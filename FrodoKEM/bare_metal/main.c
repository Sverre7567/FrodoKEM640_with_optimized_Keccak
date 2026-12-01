/* Bare-metal FrodoKEM-640 driver for the Pipeline Explorer's Ibex.
 *
 * There is no UART in the testbench, so the outcome is left in `frodo_result`
 * for the simulator to read out of the data memory after the run. The buffers
 * are static rather than automatic to keep them in `.bss` instead of on the
 * stack, which the KEM itself needs ~55 KiB of.
 */

#include <stdint.h>
#include "../src/api_frodo640.h"

#define STATUS_RUNNING  0u
#define STATUS_PASSED   0x50415353u  /* "PASS" */
#define STATUS_KEYPAIR  0x454b5031u  /* "EKP1" */
#define STATUS_ENCAPS   0x45454e43u  /* "EENC" */
#define STATUS_MISMATCH 0x454d4953u  /* "EMIS" */

volatile struct {
    uint32_t status;
    uint32_t stage;
    uint8_t  shared_secret[CRYPTO_BYTES];
} frodo_result = { STATUS_RUNNING, 0, { 0 } };

static uint8_t pk[CRYPTO_PUBLICKEYBYTES];
static uint8_t sk[CRYPTO_SECRETKEYBYTES];
static uint8_t ct[CRYPTO_CIPHERTEXTBYTES];
static uint8_t ss_encap[CRYPTO_BYTES];
static uint8_t ss_decap[CRYPTO_BYTES];

int main(void) {
    frodo_result.stage = 1;
    if (crypto_kem_keypair_Frodo640(pk, sk) != 0) {
        frodo_result.status = STATUS_KEYPAIR;
        return 1;
    }

    frodo_result.stage = 2;
    if (crypto_kem_enc_Frodo640(ct, ss_encap, pk) != 0) {
        frodo_result.status = STATUS_ENCAPS;
        return 1;
    }

    frodo_result.stage = 3;
    crypto_kem_dec_Frodo640(ss_decap, ct, sk);

    for (int i = 0; i < CRYPTO_BYTES; i++) {
        if (ss_encap[i] != ss_decap[i]) {
            frodo_result.status = STATUS_MISMATCH;
            return 1;
        }
        frodo_result.shared_secret[i] = ss_encap[i];
    }

    frodo_result.stage = 4;
    frodo_result.status = STATUS_PASSED;
    return 0;
}
