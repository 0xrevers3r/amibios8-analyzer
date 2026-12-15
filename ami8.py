#!/usr/bin/env python3
"""
ami8 - AMIBIOS8 (legacy AMI Core 8) analyzer.

UEFITool cannot open these images: they are not UEFI. ami8 walks the
AMIBIOS8 module chain, lists every module, extracts it (decompressing
LH5 modules), hashes it, and pulls strings / setup-menu text out of
the decompressed modules.

Read-only by design: it never writes to the BIOS image, never flashes
anything, and needs no hardware. Python 3 standard library only.

Author: Alejandro Juarez Contreras (0xrevers3r) - DevSecurityMX
License: MIT (see LICENSE)

Format notes (researched from public AMIBIOS8 references, e.g.
Pinczakko's AMI BIOS reverse-engineering guide, and verified against
an ECS VX900-I dump, AMIBIOSC0800, 2012-03-30):

  * The string "AMIBIOSC0800" marks the image. At +0x12 there is a
    far pointer (offset u16, segment u16) to the *last* module.
  * Each module header starts with a far pointer to the *previous*
    module; FFFF:FFFF ends the chain. Modules therefore walk
    backwards through the ROM.
  * Header, little-endian:
        u16 prev_offset, u16 prev_segment
        u16 total_size            (header + payload, in ROM)
        u8  module_id
        u8  compression           0x80/0x90 = stored, 0x00 = LH5
        u32 run_location          (for PCI ROMs: VID/DID bytes)
        -- only when compressed --
        u32 rom_size              (compressed payload size)
        u32 expanded_size
    Stored modules have a 12-byte header; compressed modules 20.
  * Compressed payloads are raw LH5 (LHA -lh5-) streams:
    8 KiB window, NC=510, NP=14, NT=19.
  * Setup structure ($MPT, in the 1B/SLAB module): a 12-byte header
    "$MPT" + u16 mpt_rel, u16 defs_rel, u16 root_rel, u16 unknown,
    where rel offsets are from a base at (mpt_offset - mpt_rel).
    Option definitions live at defs_rel..root_rel; the root menu
    stream starts at root_rel. Menu stream tokens: 41 u16 = option
    jump, 42 u16 text + 01 u16 target = submenu, 42 u16 text +
    06 u16 confirm = action, 43 u8 separator, 44 u8 u16 header,
    45 u8 u16 text u16 function = info line, 00 = end. Text IDs
    index the string table in module 21 (header "GNALSU", table
    offset u16 at +8, u16 offsets relative to the table).
    Definition lengths are flag-driven; the rules in
    _definition_length were derived from, and validated against,
    the VX900-I dump: sequential parsing lands exactly on the
    root stream and every menu option jump lands on a definition.
    Options defined but never jumped to from the root menu are
    reported as unlinked -- compiled into the firmware, absent
    from setup. That is a structural fact, not a guess from text.
  * Main module (1B/SLAB) components: u16 component count, u16
    header size, then count entries of {u32 target address,
    u32 size | present<<31} starting at offset 4. Near the end of
    the header, one name record per component: u8 class, u16
    header-entry offset (4 + 8*index), NUL-terminated name.
    Present components follow the header back to back, in entry
    order; absent ones (BSS/data segments) occupy no file bytes.
    On the VX900-I: 34 components, 23 present, and header plus
    present sizes lands exactly on the expanded SLAB size.
    SETSVR_CSEG is the setup component: its file offset is the
    $MPT base. RUN_CSEG targets F0000, POST_CSEG 40000, and so on.
  * Option definition details (type 1, choice options): byte 6
    is 2 when a choice list follows, 0 when the value is produced
    by a function instead. After byte 6, in order: u16 help text
    ID if flags & 0x80, u16 function if flags & 0x40, a 3-byte
    condition block if flags & 0x10, then u8 choice count and
    that many u16 choice text IDs (0xFFFF = empty slot). This
    parses exactly, end to end, for all 204 choice options in
    the VX900-I dump. Numeric options (type 6) carry u16 minimum
    at byte 6 and u16 maximum at byte 8. The low two flag bits
    and the condition block are reported raw: on this board the
    User Password submenu carries 03 where other root entries
    carry 01, which suggests an access level, but that semantics
    is not claimed. Choice order is value order, not default.
  * Setup tokens and CMOS defaults, reverse engineered from
    RUN_CSEG code (token reader F000:0FA0, classifier F000:1162,
    mask builder F000:11EE, default getters F000:0D8A/11BB):
    token bits [15:12] = value width in bits (0 means 16),
    bits [11:3] = CMOS byte, bits [2:0] = bit position.
    Example: IRQ3 token 15C4 = width 1, CMOS B8h bit 4; IRQ4
    is the next bit. CPU PLL Over Clock token 5320 = width 5,
    CMOS 64h bit 0, matching its 26 choices. CMOS bytes up to
    ECh are normal CMOS, EDh..100h extended, above that invalid;
    tokens 61C0/6260/1088 (supervisor/user password, specific
    key) are special-cased in a list at RUN_CSEG A6Ch.
    Two default tables in RUN_CSEG, indexed by CMOS byte - 10h,
    are located through the getter code pattern. On the VX900-I
    they differ in only 6 bytes / 6 options, and the semantics
    identify them: the first table gives USB HiSpeed, MPS 1.4,
    IDE BusMaster Enabled (optimal), the second FullSpeed,
    MPS 1.1, Disabled (failsafe).
"""

import argparse
import collections
import hashlib
import json
import math
import os
import re
import struct
import sys

