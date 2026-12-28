#!/usr/bin/env python3
# 업데이트: 2026-12-28 23:20 KST
"""04_make_fig3_zn_clash.py — Figure 3: ZN→RNA closest distance (with the low-confidence-deaminase warning)
and the has_clash = 0.0 vs recomputed heavy-atom overlap audit (15/15 RNA models; 20 models total).

Reads results/verified_numbers.json; writes figures/fig3_zn_distance_and_clash_audit.{png,pdf}.
"""
import os
import json

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
PKG = os.path.dirname(HERE)
DATA = os.path.join(PKG, "results", "verified_numbers.json")
FIG = os.path.join(PKG, "figures")
os.makedirs(FIG, exist_ok=True)

D = json.load(open(DATA))
ROWS = D["models"]
ORDER_RNA = ["cob378edit", "cob378shuf", "cob382uneda"]
COL = {"cob378edit": "#1F5F8B", "cob378shuf": "#E3A055", "cob382uneda": "#B04A32"}
LAB = {"cob378edit": "cob378edit", "cob378shuf": "cob378shuf", "cob382uneda": "cob382unedA"}
CL = D["clash_analysis"]


def jitter(n, seed):
    return np.random.default_rng(seed).uniform(-0.13, 0.13, n)


def rna_rows(cond):
    return [r for r in ROWS if r["condition"] == cond]


fig = plt.figure(figsize=(13.2, 9.0))
gs = fig.add_gridspec(2, 2, hspace=0.36, wspace=0.22, left=0.06, right=0.985, top=0.915, bottom=0.085)

# ---------- A: ZN -> RNA min distance ----------
ax = fig.add_subplot(gs[0, 0])
for i, cond in enumerate(ORDER_RNA):
    v = np.array([r["zn"]["zn_rna_min"] for r in rna_rows(cond)])
    x = i + jitter(len(v), 400 + i)
    ax.scatter(x, v, s=52, color=COL[cond], edgecolors="white", linewidths=0.8, zorder=4)
    ax.plot([i - 0.20, i + 0.20], [v.mean()] * 2, color=COL[cond], lw=2.8, zorder=5)
    ax.text(i, v.max() + 1.2, f"{v.min():.1f}–{v.max():.1f} Å", ha="center", va="bottom", fontsize=6.8)
ax.set_xticks(range(3))
ax.set_xticklabels([LAB[c] for c in ORDER_RNA], fontsize=7.6)
ax.set_ylabel("closest ZN → RNA heavy-atom distance (Å)", fontsize=8.0)
ax.set_title("A  ZN ion → 12-nt RNA closest distance (5 models each)", loc="left", fontweight="bold", fontsize=9.2)
ax.set_ylim(0, 56)
ax.set_xlim(-0.5, 2.55)
ax.grid(axis="y", alpha=0.16)
for s in ("top", "right"):
    ax.spines[s].set_visible(False)
ax.annotate("LOW-CONFIDENCE WARNING — unedA's 5.8–13.6 Å is not active-site reach:\n"
            "the deaminase module has low prediction confidence (pLDDT 41.6–45.3;\n"
            "ZN 49.9–52.2), so the Zn sits near the RNA. In the higher-confidence\n"
            "edit/shuf models the Zn sits 45.6–49.1 / 32.2–39.7 Å from the RNA.",
            xy=(2.0, 8.5), xytext=(0.42, 15.5), fontsize=6.2, color="#7A2F1C",
            bbox=dict(boxstyle="round,pad=0.35", fc="#FBEFE8", ec="#B04A32", lw=0.7),
            arrowprops=dict(arrowstyle="->", color="#B04A32", lw=0.9))
ax.axhline(45.63, color="#1F5F8B", ls=":", lw=0.8)
ax.text(1.05, 1.5, "dotted line = edit minimum (45.6 Å)", fontsize=5.8, color="#1F5F8B")

# ---------- B: has_clash vs recomputed min distance ----------
ax = fig.add_subplot(gs[0, 1])
xs, ys, cols = [], [], []
labels = []
for cond in ORDER_RNA:
    for r in rna_rows(cond):
        xs.append(len(xs))
        ys.append(r["min_prot_rna_dist"])
        cols.append(COL[cond])
        labels.append(f"{r['short']}{r['model']}")
ax.bar(range(len(ys)), ys, color=cols, width=0.72, edgecolor="white")
ax.axhline(2.0, color="#8E4139", ls="--", lw=1.2)
ax.axhline(1.5, color="#8E4139", ls=":", lw=1.0)
ax.text(14.4, 2.04, "2.0 Å threshold", fontsize=6.0, color="#8E4139", ha="right", va="bottom")
ax.text(14.4, 1.30, "1.5 Å", fontsize=6.0, color="#8E4139", ha="right", va="top")
for k, y in enumerate(ys):
    ax.text(k, y + 0.04, f"{y:.2f}", ha="center", va="bottom", fontsize=5.2, rotation=90)
ax.set_xticks(range(len(ys)))
ax.set_xticklabels(labels, fontsize=5.8)
ax.set_ylabel("minimum protein–RNA heavy-atom distance (Å)", fontsize=7.8)
ax.set_title("B  has_clash = 0.0 vs recomputed minimum distance (15/15 RNA models < 2.0 Å)",
             loc="left", fontweight="bold", fontsize=8.9)
