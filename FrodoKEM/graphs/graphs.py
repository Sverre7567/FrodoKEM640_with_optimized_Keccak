import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import matplotlib.ticker as ticker
import numpy as np
import read



# ===== all versions, old and new keccack, 100 runs ===== #
# From data in nativeresults folder, which was results from running on the device specified in the thesis

# all sw - Software-only
sw_keygens_normal = []
sw_keygens_sd_normal = []
sw_keygens_rv64im = []
sw_keygens_sd_rv64im = []

sw_encaps_normal = []
sw_encaps_sd_normal = []
sw_encaps_rv64im = []
sw_encaps_sd_rv64im = []

sw_decaps_normal = []
sw_decaps_sd_normal = []
sw_decaps_rv64im = []
sw_decaps_sd_rv64im = []


# all v1v3 - Accumulator + Windowed
asm13_keygens_normal = []
asm13_keygens_sd_normal = []
asm13_keygens_rv64im = []
asm13_keygens_sd_rv64im = []

asm13_encaps_normal = []
asm13_encaps_sd_normal = []
asm13_encaps_rv64im = []
asm13_encaps_sd_rv64im = []

asm13_decaps_normal = []
asm13_decaps_sd_normal = []
asm13_decaps_rv64im = []
asm13_decaps_sd_rv64im = []

# all v2v3 - Pair-loaded + Windowed
asm23_keygens_normal = []
asm23_keygens_sd_normal = []
asm23_keygens_rv64im = []
asm23_keygens_sd_rv64im = []

asm23_encaps_normal = []
asm23_encaps_sd_normal = []
asm23_encaps_rv64im = []
asm23_encaps_sd_rv64im = []

asm23_decaps_normal = []
asm23_decaps_sd_normal = []
asm23_decaps_rv64im = []
asm23_decaps_sd_rv64im = []


for opt in 'O0', 'O1', 'O2', 'O3', 'Os':
    
    # Division by 1000 to convert from microseconds to milliseconds
    (keygen, encap, decap) = read.read_results("FrodoKEM/graphs/nativeresults/results_" + opt + ".txt")
    sw_keygens_normal.append(float(keygen[0]) / 1000)
    sw_keygens_sd_normal.append(float(keygen[1]) / 1000)
    asm13_keygens_normal.append(float(keygen[2]) / 1000)
    asm13_keygens_sd_normal.append(float(keygen[3]) / 1000)
    asm23_keygens_normal.append(float(keygen[5]) / 1000)
    asm23_keygens_sd_normal.append(float(keygen[6]) / 1000)

    sw_encaps_normal.append(float(encap[0]) / 1000)
    sw_encaps_sd_normal.append(float(encap[1]) / 1000)
    asm13_encaps_normal.append(float(encap[2]) / 1000)
    asm13_encaps_sd_normal.append(float(encap[3]) / 1000)
    asm23_encaps_normal.append(float(encap[5]) / 1000)
    asm23_encaps_sd_normal.append(float(encap[6]) / 1000)

    sw_decaps_normal.append(float(decap[0]) / 1000)
    sw_decaps_sd_normal.append(float(decap[1]) / 1000)
    asm13_decaps_normal.append(float(decap[2]) / 1000)
    asm13_decaps_sd_normal.append(float(decap[3]) / 1000)
    asm23_decaps_normal.append(float(decap[5]) / 1000)
    asm23_decaps_sd_normal.append(float(decap[6]) / 1000)


    (keygen, encap, decap) = read.read_results("FrodoKEM/graphs/nativeresults/results-IK_" + opt + ".txt")
    sw_keygens_rv64im.append(float(keygen[0]) / 1000)
    sw_keygens_sd_rv64im.append(float(keygen[1]) / 1000)
    asm13_keygens_rv64im.append(float(keygen[2]) / 1000)
    asm13_keygens_sd_rv64im.append(float(keygen[3]) / 1000)
    asm23_keygens_rv64im.append(float(keygen[5]) / 1000)
    asm23_keygens_sd_rv64im.append(float(keygen[6]) / 1000)

    sw_encaps_rv64im.append(float(encap[0]) / 1000)
    sw_encaps_sd_rv64im.append(float(encap[1]) / 1000)
    asm13_encaps_rv64im.append(float(encap[2]) / 1000)
    asm13_encaps_sd_rv64im.append(float(encap[3]) / 1000)
    asm23_encaps_rv64im.append(float(encap[5]) / 1000)
    asm23_encaps_sd_rv64im.append(float(encap[6]) / 1000)

    sw_decaps_rv64im.append(float(decap[0]) / 1000)
    sw_decaps_sd_rv64im.append(float(decap[1]) / 1000)
    asm13_decaps_rv64im.append(float(decap[2]) / 1000)
    asm13_decaps_sd_rv64im.append(float(decap[3]) / 1000)
    asm23_decaps_rv64im.append(float(decap[5]) / 1000)
    asm23_decaps_sd_rv64im.append(float(decap[6]) / 1000)