# ---------------------------------------------------------------- names
# Module IDs as used by AMI's own module manager (MMTool). Factual
# identifiers, kept so reports read like MMTool's listing.
MODULE_NAMES = {
    0x00: "POST", 0x01: "Setup Server", 0x02: "RunTime", 0x03: "DIM",
    0x04: "Setup Client", 0x05: "Remote Server", 0x06: "DMI Data",
    0x07: "Green PC", 0x08: "Interface", 0x09: "MP", 0x0A: "Notebook",
    0x0B: "Int-10", 0x0C: "ROM-ID", 0x0D: "Int-13", 0x0E: "OEM Logo",
    0x0F: "ACPI Table", 0x10: "ACPI AML", 0x11: "P6 Microcode",
    0x12: "Configuration", 0x13: "DMI Code", 0x14: "System Health",
    0x15: "Memory Sizing", 0x16: "Memory Test", 0x17: "Debug",
    0x18: "ADM (Display MGR)", 0x19: "ADM Font", 0x1A: "Small Logo",
    0x1B: "SLAB (main BIOS)", 0x1C: "BCP Info", 0x1D: "Dual Logo",
    0x1E: "Intel OSB", 0x20: "PCI AddOn ROM", 0x21: "Multilanguage / Strings",
    0x22: "UserDefined", 0x23: "ASCII Font", 0x24: "BIG5 Font",
    0x25: "OEM Logo", 0x2A: "User ROM", 0x2B: "PXE Code",
    0x2C: "AMI Font", 0x2D: "Battery Mgmt", 0x2E: "User ROM",
    0x30: "Font Database", 0x31: "OEM Logo Data",
    0x32: "Graphic Logo Code", 0x33: "Graphic Logo Data",
    0x34: "Action Logo Code", 0x35: "Action Logo Data",
    0x36: "Virus", 0x37: "Online Menu", 0x38: "Lang1 as ROM",
    0x39: "Lang2 as ROM", 0x3A: "Lang3 as ROM", 0x70: "OSD Bitmaps",
}

STORED = (0x80, 0x90)

# ---------------------------------------------------------------- LH5
# Raw LH5 decoder. Standard LZH parameters for -lh5-.
_NC, _NP, _NT = 510, 14, 19
_TBIT, _PBIT, _CBIT = 5, 4, 9
_THRESHOLD = 3


class _Bits:
    """MSB-first bit reader over a bytes object."""

    __slots__ = ("data", "pos")

    def __init__(self, data):
        self.data = data
        self.pos = 0  # in bits

    def get(self, count):
        value = 0
        data, pos = self.data, self.pos
        for _ in range(count):
            byte = pos >> 3
            bit = (data[byte] >> (7 - (pos & 7))) & 1 if byte < len(data) else 0
            value = (value << 1) | bit
            pos += 1
        self.pos = pos
        return value


class _Huffman:
    """Canonical Huffman decoder built from code lengths."""

    def __init__(self, lengths):
        self.max_len = max(lengths) if lengths else 0
        self.table = {}
        if not self.max_len:
            return
        counts = collections.Counter(l for l in lengths if l)
        code, next_code = 0, {}
        for length in range(1, self.max_len + 1):
            next_code[length] = code
            code = (code + counts.get(length, 0)) << 1
        for symbol, length in enumerate(lengths):
            if length:
                self.table[(length, next_code[length])] = symbol
                next_code[length] += 1

    def decode(self, bits):
        code = 0
        for length in range(1, self.max_len + 1):
            code = (code << 1) | bits.get(1)
            symbol = self.table.get((length, code))
            if symbol is not None:
                return symbol
        raise ValueError("invalid Huffman code at bit %d" % bits.pos)


def _read_code_lengths(bits, count, nbit, special_index):
    """Read a PT-style code-length table; returns a decoder callable."""
    n = bits.get(nbit)
    if n == 0:
        constant = bits.get(nbit)
        return lambda: constant
    lengths = [0] * count
    i = 0
    while i < n:
        c = bits.get(3)
        if c == 7:
            while bits.get(1):
                c += 1
        lengths[i] = c
        i += 1
        if i == special_index:
            i += bits.get(2)  # run of zero lengths
    huff = _Huffman(lengths)
    return lambda: huff.decode(bits)


def lh5_decode(data, expanded_size):
    """Decode a raw LH5 stream to exactly expanded_size bytes."""
    bits = _Bits(data)
    out = bytearray()
    while len(out) < expanded_size:
        block_symbols = bits.get(16)
        if block_symbols == 0:
            break
        # T table (encodes the C table's code lengths)
        decode_t = _read_code_lengths(bits, _NT, _TBIT, 3)
        # C table (literals + match lengths)
        n = bits.get(_CBIT)
        if n == 0:
            constant = bits.get(_CBIT)
            decode_c = lambda c=constant: c
        else:
            lengths = [0] * _NC
            i = 0
            while i < n:
                c = decode_t()
                if c <= 2:
                    run = 1 if c == 0 else bits.get(4) + 3 if c == 1 else bits.get(_CBIT) + 20
                    i += run  # zero lengths, already initialised
                else:
                    lengths[i] = c - 2
                    i += 1
            huff_c = _Huffman(lengths)
            decode_c = lambda h=huff_c: h.decode(bits)
        # P table (match positions)
        decode_p = _read_code_lengths(bits, _NP, _PBIT, -1)

        for _ in range(block_symbols):
            if len(out) >= expanded_size:
                break
            symbol = decode_c()
            if symbol < 256:
                out.append(symbol)
            else:
                length = symbol - 256 + _THRESHOLD
                p = decode_p()
                distance = ((1 << (p - 1)) + bits.get(p - 1)) if p else 0
                start = len(out) - distance - 1
                if start < 0:
                    raise ValueError("match distance before start of output")
                for k in range(length):
                    out.append(out[start + k])
    if len(out) != expanded_size:
        raise ValueError("LH5 decoded %d bytes, expected %d" % (len(out), expanded_size))
    return bytes(out)


