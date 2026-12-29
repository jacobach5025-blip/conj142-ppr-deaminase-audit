#!/usr/bin/env python3
# 업데이트: 2026-12-29 21:00 KST
"""11_make_fig5_two_seed.py — Figure 5 (v1.4.0 supplement): second independent seed
replication (seed 142001) of the uned-background pair Uned_orig / Uned_A3C, and the
C-bearing vs A-bearing interface-confidence direction across the 3 same-background
comparisons.

Panels:
  A  C-bearing (filled) vs A-bearing (open) A-RNA ipTM (3 paired comparisons: Edit 142001,
     Uned 142001, Uned 142003)
  B  C-bearing vs A-bearing PAE minimum A->RNA (summary) for the same 3 comparisons (lower = better)
  C  Seed replication of A-RNA ipTM: seed 142003 vs seed 142001 for Uned_orig and Uned_A3C
  D  ZN-RNA distance: seed-to-seed variation (31.28 / 19.36 A) vs substitution shift (-1.83 / +10.09 A)
  E  Deaminase-module pLDDT: seed effect (43.54 -> 75.82; 54.90 -> 75.94) dominates; seed-142001 uned
     conditions are no longer low-confidence
  F  Local overlaps <2.0 A in the 10 new seed-142001 models (has_clash = 0.0 10/10; 121 pairs; min 0.16 A)

Reads results/supplement_v1_4_0.json + results/supplement_v1_3_0.json + results/verified_numbers.json;
writes figures/fig5_v140_two_seed_c_vs_a.{png,pdf}.
No inferential p-values (single seed per condition; 5 diffusion samples = pseudo-replicates).
"""
import os
import json

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
PKG = os.path.dirname(HERE)
RES = os.path.join(PKG, "results")
FIG = os.path.join(PKG, "figures")
os.makedirs(FIG, exist_ok=True)

S4 = json.load(open(os.path.join(RES, "supplement_v1_4_0.json")))
S3 = json.load(open(os.path.join(RES, "supplement_v1_3_0.json")))
VN = json.load(open(os.path.join(RES, "verified_numbers.json")))
N4 = {c: [r for r in S4["models"] if r["condition"] == c] for c in ("uned_orig_142001", "uned_a3c_142001")}
S3B = {c: [r for r in S3["models"] if r["condition"] == c] for c in ("edit_c3a", "uned_a3c")}
VNB = {c: [r for r in VN["models"] if r["condition"] == c] for c in ("cob378edit", "cob382uneda")}

C_BLUE = "#1F5F8B"
C_TERRA = "#B04A32"
C_GREEN = "#2B6654"
C_GOLD = "#B8862B"


def arr(rows, key):
    return np.array([float(r[key]) for r in rows], dtype=float)


def jitter(n, seed, amp=0.10):
    return np.random.default_rng(seed).uniform(-amp, amp, n)


def group_dots(ax, x, vals, color, open_marker=False, jseed=0, size=42, marker="o"):
    xx = x + jitter(len(vals), jseed)
    if open_marker:
        ax.scatter(xx, vals, s=size, facecolors="white", edgecolors=color, linewidths=1.4, zorder=4, marker=marker)
    else:
        ax.scatter(xx, vals, s=size, color=color, edgecolors="white", linewidths=0.8, zorder=4, marker=marker)
    ax.plot([x - 0.24, x + 0.24], [np.median(vals)] * 2, color=color, lw=2.5, zorder=5)


def style_axis(ax):
    ax.grid(axis="y", alpha=0.16)
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)


# ---------- data for A/B (C-bearing vs A-bearing, 3 comparisons)
pairs = [
    dict(label="Edit 142001\n(cob 367-378)", c=arr(VNB["cob378edit"], "pair_iptm_A_RNA"),
         a=arr(S3B["edit_c3a"], "pair_iptm_A_RNA"),
         c_pae=arr(VNB["cob378edit"], "pae_min_A_to_RNA_summary_crosscheck"),
         a_pae=arr(S3B["edit_c3a"], "pae_min_A_to_RNA")),
    dict(label="Uned 142001\n(cob 371-382)", c=arr(N4["uned_a3c_142001"], "pair_iptm_A_RNA"),
         a=arr(N4["uned_orig_142001"], "pair_iptm_A_RNA"),
         c_pae=arr(N4["uned_a3c_142001"], "pae_min_A_to_RNA"),
         a_pae=arr(N4["uned_orig_142001"], "pae_min_A_to_RNA")),
    dict(label="Uned 142003\n(cob 371-382)", c=arr(S3B["uned_a3c"], "pair_iptm_A_RNA"),
         a=arr(VNB["cob382uneda"], "pair_iptm_A_RNA"),
         c_pae=arr(S3B["uned_a3c"], "pae_min_A_to_RNA"),
         a_pae=arr(VNB["cob382uneda"], "pae_min_A_to_RNA_summary_crosscheck")),
]


