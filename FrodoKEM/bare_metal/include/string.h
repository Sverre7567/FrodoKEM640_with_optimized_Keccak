/* Freestanding <string.h>: just what the FrodoKEM sources use, implemented in
 * bare_metal/shim.c. The build uses -nostdlibinc, so the host glibc headers
 * are out of the picture. */
#ifndef BARE_METAL_STRING_H
#define BARE_METAL_STRING_H

#include <stddef.h>

void *memcpy(void *dst, const void *src, size_t n);
void *memmove(void *dst, const void *src, size_t n);
void *memset(void *dst, int c, size_t n);
int memcmp(const void *a, const void *b, size_t n);
size_t strlen(const char *s);
int strcmp(const char *a, const char *b);

#endif
