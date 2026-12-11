@ DT71 APP115 - kısa devre ekranı (Measure > Rx, R < 16 Ω)
@ Kısa devrede: ekran ters renk (OLED 0xA7), üst satır "KISA DEVRE!", alt satır ohm değeri (6x8 font),
@ görüntü 1 piksel aşağı kaydırılır (OLED başlangıç satırı 0x7F) ki iki satır 16 piksele ortalansın.
@ DİKKAT: DFU, 0x0801DB20'den sonrasını içeren imajı reddediyor (.ERR). Stub 0x0801DA98..0x0801DB20 arasına sığmalı.
    .syntax unified
    .cpu cortex-m4
    .fpu fpv4-sp-d16
    .thumb
    .text
    .equ STUB_BASE, 0x0801DA98
base:
    .set oled_cmd,   base + (0x08012938 - STUB_BASE)   @ (0x78, 0x00=komut, byte)
    .set oled_clear, base + (0x08012AE0 - STUB_BASE)   @ (dolgu) iki sayfayı temizler
    .set print_sm,   base + (0x08012B26 - STUB_BASE)   @ (x, sayfa, str) 6x8 font
    .set fmt_val,    base + (0x0801B038 - STUB_BASE)   @ (buf, birim; s0=değer)
    .set num_path,   base + (0x08015710 - STUB_BASE)
    .set loop_cont,  base + (0x08015742 - STUB_BASE)   @ büyük yazı çizildikten sonrası

@ --- Hook A: 0x080156F6 "cmp r7,#3; beq 0x8015710" yerine bl ---
@ r4 = alt mod (1 = Rx), r7 = 3 -> sayısal değer; çağıranın [sp]=değer (float, ohm, >= 0), [sp+4]=birim,
@ [sp+0xC] = 20 baytlık metin tamponu
    .thumb_func
hook_measure:
    push    {r4, lr}
    cmp     r7, #3
    bne     not_short
    cmp     r4, #1
    bne     not_short
    ldr     r0, [sp, #8]
    cmp.w   r0, #0x41800000          @ 16.0f (pozitif float'lar tamsayı gibi karşılaştırılır)
    bhs     not_short
    movs    r0, #0
    bl      oled_clear
    movs    r2, #0xA7                @ ters renk
    bl      send_cmd
    movs    r2, #0x7F                @ başlangıç satırı 63 -> 1 piksel aşağı
    bl      send_cmd
    adr     r2, txt_short
    movs    r1, #0
    movs    r0, #15                  @ (96 - 11*6) / 2
    bl      print_sm
    ldr     r1, [sp, #12]            @ birim
    vldr    s0, [sp, #8]             @ değer
    add     r0, sp, #(8 + 0x0C)
    bl      fmt_val
    add     r2, sp, #(8 + 0x0C)
    movs    r1, #1
    movs    r0, #30
    bl      print_sm
    pop.w   {r4, lr}
    b.w     loop_cont                @ orijinal büyük yazıyı atla
not_short:
    bl      set_normal
    pop.w   {r4, lr}
    cmp     r7, #3
    beq.w   num_path
    bx      lr                       @ 0x080156FA

send_cmd:
    movs    r1, #0
    movs    r0, #0x78
    b.w     oled_cmd

@ --- Hook B: 0x080154EC "mov.w r0,#0x3e8" yerine bl (mod değişimi) ---
@ Aynı zamanda not_short'tan çağrılır: normal renk + başlangıç satırı 0. r0=1000 dönmesi Hook B için.
    .thumb_func
hook_mode:
set_normal:
    push    {r3, lr}
    movs    r2, #0xA6                @ normal renk
    bl      send_cmd
    movs    r2, #0x40                @ başlangıç satırı 0
    bl      send_cmd
    mov.w   r0, #0x3E8
    pop     {r3, pc}

    .align 2
txt_short: .asciz "KISA DEVRE!"
