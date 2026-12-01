/* Freestanding <assert.h>. There is nowhere to print to and no abort(), so a
 * failed assertion parks the core: the run shows up as a hang at a known PC
 * rather than quietly carrying on with bad state. */
#ifndef BARE_METAL_ASSERT_H
#define BARE_METAL_ASSERT_H

void __assert_park(void);

#ifdef NDEBUG
#define assert(e) ((void)0)
#else
#define assert(e) ((e) ? (void)0 : __assert_park())
#endif

#endif
