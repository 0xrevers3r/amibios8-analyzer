# ECS VX900-I BIOS password routine — reverse engineering notes

From the verified dump (SHA-256
ed2a27de41685486f82f525ab54259b80172854464142169c4cdb375aedce5fa),
SETSVR_CSEG component (SLAB, target 4D820h). Offsets below are
SETSVR_CSEG file offsets unless stated.

## Entry points

- Change Supervisor Password definition: token 61C0h, function 2CA5h
- Change User Password definition: token 6260h, function 2CC5h
- Specific Key Enter definition: token 1088h, function 4294h
- Those three tokens are special-cased in a list at RUN_CSEG A6Ch;
  they do not go through the normal token-to-CMOS decode.

## Dispatch (2CDEh)

Operation in the setup callback frame:

- 0: check whether a password is set (supervisor path calls 2BAh,
  which tests a flag byte; user path calls through a far pointer)
- 1: return 3
- 2: get — fetch stored bytes through the service far pointer at
  CS:221h (service 6), buffer CS:20h, then decode (AH=2)
- 3: set — encode the entered string (AH=3), then store through
  the same service (service 7)
- 9: report length in CL, return AX=55AAh magic

Clearing the supervisor password (empty string on set) also clears
the user password: at 2D94h it calls POST_CSEG 4000:2915h with
token 6260h and value 0.

## Encoding is reversible, not a hash

Service dispatcher at 241h, jump table at 253h:
0263, 027D, 029C, 02AE, 02D0, 02ED, 0307, 0343.

- AH=3 (set) -> 02AEh -> encode routine 307h
- AH=2 (get) -> 029Ch -> decode routine 343h

The firmware itself decodes the stored password back to the
entered string. Encode/decode use an LFSR-style state starting
at 80h (mask C3h, parity feedback in 343h) and a scancode-to-ASCII
table at 3B0h (ESC, 1234567890-=, qwertyuiop[], asdfghjkl;',
zxcvbnm,./, ...). There is no one-way hash: anyone who can read
the stored bytes (for example with a CH341A clip, as in this lab)
and run the same decode recovers the plaintext password.

This is a property of the 2012 legacy AMIBIOS8 design on this
board, documented here for education. No password was set on
this board and none was recovered; the board does not power on.