def cross_count(cv, av, lower=False):
    return int(sum(1 for x in cv for y in av if (x < y if lower else x > y)))


fig = plt.figure(figsize=(14.8, 9.6))
gs = fig.add_gridspec(2, 3, hspace=0.58, wspace=0.30, left=0.058, right=0.988, top=0.895, bottom=0.135)

# ================= A: C vs A ipTM =================
ax = fig.add_subplot(gs[0, 0])
for i, p in enumerate(pairs):
    xc, xa = i * 2.0 + 0.28, i * 2.0 + 0.72
    group_dots(ax, xc, p["c"], C_BLUE, False, 100 + i)
    group_dots(ax, xa, p["a"], C_TERRA, True, 200 + i)
    d = round(float(np.median(p["c"]) - np.median(p["a"])), 3)
    cc = cross_count(p["c"], p["a"])
    ax.text(i * 2.0 + 0.5, 0.865, f"Δmed {d:+.3f}\nC>A {cc}/25", ha="center", va="top", fontsize=6.4, color="#222222")
ax.set_xticks([0.5, 2.5, 4.5])
ax.set_xticklabels([p["label"] for p in pairs], fontsize=6.4)
ax.tick_params(axis="x", length=0, pad=3)
ax.set_xlim(0.0, 5.7)
ax.set_ylim(0.50, 0.89)
ax.set_ylabel("chain-pair ipTM (A–RNA)", fontsize=8.0)
ax.set_title("A  C-bearing (●) vs A-bearing (○): A–RNA ipTM", loc="left", fontweight="bold", fontsize=8.8)
style_axis(ax)

# ================= B: C vs A PAE min =================
ax = fig.add_subplot(gs[0, 1])
for i, p in enumerate(pairs):
    xc, xa = i * 2.0 + 0.28, i * 2.0 + 0.72
    group_dots(ax, xc, p["c_pae"], C_BLUE, False, 300 + i)
    group_dots(ax, xa, p["a_pae"], C_TERRA, True, 400 + i)
    d = round(float(np.median(p["c_pae"]) - np.median(p["a_pae"])), 2)
    cc = cross_count(p["c_pae"], p["a_pae"], lower=True)
    ax.text(i * 2.0 + 0.5, 7.48, f"Δmed {d:+.2f} Å\nC<A {cc}/25", ha="center", va="top", fontsize=6.4, color="#222222")
ax.set_xticks([0.5, 2.5, 4.5])
ax.set_xticklabels([p["label"] for p in pairs], fontsize=6.4)
ax.tick_params(axis="x", length=0, pad=3)
ax.set_xlim(0.0, 5.7)
ax.set_ylim(2.0, 7.8)
ax.set_ylabel("PAE minimum A→RNA (Å, summary; lower = better)", fontsize=7.6)
ax.set_title("B  C-bearing (●) vs A-bearing (○): PAE minimum", loc="left", fontweight="bold", fontsize=8.8)
style_axis(ax)

# ================= C: seed replication ipTM =================
ax = fig.add_subplot(gs[0, 2])
seedsets = [
    dict(label="Uned_orig\nUUAUUAUAUUAA (A3)\nseed 142003  |  seed 142001",
         a3=arr(VNB["cob382uneda"], "pair_iptm_A_RNA"),
         a1=arr(N4["uned_orig_142001"], "pair_iptm_A_RNA")),
    dict(label="Uned_A3C\nUUCUUAUAUUAA (C3)\nseed 142003  |  seed 142001",
         a3=arr(S3B["uned_a3c"], "pair_iptm_A_RNA"),
         a1=arr(N4["uned_a3c_142001"], "pair_iptm_A_RNA")),
]
for i, p in enumerate(seedsets):
    x3, x1 = i * 2.0 + 0.30, i * 2.0 + 0.70
    group_dots(ax, x3, p["a3"], C_TERRA, False, 500 + i)
    group_dots(ax, x1, p["a1"], C_BLUE, False, 600 + i)
    d = round(float(np.median(p["a1"]) - np.median(p["a3"])), 3)
    ax.text(i * 2.0 + 0.5, 0.855, f"Δmed {d:+.3f}", ha="center", va="top", fontsize=6.4, color="#222222")
ax.set_xticks([0.5, 2.5])
ax.set_xticklabels([p["label"] for p in seedsets], fontsize=6.0)
ax.tick_params(axis="x", length=0, pad=3)
ax.set_xlim(0.0, 3.7)
ax.set_ylim(0.55, 0.88)
ax.set_ylabel("chain-pair ipTM (A–RNA)", fontsize=8.0)
ax.set_title("C  Seed replication: same RNA, seed 142003 vs 142001", loc="left", fontweight="bold", fontsize=8.8)
style_axis(ax)