# ---------------------------------------------------------------- modules
class Module:
    __slots__ = ("index", "offset", "prev", "total_size", "module_id",
                 "compression", "run_location", "rom_size", "expanded_size")

    @property
    def name(self):
        return MODULE_NAMES.get(self.module_id, "Unknown")

    @property
    def stored(self):
        return self.compression in STORED

    @property
    def header_size(self):
        return 12 if self.stored else 20

    @property
    def payload_size(self):
        if self.stored:
            # Normally total_size includes the 12-byte header.
            # ROM-ID (0x0c) is the exception seen in the wild:
            # total_size is the payload size alone (8 bytes).
            if self.total_size < self.header_size:
                return self.total_size
            return self.total_size - self.header_size
        return self.rom_size

    def pci_ids(self):
        """For PCI AddOn ROMs, run_location carries VID/DID bytes."""
        if self.module_id != 0x20:
            return None
        raw = struct.pack("<I", self.run_location)
        vid, did = struct.unpack_from("<HH", raw, 0)
        # AMI stores them byte-swapped in some images; report both
        # only when the plain reading looks like a real vendor.
        return vid, did

    def to_dict(self, data=None):
        info = {
            "index": self.index,
            "offset": self.offset,
            "offset_hex": "%06x" % self.offset,
            "id": self.module_id,
            "id_hex": "%02x" % self.module_id,
            "name": self.name,
            "compression": self.compression,
            "stored": self.stored,
            "total_size": self.total_size,
            "payload_size": self.payload_size,
            "expanded_size": self.expanded_size if not self.stored else self.payload_size,
            "run_location": "%08x" % self.run_location,
        }
        ids = self.pci_ids()
        if ids:
            info["pci_vid_did_raw"] = "%04x:%04x" % ids
        if data is not None:
            info["sha256"] = hashlib.sha256(data).hexdigest()
            info["entropy"] = round(entropy(data), 3)
        return info


def entropy(data):
    if not data:
        return 0.0
    counts = collections.Counter(data)
    total = len(data)
    return -sum((c / total) * math.log2(c / total) for c in counts.values())


def find_signature(data):
    idx = data.find(b"AMIBIOSC0800")
    if idx < 0:
        # Some images carry the signature in the bootblock only.
        idx = data.find(b"AMIBIOSC")
    return idx


def walk_modules(data):
    """Walk the module chain backwards; return modules in ROM order."""
    sig = find_signature(data)
    if sig < 0:
        raise ValueError("AMIBIOSC signature not found - not an AMIBIOS8 image?")
    # ROM is mapped at the top of the 1 MiB space in these images;
    # for larger ROMs the mapping base shifts accordingly.
    base = max(0, 0x100000 - len(data)) if len(data) <= 0x100000 else 0
    lo, hi = struct.unpack_from("<HH", data, sig + 0x12)
    offset = (hi << 4) + lo - base
    modules, seen = [], set()
    while True:
        if offset in seen or not (0 <= offset < len(data) - 12):
            raise ValueError("module chain broken at offset %06x" % offset)
        seen.add(offset)
        prev_lo, prev_hi, total, module_id, compression, run_loc = \
            struct.unpack_from("<HHHBBI", data, offset)
        mod = Module()
        mod.offset, mod.prev = offset, (prev_lo, prev_hi)
        mod.total_size, mod.module_id = total, module_id
        mod.compression, mod.run_location = compression, run_loc
        if mod.stored:
            mod.rom_size = mod.payload_size
            mod.expanded_size = mod.payload_size
        else:
            mod.rom_size, mod.expanded_size = \
                struct.unpack_from("<II", data, offset + 12)
        modules.append(mod)
        if prev_lo == 0xFFFF and prev_hi == 0xFFFF:
            break
        offset = (prev_hi << 4) + prev_lo - base
    modules.reverse()
    for i, mod in enumerate(modules):
        mod.index = i
    return modules


def module_payload(data, mod):
    start = mod.offset + mod.header_size
    return data[start:start + mod.payload_size]


def module_expanded(data, mod):
    payload = module_payload(data, mod)
    if mod.stored:
        return payload
    return lh5_decode(payload, mod.expanded_size)


# ---------------------------------------------------------------- strings
_PRINTABLE = re.compile(rb"[\x20-\x7e]{4,}")
_UTF16 = re.compile(rb"(?:[\x20-\x7e]\x00){4,}")


def extract_strings(data, min_len=4):
    """ASCII and UTF-16LE strings with offsets, longest first kept in order."""
    found = []
    for m in _PRINTABLE.finditer(data):
        if len(m.group()) >= min_len:
            found.append((m.start(), m.group().decode("ascii", "replace")))
    for m in _UTF16.finditer(data):
        text = m.group().decode("utf-16-le", "replace")
        if len(text) >= min_len:
            found.append((m.start(), text))
    found.sort()
    return found


MENU_KEYWORDS = (
    "password", "boot", "usb", "sata", "ide", "acpi", "apm", "pci",
    "irq", "dma", "serial", "parallel", "floppy", "network", "lan",
    "pxe", "video", "graphics", "memory", "cpu", "overclock", "voltage",
    "fan", "temperature", "security", "tpm", "secure", "setup", "advanced",
    "chipset", "power", "wake", "resume", "suspend", "legacy", "uefi",
    "nvme", "ahci", "raid", "audio", "wlan", "bluetooth", "hyper",
    "virtualization", "execute disable", "spread spectrum",
)


