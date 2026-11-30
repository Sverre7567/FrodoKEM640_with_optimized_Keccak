import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import matplotlib.ticker as ticker
import numpy as np
import read



# ===== all versions, old and new keccack, 100 runs =====

# all sw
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


# all v1v3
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

# all v2v3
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
    
    # Division by 1000 to convert to milliseconds
    (keygen, encap, decap) = read.read_results("nativeresults/results_" + opt + ".txt")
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


    (keygen, encap, decap) = read.read_results("nativeresults/results-IK_" + opt + ".txt")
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


# ===== Keygen ===== #

bar_width = 0.12
fig = plt.subplots(figsize=(9, 6))

br = np.arange(len(sw_keygens_normal))

br1 = [x - 2.5*bar_width for x in br] # sw_keygens_normal
br2 = [x - 1.5*bar_width for x in br] # sw_keygens_rv64im
br3 = [x - 0.5*bar_width for x in br] # asm13_keygens_normal
br4 = [x + 0.5*bar_width for x in br] # asm13_keygens_rv64im
br5 = [x + 1.5*bar_width for x in br] # asm23_keygens_normal
br6 = [x + 2.5*bar_width for x in br] # asm23_keygens_rv64im

capsize=3

plt.bar(br1, sw_keygens_normal,     yerr=sw_keygens_sd_normal,      color='goldenrod',        width=bar_width, label="Software Only Baseline",                                              capsize=capsize)
plt.bar(br2, sw_keygens_rv64im,     yerr=sw_keygens_sd_rv64im,      color='gold',           width=bar_width, label="Software Only Baseline improved keccak RV64IM version",               capsize=capsize)
plt.bar(br3, asm13_keygens_normal,  yerr=asm13_keygens_sd_normal,   color='forestgreen',    width=bar_width, label="Accumulator + Windowed",                                capsize=capsize)
plt.bar(br4, asm13_keygens_rv64im,  yerr=asm13_keygens_sd_rv64im,   color='limegreen',      width=bar_width, label="Accumulator + Windowed improved keccak RV64IM version", capsize=capsize)
plt.bar(br5, asm23_keygens_normal,  yerr=asm23_keygens_sd_normal,   color='royalblue',      width=bar_width, label="Pair-loaded + Windowed",                                capsize=capsize)
plt.bar(br6, asm23_keygens_rv64im,  yerr=asm23_keygens_sd_rv64im,   color='cornflowerblue', width=bar_width, label="Pair-loaded + Windowed improved keccak RV64IM version", capsize=capsize)


plt.title("Keygen: All versions with and without new keccak, all opt levels, 100 runs each under QEMU")
plt.xlabel("Optimization levels")
plt.ylabel("Keygen in milliseconds")
plt.xticks(br, ['O0', 'O1', 'O2', 'O3', 'Os'])

plt.legend()
plt.savefig("figures/keygen_old_v_new_keccak_rv64im_native_newcolor.png")



# # ===== Encap ===== #

# bar_width = 0.12
# fig = plt.subplots(figsize=(9, 6))

# br = np.arange(len(sw_encaps_normal))

# br1 = [x - 2.5*bar_width for x in br] # sw_encaps_normal
# br2 = [x - 1.5*bar_width for x in br] # sw_encaps_rv64im
# br3 = [x - 0.5*bar_width for x in br] # asm13_encaps_normal
# br4 = [x + 0.5*bar_width for x in br] # asm13_encaps_rv64im
# br5 = [x + 1.5*bar_width for x in br] # asm23_encaps_normal
# br6 = [x + 2.5*bar_width for x in br] # asm23_encaps_rv64im

# capsize=3

# plt.bar(br1, sw_encaps_normal,     yerr=sw_encaps_sd_normal,      color='dimgrey',        width=bar_width, label="Software Only Baseline",                                                capsize=capsize)
# plt.bar(br2, sw_encaps_rv64im,     yerr=sw_encaps_sd_rv64im,      color='grey',           width=bar_width, label="Software Only Baseline improved keccak RV64IM version",                 capsize=capsize)
# plt.bar(br3, asm13_encaps_normal,  yerr=asm13_encaps_sd_normal,   color='forestgreen',    width=bar_width, label="Accumulator + Windowed",                                  capsize=capsize)
# plt.bar(br4, asm13_encaps_rv64im,  yerr=asm13_encaps_sd_rv64im,   color='limegreen',      width=bar_width, label="Accumulator + Windowed improved keccak RV64IM version",   capsize=capsize)
# plt.bar(br5, asm23_encaps_normal,  yerr=asm23_encaps_sd_normal,   color='royalblue',      width=bar_width, label="Pair-loaded + Windowed",                                  capsize=capsize)
# plt.bar(br6, asm23_encaps_rv64im,  yerr=asm23_encaps_sd_rv64im,   color='cornflowerblue', width=bar_width, label="Pair-loaded + Windowed improved keccak RV64IM version",   capsize=capsize)