# ================= D: ZN-RNA distance seed variation =================
ax = fig.add_subplot(gs[1, 0])
parent_zn = S3["zn_nearest_nucleotide"]["parent"]["cob382uneda"]["per_model"]
znsets = [
    dict(label="Uned_orig\n142003", zn=np.array([r["zn"]["zn_rna_min"] for r in VNB["cob382uneda"]]),
         nt3=np.array([p["zn_nt3"] for p in parent_zn]),
         nt8=np.array([p["zn_nt8"] for p in parent_zn]), color=C_TERRA),
    dict(label="Uned_orig\n142001", zn=np.array([r["zn"]["zn_rna_min"] for r in N4["uned_orig_142001"]]),
         nt3=np.array([r["zn"]["zn_nt3"] for r in N4["uned_orig_142001"]]),
         nt8=np.array([r["zn"]["zn_nt8"] for r in N4["uned_orig_142001"]]), color=C_BLUE),
    dict(label="Uned_A3C\n142003", zn=np.array([r["zn"]["zn_rna_min"] for r in S3B["uned_a3c"]]),
         nt3=np.array([r["zn"]["zn_nt3"] for r in S3B["uned_a3c"]]),
         nt8=np.array([r["zn"]["zn_nt8"] for r in S3B["uned_a3c"]]), color=C_TERRA),
    dict(label="Uned_A3C\n142001", zn=np.array([r["zn"]["zn_rna_min"] for r in N4["uned_a3c_142001"]]),
         nt3=np.array([r["zn"]["zn_nt3"] for r in N4["uned_a3c_142001"]]),
         nt8=np.array([r["zn"]["zn_nt8"] for r in N4["uned_a3c_142001"]]), color=C_BLUE),
]
for i, p in enumerate(znsets):
    group_dots(ax, i, p["zn"], p["color"], False, 700 + i)
    ax.scatter(i + jitter(5, 750 + i), p["nt3"], s=26, facecolors="white", edgecolors=p["color"],
               linewidths=1.0, marker="^", zorder=3)
    ax.scatter(i + jitter(5, 780 + i), p["nt8"], s=22, color="#666666", marker="x", zorder=3)
    ax.text(i, 90.0, f"med {np.median(p['zn']):.2f}\nclosest = nt11–12(A)", ha="center", va="top",
            fontsize=5.7, color="#222222")
ax.set_xticks(range(4))
ax.set_xticklabels([p["label"] for p in znsets], fontsize=6.4)
ax.tick_params(axis="x", length=0, pad=3)
ax.set_ylim(0, 94)
ax.set_ylabel("ZN ion distance (Å)", fontsize=8.0)
ax.set_title("D  ZN→RNA (● closest, △ nt3, × nt8): seed variation ≫ substitution", loc="left",
             fontweight="bold", fontsize=8.2)
style_axis(ax)

# ================= E: deaminase pLDDT seed dependence =================
ax = fig.add_subplot(gs[1, 1])
eds = [
    dict(label="Uned_orig\n142003", v=arr(VNB["cob382uneda"], "plddt_deam_module"), color=C_TERRA),
    dict(label="Uned_orig\n142001", v=arr(N4["uned_orig_142001"], "plddt_deam_module"), color=C_BLUE),
    dict(label="Uned_A3C\n142003", v=arr(S3B["uned_a3c"], "plddt_deam_module"), color=C_TERRA),
    dict(label="Uned_A3C\n142001", v=arr(N4["uned_a3c_142001"], "plddt_deam_module"), color=C_BLUE),
]
for i, p in enumerate(eds):
    group_dots(ax, i, p["v"], p["color"], False, 800 + i)
    ax.text(i, 98.0, f"med {np.median(p['v']):.2f}", ha="center", va="top", fontsize=6.0, color="#222222")
ax.axhline(65.14, color="#888888", ls=":", lw=0.9)
ax.text(3.45, 66.0, "apo deam 65.14", ha="right", va="bottom", fontsize=5.5, color="#666666")
ax.axhline(79.58, color=C_GREEN, ls="--", lw=0.9, alpha=0.8)
ax.text(3.45, 80.4, "edit C3 seed 142001: 79.58", ha="right", va="bottom", fontsize=5.4, color=C_GREEN)
ax.axhline(83.30, color=C_GOLD, ls="--", lw=0.9, alpha=0.8)
ax.text(3.45, 84.1, "edit A3 seed 142001: 83.30", ha="right", va="bottom", fontsize=5.4, color=C_GOLD)
ax.annotate("", xy=(1.0, 76.5), xytext=(0.0, 44.5), arrowprops=dict(arrowstyle="-|>", color="#7A2F1C", lw=1.0))
ax.text(0.52, 58.0, "+32.28", fontsize=6.0, color="#7A2F1C", ha="center")
ax.annotate("", xy=(3.0, 76.5), xytext=(2.0, 55.8), arrowprops=dict(arrowstyle="-|>", color="#7A2F1C", lw=1.0))
ax.text(2.52, 65.0, "+21.04", fontsize=6.0, color="#7A2F1C", ha="center")
ax.set_xticks(range(4))
ax.set_xticklabels([p["label"] for p in eds], fontsize=6.4)
ax.tick_params(axis="x", length=0, pad=3)
ax.set_ylim(35, 101)
ax.set_ylabel("deaminase-module pLDDT (450–576)", fontsize=7.8)
ax.set_title("E  Deaminase pLDDT: seed shift +32.3 / +21.0", loc="left", fontweight="bold", fontsize=8.8)
style_axis(ax)