def compute_percentage(olds, news):
    result = []
    for old, new in zip(olds, news):
        result.append((new - old) / old * 100)

    return result


OLEVELS = ['-O0', '-O1', '-O2', '-O3', '-Os']


bar_width = 0.12
capsize = 3

br = np.arange(len(OLEVELS))

br1 = [x - 2.5*bar_width for x in br] # sw_normal
br2 = [x - 1.5*bar_width for x in br] # sw_rv64im
br3 = [x - 0.5*bar_width for x in br] # asm13_normal
br4 = [x + 0.5*bar_width for x in br] # asm13_rv64im
br5 = [x + 1.5*bar_width for x in br] # asm23_normal
br6 = [x + 2.5*bar_width for x in br] # asm23_rv64im


# ===== Keygen ===== #

fig = plt.subplots(figsize=(9, 6))

plt.bar(br1, sw_keygens_normal,     yerr=sw_keygens_sd_normal,      color='goldenrod',      width=bar_width, label="Software-only (a0)",                             capsize=capsize)
plt.bar(br2, sw_keygens_rv64im,     yerr=sw_keygens_sd_rv64im,      color='gold',           width=bar_width, label="Software-only + Optimized Keccak (a1)",          capsize=capsize)
plt.bar(br3, asm13_keygens_normal,  yerr=asm13_keygens_sd_normal,   color='forestgreen',    width=bar_width, label="Accumulator + Windowed (b0)",                    capsize=capsize)
plt.bar(br4, asm13_keygens_rv64im,  yerr=asm13_keygens_sd_rv64im,   color='limegreen',      width=bar_width, label="Accumulator + Windowed + Optimized Keccak (b1)", capsize=capsize)
plt.bar(br5, asm23_keygens_normal,  yerr=asm23_keygens_sd_normal,   color='royalblue',      width=bar_width, label="Pair-loaded + Windowed (c0)",                    capsize=capsize)
plt.bar(br6, asm23_keygens_rv64im,  yerr=asm23_keygens_sd_rv64im,   color='cornflowerblue', width=bar_width, label="Pair-loaded + Windowed + Optimized Keccak (c1)", capsize=capsize)


plt.title("Keygen: All implementations, 100 runs each under QEMU\n (error bars = 1 std dev)")
plt.xlabel("Optimization levels")
plt.ylabel("Runtime in milliseconds")
plt.xticks(br, OLEVELS)
plt.ylim(0, 30)

plt.legend()
plt.savefig("FrodoKEM/graphs/figures/keygen_old_v_new_keccak_native.png")



# ===== Encap ===== #

fig = plt.subplots(figsize=(9, 6))

plt.bar(br1, sw_encaps_normal,     yerr=sw_encaps_sd_normal,      color='goldenrod',      width=bar_width, label="Software-only (a0)",                              capsize=capsize)
plt.bar(br2, sw_encaps_rv64im,     yerr=sw_encaps_sd_rv64im,      color='gold',           width=bar_width, label="Software-only + Optimized Keccak (a1)",           capsize=capsize)
plt.bar(br3, asm13_encaps_normal,  yerr=asm13_encaps_sd_normal,   color='forestgreen',    width=bar_width, label="Accumulator + Windowed (b0)",                     capsize=capsize)
plt.bar(br4, asm13_encaps_rv64im,  yerr=asm13_encaps_sd_rv64im,   color='limegreen',      width=bar_width, label="Accumulator + Windowed + Optimized Keccak (b1)",  capsize=capsize)
plt.bar(br5, asm23_encaps_normal,  yerr=asm23_encaps_sd_normal,   color='royalblue',      width=bar_width, label="Pair-loaded + Windowed (c0)",                     capsize=capsize)
plt.bar(br6, asm23_encaps_rv64im,  yerr=asm23_encaps_sd_rv64im,   color='cornflowerblue', width=bar_width, label="Pair-loaded + Windowed + Optimized Keccak (c1)",  capsize=capsize)


