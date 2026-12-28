#!/usr/bin/env python3
# 업데이트: 2026-12-28 23:20 KST
"""02_make_fig1_domain_ppr.py — Figure 1: domain architecture and the bidirectional pLDDT branch
relative to apo_ZN (deaminase module, ZN ion, PPR array; 4 conditions x 5 models = 20 models).

  E  cob378edit    GEMP01013975 576 aa + RNA AUCUUUAUUAUA (edited A at cob 378) + ZN   seed 142001
  S  cob378shuf    GEMP01013975 576 aa + RNA UUUUAUUAUCAA (composition shuffle)  + ZN   seed 142002
  U  cob382uneda   GEMP01013975 576 aa + RNA UUAUUAUAUUAA (unedited A at cob 382) + ZN   seed 142003
  A  apo           GEMP01013975 576 aa + ZN only (no RNA)                              seed 142004

Reads results/verified_numbers.json; writes figures/fig1_domain_and_ppr_scores.{png,pdf}.
"""
import os
import json

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import Rectangle

HERE = os.path.dirname(os.path.abspath(__file__))
PKG = os.path.dirname(HERE)
DATA = os.path.join(PKG, "results", "verified_numbers.json")
FIG = os.path.join(PKG, "figures")
os.makedirs(FIG, exist_ok=True)

D = json.load(open(DATA))
ROWS = D["models"]
ORDER = ["cob378edit", "cob378shuf", "cob382uneda", "apo"]
COL = {"cob378edit": "#1F5F8B", "cob378shuf": "#E3A055", "cob382uneda": "#B04A32", "apo": "#8A97A8"}
LAB = {"cob378edit": "cob378edit\n(edited A, C=1)", "cob378shuf": "cob378shuf\n(shuffle, C=1)",
       "cob382uneda": "cob382unedA\n(unedited A, C=0)", "apo": "apo_ZN\n(no RNA)"}


def vals(cond, key):
    out = []
    for r in ROWS:
        if r["condition"] != cond:
            continue
        out.append(r["zn"][key] if key.startswith("zn_") else r[key])
    return np.array(out, dtype=float)


def jitter(n, seed):
    return np.random.default_rng(seed).uniform(-0.13, 0.13, n)


def strip_panel(ax, key, ylabel, title, ylim, fmt="{:.1f}", apo_line=True, annotate_delta=False,
                delta_y=None):
    for i, cond in enumerate(ORDER):
        v = vals(cond, key)
        x = i + jitter(len(v), 100 + i)
        ax.scatter(x, v, s=46, color=COL[cond], edgecolors="white", linewidths=0.8, zorder=4)
        ax.plot([i - 0.20, i + 0.20], [v.mean()] * 2, color=COL[cond], lw=2.7, zorder=5)
        ax.text(i, v.max() + 0.022 * (ylim[1] - ylim[0]), f"{fmt.format(v.min())}–{fmt.format(v.max())}",
                ha="center", va="bottom", fontsize=6.9, color="#222222")
        if annotate_delta and cond != "apo":
            apo = vals("apo", key).mean()
            d = v.mean() - apo
            yy = delta_y if delta_y is not None else (v.min() - 0.05 * (ylim[1] - ylim[0]))
            ax.text(i, yy, f"{d:+.1f} vs apo", ha="center", va="bottom",
                    fontsize=6.9, fontweight="bold",
                    color=("#2B6654" if d > 0 else "#8E4139"))
    if apo_line:
        apo = vals("apo", key)
        ax.axhline(apo.mean(), color="#54657A", ls="--", lw=1.1, zorder=1)
        ax.text(-0.42, apo.mean() + 0.012 * (ylim[1] - ylim[0]), f"apo mean {apo.mean():.1f}",
                fontsize=5.7, color="#54657A", va="bottom", ha="left",
                bbox=dict(boxstyle="round,pad=0.12", fc="white", ec="none", alpha=0.75))
    ax.set_xticks(range(len(ORDER)))
    ax.set_xticklabels([LAB[c] for c in ORDER], fontsize=5.9)
    ax.set_ylabel(ylabel, fontsize=8.0)
    ax.set_title(title, loc="left", fontweight="bold", fontsize=8.9)
    ax.set_ylim(*ylim)
    ax.set_xlim(-0.50, 3.95)
    ax.grid(axis="y", alpha=0.16)
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)


fig = plt.figure(figsize=(13.2, 9.0))
gs = fig.add_gridspec(2, 3, height_ratios=[0.95, 1.25], hspace=0.34, wspace=0.24,
                      left=0.055, right=0.985, top=0.925, bottom=0.095)

# ---------------- A: domain architecture (top row, full width) ----------------
ax = fig.add_subplot(gs[0, :])
ax.set_xlim(0, 600)
ax.set_ylim(-0.30, 2.05)
ax.axis("off")
ax.text(0, 1.90, "A  Domain architecture of GEMP01013975|+2 (576 aa) — PF13041 PPR array + PF14424 deaminase + HAE524…CISC552 Zn motif",
        fontsize=9.6, fontweight="bold", va="top")
ax.add_patch(Rectangle((1, 0.84), 576, 0.16, facecolor="#DCE2E9", edgecolor="#54657A", lw=0.8))
ax.add_patch(Rectangle((50, 0.78), 216, 0.28, facecolor="#C9DCEB", edgecolor="#1F5F8B", lw=1.0))
anchors = [52, 88, 123, 159, 196, 232]
for k, a in enumerate(anchors):
    b = anchors[k + 1] - 1 if k + 1 < len(anchors) else 265
    ax.add_patch(Rectangle((a, 0.78), b - a, 0.28, facecolor="#9FC3DD" if k % 2 == 0 else "#B7D2E6",
                           edgecolor="#1F5F8B", lw=0.7))
    ax.text((a + b) / 2, 0.92, f"R{k+1}", ha="center", va="center", fontsize=6.3, color="#12364F")