def menu_strings(data, modules):
    """Setup-menu-looking strings, from the strings/SLAB/setup modules.

    Honest scope: this lists the menu text present in the firmware.
    Whether a given entry is hidden in setup is decided by the setup
    structure ($MPT in the 1B/SLAB module); ami8 reports where $MPT
    lives so that structure can be parsed next, it does not guess
    visibility from text alone.
    """
    results, mpt_offsets = [], []
    for mod in modules:
        try:
            expanded = module_expanded(data, mod)
        except Exception:
            continue
        for m in re.finditer(rb"\$MPT", expanded):
            mpt_offsets.append((mod, m.start()))
        if mod.module_id not in (0x21, 0x1B, 0x01, 0x04, 0x37):
            continue
        for offset, text in extract_strings(expanded, min_len=3):
            clean = text.strip()
            if len(clean) < 3 or not any(c.isalpha() for c in clean):
                continue
            # Menu entries are mostly words, not code gibberish.
            letters = sum(c.isalpha() or c.isspace() for c in clean)
            if letters / len(clean) < 0.75:
                continue
            if any(k in clean.lower() for k in MENU_KEYWORDS):
                results.append((mod, offset, clean))
    return results, mpt_offsets


def regions(data):
    """Non-0xFF regions, merging gaps smaller than 256 bytes."""
    spans, start = [], None
    for i, byte in enumerate(data):
        if byte != 0xFF and start is None:
            start = i
        elif byte == 0xFF and start is not None:
            spans.append((start, i))
            start = None
    if start is not None:
        spans.append((start, len(data)))
    merged = []
    for a, b in spans:
        if merged and a - merged[-1][1] < 256:
            merged[-1] = (merged[-1][0], b)
        else:
            merged.append((a, b))
    return merged


# ---------------------------------------------------------------- setup ($MPT)
def parse_string_table(expanded):
    """Module 21 string table: list of strings indexed by text ID."""
    if len(expanded) < 0x18:
        raise ValueError("strings module too small")
    table_off = struct.unpack_from("<H", expanded, 8)[0]
    if not (0 < table_off < len(expanded) - 2):
        raise ValueError("bad string table offset %d" % table_off)
    first = struct.unpack_from("<H", expanded, table_off)[0]
    count = first // 2
    strings = []
    for i in range(count):
        rel = struct.unpack_from("<H", expanded, table_off + 2 * i)[0]
        start = table_off + rel
        if start >= len(expanded):
            strings.append("")
            continue
        end = expanded.find(b"\x00", start)
        raw = expanded[start:end if end >= 0 else len(expanded)]
        strings.append(raw.decode("latin-1").replace("\r", " / "))
    return strings


def _definition_length(slab, a, typ, flags):
    """Length of one option definition at slab[a]. See format notes."""
    b6 = slab[a + 6]
    if typ == 1:
        if not flags & 0xC0:
            if b6 == 0:
                return 12 if flags & 0x10 else 7
            if flags & 0x10:
                return 11 + 2 * slab[a + 10]
            return 8 + 2 * slab[a + 7]
        if flags & 0x40:
            if b6 == 0:
                return 11 if flags & 0x80 else 9
            count_at = a + (11 if flags & 0x80 else 9)
            return (12 if flags & 0x80 else 10) + 2 * slab[count_at]
        # help text, no function
        if b6 == 0:
            return 14 if flags & 0x10 else 9
        j = a + 9
        if flags & 0x10:
            # extra u16, then sub-flags byte + choice count
            return 13 + 2 * slab[a + 12]
        return 10 + 2 * slab[j]
    if typ == 6:  # numeric
        return 11 + (2 if flags & 0x20 else 0) + (5 if flags & 0x80 else 0)
    if typ == 4:  # password / key entry
        return 10
    if typ == 2:  # date
        return 16
    if typ == 3:  # time
        return 18 if flags & 0x80 else 14 if flags & 0x10 else 9
    raise ValueError("unknown definition type %d at %06x" % (typ, a))


def _definition_details(slab, a, typ, flags, length, text):
    """Help/function/choices/numeric range for one definition.

    Only fields validated against the VX900-I dump are decoded;
    anything else is returned as raw hex. See format notes.
    """
    raw = slab[a:a + length]
    details = {"raw": raw.hex()}
    if typ == 1:
        pos = 7
        if flags & 0x80 and pos + 2 <= length:
            help_id = struct.unpack_from("<H", raw, pos)[0]
            details["help_id"] = help_id
            details["help"] = text(help_id).strip()
            pos += 2
        if flags & 0x40 and pos + 2 <= length:
            details["function"] = struct.unpack_from("<H", raw, pos)[0]
            pos += 2
        if flags & 0x10 and raw[6] == 2 and pos + 3 <= length:
            details["condition"] = raw[pos:pos + 3].hex()
            pos += 3
        if raw[6] == 2 and pos < length:
            count = raw[pos]
            pos += 1
            choices = []
            for i in range(count):
                if pos + 2 > length:
                    break
                cid = struct.unpack_from("<H", raw, pos)[0]
                pos += 2
                choices.append(None if cid == 0xFFFF else text(cid).strip())
            if pos == length:
                details["choices"] = choices
    elif typ == 6 and length >= 11:
        details["minimum"], details["maximum"] = \
            struct.unpack_from("<HH", raw, 6)
    elif typ == 4 and length >= 10:
        help_id, func = struct.unpack_from("<HH", raw, 6)
        details["help_id"] = help_id
        details["help"] = text(help_id).strip()
        details["function"] = func
    return details


def decode_token(token):
    """Setup token -> (width_bits, cmos_byte, bit_position)."""
    width = token >> 12 or 16
    return width, (token & 0xFFF) >> 3, token & 7


# Default-getter code in RUN_CSEG: mov si,table / cmp dx,8 /
# ja +7 / movzbw ax,cs:[bx+si-10h] ... Two copies, one per table.
_DEFAULT_GETTER = bytes.fromhex("83fa0877072e0fb640f0")