# plt.title("Encap: All versions with and without new keccak, all opt levels, 100 runs each under QEMU")
# plt.xlabel("Optimization levels")
# plt.ylabel("Encap in microseconds")
# plt.xticks(br, ['O0', 'O1', 'O2', 'O3', 'Os'])

# plt.legend()
# plt.savefig("figures/encap_old_v_new_keccak_rv64im_native.png")



# # ===== Decap ===== #

# bar_width = 0.12
# fig = plt.subplots(figsize=(9, 6))

# br = np.arange(len(sw_decaps_normal))

# br1 = [x - 2.5*bar_width for x in br] # sw_decaps_normal
# br2 = [x - 1.5*bar_width for x in br] # sw_decaps_rv64im
# br3 = [x - 0.5*bar_width for x in br] # asm13_decaps_normal
# br4 = [x + 0.5*bar_width for x in br] # asm13_decaps_rv64im
# br5 = [x + 1.5*bar_width for x in br] # asm23_decaps_normal
# br6 = [x + 2.5*bar_width for x in br] # asm23_decaps_rv64im

# capsize=3

# plt.bar(br1, sw_decaps_normal,     yerr=sw_decaps_sd_normal,      color='dimgrey',        width=bar_width, label="Software Only Baseline",                                                capsize=capsize)
# plt.bar(br2, sw_decaps_rv64im,     yerr=sw_decaps_sd_rv64im,      color='grey',           width=bar_width, label="Software Only Baseline improved keccak RV64IM version",                 capsize=capsize)
# plt.bar(br3, asm13_decaps_normal,  yerr=asm13_decaps_sd_normal,   color='forestgreen',    width=bar_width, label="Accumulator + Windowed",                                  capsize=capsize)
# plt.bar(br4, asm13_decaps_rv64im,  yerr=asm13_decaps_sd_rv64im,   color='limegreen',      width=bar_width, label="Accumulator + Windowed improved keccak RV64IM version",   capsize=capsize)
# plt.bar(br5, asm23_decaps_normal,  yerr=asm23_decaps_sd_normal,   color='royalblue',      width=bar_width, label="Pair-loaded + Windowed",                                  capsize=capsize)
# plt.bar(br6, asm23_decaps_rv64im,  yerr=asm23_decaps_sd_rv64im,   color='cornflowerblue', width=bar_width, label="Pair-loaded + Windowed improved keccak RV64IM version",   capsize=capsize)


# plt.title("Decap: All versions with and without new keccak, all opt levels, 100 runs each under QEMU")
# plt.xlabel("Optimization levels")
# plt.ylabel("Decap in microseconds")
# plt.xticks(br, ['O0', 'O1', 'O2', 'O3', 'Os'])

# plt.legend()
# plt.savefig("figures/decap_old_v_new_keccak_rv64im_native.png")


# # get keygen, encap, decap for each O level
# # keygenO0, keygenO1, keygenO2, keygenO3, keygenOs
# # sw_normal_mean = [keygenO0[0], keygenO1[0], keygenO2[0], keygenO3[0], keygenOs[0]]
# # sw_normal_sd = []
# # sw_rv64im_mean = []
# # sw_rv64im_sd = []


# # ===== Keygen only asm and O1, O2, O3 ===== #

# bar_width = 0.15
# fig = plt.subplots(figsize=(9, 6))

# br = np.arange(len(sw_keygens_normal) - 2)

# br3 = [x - 1.5*bar_width for x in br] # asm13_keygens_normal
# br4 = [x - 0.5*bar_width for x in br] # asm13_keygens_rv64im
# br5 = [x + 0.5*bar_width for x in br] # asm23_keygens_normal
# br6 = [x + 1.5*bar_width for x in br] # asm23_keygens_rv64im

