    .syntax unified
    .cpu cortex-m4
    .fpu fpv4-sp-d16
    .thumb
    .text
    .equ STUB_BASE, 0x0801DAA0
base:
    .set oled_cmd,   base + (0x08012938 - STUB_BASE)
    .set num_path,   base + (0x08015710 - STUB_BASE)

@ --- Hook A: replaces "cmp r7,#3; beq 0x8015710" at 0x080156F6 (Measure display) ---
@ r4 = sub-mode (1 = Rx), r7 = 3 -> numeric value, [sp] = value (float, ohm), label at sp+0xC
    .thumb_func
hook_measure:
    push    {r0-r4, lr}              @ 24 bytes: keeps 8-byte alignment
    movs    r2, #0xA6                @ normal display
    cmp     r7, #3
    bne     1f
    cmp     r4, #1                   @ Rx?
    bne     1f
    vldr    s0, [sp, #24]            @ R value
    vldr    s1, thresh
    vcmp.f32 s0, s1
    vmrs    APSR_nzcv, fpscr
    bge     1f
    movs    r2, #0xA7                @ short -> inverse display
    movs    r0, #'K'
    strb    r0, [sp, #(24+0x0C)]
    movs    r0, #'D'
    strb    r0, [sp, #(24+0x0D)]
    movs    r0, #'!'
    strb    r0, [sp, #(24+0x0E)]
1:  movs    r1, #0x00
    movs    r0, #0x78
    bl      oled_cmd
    pop     {r0-r4, lr}
    cmp     r7, #3
    beq.w   num_path
    bx      lr                       @ back to 0x080156FA (non-numeric path)

@ --- Hook B: replaces "mov.w r0,#0x3e8" at 0x080154EC (mode change) ---
    .thumb_func
hook_mode:
    push    {r3, lr}
    movs    r2, #0xA6
    movs    r1, #0x00
    movs    r0, #0x78
    bl      oled_cmd
    mov.w   r0, #0x3E8
    pop     {r3, pc}

    .align 2
thresh: .float 20.0