def parse_defaults(data, modules):
    """Optimal/failsafe CMOS default tables from RUN_CSEG.

    Returns {"optimal": bytes, "failsafe": bytes,
    "optimal_offset": int, "failsafe_offset": int} where each
    table is indexed by CMOS byte - 0x10, or None if the getter
    pattern is not found exactly twice.
    """
    _expanded, info = slab_components(data, modules)
    run = next((c for c in info["components"]
                if c["name"] == "RUN_CSEG" and c["present"]), None)
    if run is None:
        return None
    blob = _expanded[run["offset"]:run["offset"] + run["size"]]
    offsets = []
    i = 0
    while True:
        i = blob.find(_DEFAULT_GETTER, i)
        if i < 0:
            break
        # mov si, imm16 immediately before the pattern
        if i >= 3 and blob[i - 3] == 0xBE:
            offsets.append(struct.unpack_from("<H", blob, i - 2)[0])
        i += 1
    offsets = sorted(set(offsets))
    if len(offsets) != 2:
        return None
    # CMOS 10h..ECh inclusive
    length = 0xEC - 0x10 + 1
    tables = [blob[o:o + length] for o in offsets]
    if any(len(t) != length for t in tables):
        return None
    return {"optimal": tables[0], "failsafe": tables[1],
            "optimal_offset": offsets[0], "failsafe_offset": offsets[1]}


def token_default(table, token):
    """Default value of a token in one default table, or None."""
    width, byte, bit = decode_token(token)
    if byte < 0x10 or byte - 0x10 >= len(table):
        return None
    raw = int.from_bytes(table[byte - 0x10:byte - 0x10 + 4].ljust(4, b"\0"),
                         "little")
    return (raw >> bit) & ((1 << width) - 1)


def parse_setup(data, modules):
    """Parse $MPT: menu tree, option definitions, unlinked options."""
    slab_mod = next((m for m in modules if m.module_id == 0x1B), None)
    str_mod = next((m for m in modules if m.module_id == 0x21), None)
    if slab_mod is None or str_mod is None:
        raise ValueError("need SLAB (1b) and strings (21) modules for setup")
    slab = module_expanded(data, slab_mod)
    strings = parse_string_table(module_expanded(data, str_mod))

    def text(tid):
        return strings[tid] if 0 <= tid < len(strings) else "<text %04x>" % tid

    mpt = slab.find(b"$MPT")
    if mpt < 0:
        raise ValueError("$MPT not found in SLAB module")
    mpt_rel, defs_rel, root_rel, _unknown = struct.unpack_from("<4H", slab, mpt + 4)
    base = mpt - mpt_rel
    if base < 0 or base + root_rel >= len(slab):
        raise ValueError("$MPT header does not fit SLAB module")

    # Option definitions, defs_rel..root_rel, parsed sequentially.
    definitions = {}
    rel = defs_rel
    while rel < root_rel:
        a = base + rel
        typ = slab[a]
        text_id, token = struct.unpack_from("<HH", slab, a + 1)
        flags = slab[a + 5]
        length = _definition_length(slab, a, typ, flags)
        if length <= 0 or rel + length > root_rel:
            raise ValueError("definition at rel %04x overruns root stream" % rel)
        definition = {
            "rel": rel, "type": typ, "text_id": text_id,
            "label": text(text_id).strip(), "token": token,
            "flags": flags, "length": length,
        }
        definition.update(_definition_details(slab, a, typ, flags, length, text))
        definitions[rel] = definition
        rel += length
    if rel != root_rel:
        raise ValueError("definitions end at %04x, root stream at %04x" % (rel, root_rel))

    defaults = parse_defaults(data, modules)
    for definition in definitions.values():
        width, byte, bit = decode_token(definition["token"])
        definition["width"] = width
        definition["cmos_byte"] = byte
        definition["cmos_bit"] = bit
        if defaults:
            definition["default_optimal"] = token_default(
                defaults["optimal"], definition["token"])
            definition["default_failsafe"] = token_default(
                defaults["failsafe"], definition["token"])

    reachable = set()
    seen_streams = set()

    def parse_stream(stream_rel):
        if stream_rel in seen_streams:
            return []
        seen_streams.add(stream_rel)
        nodes, i = [], base + stream_rel
        while True:
            if i >= len(slab):
                raise ValueError("menu stream overruns SLAB module")
            op = slab[i]
            if op == 0x00:
                return nodes
            if op == 0x41:
                target = struct.unpack_from("<H", slab, i + 1)[0]
                reachable.add(target)
                definition = definitions.get(target)
                nodes.append({
                    "kind": "option", "rel": target,
                    "label": definition["label"] if definition else "<no definition>",
                    "token": definition["token"] if definition else None,
                    "flags": definition["flags"] if definition else None,
                    "choices": definition.get("choices") if definition else None,
                    "help": definition.get("help") if definition else None,
                    "definition": definition,
                })
                i += 3
            elif op == 0x43:
                nodes.append({"kind": "separator", "style": slab[i + 1]})
                i += 2
            elif op == 0x44:
                tid = struct.unpack_from("<H", slab, i + 2)[0]
                nodes.append({"kind": "header", "label": text(tid).strip()})
                i += 4
            elif op == 0x45:
                tid, func = struct.unpack_from("<HH", slab, i + 2)
                nodes.append({"kind": "info", "label": text(tid).strip(),
                              "function": func})
                i += 6
            elif op == 0x42:
                tid = struct.unpack_from("<H", slab, i + 1)[0]
                sub = slab[i + 3]
                if sub == 0x01:
                    target = struct.unpack_from("<H", slab, i + 4)[0]
                    flags = slab[i + 6]
                    j = i + 8
                    help_text = None
                    if flags & 0x80:
                        help_text = text(struct.unpack_from("<H", slab, j)[0]).strip()
                        j += 2
                    if flags & 0x20:
                        j += 2  # extra u16, meaning not yet established
                    nodes.append({
                        "kind": "submenu", "label": text(tid).strip(),
                        "flags": flags, "help": help_text,
                        "children": parse_stream(target),
                    })
                    i = j
                elif sub == 0x06:
                    confirm = struct.unpack_from("<H", slab, i + 4)[0]
                    flags = slab[i + 6]
                    # Fixed-size action entry: 12 bytes, +2 with help text.
                    # Trailing layout bytes are kept raw, not interpreted.
                    length = 12 + (2 if flags & 0x80 else 0)
                    nodes.append({
                        "kind": "action", "label": text(tid).strip(),
                        "confirm": text(confirm).strip(), "flags": flags,
                        "trailing": slab[i + 8:i + length].hex(),
                    })
                    i += length
                elif sub == 0x43:
                    nodes.append({"kind": "label", "label": text(tid).strip()})
                    i += 4
                else:
                    raise ValueError("unknown 42 sub-token %02x at %06x" % (sub, i))
            else:
                raise ValueError("unknown menu token %02x at %06x" % (op, i))

    tree = parse_stream(root_rel)
    unlinked = [d for r, d in sorted(definitions.items()) if r not in reachable]
    return {
        "mpt_offset": mpt, "base": base, "root_rel": root_rel,
        "defs_rel": defs_rel, "strings": strings,
        "definitions": definitions, "tree": tree,
        "reachable": reachable, "unlinked": unlinked, "defaults": defaults,
    }


