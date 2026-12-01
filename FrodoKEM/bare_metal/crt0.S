# Reset handler for the Pipeline Explorer's Ibex instance: set up the stack,
# zero `.bss`, run `main`, then park.
#
# `.data` and `.rodata` need no copying: the explorer loads every section of
# the ELF file straight into the memory it is linked at.

    .section .text.start, "ax", @progbits
    .global _start
    .type _start, @function
_start:
    la      sp, __stack_top
    la      gp, __global_pointer$

    # Zero `.bss`, a word at a time: the linker script aligns both ends.
    la      t0, __bss_start
    la      t1, __bss_end
1:
    bgeu    t0, t1, 2f
    sw      zero, 0(t0)
    addi    t0, t0, 4
    j       1b
2:
    call    main

    # `main` returned: park here so the trace shows a quiet core instead of
    # running off into unwritten memory.
.Lpark:
    j       .Lpark
    .size _start, . - _start