plt.title("Encap: All implementations 100 runs each under QEMU\n (error bars = 1 std dev)")
plt.xlabel("Optimization levels")
plt.ylabel("Runtime in milliseconds")
plt.xticks(br, OLEVELS)
plt.ylim(0, 30)

plt.legend()
plt.savefig("FrodoKEM/graphs/figures/encap_old_v_new_keccak_native.png")



# ===== Decap ===== #

fig = plt.subplots(figsize=(9, 6))

plt.bar(br1, sw_decaps_normal,     yerr=sw_decaps_sd_normal,      color='goldenrod',      width=bar_width, label="Software-only (a0)",                              capsize=capsize)
plt.bar(br2, sw_decaps_rv64im,     yerr=sw_decaps_sd_rv64im,      color='gold',           width=bar_width, label="Software-only + Optimized Keccak (a1)",           capsize=capsize)
plt.bar(br3, asm13_decaps_normal,  yerr=asm13_decaps_sd_normal,   color='forestgreen',    width=bar_width, label="Accumulator + Windowed (b0)",                     capsize=capsize)
plt.bar(br4, asm13_decaps_rv64im,  yerr=asm13_decaps_sd_rv64im,   color='limegreen',      width=bar_width, label="Accumulator + Windowed + Optimized Keccak (b1)",  capsize=capsize)
plt.bar(br5, asm23_decaps_normal,  yerr=asm23_decaps_sd_normal,   color='royalblue',      width=bar_width, label="Pair-loaded + Windowed (c0)",                     capsize=capsize)
plt.bar(br6, asm23_decaps_rv64im,  yerr=asm23_decaps_sd_rv64im,   color='cornflowerblue', width=bar_width, label="Pair-loaded + Windowed + Optimized Keccak (c1)",  capsize=capsize)


plt.title("Decap: All implementations, 100 runs each under QEMU\n (error bars = 1 std dev)")
plt.xlabel("Optimization levels")
plt.ylabel("Runtime in milliseconds")
plt.xticks(br, OLEVELS)
plt.ylim(0, 30)

plt.legend()
plt.savefig("FrodoKEM/graphs/figures/decap_old_v_new_keccak_native.png")







# === Smaller figures === #


bar_width = 0.3
capsize = 3

br = np.arange(len(OLEVELS))

# ===== Keygen, Encap, Decap Software Only ===== #

br1 = [x - 0.5*bar_width for x in br]
br2 = [x + 0.5*bar_width for x in br]

fig, axes = plt.subplots(1, 3, figsize=(13, 4))

steps = [
    ("Keygen", sw_keygens_normal, sw_keygens_sd_normal, sw_keygens_rv64im, sw_keygens_sd_rv64im),
    ("Encaps", sw_encaps_normal, sw_encaps_sd_normal, sw_encaps_rv64im, sw_encaps_sd_rv64im),
    ("Decaps", sw_decaps_normal, sw_decaps_sd_normal, sw_decaps_rv64im, sw_decaps_sd_rv64im),
]


for ax, (title, sw_norm, sw_sd_norm, sw_rv, sw_sd_rv) in zip(axes, steps):
    ax.bar(br1, sw_norm,    yerr=sw_sd_norm,    color='goldenrod',        width=bar_width, label="Software-only (a0)",                      capsize=capsize)
    ax.bar(br2, sw_rv,      yerr=sw_sd_rv,      color='gold',             width=bar_width, label="Software-only + Optimized Keccak (a1)",   capsize=capsize)

    ax.set_title(title)
    ax.set_xlabel("Optimization levels")
    ax.set_ylabel("Time in milliseconds" if title == "Keygen" else "")
    ax.set_xticks(br, OLEVELS)
    ax.legend(fontsize=7)
    ax.set_ylim(0, 30)



fig.suptitle("Software-only implementations standard and optimized Keccak, 100 runs each under QEMU\n (error bars = 1 std dev)")
fig.tight_layout()
plt.savefig("FrodoKEM/graphs/figures/all_old_v_new_keccak_native_sw.png")



# ===== Keygen, Encap, Decap Software Only Improvement ===== #

fig, ax = plt.subplots(figsize=(9, 6))

br1 = [x - 1*bar_width for x in br]
br2 = [x + 1*bar_width for x in br] 