def _default_text(definition, value):
    choices = definition.get("choices")
    if choices and value is not None and value < len(choices) \
            and choices[value] is not None:
        return "%d (%s)" % (value, choices[value])
    return str(value)


def _setup_lines(nodes, depth=0):
    lines = []
    for node in nodes:
        pad = "  " * depth
        kind = node["kind"]
        if kind == "separator":
            lines.append(pad + "-" * 40)
        elif kind == "header":
            lines.append(pad + "# " + node["label"])
        elif kind == "info":
            lines.append(pad + "%s  (info, func %04x)" % (node["label"], node["function"]))
        elif kind == "option":
            line = pad + "%s  [rel %04x token %04x flags %02x]" % (
                node["label"], node["rel"], node["token"] or 0, node["flags"] or 0)
            if node.get("choices"):
                line += "  choices: " + " | ".join(
                    c if c is not None else "(empty)" for c in node["choices"])
            d = node.get("definition")
            if d:
                line += "  cmos %02x bit %d w %d" % (
                    d["cmos_byte"], d["cmos_bit"], d["width"])
                if d.get("default_optimal") is not None:
                    line += "  optimal %s failsafe %s" % (
                        _default_text(d, d["default_optimal"]),
                        _default_text(d, d["default_failsafe"]))
            lines.append(line)
        elif kind == "action":
            lines.append(pad + "%s  [action flags %02x]" % (node["label"], node["flags"]))
        elif kind == "label":
            lines.append(pad + node["label"])
        elif kind == "submenu":
            lines.append(pad + node["label"] + "  [submenu flags %02x]" % node["flags"])
            lines.extend(_setup_lines(node["children"], depth + 1))
    return lines


# ---------------------------------------------------------------- 1B/SLAB
def parse_slab_components(expanded):
    """Parse the 1B/SLAB component table. See format notes above."""
    if len(expanded) < 4:
        raise ValueError("SLAB module too small")
    count, header_size = struct.unpack_from("<HH", expanded, 0)
    if not (0 < count < 512 and 4 + 8 * count <= header_size < len(expanded)):
        raise ValueError("bad SLAB header: count=%d header=%d" % (count, header_size))

    def try_names(start):
        names, off = [], start
        for i in range(count):
            if off + 3 > header_size:
                return None
            cls, entry = struct.unpack_from("<BH", expanded, off)
            if entry != 4 + 8 * i:
                return None
            end = expanded.find(b"\x00", off + 3, header_size)
            if end < 0:
                return None
            raw = expanded[off + 3:end]
            if not raw or any(b < 0x20 or b > 0x7E for b in raw):
                return None
            names.append((cls, raw.decode("ascii")))
            off = end + 1
        return names if off == header_size else None

    names = None
    for start in range(4 + 8 * count, header_size):
        names = try_names(start)
        if names is not None:
            break
    if names is None:
        raise ValueError("SLAB component names not found in header")

    components, pos = [], header_size
    for i, (cls, name) in enumerate(names):
        target, raw_size = struct.unpack_from("<II", expanded, 4 + 8 * i)
        size = raw_size & 0x7FFFFFFF
        present = bool(raw_size & 0x80000000)
        comp = {
            "index": i, "name": name, "class": cls, "target": target,
            "size": size, "present": present,
            "offset": pos if present else None,
        }
        if present:
            comp["sha256"] = hashlib.sha256(expanded[pos:pos + size]).hexdigest()
            pos += size
        components.append(comp)
    if pos != len(expanded):
        raise ValueError(
            "SLAB components end at %06x, expanded size is %06x" % (pos, len(expanded)))
    return {"count": count, "header_size": header_size, "components": components}


def slab_components(data, modules):
    slab_mod = next((m for m in modules if m.module_id == 0x1B), None)
    if slab_mod is None:
        raise ValueError("need SLAB (1b) module for components")
    expanded = module_expanded(data, slab_mod)
    return expanded, parse_slab_components(expanded)


def _component_lines(info):
    lines = []
    for comp in info["components"]:
        lines.append("%-2d %-16s class=%-2d target=%06x size=%6d  %s" % (
            comp["index"], comp["name"], comp["class"], comp["target"],
            comp["size"],
            ("file=%06x sha256=%s" % (comp["offset"], comp["sha256"][:16]))
            if comp["present"] else "absent (no file bytes)"))
    return lines


# ---------------------------------------------------------------- CLI
def load(path):
    with open(path, "rb") as fh:
        return fh.read()


