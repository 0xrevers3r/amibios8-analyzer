# ami8 — AMIBIOS8 analyzer

**The tool that didn't exist for legacy AMI BIOS.**

UEFITool cannot open AMIBIOS8 (AMI Core 8) images: they are not UEFI.
MMTool can, but it is a closed Windows/DOS utility. `ami8` is a
read-only, standard-library-only Python analyzer for these images:
it walks the module chain, lists every module, extracts it
(decompressing LH5 modules), hashes it, and pulls strings and
setup-menu text out of the decompressed modules.

Born from a dead ECS VX900-I board (VIA VX900, AMIBIOSC0800,
2012-03-30) whose BIOS was dumped with a CH341A at 3.3 V. The board
never powered on again. The dump turned out to be enough.

## Usage

```bash
python3 ami8.py dump2.bin list
python3 ami8.py dump2.bin extract --out out/
python3 ami8.py dump2.bin strings --contains password
python3 ami8.py dump2.bin menus
python3 ami8.py dump2.bin setup
python3 ami8.py dump2.bin setup --unlinked-only
python3 ami8.py dump2.bin components
python3 ami8.py dump2.bin components --out components/
python3 ami8.py dump2.bin report --out report.md
```

No dependencies. Python 3.8+. Read-only: `ami8` never modifies the
image and never flashes anything.

## What it does

- **List** — walks the module chain backwards from the
  `AMIBIOSC0800` signature, exactly as the firmware links it.
  ID, name, offset, compression, ROM size, expanded size, and
  SHA-256 of the expanded module, plus a map of data regions
  and how much of the chip is empty (`0xFF`).
- **Extract** — every module decompressed (raw LH5 decoder
  included) into its own `.bin`, with a `manifest.json`
  (offsets, sizes, hashes, entropy).
- **Strings** — ASCII and UTF-16LE strings from the *decompressed*
  modules, attributed to the module they came from. This is where
  the setup text, password prompts and PCI ROM banners live;
  none of it is visible in the raw compressed image.
- **Menus** — setup-menu-looking text from the strings / SLAB /
  setup modules, and the location of the `$MPT` setup structure
  inside the main (1B/SLAB) module.
- **Setup** — parses `$MPT` itself: the string table (module 21),
  every option definition, and the menu streams reachable from
  the root menu. It prints the real menu tree (submenus, options
  with CMOS token and raw flags, info lines, actions) and then
  the options that are **defined in the firmware but never
  linked from setup** — compiled in, absent from the menus.
  That distinction is structural, not guessed from text.
  Choice options print their full value list (CPU PLL Over
  Clock: NO OC, 1%..20%, -1%..-5%), numeric options their
  range, and help/function/condition fields are decoded where
  validated. Choice order is value order, not default.
- **Components** — splits the main 1B/SLAB module into its named
  components (RUN_CSEG, POST_CSEG, DIM_CSEG, SETSVR_CSEG,
  ACPITBL_SEG, SMI, SMBIOS, data segments, ...), with class,
  target address, size, file offset and SHA-256, and extracts
  the present ones. Absent components are BSS/data segments
  that occupy no file bytes. This is the map that makes the
  rest of the firmware addressable: SETSVR_CSEG is the setup
  component, RUN_CSEG targets F0000, POST_CSEG 40000.
- **Report** — all of the above as one Markdown file.

## Example: ECS VX900-I

```
$ python3 ami8.py dump2.bin list
image: 1048576 bytes  sha256=ed2a27de41685486f82f525ab54259b80172854464142169c4cdb375aedce5fa
empty (0xFF): 550091 bytes (52.5%)

#   offset   id   name                     comp         rom  expanded
0   075c50   80   Unknown                  80            56        56
1   075cac   06   DMI Data                 00           848      2560
2   076010   71   Unknown                  80            96        96
3   076090   70   OSD Bitmaps              80            40        40
4   0760d8   10   ACPI AML                 00          8054     18514
5   078064   2b   PXE Code                 00          1434      2372
6   078614   11   P6 Microcode             90         28668     28668
7   07f63c   20   PCI AddOn ROM            00         38851     65536
...
12  0a6010   21   Multilanguage / Strings  00         15371     33712
13  0a9c30   1b   SLAB (main BIOS)         00        189136    407040
...
19  0df6c4   08   Interface                80          2308      2308
```

20 modules, all decode cleanly. Full report in
[`examples/vx900-i-report.md`](examples/vx900-i-report.md).

Findings on that board: `$MPT` sits at expanded offset `0x304ea`
in the SLAB module. Parsing it gives 1,421 strings, 340 option
definitions, 115 options reachable from the setup menus — and
**225 defined but unlinked**. The PCI/PnP menu, for example,
shows only "Init Display First", while IRQ3/4/5/7/9/10/11/14/15,
DMA channels, Clear NVRAM, Plug & Play O/S, Quiet Boot, CPU/PCIE
PLL Over Clock, User Access Level, Debug Group Select, Headless
mode and the watchdog timer are all compiled into the firmware
and absent from setup. Supervisor/User password submenus are
reachable; the User Password submenu carries flags `03` where
every other root entry carries `01`.

