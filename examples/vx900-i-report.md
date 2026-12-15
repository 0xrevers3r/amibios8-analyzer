# AMIBIOS8 report

- Image: 1048576 bytes
- SHA-256: `ed2a27de41685486f82f525ab54259b80172854464142169c4cdb375aedce5fa`
- Empty (0xFF): 52.5%
- Modules: 20

| # | Offset | ID | Name | Comp | ROM size | Expanded | SHA-256 (expanded) |
|---|---|---|---|---|---|---|---|
| 0 | `075c50` | `80` | Unknown | `80` | 56 | 56 | `d6f7d3ff381917014150c06b3d0dca115996657bfc0057d439725c1c1d062943` |
| 1 | `075cac` | `06` | DMI Data | `00` | 848 | 2560 | `296212e2a61f6a2898cc1ef82758818be9d32bb953c714b0df8840c207d525c4` |
| 2 | `076010` | `71` | Unknown | `80` | 96 | 96 | `0c49e826752df532c36b33af1fefb294636e3e0aad294ad93b35bbdf8d7b8631` |
| 3 | `076090` | `70` | OSD Bitmaps | `80` | 40 | 40 | `5a156dfa246108bb28ae0f1797aca90b8c296f4c3a88e29d12c25d4da0c38481` |
| 4 | `0760d8` | `10` | ACPI AML | `00` | 8054 | 18514 | `75cd836dfe9c5a2b3d1c471ea96ab31b211500050f5158d2344c77f4f75f2201` |
| 5 | `078064` | `2b` | PXE Code | `00` | 1434 | 2372 | `b1083e2551ad7be8a7f8bdb8cb6531831f9376e7a3c49b11b48f1ba4fbd7d894` |
| 6 | `078614` | `11` | P6 Microcode | `90` | 28668 | 28668 | `0342f450c0e34578972d1e2704fcbb460f1a1d099022f8917dbdc3387e4f2308` |
| 7 | `07f63c` | `20` | PCI AddOn ROM | `00` | 38851 | 65536 | `3153f1758f6f1e10a25535d4daf59760e7f96e29ba9bb93cd6b6be5559815af7` |
| 8 | `088e14` | `20` | PCI AddOn ROM | `00` | 35471 | 57344 | `ba6902e86abcaa9b58c6a5078b15892366fd811ec89881ceb60a72e6ecd2918b` |
| 9 | `0918b8` | `20` | PCI AddOn ROM | `00` | 37435 | 58368 | `b4b2d8c2822edb26e2c9692ea2f708162f50efeadef7e97a1dbe680a0b36b58d` |
| 10 | `09ab08` | `20` | PCI AddOn ROM | `00` | 24132 | 38912 | `40f5bdccbf06f700b1bd2460247338a6fd8f796b1311168436895b31416ef8aa` |
| 11 | `0a0960` | `20` | PCI AddOn ROM | `00` | 22169 | 40960 | `9dd06051d875867c89ce5476d99137d9da15cc92473263234cbabfafad770daa` |
| 12 | `0a6010` | `21` | Multilanguage / Strings | `00` | 15371 | 33712 | `9fc7516ea4a4c09a2ce3da74ed268b708065c2589f23294a6412032907e37956` |
| 13 | `0a9c30` | `1b` | SLAB (main BIOS) | `00` | 189136 | 407040 | `9c8f5cde0794a57b2510bb151fe3134d910429b09c8bf44f87d84ab10f9ce148` |
| 14 | `0d7f14` | `19` | ADM Font | `00` | 1435 | 4868 | `a29d54fbd11d8ee79b52540905d6bbb48fc32661b1996d298be972a451e0842c` |
| 15 | `0d84c4` | `18` | ADM (Display MGR) | `00` | 6141 | 16965 | `72132e7190714a8a0b860406bbad46ff25f4b77a935a34c26692918830185820` |
| 16 | `0d9cd8` | `1a` | Small Logo | `00` | 426 | 2163 | `f00d455e15b96d8c23ad586317213a3641ca9fc0262082f2814da3e44897e89d` |
| 17 | `0d9e98` | `0c` | ROM-ID | `80` | 8 | 8 | `c676a402a30d8328772e4f00dd423b6f88dca5c9fca6f87f3a31db1e9d14ca83` |
| 18 | `0d9eb4` | `04` | Setup Client | `00` | 22524 | 37005 | `4ee5181a5210e54aa12df5f6c6da1d67a9da831574f17beaf219af35afdcc06c` |
| 19 | `0df6c4` | `08` | Interface | `80` | 2308 | 2308 | `253a3bd308ea0d1004f690c17ba0eda3829daf1131f42216d940a212788a8da9` |

## Regions

- `075c48-0e0000` 435128 B, entropy 7.96
- `0ec000-0ec00b` 11 B, entropy 1.67
- `0ec800-0ecd03` 1283 B, entropy 3.49
- `0f0000-100000` 65536 B, entropy 6.67

## SLAB (1B) components

- Header: 780 bytes; components: 34; present: 23; absent: 11

```
0  RUN_CSEG         class=0  target=0f0000 size= 65536  file=00030c sha256=3915caedc80bfc32
1  POST_CSEG        class=1  target=040000 size= 55322  file=01030c sha256=b24d35199858904d
2  DIM_CSEG         class=1  target=013e30 size= 42402  file=01db26 sha256=4dde12bec87ebf6d
3  I13R_CSEG        class=2  target=0e0010 size= 14362  file=0280c8 sha256=fa382c7873685e33
4  I13P_CSEG        class=1  target=025ea0 size= 17922  file=02b8e2 sha256=0a0506b2937e81dc
5  FDR_CSEG         class=2  target=0e3840 size=     6  file=02fee4 sha256=351c351824993523
6  SETSVR_CSEG      class=1  target=04d820 size= 28712  file=02feea sha256=a2890a139bb61287
7  I19R_CSEG2       class=2  target=0e4570 size=  1861  file=036f12 sha256=e841e48cfb70d4fe
8  INT10_CSEG       class=2  target=0e3830 size=    13  file=037657 sha256=2444e9f36ab9868d
9  AFDR_CSEG        class=2  target=0e3850 size=  3354  file=037664 sha256=2de1f5eb63f50ee6
10 INTERFACE_CSEG   class=2  target=013520 size=  2308  absent (no file bytes)
11 PMM_CSEG         class=1  target=02a4b0 size=  1649  file=03837e sha256=3f444e5d656a3cd6
12 SMI_BSPCSEG      class=2  target=0ad620 size= 59690  file=0389ef sha256=e1abd6477d20356d
13 SMBIOS_CSEG      class=1  target=02d600 size=  3981  file=047319 sha256=d4d984be752aa733
14 SMI_BSPENTRYSEG  class=0  target=0a0000 size=   176  file=0482a6 sha256=bddf6d482630ecef
15 E000_CSEG        class=0  target=0e0000 size=     5  file=048356 sha256=31e8305ecc0b1b6d
16 POST3_CSEG       class=1  target=02cb60 size=  2706  file=04835b sha256=93f79313ceefe70b
17 ACPITBL_SEG      class=1  target=054850 size= 43958  file=048ded sha256=50636e43f67be997
18 SMBUS_CSEG       class=1  target=02e590 size=  2499  file=0539a3 sha256=144b23456324ab38
19 BDA_DSEG         class=16 target=000400 size=   272  absent (no file bytes)
20 BBLK_DSEG        class=18 target=000510 size=    32  absent (no file bytes)
21 DIM_DSEG         class=17 target=01e3e0 size= 31419  file=054366 sha256=2068f959cdfa047e
22 IVT_DSEG         class=16 target=000000 size=  1024  absent (no file bytes)
23 PMM_DSEG         class=17 target=02ab30 size=  4127  file=05be21 sha256=fa0531c460963e0f
24 POST_DSEG        class=17 target=02bb50 size=  4104  file=05ce40 sha256=ef3d9eacb868dc72
25 TEMP_DSEG        class=16 target=030000 size= 65536  absent (no file bytes)
26 USEG             class=18 target=004530 size= 61424  absent (no file bytes)
27 SMI_BSPDSEG      class=18 target=0a8000 size= 22048  file=05de48 sha256=adcd41b00b4c7fe8
28 SMI_STRUCSEG     class=18 target=0bbf50 size=   408  file=063468 sha256=9dfde6f140b7e4e5
29 SMI_BSPDUMPSEG   class=16 target=0a7d00 size=   768  absent (no file bytes)
30 USB_DATA         class=16 target=0e8000 size= 32768  absent (no file bytes)
31 STACK_SEG        class=34 target=000530 size= 16384  absent (no file bytes)
32 SMI_BSPSTACKSEG  class=32 target=0a7500 size=  2048  absent (no file bytes)
33 SHADOWREGIONS    class=3  target=0c0000 size=131072  absent (no file bytes)
```

