; Minimal legacy Option ROM payload for emulator lab use.
; Prints a banner via INT 10h teletype, then returns to BIOS.
; Build: nasm -f bin hello-rom.asm -o hello-rom.rom
; Run:   qemu-system-i386 -option-rom hello-rom.rom
bits 16
org 0

header:
    dw 0xAA55           ; Option ROM signature
    db 0x02             ; size in 512-byte blocks (1 KiB)
init:
    push ds
    push si
    push ax
    push bx
    mov ax, cs
    mov ds, ax
    mov si, msg
    mov ah, 0x0E        ; teletype output
    mov bx, 0x0007      ; page 0, light grey
.loop:
    lodsb
    test al, al
    jz .done
    int 0x10
    jmp .loop
.done:
    mov ah, 0x00        ; wait for key so banner stays on screen
    int 0x16
    pop bx
    pop ax
    pop si
    pop ds
    retf
msg:
    db 13, 10, "0xrevers3r Option ROM payload - ECS VX900-I lab", 13, 10, "Press any key...", 13, 10, 0

    times 1023-($-$$) db 0
    db 0                ; checksum byte, fixed by fix_checksum.py