ax.text(158, 0.60, "PPR array 50–265 (6 × PF13041 repeats; state-7 anchors 52/88/123/159/196/232)",
        ha="center", va="top", fontsize=6.9, color="#1F5F8B")
ax.add_patch(Rectangle((266, 0.84), 183, 0.16, facecolor="#EEF2F6", edgecolor="#8A97A8", lw=0.7))
ax.text(357, 0.92, "linker 266–449", ha="center", va="center", fontsize=6.6, color="#54657A")
ax.add_patch(Rectangle((450, 0.76), 127, 0.32, facecolor="#F3D9CE", edgecolor="#B04A32", lw=1.2))
ax.text(513, 0.90, "deaminase module 450–576", ha="center", va="center", fontsize=6.7, color="#7A2F1C", fontweight="bold")
ax.add_patch(Rectangle((534, 0.365), 36, 0.20, facecolor="#E3A055", edgecolor="#8A6A2C", lw=0.9))
ax.text(527, 0.465, "PF14424 hit 534–569 · 12.3 bits", ha="right", va="center", fontsize=6.3, color="#5E4515")
ax.plot([527, 534], [0.465, 0.465], color="#8A6A2C", lw=0.6)
ax.plot([552, 552], [0.57, 0.76], color="#8A6A2C", lw=0.7, ls=":")
for pos, nm, colr, dy in [(524, "H524", "#2B6654", 0), (526, "E526", "#2B6654", 0.14),
                           (549, "C549", "#8E4139", 0), (552, "C552", "#8E4139", 0.14)]:
    ax.plot([pos], [1.16], marker="v", ms=6.5, color=colr, zorder=6)
    ax.text(pos, 1.21 + dy, nm, ha="center", va="bottom", fontsize=5.9, color=colr)
ax.plot([524, 552], [1.13, 1.13], color="#2B6654", lw=0.8)
ax.text(452, 1.62, "Zn motif HAE524 … CISC549–552 (H546 not coordinating)", ha="left", va="bottom", fontsize=6.3, color="#2B6654")
for x in [1, 100, 200, 300, 400, 500, 576]:
    ax.plot([x, x], [0.15, 0.24], color="#54657A", lw=0.6)
    ax.text(x, 0.07, str(x), ha="center", va="top", fontsize=5.8, color="#54657A")
ax.text(288, -0.14, "residue (GEMP01013975|+2, 576 aa; ORF from GEMP01 transcriptome, EukProt v3 EP00397)",
        ha="center", va="top", fontsize=6.0, color="#6B7A8C")

# ---------------- B: deaminase module pLDDT ----------------
ax = fig.add_subplot(gs[1, 0])
strip_panel(ax, "plddt_deam_module", "deaminase module pLDDT\n(all-atom mean, residues 450–576)",
            "B  Deaminase module pLDDT", (30, 94), "{:.1f}", apo_line=True, annotate_delta=True, delta_y=30.6)
ax.text(0.02, 0.965, "points = 5 models · bar = mean · bottom labels = mean Δ vs apo_ZN",
        transform=ax.transAxes, fontsize=5.9, color="#33465C", va="top")

# ---------------- C: ZN pLDDT ----------------
ax = fig.add_subplot(gs[1, 1])
strip_panel(ax, "plddt_zn", "ZN ion pLDDT (chain B)",
            "C  ZN ion pLDDT", (40, 98), "{:.1f}", apo_line=True, annotate_delta=True, delta_y=40.8)
ax.text(0.02, 0.965, "same branch as the deaminase module · single ZN ion (chain B)",
        transform=ax.transAxes, fontsize=5.9, color="#33465C", va="top")

# ---------------- D: PPR array pLDDT ----------------
ax = fig.add_subplot(gs[1, 2])
strip_panel(ax, "plddt_ppr_array", "PPR array pLDDT\n(all-atom mean, residues 50–265)",
            "D  PPR array pLDDT", (82.5, 96), "{:.1f}", apo_line=True, annotate_delta=True, delta_y=82.9)
ax.text(0.02, 0.965, "edit > shuffle 5/5 (91.0–91.9 vs 87.9–89.0) · PPR array stays folded",
        transform=ax.transAxes, fontsize=5.9, color="#33465C", va="top")

fig.text(0.5, 0.020,
         "AF3 #142 — 4 conditions × 5 models = 20 models, all useStructureTemplate false (no templates/, 0 _ma_template rows); chains verified per model:\n"
         "A = 576 aa protein, B = ZN (1 atom), C = 12 nt RNA (RNA jobs). One seed per condition (142001–142004): the 5 models are pseudo-replicates.\n"
         "Regions: PPR array 50–265, deaminase module 450–576 (PF14424 534–569). Source: results/verified_numbers.json (ranges_means, delta_vs_apo).",
         ha="center", va="center", fontsize=5.9, color="#555555", linespacing=1.35)

out = os.path.join(FIG, "fig1_domain_and_ppr_scores")
fig.savefig(out + ".png", dpi=300)
fig.savefig(out + ".pdf")
print("wrote", out + ".png / .pdf")