# capsize=3

# plt.bar(br3, asm13_keygens_normal[1:4],  yerr=asm13_keygens_sd_normal[1:4],   color='forestgreen',    width=bar_width, label="Accumulator + Windowed",                                capsize=capsize)
# plt.bar(br4, asm13_keygens_rv64im[1:4],  yerr=asm13_keygens_sd_rv64im[1:4],   color='limegreen',      width=bar_width, label="Accumulator + Windowed improved keccak RV64IM version", capsize=capsize)
# plt.bar(br5, asm23_keygens_normal[1:4],  yerr=asm23_keygens_sd_normal[1:4],   color='royalblue',      width=bar_width, label="Pair-loaded + Windowed",                                capsize=capsize)
# plt.bar(br6, asm23_keygens_rv64im[1:4],  yerr=asm23_keygens_sd_rv64im[1:4],   color='cornflowerblue', width=bar_width, label="Pair-loaded + Windowed improved keccak RV64IM version", capsize=capsize)


# plt.title("Keygen: Assembly versions with and without new keccak, levels O1, O2 and O3, 100 runs each under QEMU")
# plt.xlabel("Optimization levels")
# plt.ylabel("Keygen in microseconds")
# plt.xticks(br, ['O1', 'O2', 'O3'])

# plt.legend()
# plt.savefig("figures/keygen_old_v_new_keccak_rv64im_native_asm_only.png")




# # ===== Encap only asm and O1, O2, O3 ===== #

# bar_width = 0.15
# fig = plt.subplots(figsize=(9, 6))

# br = np.arange(len(sw_encaps_normal) - 2)

# br3 = [x - 1.5*bar_width for x in br] # asm13_encaps_normal
# br4 = [x - 0.5*bar_width for x in br] # asm13_encaps_rv64im
# br5 = [x + 0.5*bar_width for x in br] # asm23_encaps_normal
# br6 = [x + 1.5*bar_width for x in br] # asm23_encaps_rv64im

# capsize=3

# plt.bar(br3, asm13_encaps_normal[1:4],  yerr=asm13_encaps_sd_normal[1:4],   color='forestgreen',    width=bar_width, label="Accumulator + Windowed",                                  capsize=capsize)
# plt.bar(br4, asm13_encaps_rv64im[1:4],  yerr=asm13_encaps_sd_rv64im[1:4],   color='limegreen',      width=bar_width, label="Accumulator + Windowed improved keccak RV64IM version",   capsize=capsize)
# plt.bar(br5, asm23_encaps_normal[1:4],  yerr=asm23_encaps_sd_normal[1:4],   color='royalblue',      width=bar_width, label="Pair-loaded + Windowed",                                  capsize=capsize)
# plt.bar(br6, asm23_encaps_rv64im[1:4],  yerr=asm23_encaps_sd_rv64im[1:4],   color='cornflowerblue', width=bar_width, label="Pair-loaded + Windowed improved keccak RV64IM version",   capsize=capsize)


# plt.title("Encap: Assembly versions with and without new keccak, levels O1, O2 and O3, 100 runs each under QEMU")
# plt.xlabel("Optimization levels")
# plt.ylabel("Encap in microseconds")
# plt.xticks(br, ['O1', 'O2', 'O3'])

# plt.legend()
# plt.savefig("figures/encap_old_v_new_keccak_rv64im_native_asm_only.png")



# # ===== Decap only asm and O1, O2, O3 ===== #

# bar_width = 0.15
# fig = plt.subplots(figsize=(9, 6))

# br = np.arange(len(sw_decaps_normal) - 2)

# br3 = [x - 1.5*bar_width for x in br] # asm13_decaps_normal
# br4 = [x - 0.5*bar_width for x in br] # asm13_decaps_rv64im
# br5 = [x + 0.5*bar_width for x in br] # asm23_decaps_normal
# br6 = [x + 1.5*bar_width for x in br] # asm23_decaps_rv64im

# capsize=3