sw_keygens_delta = compute_percentage(sw_keygens_normal, sw_keygens_rv64im)
sw_encaps_delta = compute_percentage(sw_encaps_normal, sw_encaps_rv64im)
sw_decaps_delta = compute_percentage(sw_decaps_normal, sw_decaps_rv64im)

    
ax.bar(br1, sw_keygens_delta,   color='xkcd:gold',       width=bar_width, label="Keygen")
ax.bar(br,  sw_encaps_delta,    color='xkcd:dandelion',  width=bar_width, label="Encaps")
ax.bar(br2, sw_decaps_delta,    color='xkcd:straw',      width=bar_width, label="Decaps")


for i, (key, enc, dec) in enumerate(zip(sw_keygens_delta, sw_encaps_delta, sw_decaps_delta)):
    ax.text(br1[i], key - 0.75, str(round(key, 1)) + "%", ha='center', va='top', fontsize=7.5)
    ax.text(br[i],  enc - 0.75, str(round(enc, 1)) + "%", ha='center', va='top', fontsize=7.5)
    ax.text(br2[i], dec - 0.75, str(round(dec, 1)) + "%", ha='center', va='top', fontsize=7.5)


plt.title("Improvement Software-only implementations with optimized Keccak over old Keccak\n (negative = faster)")
plt.xlabel("Optimization levels")
plt.ylabel("Change in runtime (%)")
plt.xticks(br, OLEVELS)
plt.ylim(-50,0)
plt.legend()

plt.savefig("FrodoKEM/graphs/figures/all_old_v_new_keccak_native_sw_improvement.png")



# ===== Keygen, Encap, Decap Accumulator + Windowed ===== #

fig, axes = plt.subplots(1, 3, figsize=(13, 4))

br1 = [x - 0.5*bar_width for x in br]
br2 = [x + 0.5*bar_width for x in br]


steps = [
    ("Keygen", asm13_keygens_normal, asm13_keygens_sd_normal, asm13_keygens_rv64im, asm13_keygens_sd_rv64im),
    ("Encaps", asm13_encaps_normal, asm13_encaps_sd_normal, asm13_encaps_rv64im, asm13_encaps_sd_rv64im),
    ("Decaps", asm13_decaps_normal, asm13_decaps_sd_normal, asm13_decaps_rv64im, asm13_decaps_sd_rv64im),
]


for ax, (title, asm13_norm, asm13_sd_norm, asm13_rv, asm13_sd_rv) in zip(axes, steps):
    ax.bar(br1, asm13_norm,    yerr=asm13_sd_norm,    color='forestgreen',  width=bar_width, label="Accumulator + Windowed (b0)",                       capsize=capsize)
    ax.bar(br2, asm13_rv,      yerr=asm13_sd_rv,      color='limegreen',    width=bar_width, label="Accumulator + Windowed + Optimized Keccak (b1)",    capsize=capsize)

    ax.set_title(title)
    ax.set_xlabel("Optimization levels")
    ax.set_ylabel("Time in milliseconds" if title == "Keygen" else "")
    ax.set_xticks(br, OLEVELS)
    ax.legend(fontsize=7)
    ax.set_ylim(0, 15)



fig.suptitle("Accumulator + Windowed implementations standard and optimized Keccak, 100 runs each under QEMU\n (error bars = 1 std dev)")
fig.tight_layout()
plt.savefig("FrodoKEM/graphs/figures/all_old_v_new_keccak_native_asm13.png")



# ===== Keygen, Encap, Decap Accumulator + Windowed Improvement ===== #

fig, ax = plt.subplots(figsize=(9, 6))

br1 = [x - 1*bar_width for x in br]
br2 = [x + 1*bar_width for x in br] 


asm13_keygens_delta = compute_percentage(asm13_keygens_normal, asm13_keygens_rv64im)
asm13_encaps_delta = compute_percentage(asm13_encaps_normal, asm13_encaps_rv64im)
asm13_decaps_delta = compute_percentage(asm13_decaps_normal, asm13_decaps_rv64im)

    
ax.bar(br1, asm13_keygens_delta,    color='forestgreen',    width=bar_width, label="Keygen")
ax.bar(br,  asm13_encaps_delta,     color='limegreen',      width=bar_width, label="Encaps")
ax.bar(br2, asm13_decaps_delta,     color='lightgreen',     width=bar_width, label="Decaps")