## Setup structure ($MPT)

- `$MPT` at SLAB expanded offset `0304ea`, base `02feea`, root rel `195c`
- Strings: 1421; option definitions: 340; reachable from setup: 115; unlinked: 225

### Menu tree

```
Standard CMOS Setup  [submenu flags 01]
  Date  [rel 192c token 8038 flags 40]  cmos 07 bit 0 w 8
  Time  [rel 193c token 8000 flags 10]  cmos 00 bit 0 w 8
  ----------------------------------------
  SATA1                           :  [submenu flags a3]
    # BIOS SETUP UTILITY
    # Primary IDE Master
    ----------------------------------------
    Device    :  (info, func 33ba)
    Vendor    :  (info, func 34ff)
    Size      :  (info, func 3588)
    LBA Mode  :  (info, func 3604)
    Block Mode:  (info, func 371f)
    PIO Mode  :  (info, func 368a)
    Async DMA :  (info, func 37e5)
    Ultra DMA :  (info, func 38be)
    S.M.A.R.T.:  (info, func 3964)
    A new device has been detected.  Please reboot.  (info, func 34b9)
    ----------------------------------------
    Type  [rel 064a token 80c8 flags c1]  cmos 19 bit 0 w 8  optimal 48 failsafe 48
    Cylinder  [rel 0620 token 00d8 flags 21]  cmos 1b bit 0 w 16  optimal 0 failsafe 0
    Head  [rel 0655 token 80e8 flags 21]  cmos 1d bit 0 w 8  optimal 0 failsafe 0
    Sector  [rel 0662 token 8100 flags 21]  cmos 20 bit 0 w 8  optimal 0 failsafe 0
    Size  (info, func 324f)
    LBA/Large Mode  [rel 100a token 1150 flags c1]  cmos 2a bit 0 w 1  optimal 1 failsafe 1
    Block (Multi-Sector Transfer) Mode  [rel 1015 token 1151 flags c1]  cmos 2a bit 1 w 1  optimal 1 failsafe 1
    PIO Mode  [rel 0a13 token 3153 flags c1]  cmos 2a bit 3 w 3  optimal 0 failsafe 0
    DMA Mode  [rel 075c token 42c4 flags c1]  cmos 58 bit 4 w 4  optimal 0 failsafe 0
    S.M.A.R.T.  [rel 0da9 token 22e6 flags c1]  cmos 5c bit 6 w 2  optimal 0 failsafe 0
    32Bit Data Transfer  [rel 1020 token 1152 flags c1]  cmos 2a bit 2 w 1  optimal 1 failsafe 1
    ARMD Emulation Type  [rel 0db4 token 22ee flags c1]  cmos 5d bit 6 w 2  optimal 0 failsafe 0
  SATA2                           :  [submenu flags a3]
    # BIOS SETUP UTILITY
    # Primary IDE Slave
    ----------------------------------------
    Device    :  (info, func 33c7)
    Vendor    :  (info, func 350c)
    Size      :  (info, func 3595)
    LBA Mode  :  (info, func 3611)
    Block Mode:  (info, func 372c)
    PIO Mode  :  (info, func 3697)
    Async DMA :  (info, func 37f2)
    Ultra DMA :  (info, func 38cb)
    S.M.A.R.T.:  (info, func 3971)
    A new device has been detected.  Please reboot.  (info, func 34b9)
    ----------------------------------------
    Type  [rel 066f token 80d0 flags c1]  cmos 1a bit 0 w 8  optimal 48 failsafe 48
    Cylinder  [rel 062d token 0108 flags 21]  cmos 21 bit 0 w 16  optimal 0 failsafe 0
    Head  [rel 067a token 8118 flags 21]  cmos 23 bit 0 w 8  optimal 0 failsafe 0
    Sector  [rel 0687 token 8130 flags 21]  cmos 26 bit 0 w 8  optimal 0 failsafe 0
    Size  (info, func 325c)
    LBA/Large Mode  [rel 102b token 1158 flags c1]  cmos 2b bit 0 w 1  optimal 1 failsafe 1
    Block (Multi-Sector Transfer) Mode  [rel 1036 token 1159 flags c1]  cmos 2b bit 1 w 1  optimal 1 failsafe 1
    PIO Mode  [rel 0a1e token 315b flags c1]  cmos 2b bit 3 w 3  optimal 0 failsafe 0
    DMA Mode  [rel 0767 token 4358 flags c1]  cmos 6b bit 0 w 4  optimal 0 failsafe 0
    S.M.A.R.T.  [rel 0dbf token 246e flags c1]  cmos 8d bit 6 w 2  optimal 0 failsafe 0
    32Bit Data Transfer  [rel 1041 token 115a flags c1]  cmos 2b bit 2 w 1  optimal 1 failsafe 1
    ARMD Emulation Type  [rel 0dca token 2476 flags c1]  cmos 8e bit 6 w 2  optimal 0 failsafe 0
Advanced Setup  [submenu flags 01]
  Quick Power on Self Test  [rel 1164 token 15d3 flags 82]  choices: Disabled | Enabled  cmos ba bit 3 w 1  optimal 1 (Enabled) failsafe 1 (Enabled)
  Boot Up Numlock Status  [rel 1191 token 15d6 flags 81]  choices: Off | On  cmos ba bit 6 w 1  optimal 1 (On) failsafe 1 (On)
  APIC Mode  [rel 1684 token 1662 flags 91]  choices: Disabled | Enabled  cmos cc bit 2 w 1  optimal 1 (Enabled) failsafe 1 (Enabled)
  1st Boot Device  [rel 0772 token 4364 flags c1]  cmos 6c bit 4 w 4  optimal 0 failsafe 0
  2nd Boot Device  [rel 077d token 4368 flags c1]  cmos 6d bit 0 w 4  optimal 1 failsafe 1
  3rd Boot Device  [rel 0788 token 436c flags c1]  cmos 6d bit 4 w 4  optimal 2 failsafe 2
  Hard Disk Drives  [submenu flags a3]
    # BIOS SETUP UTILITY
    # Hard Disk Drives
    ----------------------------------------
    1st Drive  [rel 07f6 token 43a4 flags c1]  cmos 74 bit 4 w 4  optimal 0 failsafe 0
    2nd Drive  [rel 0801 token 43a8 flags c1]  cmos 75 bit 0 w 4  optimal 1 failsafe 1
    3rd Drive  [rel 080c token 43ac flags c1]  cmos 75 bit 4 w 4  optimal 2 failsafe 2
    4th Drive  [rel 0817 token 43b8 flags c1]  cmos 77 bit 0 w 4  optimal 3 failsafe 3
    5th Drive  [rel 0822 token 43bc flags c1]  cmos 77 bit 4 w 4  optimal 4 failsafe 4
    6th Drive  [rel 082d token 43c0 flags c1]  cmos 78 bit 0 w 4  optimal 5 failsafe 5
    7th Drive  [rel 0838 token 43c4 flags c1]  cmos 78 bit 4 w 4  optimal 6 failsafe 6
    8th Drive  [rel 0843 token 43c8 flags c1]  cmos 79 bit 0 w 4  optimal 7 failsafe 7
    9th Drive  [rel 084e token 43cc flags c1]  cmos 79 bit 4 w 4  optimal 8 failsafe 8
    10th Drive  [rel 0859 token 43d0 flags c1]  cmos 7a bit 0 w 4  optimal 9 failsafe 9
    11th Drive  [rel 0864 token 43d4 flags c1]  cmos 7a bit 4 w 4  optimal 10 failsafe 10
    12th Drive  [rel 086f token 43d8 flags c1]  cmos 7b bit 0 w 4  optimal 11 failsafe 11
    13th Drive  [rel 087a token 43dc flags c1]  cmos 7b bit 4 w 4  optimal 11 failsafe 11
    14th Drive  [rel 0885 token 43e0 flags c1]  cmos 7c bit 0 w 4  optimal 11 failsafe 11
    15th Drive  [rel 0890 token 43e4 flags c1]  cmos 7c bit 4 w 4  optimal 11 failsafe 11
    16th Drive  [rel 089b token 4400 flags c1]  cmos 80 bit 0 w 4  optimal 11 failsafe 11
  Removable Drives  [submenu flags a3]
    # BIOS SETUP UTILITY
    # Removable Drives
    ----------------------------------------
    1st Drive  [rel 0b00 token 3464 flags c1]  cmos 8c bit 4 w 3  optimal 0 failsafe 0
    2nd Drive  [rel 0b0b token 3468 flags c1]  cmos 8d bit 0 w 3  optimal 1 failsafe 1
    3rd Drive  [rel 0b16 token 346b flags c1]  cmos 8d bit 3 w 3  optimal 2 failsafe 2
    4th Drive  [rel 0b21 token 3470 flags c1]  cmos 8e bit 0 w 3  optimal 3 failsafe 3
    5th Drive  [rel 0b2c token 3473 flags c1]  cmos 8e bit 3 w 3  optimal 4 failsafe 4
    6th Drive  [rel 0b37 token 3478 flags c1]  cmos 8f bit 0 w 3  optimal 5 failsafe 5
    7th Drive  [rel 0b42 token 347b flags c1]  cmos 8f bit 3 w 3  optimal 6 failsafe 6
    8th Drive  [rel 0b4d token 3480 flags c1]  cmos 90 bit 0 w 3  optimal 7 failsafe 7
    9th Drive  [rel 0b58 token 3483 flags c1]  cmos 90 bit 3 w 3  optimal 0 failsafe 0
    10th Drive  [rel 0b63 token 3488 flags c1]  cmos 91 bit 0 w 3  optimal 1 failsafe 1
    11th Drive  [rel 0b6e token 348b flags c1]  cmos 91 bit 3 w 3  optimal 3 failsafe 3
    12th Drive  [rel 0b79 token 3490 flags c1]  cmos 92 bit 0 w 3  optimal 3 failsafe 3
    13th Drive  [rel 0b84 token 3493 flags c1]  cmos 92 bit 3 w 3  optimal 5 failsafe 5
    14th Drive  [rel 0b8f token 3498 flags c1]  cmos 93 bit 0 w 3  optimal 5 failsafe 5
    15th Drive  [rel 0b9a token 349b flags c1]  cmos 93 bit 3 w 3  optimal 7 failsafe 7
    16th Drive  [rel 0ba5 token 34a0 flags c1]  cmos 94 bit 0 w 3  optimal 7 failsafe 7
  CD/DVD Drives  [submenu flags a3]
    # BIOS SETUP UTILITY
    # CD/DVD Drives
    ----------------------------------------
    1st Drive  [rel 0bb0 token 34a3 flags c1]  cmos 94 bit 3 w 3  optimal 1 failsafe 1
    2nd Drive  [rel 0bbb token 34a8 flags c1]  cmos 95 bit 0 w 3  optimal 1 failsafe 1
    3rd Drive  [rel 0bc6 token 34ab flags c1]  cmos 95 bit 3 w 3  optimal 2 failsafe 2
    4th Drive  [rel 0bd1 token 34b0 flags c1]  cmos 96 bit 0 w 3  optimal 3 failsafe 3
  Boot Other Device  [rel 11e2 token 15dc flags 01]  choices: No | Yes  cmos bb bit 4 w 1  optimal 1 (Yes) failsafe 1 (Yes)
  Security Check  [rel 11bb token 15d9 flags c1]  cmos bb bit 1 w 1  optimal 0 failsafe 0
Advanced Chipset Setup  [submenu flags 01]
  DRAM Frequency  [rel 0c08 token 34e3 flags 01]  choices: Auto | (empty) | (empty) | 400 MHz | 533 MHz  cmos 9c bit 3 w 3  optimal 0 (Auto) failsafe 0 (Auto)
  Bank Interleave  [rel 0c1a token 34e8 flags 01]  choices: SPD | Non-Page | 2-Way | 4-Way | 8-Way  cmos 9d bit 0 w 3  optimal 0 (SPD) failsafe 0 (SPD)
  Share Memory Auto Detection  [rel 180a token 1681 flags 41]  cmos d0 bit 1 w 1  optimal 1 failsafe 1
  Share Memory Size  [rel 0c66 token 34f8 flags 41]  cmos 9f bit 0 w 3  optimal 5 failsafe 5
  HPET  [rel 161f token 1656 flags 01]  choices: Disabled | Enabled  cmos ca bit 6 w 1  optimal 1 (Enabled) failsafe 1 (Enabled)
Integrated Peripherals  [submenu flags 01]
  SATA Configuration  [rel 1568 token 163f flags 01]  choices: IDE | RAID  cmos c7 bit 7 w 1  optimal 0 (IDE) failsafe 0 (IDE)
  Onboard AUDIO Function  [rel 159e token 1648 flags 01]  choices: Disabled | Enabled  cmos c9 bit 0 w 1  optimal 1 (Enabled) failsafe 1 (Enabled)
  Onboard LAN Function  [rel 13b2 token 1603 flags 41]  cmos c0 bit 3 w 1  optimal 1 failsafe 1
  Onboard LAN Boot ROM  [rel 1909 token 1697 flags 41]  cmos d2 bit 7 w 1  optimal 0 failsafe 0
  Network Boot Protocol  [rel 17fc token 167e flags 41]  choices: PXE | RPL  cmos cf bit 6 w 1  optimal 0 (PXE) failsafe 0 (PXE)
  Boot Order  [rel 0fc2 token 25bc flags 41]  choices: (empty) | Int 18h | Int 19h | (empty)  cmos b7 bit 4 w 2  optimal 1 (Int 18h) failsafe 1 (Int 18h)
  Serial Port1 Address  [rel 0ec3 token 2584 flags 81]  choices: Disabled | Enabled | (empty)  cmos b0 bit 4 w 2  optimal 1 (Enabled) failsafe 1 (Enabled)
  Serial Port2 Address  [rel 0bdc token 34b3 flags c1]  cmos 96 bit 3 w 3  optimal 3 failsafe 3
  Serial Port3 Address  [rel 0be7 token 34b8 flags c1]  cmos 97 bit 0 w 3  optimal 4 failsafe 4
  Parallel Port Address  [rel 0bf2 token 34bb flags c1]  cmos 97 bit 3 w 3  optimal 2 failsafe 2
  Parallel Port Mode  [rel 0e02 token 24be flags c1]  cmos 97 bit 6 w 2  optimal 0 failsafe 0
  ECP Mode DMA Channel  [rel 0e0d token 24c6 flags c1]  cmos 98 bit 6 w 2  optimal 3 failsafe 3
  Parallel Port IRQ  [rel 11ee token 15dd flags c1]  cmos bb bit 5 w 1  optimal 1 failsafe 1
  USB Functions  [rel 1813 token 1682 flags 81]  choices: Enabled | Disabled  cmos d0 bit 2 w 1  optimal 0 (Enabled) failsafe 0 (Enabled)
  Legacy USB Support  [rel 0fd4 token 25c0 flags 91]  choices: Disabled | Enabled | (empty)  cmos b8 bit 0 w 2  optimal 1 (Enabled) failsafe 1 (Enabled)
Power Management Setup  [submenu flags 01]
  ACPI Suspend Type  [rel 0efd token 25a4 flags 91]  choices: S1 | S3 | Auto | (empty)  cmos b4 bit 4 w 2  optimal 1 (S3) failsafe 1 (S3)
  Power LED Type  [rel 1912 token 1698 flags 81]  choices: Single Color LED | Dual Color LED  cmos d3 bit 0 w 1  optimal 1 (Dual Color LED) failsafe 1 (Dual Color LED)
  PWRON After PWR-Fail  [rel 0e28 token 24d6 flags 01]  choices: Power Off | Power On | Former-Sts | (empty)  cmos 9a bit 6 w 2  optimal 0 (Power Off) failsafe 0 (Power Off)
  Resume By RING  [rel 1797 token 1674 flags 11]  choices: Disabled | Enabled  cmos ce bit 4 w 1  optimal 0 (Disabled) failsafe 0 (Disabled)
  Resume By PCI/PCI-E/Lan PME  [rel 17a6 token 1676 flags 11]  choices: Disabled | Enabled  cmos ce bit 6 w 1  optimal 0 (Disabled) failsafe 0 (Disabled)
  Resume By USB(S3)  [rel 1524 token 1624 flags 81]  choices: Disabled | Enabled  cmos c4 bit 4 w 1  optimal 0 (Disabled) failsafe 0 (Disabled)
  Resume By PS2 KB (S3)  [rel 0e18 token 24ce flags 01]  choices: Disabled | (empty) | (empty) | Enabled  cmos 99 bit 6 w 2  optimal 0 (Disabled) failsafe 0 (Disabled)
  Resume By PS2 MS (S3)  [rel 11f9 token 15de flags 01]  choices: Disabled | Enabled  cmos bb bit 6 w 1  optimal 0 (Disabled) failsafe 0 (Disabled)
  Resume On RTC Alarm  [rel 17b5 token 1677 flags 91]  choices: Disabled | Enabled  cmos ce bit 7 w 1  optimal 0 (Disabled) failsafe 0 (Disabled)
  RTC Alarm Date (Days)  [rel 073f token 5330 flags c1]  cmos 66 bit 0 w 5  optimal 0 failsafe 0
  Time Alarm (hh:mm:ss)  [rel 194a token 62e8 flags e0]  cmos 5d bit 0 w 6  optimal 0 failsafe 0
  EUP Support  [rel 1920 token 1699 flags 01]  choices: Disabled | Enabled  cmos d3 bit 1 w 1  optimal 1 (Enabled) failsafe 1 (Enabled)
PCI/PnP Setup  [submenu flags 01]
  Init Display First  [rel 0e86 token 250e flags 01]  choices: PCI | Onboard | (empty)  cmos a1 bit 6 w 2  optimal 0 (PCI) failsafe 0 (PCI)
PC Health Status  [submenu flags 01]
  # -=- System Hardware Monitor -=-
  Smart Fan Function  [submenu flags 01]
    CPU SMART Fan Control  [rel 17d4 token 1679 flags 01]  choices: Disabled | Enabled  cmos cf bit 1 w 1  optimal 1 (Enabled) failsafe 1 (Enabled)
    SMART Fan Mode  [rel 0f77 token 25b2 flags c1]  cmos b6 bit 2 w 2  optimal 0 failsafe 0
    SMART Fan start PWM value  [rel 06a9 token 7148 flags 20]  cmos 29 bit 0 w 7  optimal 50 failsafe 50
    SMART Fan start TEMP. (àøC)  [rel 06b6 token 7290 flags 20]  cmos 52 bit 0 w 7  optimal 50 failsafe 50
    CPU DeltaT  [rel 0a01 token 4444 flags 41]  cmos 88 bit 4 w 4  optimal 3 failsafe 3
    SMART Fan Slope PWM value  [rel 0a0a token 4448 flags 41]  cmos 89 bit 0 w 4  optimal 4 failsafe 4
    CPU FAN Full Limit Temp  (info, func 4763)
  Shutdown Temperature  [rel 074a token 5340 flags 41]  cmos 68 bit 0 w 5  optimal 0 failsafe 0
  Warning Temperature  [rel 0753 token 5350 flags 41]  cmos 6a bit 0 w 5  optimal 0 failsafe 0
  CPU Temperature             :  (info, func 3f04)
  CPU Fan Speed               :  (info, func 3f8f)
  System Fan Speed            :  (info, func 3f9d)
  CPU Vcore                   :  (info, func 402d)
  VDIMM                       :  (info, func 403c)
  ----------------------------------------
  Case Open Warning  [rel 0f69 token 25b0 flags 01]  choices: Disabled | Enabled | Clear  cmos b6 bit 0 w 2  optimal 0 (Disabled) failsafe 0 (Disabled)
  Chassis Opened  [rel 17c6 token 1678 flags 41]  choices: No | Yes  cmos cf bit 0 w 1  optimal 0 (No) failsafe 0 (No)
Frequency/Voltage Control  [submenu flags 01]
  Manufacturer:  (info, func 508a)
    (info, func 50e8)
  Frequency   :  (info, func 4e60)
  FSB Speed   :  (info, func 4ee8)
  Cache L1    :  (info, func 4f37)
  Cache L2    :  (info, func 4fc6)
  Ratio Status:  (info, func 51f2)
  Ratio Actual Value:  (info, func 5118)
  Auto Detect DIMM/PCI Clk  [rel 18d6 token 1693 flags 01]  choices: Disabled | Enabled  cmos d2 bit 3 w 1  optimal 1 (Enabled) failsafe 1 (Enabled)
  Spread Spectrum  [rel 18e2 token 1694 flags 01]  choices: Disabled | Enabled  cmos d2 bit 4 w 1  optimal 1 (Enabled) failsafe 1 (Enabled)
Load Default Settings  [action flags 25]
Supervisor Password  [submenu flags 01]
  Supervisor Password :  (info, func 2bbf)
  ----------------------------------------
  ----------------------------------------
  Change Supervisor Password  [rel 060c token 61c0 flags a0]  cmos 38 bit 0 w 6  optimal 0 failsafe 0
User Password  [submenu flags 03]
  User Password       :  (info, func 2c27)
  ----------------------------------------
  ----------------------------------------
  Change User Password  [rel 0616 token 6260 flags a3]  cmos 4c bit 0 w 6  optimal 0 failsafe 0
Save & Exit Setup  [action flags 27]
Exit Without Saving  [action flags 27]
```