# plt.bar(br3, asm13_decaps_normal[1:4],  yerr=asm13_decaps_sd_normal[1:4],   color='forestgreen',    width=bar_width, label="Accumulator + Windowed",                                  capsize=capsize)
# plt.bar(br4, asm13_decaps_rv64im[1:4],  yerr=asm13_decaps_sd_rv64im[1:4],   color='limegreen',      width=bar_width, label="Accumulator + Windowed improved keccak RV64IM version",   capsize=capsize)
# plt.bar(br5, asm23_decaps_normal[1:4],  yerr=asm23_decaps_sd_normal[1:4],   color='royalblue',      width=bar_width, label="Pair-loaded + Windowed",                                  capsize=capsize)
# plt.bar(br6, asm23_decaps_rv64im[1:4],  yerr=asm23_decaps_sd_rv64im[1:4],   color='cornflowerblue', width=bar_width, label="Pair-loaded + Windowed improved keccak RV64IM version",   capsize=capsize)


# plt.title("Decap: Assembly versions with and without new keccak, levels O1, O2 and O3, 100 runs each under QEMU")
# plt.xlabel("Optimization levels")
# plt.ylabel("Decap in microseconds")
# plt.xticks(br, ['O1', 'O2', 'O3'])

# plt.legend()
# plt.savefig("figures/decap_old_v_new_keccak_rv64im_native_asm_only.png")





# ===== Keygen, Encap, Decap Software Only ===== #

bar_width = 0.3
fig, axes = plt.subplots(1, 3, figsize=(13, 4))

br = np.arange(len(sw_keygens_normal))

br1 = [x - 0.5*bar_width for x in br]
br2 = [x + 0.5*bar_width for x in br]



capsize=3

steps = [
    ("Keygen", sw_keygens_normal, sw_keygens_sd_normal, sw_keygens_rv64im, sw_keygens_sd_rv64im),
    ("Encaps", sw_encaps_normal, sw_encaps_sd_normal, sw_encaps_rv64im, sw_encaps_sd_rv64im),
    ("Decaps", sw_decaps_normal, sw_decaps_sd_normal, sw_decaps_rv64im, sw_decaps_sd_rv64im),
]


for ax, (title, sw_norm, sw_sd_norm, sw_rv, sw_sd_rv) in zip(axes, steps):
    ax.bar(br1, sw_norm,    yerr=sw_sd_norm,    color='goldenrod',        width=bar_width, label="Software-only",                    capsize=capsize)
    ax.bar(br2, sw_rv,      yerr=sw_sd_rv,      color='gold',             width=bar_width, label="Software-only Improved Keccak",    capsize=capsize)

    ax.set_title(title)
    ax.set_xlabel("Optimization levels")
    ax.set_ylabel("Time in milliseconds" if title == "Keygen" else "")
    ax.set_xticks(br, OLEVELS)
    ax.legend(fontsize=7)
    ax.set_ylim(0, 30)



fig.suptitle("Software-only implementations standard and optimized Keccak, 100 runs each under QEMU\n error bars = 1 std dev")
fig.tight_layout()
plt.savefig("figures/all_old_v_new_keccak_rv64im_native_sw.png")



# ===== Keygen, Encap, Decap Software Only Improvement ===== #

bar_width = 0.3
fig, ax = plt.subplots(figsize=(9, 6))

br = np.arange(len(sw_keygens_normal))

br1 = [x - 1*bar_width for x in br]
br2 = [x + 1*bar_width for x in br] 


sw_keygens_delta = compute_percentage(sw_keygens_normal, sw_keygens_rv64im)
sw_encaps_delta = compute_percentage(sw_encaps_normal, sw_encaps_rv64im)
sw_decaps_delta = compute_percentage(sw_decaps_normal, sw_decaps_rv64im)

    
ax.bar(br1, sw_keygens_delta,  color='xkcd:gold',    width=bar_width, label="Keygen")
ax.bar(br, sw_encaps_delta,    color='xkcd:dandelion',    width=bar_width, label="Encaps")
ax.bar(br2, sw_decaps_delta,   color='xkcd:straw',    width=bar_width, label="Decaps")


for i, (key, enc, dec) in enumerate(zip(sw_keygens_delta, sw_encaps_delta, sw_decaps_delta)):
    ax.text(br1[i], key - 0.75, str(round(key, 1)) + "%", ha='center', va='top', fontsize=7.5)
    ax.text(br[i], enc - 0.75, str(round(enc, 1)) + "%", ha='center', va='top', fontsize=7.5)
    ax.text(br2[i], dec - 0.75, str(round(dec, 1)) + "%", ha='center', va='top', fontsize=7.5)


