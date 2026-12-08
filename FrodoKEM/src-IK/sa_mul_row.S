.section .text
.globl sa_mul_row


# Equivalent C:
#   for (j = 0; j < PARAMS_N; j++)
#       out[k*PARAMS_N + j] += s_prime * A_row[j];


sa_mul_row:
    addi    sp, sp, -64
    sw      s0,  0(sp)
    sw      s1,  8(sp)
    sw      s2, 16(sp)
    sw      s3, 24(sp)
    sw      s4, 32(sp)
    sw      s5, 40(sp)
    sw      s6, 48(sp)
    sw      s7, 56(sp)

    # window loop: 80 iterations 
    li      t5, 80

.Lwindow_loop:
    lhu     s0,  0(a0)
    lhu     s1,  2(a0)
    lhu     s2,  4(a0)
    lhu     s3,  6(a0)
    lhu     s4,  8(a0)
    lhu     s5, 10(a0)
    lhu     s6, 12(a0)
    lhu     s7, 14(a0)

    lhu     a3,  0(a1)      # a3 bits 15:0  = A[j],   bits 31:16 = A[j+1]
    lhu     a4,  4(a1)      # a4 bits 15:0  = A[j+2], bits 31:16 = A[j+3]
    lhu     a5,  8(a1)      # a5 bits 15:0  = A[j+4], bits 31:16 = A[j+5]
    lhu     a6, 12(a1)      # a6 bits 15:0  = A[j+6], bits 31:16 = A[j+7]

    slli    t0, a3, 24
    srli    t0, t0, 24      # t0 = A[j]
    srli    t1, a3, 16      # t1 = A[j+1]

    mul    t4, t0, a2  ;  add    s0, s0, t4
    mul    t4, t1, a2  ;  add    s1, s1, t4

    slli    t2, a4, 24
    srli    t2, t2, 24      # t2 = A[j+2]
    srli    t3, a4, 16      # t3 = A[j+3]

    mul    t4, t2, a2  ;  add    s2, s2, t4
    mul    t4, t3, a2  ;  add    s3, s3, t4

    slli    t0, a5, 24
    srli    t0, t0, 24      # t0 = A[j+4]
    srli    t1, a5, 16      # t1 = A[j+5]

    mul    t4, t0, a2  ;  add    s4, s4, t4
    mul    t4, t1, a2  ;  add    s5, s5, t4

    slli    t2, a6, 24
    srli    t2, t2, 24      # t2 = A[j+6]
    srli    t3, a6, 16      # t3 = A[j+7]

    mul    t4, t2, a2  ;  add    s6, s6, t4
    mul    t4, t3, a2  ;  add    s7, s7, t4

    sh      s0,  0(a0)
    sh      s1,  2(a0)
    sh      s2,  4(a0)
    sh      s3,  6(a0)
    sh      s4,  8(a0)
    sh      s5, 10(a0)
    sh      s6, 12(a0)
    sh      s7, 14(a0)

    addi    a0, a0, 16
    addi    a1, a1, 16

    addi    t5, t5, -1
    bnez    t5, .Lwindow_loop

    lw      s0,  0(sp)
    lw      s1,  8(sp)
    lw      s2, 16(sp)
    lw      s3, 24(sp)
    lw      s4, 32(sp)
    lw      s5, 40(sp)
    lw      s6, 48(sp)
    lw      s7, 56(sp)
    addi    sp, sp, 64

    ret