def cmd_list(data, _args):
    modules = walk_modules(data)
    print("image: %d bytes  sha256=%s" % (len(data), hashlib.sha256(data).hexdigest()))
    print("empty (0xFF): %d bytes (%.1f%%)" % (data.count(0xFF), 100 * data.count(0xFF) / len(data)))
    print()
    print("%-3s %-8s %-4s %-24s %-6s %9s %9s  %s" %
          ("#", "offset", "id", "name", "comp", "rom", "expanded", "sha256 (expanded)"))
    for mod in modules:
        try:
            expanded = module_expanded(data, mod)
            digest = hashlib.sha256(expanded).hexdigest()[:16]
            status = ""
        except Exception as exc:  # keep listing even if one module fails
            digest, status = "-", "  DECODE ERROR: %s" % exc
        print("%-3d %06x   %02x   %-24s %02x     %9d %9d  %s%s" %
              (mod.index, mod.offset, mod.module_id, mod.name[:24],
               mod.compression, mod.payload_size,
               mod.expanded_size if not mod.stored else mod.payload_size,
               digest, status))
    print()
    print("regions with data:")
    for a, b in regions(data):
        chunk = data[a:b]
        print("  %06x-%06x  %7d B  entropy=%.2f" % (a, b, b - a, entropy(chunk)))
    return 0


def cmd_extract(data, args):
    modules = walk_modules(data)
    os.makedirs(args.out, exist_ok=True)
    manifest = []
    for mod in modules:
        entry = mod.to_dict()
        try:
            expanded = module_expanded(data, mod)
            entry.update(mod.to_dict(expanded))
            name = "%02d_%02x_%s.bin" % (
                mod.index, mod.module_id,
                re.sub(r"[^A-Za-z0-9]+", "_", mod.name).strip("_") or "module")
            with open(os.path.join(args.out, name), "wb") as fh:
                fh.write(expanded)
            entry["file"] = name
            print("extracted %s (%d bytes)" % (name, len(expanded)))
        except Exception as exc:
            entry["error"] = str(exc)
            print("FAILED module %02x at %06x: %s" % (mod.module_id, mod.offset, exc))
        manifest.append(entry)
    with open(os.path.join(args.out, "manifest.json"), "w") as fh:
        json.dump({"image_sha256": hashlib.sha256(data).hexdigest(),
                   "image_size": len(data), "modules": manifest}, fh, indent=2)
    print("manifest: %s" % os.path.join(args.out, "manifest.json"))
    return 0


def cmd_strings(data, args):
    modules = walk_modules(data)
    needle = args.contains.lower() if args.contains else None
    for mod in modules:
        try:
            expanded = module_expanded(data, mod)
        except Exception:
            continue
        for offset, text in extract_strings(expanded, min_len=args.min_len):
            if needle and needle not in text.lower():
                continue
            print("%02x %-24s +%06x  %s" % (mod.module_id, mod.name[:24], offset, text))
    return 0


def cmd_menus(data, _args):
    modules = walk_modules(data)
    results, mpt = menu_strings(data, modules)
    for mod, offset in mpt:
        print("$MPT setup structure: module %02x (%s) at expanded offset %06x"
              % (mod.module_id, mod.name, offset))
    if mpt:
        print("note: run the setup command to parse $MPT (menu tree +")
        print("      options defined in firmware but absent from setup).")
        print()
    seen = set()
    for mod, offset, text in results:
        if text in seen:
            continue
        seen.add(text)
        print("%02x +%06x  %s" % (mod.module_id, offset, text))
    print()
    print("%d unique menu-like strings" % len(seen))
    return 0


def cmd_setup(data, args):
    modules = walk_modules(data)
    setup = parse_setup(data, modules)
    print("$MPT at SLAB expanded offset %06x, base %06x, root rel %04x"
          % (setup["mpt_offset"], setup["base"], setup["root_rel"]))
    print("strings: %d  definitions: %d  reachable options: %d  unlinked: %d"
          % (len(setup["strings"]), len(setup["definitions"]),
             len(setup["reachable"]), len(setup["unlinked"])))
    if not args.unlinked_only:
        print()
        print("\n".join(_setup_lines(setup["tree"])))
    print()
    print("Unlinked options (defined in firmware, absent from setup): %d"
          % len(setup["unlinked"]))
    for d in setup["unlinked"]:
        line = "  rel %04x  token %04x  flags %02x  %s" % (
            d["rel"], d["token"], d["flags"], d["label"])
        if d.get("choices"):
            line += "  choices: " + " | ".join(
                c if c is not None else "(empty)" for c in d["choices"])
        elif "minimum" in d:
            line += "  range: %d..%d" % (d["minimum"], d["maximum"])
        line += "  cmos %02x bit %d w %d" % (d["cmos_byte"], d["cmos_bit"], d["width"])
        if d.get("default_optimal") is not None:
            line += "  optimal %s failsafe %s" % (
                _default_text(d, d["default_optimal"]),
                _default_text(d, d["default_failsafe"]))
        print(line)
    return 0


def cmd_components(data, args):
    modules = walk_modules(data)
    expanded, info = slab_components(data, modules)
    present = [c for c in info["components"] if c["present"]]
    print("SLAB expanded: %d bytes  header: %d  components: %d  present: %d  absent: %d"
          % (len(expanded), info["header_size"], info["count"],
             len(present), info["count"] - len(present)))
    print()
    print("\n".join(_component_lines(info)))
    if args.out:
        os.makedirs(args.out, exist_ok=True)
        manifest = []
        for comp in info["components"]:
            entry = dict(comp)
            if comp["present"]:
                name = "%02d_%s.bin" % (comp["index"], comp["name"])
                with open(os.path.join(args.out, name), "wb") as fh:
                    fh.write(expanded[comp["offset"]:comp["offset"] + comp["size"]])
                entry["file"] = name
            manifest.append(entry)
        with open(os.path.join(args.out, "manifest.json"), "w") as fh:
            json.dump({"header_size": info["header_size"],
                       "components": manifest}, fh, indent=2)
        print()
        print("extracted %d present components to %s" % (len(present), args.out))
    return 0