for i, (key, enc, dec) in enumerate(zip(asm13_keygens_delta, asm13_encaps_delta, asm13_decaps_delta)):
    ax.text(br1[i], key - 0.75, str(round(key, 1)) + "%", ha='center', va='top', fontsize=7.5)
    ax.text(br[i],  enc - 0.75, str(round(enc, 1)) + "%", ha='center', va='top', fontsize=7.5)
    ax.text(br2[i], dec - 0.75, str(round(dec, 1)) + "%", ha='center', va='top', fontsize=7.5)


plt.title("Improvement Accumulator + Windowed implementations with optimized Keccak over old Keccak\n (negative = faster)")
plt.xlabel("Optimization levels")
plt.ylabel("Change in runtime (%)")
plt.xticks(br, OLEVELS)
plt.ylim(-60,0)
plt.legend()


plt.savefig("FrodoKEM/graphs/figures/all_old_v_new_keccak_native_asm13_improvement.png")



# ===== Keygen, Encap, Decap Pair-loaded + Windowed ===== #

fig, axes = plt.subplots(1, 3, figsize=(13, 4))

br1 = [x - 0.5*bar_width for x in br]
br2 = [x + 0.5*bar_width for x in br]


steps = [
    ("Keygen", asm23_keygens_normal, asm23_keygens_sd_normal, asm23_keygens_rv64im, asm23_keygens_sd_rv64im),
    ("Encaps", asm23_encaps_normal, asm23_encaps_sd_normal, asm23_encaps_rv64im, asm23_encaps_sd_rv64im),
    ("Decaps", asm23_decaps_normal, asm23_decaps_sd_normal, asm23_decaps_rv64im, asm23_decaps_sd_rv64im),
]


for ax, (title, asm23_norm, asm23_sd_norm, asm23_rv, asm23_sd_rv) in zip(axes, steps):
    ax.bar(br1, asm23_norm,    yerr=asm23_sd_norm,    color='royalblue',        width=bar_width, label="Pair-loaded + Windowed (c0)",                       capsize=capsize)
    ax.bar(br2, asm23_rv,      yerr=asm23_sd_rv,      color='cornflowerblue',   width=bar_width, label="Pair-loaded + Windowed + Optimized Keccak (c1)",    capsize=capsize)

    ax.set_title(title)
    ax.set_xlabel("Optimization levels")
    ax.set_ylabel("Time in milliseconds" if title == "Keygen" else "")
    ax.set_xticks(br, OLEVELS)
    ax.legend(fontsize=7)
    ax.set_ylim(0, 15)



fig.suptitle("Accumulator + Windowed implementations standard and optimized Keccak, 100 runs each under QEMU\n (error bars = 1 std dev)")
fig.tight_layout()
plt.savefig("FrodoKEM/graphs/figures/all_old_v_new_keccak_native_asm23.png")


# ===== Keygen, Encap, Decap Pair-loaded + Windowed Improvement ===== #

fig, ax = plt.subplots(figsize=(9, 6))

br1 = [x - 1*bar_width for x in br]
br2 = [x + 1*bar_width for x in br] 


asm23_keygens_delta = compute_percentage(asm23_keygens_normal, asm23_keygens_rv64im)
asm23_encaps_delta = compute_percentage(asm23_encaps_normal, asm23_encaps_rv64im)
asm23_decaps_delta = compute_percentage(asm23_decaps_normal, asm23_decaps_rv64im)

    
ax.bar(br1, asm23_keygens_delta,    color='royalblue',          width=bar_width, label="Keygen")
ax.bar(br,  asm23_encaps_delta,     color='cornflowerblue',     width=bar_width, label="Encaps")
ax.bar(br2, asm23_decaps_delta,     color='xkcd:light blue',    width=bar_width, label="Decaps")


for i, (key, enc, dec) in enumerate(zip(asm23_keygens_delta, asm23_encaps_delta, asm23_decaps_delta)):
    ax.text(br1[i], key - 0.75, str(round(key, 1)) + "%", ha='center', va='top', fontsize=7.5)
    ax.text(br[i],  enc - 0.75, str(round(enc, 1)) + "%", ha='center', va='top', fontsize=7.5)
    ax.text(br2[i], dec - 0.75, str(round(dec, 1)) + "%", ha='center', va='top', fontsize=7.5)


plt.title("Improvement Pair-loaded + Windowed implementations with optimized Keccak over old Keccak\n (negative = faster)")
plt.xlabel("Optimization levels")
plt.ylabel("Change in runtime (%)")
plt.xticks(br, OLEVELS)
plt.ylim(-60,0)
plt.legend()


plt.savefig("FrodoKEM/graphs/figures/all_old_v_new_keccak_native_asm23_improvement.png")