plt.title("Improvement Software-only implementations with optimized Keccak over old Keccak")
plt.xlabel("Optimization levels")
plt.ylabel("Change in runtime (%)")
plt.xticks(br, OLEVELS)
plt.ylim(-50,0)
plt.legend()




# for ax, (title, sw_delta) in zip(axes, steps):
#     bars = ax.bar(br, sw_delta, color='grey', width=bar_width, label="Software-only with new Keccak", capsize=capsize)
    
#     ax.set_title(title)
#     ax.set_xlabel("Optimization levels")
#     ax.set_ylabel("Change in runtime (%)" if title == "Keygen" else "")
#     ax.set_xticks(br, ['O0', 'O1', 'O2', 'O3', 'Os'])
#     for bar, value in zip(bars, sw_delta):
#         ax.text(bar.get_x() + bar.get_width() / 2, value - 1.5, str(round(value, 1)) + "%", ha='center', va='top', fontsize = 9)
#     ax.set_ylim(-50, 0)

#fig.suptitle("Improvement software-only implementation with new Keccak over with old Keccak")
plt.savefig("figures/all_old_v_new_keccak_rv64im_native_sw_improvement.png")



# ===== Keygen, Encap, Decap Accumulator + Windowed ===== #

bar_width = 0.3
fig, axes = plt.subplots(1, 3, figsize=(13, 4))

br = np.arange(len(OLEVELS))

br1 = [x - 0.5*bar_width for x in br]
br2 = [x + 0.5*bar_width for x in br]

capsize=3

steps = [
    ("Keygen", asm13_keygens_normal, asm13_keygens_sd_normal, asm13_keygens_rv64im, asm13_keygens_sd_rv64im),
    ("Encaps", asm13_encaps_normal, asm13_encaps_sd_normal, asm13_encaps_rv64im, asm13_encaps_sd_rv64im),
    ("Decaps", asm13_decaps_normal, asm13_decaps_sd_normal, asm13_decaps_rv64im, asm13_decaps_sd_rv64im),
]


for ax, (title, asm13_norm, asm13_sd_norm, asm13_rv, asm13_sd_rv) in zip(axes, steps):
    ax.bar(br1, asm13_norm,    yerr=asm13_sd_norm,    color='forestgreen',  width=bar_width, label="Accumulator + Windowed",                    capsize=capsize)
    ax.bar(br2, asm13_rv,      yerr=asm13_sd_rv,      color='limegreen',    width=bar_width, label="Accumulator + Windowed Improved Keccak",    capsize=capsize)

    ax.set_title(title)
    ax.set_xlabel("Optimization levels")
    ax.set_ylabel("Time in milliseconds" if title == "Keygen" else "")
    ax.set_xticks(br, OLEVELS)
    ax.legend(fontsize=7)
    ax.set_ylim(0, 15)



fig.suptitle("Accumulator + Windowed implementations standard and optimized Keccak, 100 runs each under QEMU\n error bars = 1 std dev")
fig.tight_layout()
plt.savefig("figures/all_old_v_new_keccak_rv64im_native_asm13.png")


# ===== Keygen, Encap, Decap Accumulator + Windowed Improvement ===== #

bar_width = 0.3
fig, ax = plt.subplots(figsize=(9, 6))

br = np.arange(len(OLEVELS))

br1 = [x - 1*bar_width for x in br]
br2 = [x + 1*bar_width for x in br] 


asm13_keygens_delta = compute_percentage(asm13_keygens_normal, asm13_keygens_rv64im)
asm13_encaps_delta = compute_percentage(asm13_encaps_normal, asm13_encaps_rv64im)
asm13_decaps_delta = compute_percentage(asm13_decaps_normal, asm13_decaps_rv64im)

    
ax.bar(br1, asm13_keygens_delta,  color='forestgreen',    width=bar_width, label="Keygen")
ax.bar(br, asm13_encaps_delta,    color='limegreen',    width=bar_width, label="Encaps")
ax.bar(br2, asm13_decaps_delta,   color='lightgreen',    width=bar_width, label="Decaps")


for i, (key, enc, dec) in enumerate(zip(asm13_keygens_delta, asm13_encaps_delta, asm13_decaps_delta)):
    ax.text(br1[i], key - 0.75, str(round(key, 1)) + "%", ha='center', va='top', fontsize=7.5)
    ax.text(br[i], enc - 0.75, str(round(enc, 1)) + "%", ha='center', va='top', fontsize=7.5)
    ax.text(br2[i], dec - 0.75, str(round(dec, 1)) + "%", ha='center', va='top', fontsize=7.5)


