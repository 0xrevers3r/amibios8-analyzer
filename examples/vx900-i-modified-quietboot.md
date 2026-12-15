# Modified BIOS copy — Quiet Boot unhidden (offline lab only)

DO NOT FLASH. This image is an offline proof that the setup menu
stream can be edited and the image rebuilt so ami8 parses it.
Checksums the real BIOS loader may verify are not established,
the board does not power on, and there is no CPU to test with.

## Change

In the reachable Advanced Setup stream, the option jump at
$MPT-relative 233Dh pointed to Boot Up Numlock Status
(definition rel 1191h). It now points to Quiet Boot
(definition rel 1172h), an option that was defined in firmware
but absent from setup. Numlock becomes the unlinked one;
reachable/unlinked counts stay 115/225.

## Rebuild

- SLAB expanded (407,040 bytes) edited in place, 2 bytes changed.
- Recompressed with a literal-only LH5 encoder written for this
  lab (fixed 8-bit literal codes, no matches): 407,329 bytes,
  verified by decoding back to the exact edited SLAB.
- The larger module does not fit the original SLAB slot
  (189,136 bytes), so it was placed in the free 0xFF area at
  ROM offset 10000h, the old SLAB area erased to 0xFF, and the
  following module's previous-module pointer updated.
- A real flashable image would need proper LH5 compression
  to fit the original slot plus checksum validation.

## Verification (ami8 on the modified copy)

- 20 modules walk cleanly, setup parses, defaults tables found
  at the same RUN_CSEG offsets (091Bh optimal, 0A74h failsafe).
- Quiet Boot is now reachable:
  choices Disabled | Enabled, cmos ba bit 4, optimal Disabled.
- Boot Up Numlock Status is now in the unlinked list.
- SHA-256 of modified image:
  10887c772b5565ac476ad7fbd919eddef0b51b742d7c7e2cb22020d6dc6af4bb
- Original dump SHA-256 (unchanged):
  ed2a27de41685486f82f525ab54259b80172854464142169c4cdb375aedce5fa

## Slot-fit rebuild (real LH5 compression)

A real LH5 encoder (LZ77 + Huffman, tools/lh5_encode.py) with an
optimal-parse pass in C (tools/optparse.c, ~4 s vs >90 s in
Python) compresses the edited SLAB to 187,893 bytes, inside the
original 189,136-byte slot with 1,243 bytes to spare (padded
0xFF). The slot-fit image keeps the SLAB module at its original
offset A9C30h and all other modules untouched. ami8 verifies:
20 modules, Quiet Boot reachable, defaults and components
unchanged. SHA-256:
260d0862007ca7d535fc89f74d0040cbb80ea00f0d9cf5cacdf72f2c616fe1c1

Still DO NOT FLASH: loader checksums are not established and
the board cannot be tested.

## Payload module insertion

The hello-rom Option ROM payload was inserted into the slot-fit
image as a new PCI AddOn ROM module (ID 20h, stored) at ROM
offset 8000h in the free 0xFF area, chained after the last
existing PCI ROM and before the strings module. Run location
56781234h is a fake lab VID/DID (1234:5678), so a real BIOS
would only execute it for a matching PCI device; execution was
demonstrated separately in QEMU with -option-rom. ami8 verifies
21 modules, payload signature 55AA, checksum sum 0, banner
present, Quiet Boot still reachable. SHA-256:
f77fbe2294150ccfed2327fcc78afedf580d96ddc295dc5bf9fda903fe8d975a
Still DO NOT FLASH.