### Unlinked options (defined, absent from setup)

- `ECLK Frequency in MHz (Dec)` (rel `063a`, token `c2b8`, flags `91`)
- `Specific Key Enter` (rel `0694`, token `1088`, flags `a1`)
- `Ratio CMOS Setting` (rel `069e`, token `8298`, flags `c0`)
- `SB Group Select` (rel `06c3`, token `52f8`, flags `91`)
- `CPU PLL Over Clock` (rel `06d1`, token `5320`, flags `01`)
- `PCIE PLL Over Clock` (rel `070d`, token `5328`, flags `01`)
- `4th Boot Device` (rel `0793`, token `4370`, flags `c1`)
- `5th Boot Device` (rel `079e`, token `4374`, flags `c1`)
- `6th Boot Device` (rel `07a9`, token `4378`, flags `c1`)
- `7th Boot Device` (rel `07b4`, token `437c`, flags `c1`)
- `8th Boot Device` (rel `07bf`, token `4390`, flags `c1`)
- `9th Boot Device` (rel `07ca`, token `4394`, flags `c1`)
- `10th Boot Device` (rel `07d5`, token `4398`, flags `c1`)
- `11th Boot Device` (rel `07e0`, token `439c`, flags `c1`)
- `12th Boot Device` (rel `07eb`, token `43a0`, flags `c1`)
- `Select Display Device 1` (rel `08a6`, token `46c8`, flags `11`)
- `Select Display Device 2` (rel `08d1`, token `46cc`, flags `11`)
- `Panel Type` (rel `08fc`, token `46d0`, flags `01`)
- `Panel Type 2` (rel `0907`, token `46d4`, flags `01`)
- `TV H/W Layout` (rel `0912`, token `46d8`, flags `01`)
- `LCD Back Light control` (rel `0938`, token `46dc`, flags `01`)
- `NB Group Select` (rel `0952`, token `4408`, flags `91`)
- `Manual Throttle Ratio` (rel `0960`, token `4430`, flags `11`)
- `THRM throttle Ratio` (rel `098b`, token `4434`, flags `43`)
- `Standby Time Out` (rel `0994`, token `4438`, flags `11`)
- `Suspend Time Out` (rel `09b5`, token `443c`, flags `11`)
- `Hard Disk Time Out (Minute)` (rel `09d6`, token `4440`, flags `11`)
- `PCI Latency Timer` (rel `0a29`, token `330d`, flags `81`)
- `OffBoard PCI/ISA IDE Card` (rel `0a43`, token `331d`, flags `81`)
- `OffBoard PCI IDE Primary IRQ` (rel `0a5b`, token `3325`, flags `91`)
- `OffBoard PCI IDE Secondary` (rel `0a78`, token `332d`, flags `91`)
- `Reserved Memory Address` (rel `0a95`, token `3335`, flags `91`)
- `HotPlug Reserve I/O Port Size` (rel `0ab2`, token `333d`, flags `81`)
- `HotPlug Reserve Memory Size` (rel `0acc`, token `3345`, flags `81`)
- `HotPlug Reserve PFMemory Size` (rel `0ae6`, token `3355`, flags `81`)
- `Stroke Keys Selected` (rel `0bfd`, token `34c0`, flags `c1`)
- `DDR2 Memory Chip ODT [DDR2/DDR3]` (rel `0c2c`, token `34eb`, flags `01`)
- `BA0 SEL` (rel `0c42`, token `34f0`, flags `01`)
- `BA1 SEL` (rel `0c54`, token `34f3`, flags `01`)
- `TV Type` (rel `0c6f`, token `36e0`, flags `01`)
- `TV Output Connector` (rel `0c87`, token `36e3`, flags `01`)
- `HDTV Type` (rel `0c9d`, token `36e8`, flags `01`)
- `VIA Processor C State` (rel `0cb3`, token `3510`, flags `81`)
- `Thermal Active Temperature` (rel `0cbc`, token `3518`, flags `43`)
- `Maximum Payload Size` (rel `0cc5`, token `351b`, flags `82`)
- `Maximum Read Request Size` (rel `0cdf`, token `3520`, flags `82`)
- `Emulation Type` (rel `0cf9`, token `3523`, flags `c1`)
- `Emulation Type` (rel `0d04`, token `3528`, flags `c1`)
- `Emulation Type` (rel `0d0f`, token `352b`, flags `c1`)
- `Emulation Type` (rel `0d1a`, token `3530`, flags `c1`)
- `Emulation Type` (rel `0d25`, token `3533`, flags `c1`)
- `Emulation Type` (rel `0d30`, token `3538`, flags `c1`)
- `Emulation Type` (rel `0d3b`, token `353b`, flags `c1`)
- `Emulation Type` (rel `0d46`, token `3540`, flags `c1`)
- `Emulation Type` (rel `0d51`, token `3543`, flags `c1`)
- `Emulation Type` (rel `0d5c`, token `3548`, flags `c1`)
- `Emulation Type` (rel `0d67`, token `354b`, flags `c1`)
- `Emulation Type` (rel `0d72`, token `3550`, flags `c1`)
- `Emulation Type` (rel `0d7d`, token `3553`, flags `c1`)
- `Emulation Type` (rel `0d88`, token `3558`, flags `c1`)
- `Emulation Type` (rel `0d93`, token `355b`, flags `c1`)
- `Emulation Type` (rel `0d9e`, token `3560`, flags `c1`)
- `Reserved Memory Size` (rel `0dd5`, token `24a6`, flags `81`)
- `PS/2 Mouse Support` (rel `0de7`, token `24ae`, flags `81`)
- `User Access Level` (rel `0df7`, token `24b6`, flags `c0`)
- `DDR3 Dynamic ODT` (rel `0e38`, token `24e6`, flags `01`)
- `BA2 SEL` (rel `0e48`, token `24ee`, flags `01`)
- `VR Interleave Address Bit 0` (rel `0e58`, token `24f6`, flags `01`)
- `VR Interleave Address Bit 1` (rel `0e68`, token `24fe`, flags `01`)
- `Internal VGA DVO Support` (rel `0e78`, token `2506`, flags `01`)
- `Display Clock SSC` (rel `0e94`, token `2516`, flags `11`)
- `VX900 NB S/P/E Value` (rel `0ea7`, token `251e`, flags `01`)
- `Debug Group Select` (rel `0eae`, token `2572`, flags `81`)
- `GFX Group Select` (rel `0eb7`, token `2574`, flags `11`)
- `* SMBus Clock Switch` (rel `0ed3`, token `2588`, flags `81`)
- `VX900 SB S/P/E Value` (rel `0ee3`, token `258a`, flags `01`)
- `ACPI Version Features` (rel `0eea`, token `25a2`, flags `91`)
- `Soft-off by PWR-BTTN` (rel `0f12`, token `25a6`, flags `11`)
- `PWRON After PWR-Fail` (rel `0f23`, token `25a8`, flags `11`)
- `Green PC Monitor Power State` (rel `0f36`, token `25aa`, flags `11`)
- `Video Power Down Mode` (rel `0f47`, token `25ac`, flags `11`)
- `Hard Disk Power Down Mode` (rel `0f58`, token `25ae`, flags `11`)
- `Relaxed Ordering` (rel `0f82`, token `25b4`, flags `82`)
- `Extended Tag Field` (rel `0f92`, token `25b6`, flags `82`)
- `No Snoop` (rel `0fa2`, token `25b8`, flags `82`)
- `Extended Synch` (rel `0fb2`, token `25ba`, flags `82`)
- `USB Mass Storage Reset Delay` (rel `0fe7`, token `25c2`, flags `91`)
- `Display Mode` (rel `0ffc`, token `1800`, flags `81`)
- `Clear NVRAM` (rel `104c`, token `1297`, flags `81`)
- `Plug & Play O/S` (rel `105a`, token `12cf`, flags `81`)
- `Allocate IRQ to PCI VGA` (rel `1068`, token `12d7`, flags `81`)
- `Palette Snooping` (rel `1076`, token `1467`, flags `81`)
- `IDE BusMaster` (rel `1084`, token `1567`, flags `81`)
- `IRQ3` (rel `1092`, token `15c4`, flags `81`)
- `IRQ4` (rel `10a0`, token `15c5`, flags `81`)
- `IRQ5` (rel `10ae`, token `15c6`, flags `81`)
- `IRQ7` (rel `10bc`, token `15c7`, flags `81`)
- `IRQ9` (rel `10ca`, token `15c8`, flags `81`)
- `IRQ10` (rel `10d8`, token `15c9`, flags `81`)
- `IRQ11` (rel `10e6`, token `15ca`, flags `81`)
- `IRQ14` (rel `10f4`, token `15cb`, flags `81`)
- `IRQ15` (rel `1102`, token `15cc`, flags `81`)
- `DMA Channel 0` (rel `1110`, token `15cd`, flags `81`)
- `DMA Channel 1` (rel `111e`, token `15ce`, flags `81`)
- `DMA Channel 3` (rel `112c`, token `15cf`, flags `81`)
- `DMA Channel 5` (rel `113a`, token `15d0`, flags `81`)
- `DMA Channel 6` (rel `1148`, token `15d1`, flags `81`)
- `DMA Channel 7` (rel `1156`, token `15d2`, flags `81`)
- `Quiet Boot` (rel `1172`, token `15d4`, flags `92`)
- `AddOn ROM Display Mode` (rel `1183`, token `15d5`, flags `81`)
- `Wait For 'F1' If Error` (rel `119f`, token `15d7`, flags `81`)
- `Hit 'DEL' Message Display` (rel `11ad`, token `15d8`, flags `81`)
- `Boot Sector Virus Protection` (rel `11c6`, token `15da`, flags `81`)
- `Interrupt 19 Capture` (rel `11d4`, token `15db`, flags `81`)
- `H/W Health Function` (rel `1205`, token `15df`, flags `81`)
- `CMPXCHG8B instruction support` (rel `1213`, token `15e0`, flags `c1`)
- `Enable MSR 3A[2][0]` (rel `121e`, token `15e1`, flags `81`)
- `Enhanced C-state` (rel `122c`, token `15e2`, flags `01`)
- `Dual monitor Support` (rel `1238`, token `15e5`, flags `01`)
- `Output Impedance Control` (rel `1244`, token `15e6`, flags `01`)
- `Virtual Rank Interleave` (rel `1250`, token `15e7`, flags `01`)
- `BA Scramble` (rel `125c`, token `15e8`, flags `01`)
- `RDRDY` (rel `1268`, token `15e9`, flags `01`)
- `Conversion Circuit` (rel `1274`, token `15ea`, flags `01`)
- `DRAM 32-Bit data width` (rel `1280`, token `15eb`, flags `01`)
- `DramInitMethod` (rel `128c`, token `15ec`, flags `01`)
- `Dram Self Refresh` (rel `1298`, token `15ed`, flags `01`)
- `Dynamic CKE` (rel `12a4`, token `15ee`, flags `01`)
- `Memory Remap Control` (rel `12b0`, token `15ef`, flags `01`)
- `CPU Direct Access Frame Buffer` (rel `12bc`, token `15f0`, flags `01`)
- `Hide D1F1` (rel `12c8`, token `15f1`, flags `01`)
- `Select Display Device Control` (rel `12d4`, token `16e7`, flags `01`)
- `HDTV Connector` (rel `12e0`, token `16eb`, flags `01`)
- `Engine Clock Control` (rel `12ec`, token `15f2`, flags `01`)
- `SSC On/Off` (rel `12f8`, token `15f3`, flags `01`)
- `SSC Path Selection` (rel `1304`, token `15f4`, flags `11`)
- `SSC Original/FIFO Mode` (rel `1313`, token `15f5`, flags `11`)
- `Reset PCIE When Link Fail` (rel `1322`, token `15f7`, flags `01`)
- `Reset PE0 When Link Fail` (rel `132e`, token `15f8`, flags `11`)
- `Reset PE1 When Link Fail` (rel `133d`, token `15f9`, flags `11`)
- `Reset PE2 When Link Fail` (rel `134c`, token `15fa`, flags `11`)
- `Reset PE3 When Link Fail` (rel `135b`, token `15fb`, flags `11`)
- `PCIE Target Link Speed` (rel `136a`, token `15fd`, flags `11`)
- `PCIE Root Port` (rel `1379`, token `15fe`, flags `01`)
- `PCIE PE0 Control` (rel `1385`, token `15ff`, flags `11`)
- `PCIE PE1 Control` (rel `1394`, token `1601`, flags `11`)
- `PCIE PE2 Control` (rel `13a3`, token `1602`, flags `11`)
- `VX900 Model Selection` (rel `13bb`, token `1606`, flags `01`)
- `NB Dynamic Clock Stop Control` (rel `13c2`, token `160a`, flags `81`)
- `STPGNT Cycle Handling in MSGC` (rel `13d0`, token `160b`, flags `91`)
- `ECLK_PE3-PE0 in MSGC for RP0-3` (rel `13e1`, token `160c`, flags `91`)
- `GCLK_PE3-PE0 in MSGC for RP0-3` (rel `13f2`, token `160d`, flags `91`)
- `RP0-RP3 Link PMU` (rel `1403`, token `160e`, flags `91`)
- `RP0-RP3 Physical Layer` (rel `1414`, token `160f`, flags `91`)
- `RP0-RP3 Transaction Layer` (rel `1425`, token `1610`, flags `91`)
- `RP0-RP3 Data Link Layer` (rel `1436`, token `1611`, flags `91`)
- `CFGCLK at PXPTRF` (rel `1447`, token `1612`, flags `91`)
- `APICCLK at PXPTRF` (rel `1458`, token `1613`, flags `91`)
- `ECLK of Dns RP0-RP3 at PXPTRF` (rel `1469`, token `1614`, flags `91`)
- `ECLK of Ups RP0-RP3 at PXPTRF` (rel `147a`, token `1615`, flags `91`)
- `GCLK at PXPTRF` (rel `148b`, token `1616`, flags `91`)
- `APBCLK at PXPTRF` (rel `149c`, token `1617`, flags `91`)
- `HCLK at PXPTRF` (rel `14ad`, token `1618`, flags `91`)
- `Dynamic Clock for Data Path` (rel `14be`, token `1619`, flags `91`)
- `Dynamic Clock for V4IF` (rel `14cf`, token `161a`, flags `91`)
- `Dynamic Clock for DCLK at VDIF` (rel `14e0`, token `161b`, flags `91`)
- `Dynamic Clock for GMINT` (rel `14f1`, token `161c`, flags `91`)
- `Dynamic Clock for DRAMC` (rel `1502`, token `161d`, flags `91`)
- `Dynamic Clock for APICX` (rel `1513`, token `161e`, flags `91`)
- `* PCI Lan S5 Wakeup` (rel `1532`, token `1625`, flags `81`)
- `C4P Control` (rel `1540`, token `1632`, flags `81`)
- `Mobile Center` (rel `1549`, token `1637`, flags `01`)
- `APIC Cycle Control` (rel `1550`, token `163b`, flags `01`)
- `PCICFG Cycle Control` (rel `155c`, token `163c`, flags `01`)
- `Channel Operating Mode` (rel `1574`, token `1640`, flags `11`)
- `RAID BIOS Execute` (rel `1583`, token `1641`, flags `11`)
- `* ISA Master Support` (rel `1592`, token `1647`, flags `01`)
- `Enhance SATA Power Management` (rel `15aa`, token `1649`, flags `81`)
- `Support PMP during BIOS POST` (rel `15b8`, token `164a`, flags `81`)
- `VIA SATA Driver Cap Port0` (rel `15c6`, token `164b`, flags `c3`)
- `VIA SATA Driver Cap Port1` (rel `15d1`, token `164c`, flags `c3`)
- `HIPM Function Port0` (rel `15dc`, token `164d`, flags `c3`)
- `HIPM Function Port1` (rel `15e7`, token `164e`, flags `c3`)
- `* SATA Gen2 Support` (rel `15f2`, token `164f`, flags `81`)
- `* HDAC FIFO 256B support` (rel `1600`, token `1650`, flags `91`)
- `* SDIO Host Controller` (rel `1611`, token `1652`, flags `81`)
- `* WATCHDOG Timer Enable` (rel `162b`, token `1657`, flags `81`)
- `* Keyboard/Mouse Wakeup Control` (rel `1634`, token `165a`, flags `81`)
- `* SMBus Device Switch` (rel `1642`, token `165b`, flags `81`)
- `* Show SMBus Device Control` (rel `1650`, token `165c`, flags `81`)
- `* CPU Fan Control` (rel `165e`, token `165e`, flags `81`)
- `* DVP or VCP Pad` (rel `166c`, token `165f`, flags `11`)
- `ACPI Aware O/S` (rel `167b`, token `1661`, flags `81`)
- `AMI OEMB table` (rel `1695`, token `1663`, flags `91`)
- `Headless mode` (rel `16a6`, token `1664`, flags `91`)
- `Repost Video on S3 Resume` (rel `16b7`, token `1665`, flags `92`)
- `Power Management` (rel `16c8`, token `1666`, flags `01`)
- `Suspend Power Saving Type` (rel `16d4`, token `1667`, flags `11`)
- `System Thermal` (rel `16e3`, token `1668`, flags `11`)
- `Display Activity` (rel `16f2`, token `1669`, flags `11`)
- `Monitor IRQ3` (rel `1701`, token `166a`, flags `11`)
- `Monitor IRQ4` (rel `1710`, token `166b`, flags `11`)
- `Monitor IRQ5` (rel `171f`, token `166c`, flags `11`)
- `Monitor IRQ7` (rel `172e`, token `166d`, flags `11`)
- `Monitor IRQ9` (rel `173d`, token `166e`, flags `11`)
- `Monitor IRQ10` (rel `174c`, token `166f`, flags `11`)
- `Monitor IRQ11` (rel `175b`, token `1670`, flags `11`)
- `Monitor IRQ13` (rel `176a`, token `1671`, flags `11`)
- `Monitor IRQ14` (rel `1779`, token `1672`, flags `11`)
- `Monitor IRQ15` (rel `1788`, token `1673`, flags `11`)
- `MPS Revision` (rel `17e0`, token `167b`, flags `81`)
- `Active State Power Management` (rel `17ee`, token `167c`, flags `82`)
- `OnChip UHCI2 Device` (rel `1821`, token `1683`, flags `91`)
- `OnChip UHCI3 Device` (rel `1832`, token `1684`, flags `91`)
- `OnChip UHCI4 Device` (rel `1843`, token `1685`, flags `91`)
- `OnChip EHCI Device` (rel `1854`, token `1686`, flags `91`)
- `USBD Interface Selection` (rel `1865`, token `1687`, flags `91`)
- `USB Device Mode Enable` (rel `1876`, token `1688`, flags `81`)
- `USB Endpoint0 Ctrl Clk` (rel `1884`, token `1689`, flags `91`)
- `USB 2.0 Controller Mode` (rel `1895`, token `168d`, flags `91`)
- `BIOS EHCI Hand-Off` (rel `18a6`, token `168e`, flags `91`)
- `Legacy USB1.1 HC Support` (rel `18b7`, token `168f`, flags `91`)
- `VIA Processor Power Management.` (rel `18c8`, token `1691`, flags `81`)
- `VT6130 LAN Control` (rel `18ee`, token `1695`, flags `01`)
- `LAN Option ROM` (rel `18fa`, token `1696`, flags `11`)