plt.title("Improvement Accumulator + Windowed implementations with optimized Keccak over old Keccak")
plt.xlabel("Optimization levels")
plt.ylabel("Change in runtime (%)")
plt.xticks(br, OLEVELS)
plt.ylim(-60,0)
plt.legend()


plt.savefig("figures/all_old_v_new_keccak_rv64im_native_asm13_improvement.png")



# ===== Keygen, Encap, Decap Pair-loaded + Windowed ===== #

bar_width = 0.3
fig, axes = plt.subplots(1, 3, figsize=(13, 4))

br = np.arange(len(OLEVELS))

br1 = [x - 0.5*bar_width for x in br]
br2 = [x + 0.5*bar_width for x in br]

capsize=3

steps = [
    ("Keygen", asm23_keygens_normal, asm23_keygens_sd_normal, asm23_keygens_rv64im, asm23_keygens_sd_rv64im),
    ("Encaps", asm23_encaps_normal, asm23_encaps_sd_normal, asm23_encaps_rv64im, asm23_encaps_sd_rv64im),
    ("Decaps", asm23_decaps_normal, asm23_decaps_sd_normal, asm23_decaps_rv64im, asm23_decaps_sd_rv64im),
]


for ax, (title, asm23_norm, asm23_sd_norm, asm23_rv, asm23_sd_rv) in zip(axes, steps):
    ax.bar(br1, asm23_norm,    yerr=asm23_sd_norm,    color='royalblue',        width=bar_width, label="Pair-loaded + Windowed",                    capsize=capsize)
    ax.bar(br2, asm23_rv,      yerr=asm23_sd_rv,      color='cornflowerblue',   width=bar_width, label="Pair-loaded + Windowed Improved Keccak",    capsize=capsize)

    ax.set_title(title)
    ax.set_xlabel("Optimization levels")
    ax.set_ylabel("Time in milliseconds" if title == "Keygen" else "")
    ax.set_xticks(br, OLEVELS)
    ax.legend(fontsize=7)
    ax.set_ylim(0, 15)



fig.suptitle("Accumulator + Windowed implementations standard and optimized Keccak, 100 runs each under QEMU\n error bars = 1 std dev")
fig.tight_layout()
plt.savefig("figures/all_old_v_new_keccak_rv64im_native_asm23.png")


# ===== Keygen, Encap, Decap Pair-loaded + Windowed Improvement ===== #

bar_width = 0.3
fig, ax = plt.subplots(figsize=(9, 6))

br = np.arange(len(OLEVELS))

br1 = [x - 1*bar_width for x in br]
br2 = [x + 1*bar_width for x in br] 


asm23_keygens_delta = compute_percentage(asm23_keygens_normal, asm23_keygens_rv64im)
asm23_encaps_delta = compute_percentage(asm23_encaps_normal, asm23_encaps_rv64im)
asm23_decaps_delta = compute_percentage(asm23_decaps_normal, asm23_decaps_rv64im)

    
ax.bar(br1, asm23_keygens_delta,  color='royalblue',    width=bar_width, label="Keygen")
ax.bar(br, asm23_encaps_delta,    color='cornflowerblue',    width=bar_width, label="Encaps")
ax.bar(br2, asm23_decaps_delta,   color='xkcd:light blue',    width=bar_width, label="Decaps")


for i, (key, enc, dec) in enumerate(zip(asm23_keygens_delta, asm23_encaps_delta, asm23_decaps_delta)):
    ax.text(br1[i], key - 0.75, str(round(key, 1)) + "%", ha='center', va='top', fontsize=7.5)
    ax.text(br[i], enc - 0.75, str(round(enc, 1)) + "%", ha='center', va='top', fontsize=7.5)
    ax.text(br2[i], dec - 0.75, str(round(dec, 1)) + "%", ha='center', va='top', fontsize=7.5)


plt.title("Improvement Pair-loaded + Windowed implementations with optimized Keccak over old Keccak")
plt.xlabel("Optimization levels")
plt.ylabel("Change in runtime (%)")
plt.xticks(br, OLEVELS)
plt.ylim(-60,0)
plt.legend()


plt.savefig("figures/all_old_v_new_keccak_rv64im_native_asm23_improvement.png")