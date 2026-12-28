#!/usr/bin/env python3
# 업데이트: 2026-12-28 23:20 KST
"""03_make_fig2_rna_interface.py — Figure 2: RNA interface and PAE for the three RNA jobs
(cob378edit vs cob378shuf vs cob382unedA; 3 conditions x 5 models = 15 RNA models).

Panels: (A) chain-pair A–RNA ipTM, (B) PAE A→RNA minimum (Å), (C) PAE A→RNA median (Å),
(D) RNA pLDDT (all atoms of chain C, 12 nt). Reads results/verified_numbers.json;
writes figures/fig2_rna_interface_and_pae.{png,pdf}.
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
CMP = D["comparisons"]
ORDER = ["cob378edit", "cob378shuf", "cob382uneda"]
COL = {"cob378edit": "#1F5F8B", "cob378shuf": "#E3A055", "cob382uneda": "#B04A32"}
LAB = {"cob378edit": "cob378edit\nRNA AUCUUUAUUAUA\n(edited A at 378, C=1)",
       "cob378shuf": "cob378shuf\nUUUUAUUAUCAA\n(composition shuffle, C=1)",
       "cob382uneda": "cob382unedA\nUUAUUAUAUUAA\n(unedited A at 382, C=0)"}


def vals(cond, key):
    return np.array([r[key] for r in ROWS if r["condition"] == cond], dtype=float)


def jitter(n, seed):
    return np.random.default_rng(seed).uniform(-0.13, 0.13, n)


def panel(ax, key, ylabel, title, ylim, fmt="{:.2f}", higher_is_better=True, extra=None):
    for i, cond in enumerate(ORDER):
        v = vals(cond, key)
        x = i + jitter(len(v), 200 + i)
        ax.scatter(x, v, s=48, color=COL[cond], edgecolors="white", linewidths=0.8, zorder=4)
        ax.plot([i - 0.20, i + 0.20], [v.mean()] * 2, color=COL[cond], lw=2.8, zorder=5)
        top = v.max() + 0.024 * (ylim[1] - ylim[0]) if higher_is_better else v.min() - 0.024 * (ylim[1] - ylim[0])
        va = "bottom" if higher_is_better else "top"
        ax.text(i, top, f"{fmt.format(v.min())}–{fmt.format(v.max())}", ha="center", va=va,
                fontsize=6.8, color="#222222")
    ax.set_xticks(range(len(ORDER)))
    ax.set_xticklabels([LAB[c] for c in ORDER], fontsize=5.8)
    ax.set_ylabel(ylabel, fontsize=8.0)
    ax.set_title(title, loc="left", fontweight="bold", fontsize=9.2)
    ax.set_ylim(*ylim)
    ax.set_xlim(-0.50, 2.55)
    ax.grid(axis="y", alpha=0.16)
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    if extra:
        ax.text(0.02, 0.955, extra, transform=ax.transAxes, fontsize=6.2, va="top", color="#33465C")


fig, axes = plt.subplots(2, 2, figsize=(12.6, 8.4))

# ---- A: chain-pair A-RNA ipTM
ax = axes[0, 0]
c = CMP["edit_vs_shuf"]
panel(ax, "pair_iptm_A_RNA", "chain-pair ipTM (A–RNA)", "A  A–RNA interface ipTM — edit vs shuffle",
      (0.60, 0.86), "{:.2f}",
      extra="edit > shuf 23/25 cross-pairs; ranges overlap at 0.74 (no complete separation)\nedit–unedA 23/25, shuf–unedA 15/25")
ax.axhline(0.6, color="#888888", ls=":", lw=1.0)
ax.text(2.02, 0.603, "ipTM 0.6 guide", fontsize=5.9, color="#666666")

# ---- B: PAE A->RNA minimum
ax = axes[0, 1]
panel(ax, "pae_min_A_to_RNA", "PAE minimum A→RNA (Å, lower = better)",
      "B  PAE minimum protein→RNA (Å)", (2.0, 6.2), "{:.1f}", higher_is_better=False,
      extra="edit < shuf 25/25 (3.0–3.8 vs 4.3–4.6 Å; complete separation, p = 1/252)")
ax.axhline(5.0, color="#888888", ls=":", lw=1.0)
ax.text(2.02, 5.08, "5 Å guide", fontsize=5.9, color="#666666")

# ---- C: PAE A->RNA median
ax = axes[1, 0]
panel(ax, "pae_median_A_to_RNA", "PAE median A→RNA (Å, lower = better)",
      "C  PAE median protein→RNA (Å)", (9.0, 16.8), "{:.1f}", higher_is_better=False,
      extra="edit < shuf 25/25 (10.6–12.1 vs 13.3–14.1 Å; complete separation)")
ax.axhline(15.0, color="#888888", ls=":", lw=1.0)
ax.text(2.02, 15.12, "15 Å guide", fontsize=5.9, color="#666666")

# ---- D: RNA pLDDT
ax = axes[1, 1]
panel(ax, "plddt_rna", "RNA pLDDT (all atoms, chain C, 12 nt)", "D  RNA pLDDT (0–100)",
      (50, 80), "{:.1f}",
      extra="edit > shuf 25/25 (63.1–72.4 vs 57.9–60.2; complete separation)\nedit > unedA 24/25 (unedA 55.2–64.1; ranges overlap slightly)")

fig.suptitle("AF3 #142 — RNA interface and PAE: cob378edit vs cob378shuf vs cob382unedA (3 conditions × 5 models = 15 RNA models, template-free)",
             fontsize=10.2, fontweight="bold", y=0.985)
fig.text(0.5, 0.020,
         "Edited-A RNA (AUCUUUAUUAUA; cob 367–378), composition-matched shuffle (UUUUAUUAUCAA; A4/U7/C1) and unedited-A RNA (UUAUUAUAUUAA;\n"
         "cob 371–382 with A382 unedited) are hypothesis / control RNAs (target status not validated), not proven targets. Chains verified per model: A = GEMP01013975 576 aa, B = ZN, C = 12 nt RNA.\n"
         "5 models per condition share one seed (142001–142003): pseudo-replicates. Source: results/verified_numbers.json (comparisons).",
         ha="center", va="center", fontsize=5.9, color="#555555", linespacing=1.35)
fig.tight_layout(rect=[0, 0.075, 1, 0.955])
out = os.path.join(FIG, "fig2_rna_interface_and_pae")
fig.savefig(out + ".png", dpi=300)
fig.savefig(out + ".pdf")
print("wrote", out + ".png / .pdf")