## Setup menu text

- `$MPT` in module `1b` (SLAB (main BIOS)) at expanded offset `0304ea`

- BootSector Write !!
- Select Boot Image  :
- 1.2MB  Floppy Image:
- Booting from CDROM with Multiple Boot Image
- 1.44MB Floppy Image:
- 2.88MB Floppy Image:
- Reboot and Select proper Boot device
- or Insert Boot Media in selected Boot device and press a key
- Save & Exit Setup
- Save & Exit Setup?
- IDE BusMaster
- Quick Power on Self Test
- Boot Up Numlock Status
- Boot Other Device
- Security Check
- Onboard IDE Controller
- ACPI Suspend Type
- Frequency/Voltage Control
- SATA1                           :
- SATA2                           :
- Share Memory Size
- SATA Configuration
- Onboard AUDIO Function
- Serial Port2 Address
- Serial Port3 Address
- Serial Port1 Address
- USB Functions
- Enables USB
- Resume By RING
- Resume By PCI/PCI-E/Lan PME
- Resume By USB(S3)
- PCI
- System Temperature          :
- CPU Temperature             :
- CPU Fan Speed               :
- System Fan Speed            :
- CPU Vcore                   :
- Auto-Detecting SATA1    ...
- SATA1      :
- Auto-Detecting SATA2    ...
- SATA2      :
- Power Management
- CMOS Setup Utility - Copyright (C) 1985-2005, American Megatrends, Inc.
- Secondary IDE Master
- Secondary IDE Slave
- Load Optimal Default values for all the setup questions.
- Load Failsafe Default values for all the setup questions.
- Discards changes done so far to any of the setup questions.
- Exit system setup without saving the changes.
- Exit system setup with saving the changes.
- ACPI Version Features
- Power-Off
- PCIE-NB Configuration
- Options for PCIE-NB
- 1st Boot Device
- Specifies the boot
- Enter Password
- Enter New Password
- Confirm New Password
- Clear All Passwords?
- Clear User Password
- Incorrect Password!
- Passwords do not match!
- Password uninstalled.
- Password installed.
- User password.
- Select Power-on state
- Change Supervisor Password
- Change User Password
- password.
- Input PowerOn Password.
- between CPU Core
- SMART Fan start PWM value
- SMART Fan start TEMP. (
- CPU PLL Over Clock
- PCIE PLL Over Clock
- Shutdown Temperature
- Warning Temperature
- DMA Mode
- Select DMA Mode.
- SWDMAn: SingleWordDMAn
- MWDMAn: MultiWordDMAn
- UDMAn : UltraDMAn
- 2nd Boot Device
- 3rd Boot Device
- 4th Boot Device
- 5th Boot Device
- 6th Boot Device
- 7th Boot Device
- 8th Boot Device
- 9th Boot Device
- 10th Boot Device
- 11th Boot Device
- 12th Boot Device
- COMPOSITE+S-Video
- S-Video + S-Video
- S-Video
- Suspend Time Out
- CPU DeltaT
- SMART Fan Slope PWM value
- PCI Latency Timer
- Value in units of PCI
- clocks for PCI device
- OffBoard PCI/ISA IDE Card
- Some PCI IDE cards
- set to the PCI slot
- PCI IDE cards.
- PCI Slot1
- PCI Slot2
- PCI Slot3
- PCI Slot4
- PCI Slot5
- PCI Slot6
- OffBoard PCI IDE Primary IRQ
- OffBoard PCI IDE Secondary
- not need an IRQ.
- IRQ to the IntPin used
- Reserved Memory Address
- Base address of memory
- legacy ISA devices.
- HotPlug Reserve Memory Size
- Size of memory block
- HotPlug Reserve PFMemory Size
- memory block to
- Serial Port1 Base
- Serial Port2 Base
- Parallel Port Address
- Parallel Port Base
- Stroke Key Power On
- DDR2 Memory Chip ODT [DDR2/DDR3]
- VIA CPU Processor
- Thermal Active Temperature
- of Pci Express Device
- Pci Express Device
- If Auto, USB devices
- be emulated as Floppy
- drive to boot as FDD
- Reserved Memory Size
- to reserve for legacy
- Setup Utility.
- access to the Setup
- Parallel Port Mode
- Parallel Port mode.
- ECP Mode DMA Channel
- Parallel Port ECP
- DMA.
- Resume By PS2 KB (S3)
- Power Off
- Power On
- UART Lagacy/PCI
- Different ACPI version
- Select the ACPI
- System Suspend.
- Green PC Monitor Power State
- Video Power Down Mode
- Hard Disk Power Down Mode
- SMART Fan Mode
- depending on the CPU
- temperature.
- fan speed for quiet
- fan speed to make
- Manual: the fan adjusts
- Boot Order
- Legacy USB Support
- legacy USB. AUTO
- legacy support if
- no USB devices are
- USB Mass Storage Reset Delay
- USB mass storage
- Graphics
- System Boot.
- required for boot if
- Allocate IRQ to PCI VGA
- YES: Assigns IRQ to
- PCI VGA card if card
- requests IRQ.
- IRQ to PCI VGA card
- an IRQ.
- PCI devices that an
- ISA graphics device
- PCI busmastering for
- IDE drives.
- IRQ3
- IRQ4
- IRQ5
- IRQ7
- IRQ9
- IRQ is available to be
- used by PCI/PnP
- IRQ is reserved for
- use by Legacy ISA
- DMA Channel 0
- DMA Channel 1
- DMA Channel 3
- DMA Channel 5
- DMA Channel 6
- DMA Channel 7
- DMA is available to be
- DMA is reserved for
- booting. This will
- needed to boot the
- Quiet Boot
- run Setup"
- Setup: Check password
- while invoking setup.
- Always: Check password
- while invoking setup as
- well as on each boot.
- Boot Sector Virus Protection
- Boot Sector Virus
- Parallel Port IRQ
- Parallel Port IRQ.
- Resume By PS2 MS (S3)
- Memory Remap Control
- CPU Direct Access Frame Buffer
- Hide D1F1
- Reset PCIE When Link Fail
- PCIE Target Link Speed
- PCIE Root Port
- PCIE PE0 Control
- PCIE PE1 Control
- PCIE PE2 Control
- Onboard LAN Function
- USBPWR_R for Rear
- USB Connectors,
- USBPWR_F for Front
- unexpected wake
- * PCI Lan S5 Wakeup
- Support PCI Lan
- S5 Wakeup
- PCICFG Cycle Control
- RAID
- Native PCI
- RAID BIOS Execute
- Enhance SATA Power Management
- SATA Power Management
- VIA SATA Driver Cap Port0
- SATA Port Capability
- Enabling by VIA SATA
- VIA SATA Driver Cap Port1
- SATA HIPM function
- * SATA Gen2 Support
- SATA Gen2 Support
- * Keyboard/Mouse Wakeup Control
- Wakeup Control
- * CPU Fan Control
- CPU Fan Control
- ACPI Aware O/S
- ACPI support for
- supports ACPI.
- ACPI.
- Include ACPI APIC
- mode through ACPI.
- Repost Video on S3 Resume
- on S3/STR resume.
- Suspend Power Saving Type
- Monitor IRQ3
- Monitor IRQ4
- Monitor IRQ5
- Monitor IRQ7
- Monitor IRQ9
- Monitor IRQ10
- Monitor IRQ11
- Monitor IRQ13
- Monitor IRQ14
- Monitor IRQ15
- Resume On RTC Alarm
- a wake event.
- CPU SMART Fan Control
- Active State Power Management
- PCI Express L0s and
- L1 link power
- Network Boot Protocol
- Share Memory Auto Detection
- USBD Interface Selection
- USB Device Mode Enable
- Enables USB device
- USB Endpoint0 Ctrl Clk
- USB 2.0 Controller Mode
- Configures the USB
- Legacy USB1.1 HC Support
- Support USB1.1 HC.
- VIA Processor Power Management.
- Enabled: CPU speed
- Disable: CPU speed
- Auto Detect DIMM/PCI Clk
- Spread Spectrum
- VT6130 LAN Control
- LAN Option ROM
- Onboard LAN Boot ROM
- Power LED Type
- Standard CMOS Setup
- Advanced Setup
- Advanced Chipset Setup
- Power Management Setup
- PCI/PnP Setup
- Supervisor Password
- User Password
- System Memory
- Advanced Settings
- CPU Configuration
- Configure CPU.
- IDE Configuration
- Configure the IDE
- ACPI Configuration
- Section for Advanced
- ACPI Configuration.
- APM Configuration
- Power Management(APM)
- PCI Express Configuration
- Configure PCI Express
- Configure the USB
- Serial ATA IDE devices
- Primary IDE Master
- Primary IDE Slave
- Async DMA :
- Ultra DMA :
- A new device has been detected.  Please reboot.
- Advanced PCI/PnP Settings
- Boot Settings
- during System Boot.
- Boot Device
- BIOS Boot Configuration Options
- Boot Settings Configuration
- Security Settings
- Clear User Password?
- Boot Device Priority
- BIOS Boot Configuration
- Configure ite8728 Super IO Chipset
- BIOS SETUP UTILITY
- Temperature Sensor #3       :
- Fan3 Speed                  :
- Configure advanced CPU settings
- Advanced Chipset Settings
- Dynamic Clock Stop for MSGC within PCIe
- Dynamic Clock Stop for PCIE
- ACPI Settings
- General ACPI
- Advanced ACPI Configuration
- Advanced ACPI
- ACPI options.
- Chipset ACPI Configuration
- Chipset ACPI related
- General ACPI Configuration
- Advanced Monitor Events Controls
- Advanced Resume Events Controls
- USB Configuration
- USB Devices Enabled :
- USB Mass Storage Device Configuration
- While entering setup,
- presence of IDE
- detection of IDE
- Supervisor Password :
- User Password       :
- Smart Fan Function
- CPU FAN Full Limit Temp
- Floppy
- MWDMA0
- MWDMA1
- MWDMA2
- Network
- Setup
- SWDMA0
- SWDMA1
- SWDMA2
- UDMA0
- UDMA1
- UDMA2
- UDMA3
- UDMA4
- UDMA5
- UDMA6
- Turn off power and reinstall the jumper in Normal mode position
- DMA0
- DMA1
- DMA2
- DMA3
- Wake Key
- Power Key
- USB 2 Ports
- USB 4 Ports
- USB 6 Ports
- Warning! USB Host Controller not found at the specified address !!!
- Error! USB device failed to initialize !!!
- Warning! Port 60h/64h emulation is not supported by this USB Host Controller !!!
- Not enough space to copy PCI Option ROM
- PCI I/O conflict:
- PCI ROM conflict:
- PCI IRQ conflict:
- PCI IRQ routing table error
- Display memory test failed
- CMOS Memory Size Wrong
- DMA Controller Error
- DMA-1 Error
- DMA-2 Error
- Password check failed
- Floppy Controller Failure
- Press F1 to Resume
- Press F1 to Run SETUP
- Enter CURRENT Password:
- Entering SETUP...
- Press DEL to run Setup
- ATA(PI) Device(s)  Type       Size    LBA   Block  SMART 32Bit DMA    PIO
- Floppy Drive A:
- Floppy Drive B:
- Base Memory Size
- Extd Memory Size
- Serial Port(s)
- Parallel Port(s)
- ARMD-Floppy
- UDMA
- MwDMA
- SwDMA
- PCI Bridge
- PCI Devices:
- PCI Onboard
- PCI Slot-
- PCIE Slot-
- PCIE Bridge
- PCIE Onboard
- Memory Controller
- Network Controller
- SerialBus Cntlr
- USB Controller
- ,IRQ
- ERROR! The CPU Core to Bus ratio or VID configuration has failed!
- Please enter BIOS Setup and re-configure it.
- ERROR!  BIOS has failed to setup CPU MTRRs!
- Uncacheable memory hole or PCI space is too complicated.
- Press any key to enter setup
- Boot Selection Popup menu has been selected
- Please select boot device:
- ENTER to select boot device
- ESC to boot using defaults
- <Enter Setup>
- USB Device(s):
- USB Legacy Support Disabled in the Setup !
- IDE Hard Disk
- Ultra DMA Mode-
- Rebooting...
- SATA
- AHCI
- IDE Controller Card
- RAID Card
- Network Card
- Memory Flash Card
- Network Drives
- USB Drives
- USB reserved 60 chars                                      .
- Network reserved 60 chars                                  .
- USB Drives                   [Not Installed]
- Network Drives               [Not Installed]
- 4GB+ Memory Size
- ACPI 1.0 Support
- Failed to allocate memory
- CMOS memory size different
- Floppy drive 0 error
- Floppy drive 1 error
- Floppy controller error
- Memory decreased in size
- Chassis secure switch activated
- Fan #1 out of range
- Fan #2 out of range
- Fan #3 out of range
- Fan #4 out of range
- System board temperature out of range
- (Re-assigning CPUs' local APIC ID may solve this issue)
- Advanced
- ACPITBL_SEG
- USB_DATA
- PCI f
- ACPIAM
- Onboard PCI IDE Dev#&Func#, Bus#
- MB Shared Memory Size Used)
- ?PCIRu
- <PCIRu
- Onboard PCI IDE Init Values
- D$PCI
- D(SATA
- E$PCI f&
- E(USB f&
- USB Disk Drive
- 1st FLOPPY DRIVE
- 2nd FLOPPY DRIVE
- SingleWord DMA-
- MultiWord DMA-
- Ultra DMA-
- USB     Storage Device
- USBCf
- ?USBSu
- _PCI
- CPU :
- $APMSMI$
- $APMEND$