ax.set_ylim(0, 2.5)
ax.grid(axis="y", alpha=0.16)
for s in ("top", "right"):
    ax.spines[s].set_visible(False)
ax.text(0.015, 0.955, "every bar is below the 2.0 Å line (black = has_clash flag 0.0 in all); 11/15 < 1.5 Å",
        transform=ax.transAxes, fontsize=6.1, va="top", color="#33465C")

# ---------- C: sub-2 A pair counts ----------
ax = fig.add_subplot(gs[1, 0])
n15, n1520 = [], []
for cond in ORDER_RNA:
    for r in rna_rows(cond):
        n15.append(r["contacts_lt15"])
        n1520.append(r["contacts_lt2"] - r["contacts_lt15"])
idx = np.arange(15)
ax.bar(idx, n15, color="#5C2B22", width=0.72, label="< 1.5 Å")
ax.bar(idx, n1520, bottom=n15, color="#D99A86", width=0.72, label="1.5–2.0 Å")
for k in range(15):
    ax.text(k, n15[k] + n1520[k] + 0.3, str(n15[k] + n1520[k]), ha="center", va="bottom", fontsize=5.8)
ax.set_xticks(idx)
ax.set_xticklabels(labels, fontsize=5.8)
ax.set_ylabel("protein–RNA atom pairs < 2.0 Å (count)", fontsize=7.8)
ax.set_title("C  Recalculated sub-2.0 Å heavy-atom pairs per model (total 151 pairs; 40 pairs < 1.5 Å)",
             loc="left", fontweight="bold", fontsize=8.9)
ax.set_ylim(0, 32)
ax.legend(fontsize=6.4, frameon=False, loc="upper right", ncol=2)
ax.grid(axis="y", alpha=0.16)
for s in ("top", "right"):
    ax.spines[s].set_visible(False)
ax.text(0.015, 0.955,
        "edit 42 pairs (4–18/model) · shuf 38 (3–12) · unedA 71 (3–23);\n"
        "top clash residues: W120 (59), I49 (14), H267 (8), M300 (8), R521 (7)",
        transform=ax.transAxes, fontsize=5.9, va="top", color="#33465C")

# ---------- D: deam pLDDT vs ZN->RNA distance (low-confidence deaminase) ----------
ax = fig.add_subplot(gs[1, 1])
for cond in ORDER_RNA:
    rr = rna_rows(cond)
    x = np.array([r["zn"]["zn_rna_min"] for r in rr])
    y = np.array([r["plddt_deam_module"] for r in rr])
    ax.scatter(x, y, s=56, color=COL[cond], edgecolors="white", linewidths=0.8, label=LAB[cond], zorder=4)
ax.set_xlabel("closest ZN → RNA distance (Å)", fontsize=8.0)
ax.set_ylabel("deaminase module pLDDT (450–576)", fontsize=8.0)
ax.set_title("D  Short ZN–RNA distance occurs only with low-confidence deaminase", loc="left",
             fontweight="bold", fontsize=9.0)
ax.set_xlim(0, 56)
ax.set_ylim(35, 90)
ax.grid(alpha=0.16)
for s in ("top", "right"):
    ax.spines[s].set_visible(False)
ax.legend(fontsize=6.4, frameon=False, loc="lower right")
ax.annotate("unedA: close Zn–RNA (5.8–13.6 Å)\nbut deaminase pLDDT 41.6–45.3",
            xy=(10.0, 43.5), xytext=(20.0, 50.5), fontsize=6.3, color="#7A2F1C",
            bbox=dict(boxstyle="round,pad=0.3", fc="#FBEFE8", ec="#B04A32", lw=0.7),
            arrowprops=dict(arrowstyle="->", color="#B04A32", lw=0.9))
ax.annotate("higher-confidence deaminase (pLDDT 78.6–81.8)\nZn stays 32–49 Å from RNA",
            xy=(44.0, 80.0), xytext=(20.5, 70.5), fontsize=6.3, color="#12364F",
            bbox=dict(boxstyle="round,pad=0.3", fc="#EEF4F9", ec="#1F5F8B", lw=0.7),
            arrowprops=dict(arrowstyle="->", color="#1F5F8B", lw=0.9))

fig.suptitle("AF3 #142 — ZN→RNA distance (low-confidence warning) and has_clash = 0.0 vs heavy-atom overlap audit "
             "(15 RNA models; 20 models total, template-free)", fontsize=9.6, fontweight="bold", y=0.98)
fig.text(0.5, 0.018,
         "has_clash in summary_confidences is 0.0 for all 20 models (20/20), yet every RNA job model (15/15) has protein–RNA heavy-atom pairs < 2.0 Å "
         "(minimum 0.52 Å in edit m0: I49 CD1 – U2 C4). apo_ZN has no RNA and therefore no protein–RNA pairs.\n"
         "Chains verified per model: A = GEMP01013975 576 aa, B = ZN (1 atom), C = 12 nt RNA. One seed per condition (142001–142003); 5 models each are pseudo-replicates. "
         "Source: results/verified_numbers.json (zn_geometry, clash_analysis, models).",
         ha="center", va="center", fontsize=5.9, color="#555555", linespacing=1.35)

out = os.path.join(FIG, "fig3_zn_distance_and_clash_audit")
fig.savefig(out + ".png", dpi=300)
fig.savefig(out + ".pdf")
print("wrote", out + ".png / .pdf")
