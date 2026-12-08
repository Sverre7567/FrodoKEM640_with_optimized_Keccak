#!/usr/bin/env bash
# Build FrodoKEM-640 for the Pipeline Explorer's Ibex (RV32IM, bare metal)
# at multiple optimization levels, using clang's built-in cross support.

set -e

for _v in $(compgen -v NIX_HARDENING_ENABLE || true); do
    export "$_v="
done
unset _v

CC=clang
TARGET="--target=riscv32-unknown-none-elf -march=rv32im_zilsd -mabi=ilp32 -mno-relax"
DEFINES="-DNIX -D_PPC_ -D_REFERENCE_ -D_SHAKE128_FOR_A_ -DNO_OPENSSL -DUSE_TESTING"
INCLUDES="-Ibare_metal/include -I./src-IK -I../common -I../common/aes -I../common/sha3-improved -I../common/random"

COMMON_FLAGS="-std=gnu11 $TARGET $DEFINES $INCLUDES \
              -ffreestanding -nostdlibinc -fno-pic -fno-builtin -fno-common \
              -msmall-data-limit=0 -ffunction-sections -fdata-sections -g0"
STACK_SIZE=0x20000

LDFLAGS="-nostdlib -nostartfiles -static -fuse-ld=lld \
         -Wl,-T,ibex.ld -Wl,--no-pie -Wl,--gc-sections \
         -Wl,--defsym,__stack_size=$STACK_SIZE"

SRCS="src-IK/frodo640.c src-IK/util.c src-IK/inner_mul.S src-IK/inner_mul_v2.S src-IK/sa_mul_row.S \
      ../common/aes/aes_c.c \
      ../common/sha3-improved/fips202_rv32.c \
      ../common/sha3-improved/fips202_rv32im.S \
      bare_metal/shim.c \
      bare_metal/main.c"

mkdir -p benchmarks_ibex

for OPT in O0 O1 O2 O3 Os; do
    OUT="benchmarks_ibex/frodo640_ibex_opts_sw_$OPT.elf"

    $CC -$OPT $COMMON_FLAGS \
        bare_metal/crt0.S \
        $SRCS \
        $LDFLAGS \
        -Wl,-Map=${OUT%.elf}.map \
        -o $OUT

    echo "    Built: $OUT"
    size -A "$OUT" | awk '/^\.(text|rodata|data|bss)/ {printf "      %-8s %7d bytes @ 0x%08x\n", $1, $2, $3}'
done

ls -lh benchmarks_ibex/