Splitting the SLAB gives 34 components, 23 present and 11 absent,
and header (780 bytes) plus present sizes lands exactly on the
407,040-byte expanded module. SETSVR_CSEG's file offset is the
`$MPT` base, which cross-validates both parsers.

## Format notes

Researched from public AMIBIOS8 references (Pinczakko's AMI BIOS
reverse-engineering guide and other public module walkers) and
verified byte-for-byte against the VX900-I dump:

- `AMIBIOSC0800` signature; at `+0x12`, a far pointer
  (offset u16, segment u16) to the last module.
- Each module header starts with a far pointer to the previous
  module; `FFFF:FFFF` ends the chain.
- Header (little-endian): `u16 prev_off, u16 prev_seg,
  u16 total_size, u8 id, u8 compression, u32 run_location`,
  plus `u32 rom_size, u32 expanded_size` when compressed.
  Stored modules (`compression` `0x80`/`0x90`) have a 12-byte
  header; compressed modules (`0x00`) have 20 bytes.
  ROM-ID (`0x0c`) is an exception: its `total_size` is the
  payload size alone.
- Compressed payloads are raw LH5 (LHA `-lh5-`) streams:
  8 KiB window, NC=510, NP=14, NT=19.
- Setup (`$MPT` in the 1B/SLAB module): 12-byte header
  `"$MPT" + u16 mpt_rel, u16 defs_rel, u16 root_rel, u16 unknown`;
  offsets are relative to `mpt_offset - mpt_rel`. Option
  definitions occupy `defs_rel..root_rel`; menu streams start at
  `root_rel`. Tokens: `41 u16` option jump, `42 u16 text +
  01 u16 target` submenu, `42 u16 text + 06 u16 confirm` action,
  `43 u8` separator, `44 u8 u16` header, `45 u8 u16 text
  u16 function` info line, `00` end. Text IDs index module 21's
  string table (`"GNALSU"` header, table offset u16 at +8, u16
  offsets relative to the table). Definition lengths are
  flag-driven; the rules in `ami8.py` were derived from the
  VX900-I dump and validated by construction: sequential parsing
  lands exactly on the root stream, and every option jump lands
  on a definition start. Raw flags are reported as-is; their
  full semantics (access levels, conditions) are not claimed.
- 1B/SLAB components: `u16 count, u16 header_size`, then count
  entries of `{u32 target, u32 size | present<<31}` at offset 4.
  Near the end of the header, one name record per component:
  `u8 class, u16 entry_offset (4 + 8*index), NUL-terminated name`.
  Present components follow the header back to back in entry
  order; absent ones occupy no file bytes.

## Roadmap

- Low flag bits (access level?) and the 3-byte condition
  block are still reported raw. Setup tokens decode to CMOS
  byte/bit/width and each option reports its optimal and
  failsafe defaults from the RUN_CSEG default tables.
- Disassembly aids per component: entry points, POST code
  tables, ACPI table splitting inside ACPITBL_SEG.
- PCI AddOn ROM detail: VID/DID, PCIR header, checksum verify.
- Module checksum verification.
- Diff two images module by module.

## Safety

Work on a copy of your dump. Keep the original hash. `ami8` only
reads; flashing a modified image is a different tool and a
different risk, and is deliberately out of scope here.

## Author

Alejandro Juárez Contreras (0xrevers3r) — DevSecurityMX, Puebla, México.
Security research on his own hardware.

## License

MIT. See [LICENSE](LICENSE).
## Doom in the VX900-I dump

The same board later became a firmware payload lab. The original
id Software `linuxdoom-1.10` engine was ported to bare metal
(protected-mode entry, VGA mode 13h programmed through registers,
PS/2 keyboard, stub libc, XZ loader) with a generated WAD: own map,
monsters and graphics, no id Software assets.

The payload was inserted into a modified copy of the dump as a new
PCI AddOn ROM module and verified structurally with `ami8`:

```
12  008000   20   PCI AddOn ROM   00   140983   143348
```

- Loader: 9,216 bytes
- Doom engine, XZ-compressed: 111,212 bytes
- Generated WAD, compressed: 22,900 bytes
- Payload total: 143,348 bytes
- As an LH5 module inside the 1 MiB BIOS image: 140,983 bytes

It is playable in QEMU (walk, turn, shoot, take damage, die,
restart). Honest limits: the board is still dead, nothing was
flashed, the module carries a fake lab VID/DID, and QEMU execution
uses an `fw_cfg` transport because SeaBIOS will not execute an
Option ROM that large. Doom in firmware already existed in
coreboot/UEFI; this came from a proprietary 2012 AMIBIOS8 dump
opened with a tool that did not exist before this project.
