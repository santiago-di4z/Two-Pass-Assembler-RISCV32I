.text
.globl _start

_start:
    li t0, 0x12345678
    li t1, -1
    li t2, 2047
    li t3, 2048

fin:
    beq x0, x0, fin