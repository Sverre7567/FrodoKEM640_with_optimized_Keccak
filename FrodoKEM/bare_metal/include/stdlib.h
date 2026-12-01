/* Freestanding <stdlib.h>. common/aes/aes.h includes it, but only ever needs
 * size_t; there is no allocator in this build. */
#ifndef BARE_METAL_STDLIB_H
#define BARE_METAL_STDLIB_H

#include <stddef.h>

#endif
