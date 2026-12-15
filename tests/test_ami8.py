"""Tests for ami8. Run: python3 -m pytest tests/  (or plain python3)."""
import os
import struct
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
import ami8  # noqa: E402


def synthetic_image():
    """A minimal AMIBIOS8-like image: one stored module + signature."""
    payload = b"$TESTSTRING hello bios\x00"
    total = 12 + len(payload)
    header = struct.pack("<HHHBBI", 0xFFFF, 0xFFFF, total, 0x70, 0x80, 0)
    module = header + payload
    # Module at file offset 0x100; signature after it, pointing back.
    image = bytearray(b"\xff" * 0x100)
    image += module
    sig_at = len(image)
    image += b"AMIBIOSC0800" + b"\x00" * 6
    # far pointer at sig+0x12: segment:offset -> file offset 0x100
    image += struct.pack("<HH", 0x100, 0)
    image += b"\xff" * (0x100000 - len(image))
    assert sig_at + 0x12 + 4 <= len(image)
    return bytes(image)


def test_walk_synthetic():
    modules = ami8.walk_modules(synthetic_image())
    assert len(modules) == 1
    assert modules[0].module_id == 0x70
    assert ami8.module_expanded(synthetic_image(), modules[0]).startswith(b"$TESTSTRING")


def test_strings():
    found = ami8.extract_strings(b"\x00hello bios\x00\x00world\x00")
    texts = [t for _off, t in found]
    assert "hello bios" in texts


def test_entropy():
    assert ami8.entropy(b"\xff" * 100) == 0.0
    assert ami8.entropy(bytes(range(256))) == 8.0


def test_real_dump_if_present():
    path = os.path.expanduser("~/workspace/user/files/dump2.bin")
    if not os.path.exists(path):
        return  # dump is the author's own; not shipped with the repo
    data = open(path, "rb").read()
    modules = ami8.walk_modules(data)
    assert len(modules) == 20
    for mod in modules:
        expanded = ami8.module_expanded(data, mod)
        expected = mod.expanded_size if not mod.stored else mod.payload_size
        assert len(expanded) == expected, (mod.module_id, len(expanded), expected)
    slab = [m for m in modules if m.module_id == 0x1B][0]
    assert b"$MPT" in ami8.module_expanded(data, slab)
    setup = ami8.parse_setup(data, modules)
    assert len(setup["strings"]) == 1421
    assert len(setup["definitions"]) == 340
    assert len(setup["reachable"]) == 115
    assert len(setup["unlinked"]) == 225
    root_labels = [n["label"] for n in setup["tree"]]
    assert root_labels[:3] == ["Standard CMOS Setup", "Advanced Setup",
                               "Advanced Chipset Setup"]
    assert "Supervisor Password" in root_labels
    assert "User Password" in root_labels
    unlinked = {d["label"] for d in setup["unlinked"]}
    # Compiled into the firmware, absent from the setup menus.
    assert {"Quiet Boot", "CPU PLL Over Clock", "PCIE PLL Over Clock",
            "Clear NVRAM", "User Access Level"} <= unlinked
    reachable_labels = {setup["definitions"][r]["label"]
                        for r in setup["reachable"]}
    assert "Quick Power on Self Test" in reachable_labels
    assert "Change Supervisor Password" in reachable_labels
    # 1B/SLAB components: header + present sizes == expanded size.
    expanded, info = ami8.slab_components(data, modules)
    assert info["count"] == 34
    assert info["header_size"] == 780
    present = [c for c in info["components"] if c["present"]]
    assert len(present) == 23
    by_name = {c["name"]: c for c in info["components"]}
    assert by_name["RUN_CSEG"]["target"] == 0xF0000
    assert by_name["RUN_CSEG"]["size"] == 65536
    assert by_name["POST_CSEG"]["target"] == 0x40000
    # SETSVR_CSEG is the setup component: its offset is the $MPT base.
    assert by_name["SETSVR_CSEG"]["offset"] == setup["base"]
    assert not by_name["INTERFACE_CSEG"]["present"]
    assert by_name["ACPITBL_SEG"]["present"]
    assert info["header_size"] + sum(c["size"] for c in present) == len(expanded)
    # Definition details: choices/help/function/numeric range.
    by_label = {}
    for d in setup["definitions"].values():
        by_label.setdefault(d["label"], d)
    cpu_oc = by_label["CPU PLL Over Clock"]
    assert len(cpu_oc["choices"]) == 26
    assert cpu_oc["choices"][0] == "NO OC"
    assert cpu_oc["choices"][-1] == "-5%"
    assert by_label["SATA Configuration"]["choices"] == ["IDE", "RAID"]
    assert by_label["Quick Power on Self Test"]["choices"] == ["Disabled", "Enabled"]
    assert by_label["USB Functions"]["choices"] == ["Enabled", "Disabled"]
    assert by_label["ECLK Frequency in MHz (Dec)"]["minimum"] == 0
    assert by_label["ECLK Frequency in MHz (Dec)"]["maximum"] == 99
    choice_options = [d for d in setup["definitions"].values() if d.get("choices")]
    assert len(choice_options) == 204
    # Token encoding + optimal/failsafe defaults (RUN_CSEG RE).
    assert ami8.decode_token(0x15C4) == (1, 0xB8, 4)   # IRQ3
    assert ami8.decode_token(0x5320) == (5, 0x64, 0)   # CPU PLL OC
    assert ami8.decode_token(0x00D8) == (16, 0x1B, 0)  # Cylinder
    defaults = setup["defaults"]
    assert defaults["optimal_offset"] == 0x91B
    assert defaults["failsafe_offset"] == 0xA74
    diff = [d for d in setup["definitions"].values()
            if d.get("default_optimal") != d.get("default_failsafe")]
    assert len(diff) == 6
    assert by_label["USB 2.0 Controller Mode"]["default_optimal"] == 1
    assert by_label["USB 2.0 Controller Mode"]["default_failsafe"] == 0
    assert by_label["Quick Power on Self Test"]["default_optimal"] == 1
    assert by_label["CPU PLL Over Clock"]["default_optimal"] == 0


if __name__ == "__main__":
    test_walk_synthetic()
    test_strings()
    test_entropy()
    test_real_dump_if_present()
    print("all tests passed")