def cmd_report(data, args):
    modules = walk_modules(data)
    lines = []
    lines.append("# AMIBIOS8 report")
    lines.append("")
    lines.append("- Image: %d bytes" % len(data))
    lines.append("- SHA-256: `%s`" % hashlib.sha256(data).hexdigest())
    lines.append("- Empty (0xFF): %.1f%%" % (100 * data.count(0xFF) / len(data)))
    lines.append("- Modules: %d" % len(modules))
    lines.append("")
    lines.append("| # | Offset | ID | Name | Comp | ROM size | Expanded | SHA-256 (expanded) |")
    lines.append("|---|---|---|---|---|---|---|---|")
    for mod in modules:
        try:
            expanded = module_expanded(data, mod)
            digest = hashlib.sha256(expanded).hexdigest()
        except Exception as exc:
            digest = "DECODE ERROR: %s" % exc
        lines.append("| %d | `%06x` | `%02x` | %s | `%02x` | %d | %d | `%s` |" % (
            mod.index, mod.offset, mod.module_id, mod.name, mod.compression,
            mod.payload_size,
            mod.expanded_size if not mod.stored else mod.payload_size, digest))
    lines.append("")
    lines.append("## Regions")
    lines.append("")
    for a, b in regions(data):
        lines.append("- `%06x-%06x` %d B, entropy %.2f" % (a, b, b - a, entropy(data[a:b])))
    try:
        _expanded, comp_info = slab_components(data, modules)
    except Exception as exc:
        comp_info = None
        lines.append("")
        lines.append("## SLAB (1B) components")
        lines.append("")
        lines.append("- not parsed: %s" % exc)
    if comp_info is not None:
        present = [c for c in comp_info["components"] if c["present"]]
        lines.append("")
        lines.append("## SLAB (1B) components")
        lines.append("")
        lines.append("- Header: %d bytes; components: %d; present: %d; absent: %d"
                     % (comp_info["header_size"], comp_info["count"],
                        len(present), comp_info["count"] - len(present)))
        lines.append("")
        lines.append("```")
        lines.extend(_component_lines(comp_info))
        lines.append("```")
    try:
        setup = parse_setup(data, modules)
    except Exception as exc:
        setup = None
        lines.append("")
        lines.append("## Setup structure ($MPT)")
        lines.append("")
        lines.append("- not parsed: %s" % exc)
    if setup is not None:
        lines.append("")
        lines.append("## Setup structure ($MPT)")
        lines.append("")
        lines.append("- `$MPT` at SLAB expanded offset `%06x`, base `%06x`, root rel `%04x`"
                     % (setup["mpt_offset"], setup["base"], setup["root_rel"]))
        lines.append("- Strings: %d; option definitions: %d; reachable from setup: %d; unlinked: %d"
                     % (len(setup["strings"]), len(setup["definitions"]),
                        len(setup["reachable"]), len(setup["unlinked"])))
        lines.append("")
        lines.append("### Menu tree")
        lines.append("")
        lines.append("```")
        lines.extend(_setup_lines(setup["tree"]))
        lines.append("```")
        lines.append("")
        lines.append("### Unlinked options (defined, absent from setup)")
        lines.append("")
        for d in setup["unlinked"]:
            lines.append("- `%s` (rel `%04x`, token `%04x`, flags `%02x`)"
                         % (d["label"], d["rel"], d["token"], d["flags"]))
    results, mpt = menu_strings(data, modules)
    lines.append("")
    lines.append("## Setup menu text")
    lines.append("")
    for mod, offset in mpt:
        lines.append("- `$MPT` in module `%02x` (%s) at expanded offset `%06x`"
                     % (mod.module_id, mod.name, offset))
    lines.append("")
    seen = set()
    for _mod, _off, text in results:
        if text not in seen:
            seen.add(text)
            lines.append("- %s" % text)
    text = "\n".join(lines) + "\n"
    if args.out:
        with open(args.out, "w") as fh:
            fh.write(text)
        print("wrote %s" % args.out)
    else:
        sys.stdout.write(text)
    return 0


def main(argv=None):
    parser = argparse.ArgumentParser(
        prog="ami8", description="AMIBIOS8 legacy BIOS analyzer (read-only)")
    parser.add_argument("image", help="BIOS image / dump file")
    sub = parser.add_subparsers(dest="command")
    sub.add_parser("list", help="list modules, hashes and regions (default)")
    p = sub.add_parser("extract", help="extract decompressed modules")
    p.add_argument("--out", default="ami8-out", help="output directory")
    p = sub.add_parser("strings", help="strings from decompressed modules")
    p.add_argument("--contains", help="only strings containing this text")
    p.add_argument("--min-len", type=int, default=4)
    sub.add_parser("menus", help="setup menu text + $MPT location")
    p = sub.add_parser("setup", help="parse $MPT: menu tree + unlinked options")
    p.add_argument("--unlinked-only", action="store_true",
                   help="only list options absent from setup")
    p = sub.add_parser("components",
                       help="list/extract 1B/SLAB components (RUN_CSEG, POST_CSEG, ...)")
    p.add_argument("--out", help="also extract present components to this directory")
    p = sub.add_parser("report", help="Markdown report")
    p.add_argument("--out", help="write report to this file")
    args = parser.parse_args(argv)
    data = load(args.image)
    handlers = {"list": cmd_list, "extract": cmd_extract,
                "strings": cmd_strings, "menus": cmd_menus,
                "setup": cmd_setup, "components": cmd_components,
                "report": cmd_report}
    return handlers[args.command or "list"](data, args)


if __name__ == "__main__":
    sys.exit(main())