# ================= F: local overlaps <2.0 A (10 new models) =================
ax = fig.add_subplot(gs[1, 2])
newrows = N4["uned_orig_142001"] + N4["uned_a3c_142001"]
xs = np.arange(len(newrows))
pairs_lt2 = np.array([r["contacts_lt2"] for r in newrows], dtype=float)
colors = [C_TERRA if r["condition"] == "uned_orig_142001" else C_BLUE for r in newrows]
ax.bar(xs, pairs_lt2, width=0.68, color=colors, edgecolor="white", zorder=3, alpha=0.85)
for x, r in zip(xs, newrows):
    ax.text(x, r["contacts_lt2"] + 0.6, f"{r['min_prot_rna_dist']:.2f}", ha="center", va="bottom",
            fontsize=5.5, color="#222222")
ax.set_xticks(xs)
ax.set_xticklabels([f"{'U1' if r['condition'] == 'uned_orig_142001' else 'U1C'}\nm{r['model']}" for r in newrows],
                   fontsize=5.8)
ax.tick_params(axis="x", length=0, pad=2)
ax.set_ylim(0, 42)
ax.set_ylabel("protein–RNA heavy-atom pairs <2.0 Å", fontsize=7.8)
ax.set_title("F  Overlaps <2.0 Å in the 10 new models (has_clash=0.0 10/10)", loc="left",
             fontweight="bold", fontsize=8.2)
style_axis(ax)
ax.text(0.015, 0.985,
        "121 pairs <2.0 Å; 41 <1.5 Å; 8/10 models <1.5 Å; min 0.16 Å (U1 m4 W120 CH2–A3 C6)\n"
        "top residue W120 59 pairs, I229 10, M300 8 · labels = minimum protein–RNA distance (Å)",
        transform=ax.transAxes, fontsize=5.2, va="top", color="#33465C",
        bbox=dict(boxstyle="round,pad=0.24", fc="#F7F9FC", ec="#CBD3DD", lw=0.6))

fig.suptitle("AF3 #142 v1.4.0 supplement — second independent seed replication (seed 142001; 10 new + 30 prior models, template-free)",
             fontsize=9.6, fontweight="bold", y=0.975)
fig.text(0.5, 0.022,
         "v1.4.0 AF3 supplement: 2 conditions × 5 models = 10 new models (seed 142001: Uned_orig UUAUUAUAUUAA; Uned_A3C UUCUUAUAUUAA; template-free; A = protein 576 aa, B = ZN, C = 12-nt RNA).\n"
         "Correction: prior uned-background conditions cob382unedA (v1.2.0) and Uned_A3C (v1.3.0) were BOTH seed 142003 — the new seed-142001 pair is a second independent seed replication of both RNAs.\n"
         "Each condition has ONE seed; 5 diffusion samples = pseudo-replicates. NO inferential p-values anywhere. C vs A: C gain + A loss + local sequence change co-occur; independent causal effect and statistical significance undetermined.\n"
         "ZN→RNA seed variation 31.28 Å (Uned_orig 42.24 vs 10.96) and 19.36 Å (Uned_A3C 40.41 vs 21.05); A3C swap −1.83 Å at seed 142001 vs +10.09 Å at seed 142003; closest nucleotide always nt11–12(A); nt3 and cob378 (nt8) never closest (0/5).\n"
         "Deaminase pLDDT seed shift: Uned_orig 43.54→75.82 (+32.28); Uned_A3C 54.90→75.94 (+21.04). At seed 142001 all four conditions are high (75.8–83.3): the low unedA branch is seed-142003-specific.\n"
         "Source: results/supplement_v1_4_0.json + results/supplement_v1_3_0.json + results/verified_numbers.json.",
         ha="center", va="center", fontsize=5.5, color="#555555", linespacing=1.35)

out = os.path.join(FIG, "fig5_v140_two_seed_c_vs_a")
fig.savefig(out + ".png", dpi=300)
fig.savefig(out + ".pdf")
print("wrote", out + ".png / .pdf")
