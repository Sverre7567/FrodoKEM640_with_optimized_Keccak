ENTRY(_start)

MEMORY
{
    IMEM (rx)  : ORIGIN = 0x00000080, LENGTH = 0x40000 - 0x80
    DMEM (rwx) : ORIGIN = 0x80000000, LENGTH = 0x40000
}

/* The stack grows down from the top of the data memory, at the 16-byte
 * alignment the ABI wants. Derived from the region so that resizing the
 * memory in `tb.v` only means changing `LENGTH` above. */
__stack_size = DEFINED(__stack_size) ? __stack_size : 512;
__stack_top  = (ORIGIN(DMEM) + LENGTH(DMEM)) & ~15;

SECTIONS
{
    .text : ALIGN(4)
    {
        KEEP(*(.text.start))        /* _start, at the reset vector */
        *(.text .text.* .gnu.linkonce.t.*)
        . = ALIGN(4);
    } > IMEM

    .rodata : ALIGN(4)
    {
        *(.rodata .rodata.* .gnu.linkonce.r.*)
        *(.srodata .srodata.*)
        *(.got .got.plt .igot.plt)
        . = ALIGN(4);
    } > DMEM

    .data : ALIGN(4)
    {
        __data_start = .;
        *(.data .data.* .gnu.linkonce.d.*)
        *(.sdata .sdata.* .sdata2 .sdata2.*)
        . = ALIGN(4);
        __data_end = .;
    } > DMEM

    /* `__global_pointer$` is what `gp`-relative addressing is relaxed
     * against; it has to exist even with `-msmall-data-limit=0`. */
    __global_pointer$ = __data_start + 0x400;

    .bss (NOLOAD) : ALIGN(4)
    {
        __bss_start = .;
        *(.sbss .sbss.* .gnu.linkonce.sb.*)
        *(.scommon)
        *(.bss .bss.* .gnu.linkonce.b.*)
        *(COMMON)
        . = ALIGN(4);
        __bss_end = .;
    } > DMEM

    __heap_start = __bss_end;

    /* Nothing below takes up memory at run time, so the loader ignores it. */
    .riscv.attributes 0 : { *(.riscv.attributes) }
    .comment          0 : { *(.comment) }

    /DISCARD/ :
    {
        *(.eh_frame .eh_frame_hdr)
        *(.note .note.*)
        *(.dynamic .dynsym .dynstr .hash .gnu.hash .interp)
        *(.plt .iplt .rela.* .rel.*)
    }
}

ASSERT(ADDR(.text) == 0x80,
       "'.text' must start at the reset vector, 0x80")
ASSERT(__bss_end <= __stack_top - __stack_size,
       "the data memory is full: .data/.rodata/.bss leave no room for the stack")