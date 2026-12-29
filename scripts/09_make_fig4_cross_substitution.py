#!/usr/bin/env python3
# 업데이트: 2026-12-29 21:00 KST
"""09_make_fig4_cross_substitution.py — Figure 4 (v1.3.0 supplement): AF3 cross-substitution
controls Edit_C3A (seed 142001) and Uned_A3C (seed 142003) against the v1.2.0 parent conditions
cob378edit / cob378shuf / cob382unedA (5 models each; 10 new models).

Panels:
  A  chain-pair A-RNA ipTM (5 RNA conditions; medians/means labelled)
  B  deaminase-module pLDDT (450-576) and ZN pLDDT — the branch tracks the RNA background, not position 3
  C  ZN geometry: closest ZN-RNA, ZN-substituted nt3, ZN-cob378 position (nt12 edit bg / nt8 uned bg)
  D  PAE minimum A->RNA (summary chain_pair_pae_min) — C-bearing lower than A-bearing in both backgrounds
     (same direction when framed as C-bearing minus A-bearing; corrected wording in v1.4.0)

Reads results/supplement_v1_3_0.json and results/verified_numbers.json (parent rows only);
writes figures/fig4_cross_substitution_controls.{png,pdf}.
No inferential p-values (single seed per condition; pseudo-replicates; 8-nt window overlap).
"""
import os
import json

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
PKG = os.path.dirname(HERE)
SUPP = os.path.join(PKG, "results", "supplement_v1_3_0.json")
MAIN = os.path.join(PKG, "results", "verified_numbers.json")
FIG = os.path.join(PKG, "figures")
os.makedirs(FIG, exist_ok=True)

S = json.load(open(SUPP))
M = json.load(open(MAIN))
NEW = {c: [r for r in S["models"] if r["condition"] == c] for c in ("edit_c3a", "uned_a3c")}
PAR = {c: [r for r in M["models"] if r["condition"] == c] for c in ("cob378edit", "cob378shuf", "cob382uneda")}

ORDER = ["cob378edit", "edit_c3a", "cob378shuf", "cob382uneda", "uned_a3c"]
COL = {"cob378edit": "#1F5F8B", "edit_c3a": "#6FA3CC", "cob378shuf": "#E3A055",
       "cob382uneda": "#B04A32", "uned_a3c": "#D98B72"}
LAB = {"cob378edit": "cob378edit\ncob 367-378 C3\n(seed 142001)",
       "edit_c3a": "Edit_C3A\ncob 367-378 A3\n(seed 142001)",
       "cob378shuf": "cob378shuf\nshuffle\n(seed 142002)",
       "cob382uneda": "cob382unedA\ncob 371-382 A3\n(seed 142003)",
       "uned_a3c": "Uned_A3C\ncob 371-382 C3\n(seed 142003)"}


def rows(cond):
    return PAR[cond] if cond in PAR else NEW[cond]


def arr(cond, fn):
    return np.array([fn(r) for r in rows(cond)], dtype=float)


def jitter(n, seed):
    return np.random.default_rng(seed).uniform(-0.11, 0.11, n)


def dot_panel(ax, vals_by_cond, ylabel, title, ylim, fmt="{:.2f}", med_line=True, note=None):
    for i, cond in enumerate(ORDER):
        v = vals_by_cond[cond]
        x = i + jitter(len(v), 900 + i)
        ax.scatter(x, v, s=46, color=COL[cond], edgecolors="white", linewidths=0.8, zorder=4)
        if med_line:
            ax.plot([i - 0.22, i + 0.22], [np.median(v)] * 2, color=COL[cond], lw=2.6, zorder=5)
        ax.text(i, ylim[1] - 0.035 * (ylim[1] - ylim[0]),
                f"{fmt.format(v.min())}–{fmt.format(v.max())}", ha="center", va="top", fontsize=5.9, color="#222222")
    ax.set_xticks(range(len(ORDER)))
    ax.set_xticklabels([LAB[c] for c in ORDER], fontsize=5.5)
    ax.set_ylabel(ylabel, fontsize=7.8)
    ax.set_title(title, loc="left", fontweight="bold", fontsize=9.0)
    ax.set_ylim(*ylim)
    ax.set_xlim(-0.55, len(ORDER) - 0.45)
    ax.grid(axis="y", alpha=0.16)
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    if note:
        ax.text(0.015, 0.045, note, transform=ax.transAxes, fontsize=5.8, va="bottom", color="#33465C",
                bbox=dict(boxstyle="round,pad=0.28", fc="#F7F9FC", ec="#CBD3DD", lw=0.6))


# ------------------------------------------------------------------ data
iptm = {}
paemin = {}
icode = {}
plddt_deam = {}
plddt_zn = {}
plddt_rna = {}
for cond in ORDER:
    if cond in PAR:
        iptm[cond] = arr(cond, lambda r: r["pair_iptm_A_RNA"])
        paemin[cond] = arr(cond, lambda r: r["pae_min_A_to_RNA_summary_crosscheck"])
        plddt_deam[cond] = arr(cond, lambda r: r["plddt_deam_module"])
        plddt_zn[cond] = arr(cond, lambda r: r["plddt_zn"])
        plddt_rna[cond] = arr(cond, lambda r: r["plddt_rna"])
    else:
        iptm[cond] = arr(cond, lambda r: r["pair_iptm_A_RNA"])
        paemin[cond] = arr(cond, lambda r: r["pae_min_A_to_RNA"])
        plddt_deam[cond] = arr(cond, lambda r: r["plddt_deam_module"])
        plddt_zn[cond] = arr(cond, lambda r: r["plddt_zn"])
        plddt_rna[cond] = arr(cond, lambda r: r["plddt_rna"])

fig = plt.figure(figsize=(13.4, 9.2))
gs = fig.add_gridspec(2, 2, hspace=0.44, wspace=0.23, left=0.065, right=0.985, top=0.915, bottom=0.115)

# ---------- A: A-RNA ipTM ----------
ax = fig.add_subplot(gs[0, 0])
dot_panel(ax, iptm, "chain-pair ipTM (A–RNA)", "A  A–RNA interface ipTM — same-background substitutions",
          (0.50, 0.86), "{:.2f}",
          note="medians  Edit: 0.760 (mean 0.770) -> Edit_C3A 0.670\nUned: 0.710 -> Uned_A3C 0.730; shuf 0.730\n"
               "no inferential p-values (pseudo-replicates; 8-nt overlap)")

# ---------- B: deaminase module and ZN pLDDT ----------
ax = fig.add_subplot(gs[0, 1])
for i, cond in enumerate(ORDER):
    dv = plddt_deam[cond]
    zv = plddt_zn[cond]
    xd = i - 0.12 + jitter(len(dv), 700 + i)
    xz = i + 0.12 + jitter(len(zv), 760 + i)
    ax.scatter(xd, dv, s=42, color=COL[cond], edgecolors="white", linewidths=0.7, zorder=4)
    ax.plot([i - 0.30, i + 0.02], [np.median(dv)] * 2, color=COL[cond], lw=2.4, zorder=5)
    ax.scatter(xz, zv, s=44, facecolors="white", edgecolors=COL[cond], linewidths=1.4, marker="s", zorder=4)
    ax.plot([i + 0.02, i + 0.30], [np.median(zv)] * 2, color=COL[cond], lw=1.4, ls="--", zorder=5)
    ax.text(i, 97.5, f"deam {np.median(dv):.1f} · ZN {np.median(zv):.1f}", ha="center", va="top", fontsize=5.6, color="#222222")
ax.axhline(65.14, color="#888888", ls=":", lw=0.9)
ax.text(4.42, 65.8, "apo deam 65.1", ha="right", va="bottom", fontsize=5.6, color="#666666")
ax.set_xticks(range(len(ORDER)))
ax.set_xticklabels([LAB[c] for c in ORDER], fontsize=5.5)
ax.set_ylabel("pLDDT (filled = deaminase module 450–576; open = ZN ion)", fontsize=7.2)
ax.set_title("B  Deaminase/ZN confidence tracks RNA background, not position 3",
             loc="left", fontweight="bold", fontsize=8.4)
ax.set_ylim(35, 100)
ax.set_xlim(-0.55, len(ORDER) - 0.45)
ax.grid(axis="y", alpha=0.16)
for s in ("top", "right"):
    ax.spines[s].set_visible(False)
ax.text(0.015, 0.035,
        "Edit background: C3 79.6 vs A3 83.3 (both high)\nUned background: A3 43.5 vs C3 54.9 (both low)\n"
        "=> no consistent C3/A3 effect; background (and paired seed) differs",
        transform=ax.transAxes, fontsize=5.9, va="bottom", color="#33465C",
        bbox=dict(boxstyle="round,pad=0.28", fc="#F7F9FC", ec="#CBD3DD", lw=0.6))

# ---------- C: ZN geometry ----------
ax = fig.add_subplot(gs[1, 0])
for i, cond in enumerate(ORDER):
    rr = rows(cond)
    if cond in PAR:
        pm = S["zn_nearest_nucleotide"]["parent"][cond]["per_model"]
        zn_min = np.array([p["zn_rna_min"] for p in pm])
        nt3_vals = np.array([p["zn_nt3"] for p in pm])
        cob378_vals = np.array([p["zn_nt8"] if cond == "cob382uneda" else p["zn_nt12"] for p in pm])
        nearest = [p["nearest_nt"] for p in pm]
    else:
        zn_min = np.array([r["zn"]["zn_rna_min"] for r in rr])
        nt3_vals = np.array([r["zn"]["zn_nt3"] for r in rr])
        cob378_vals = np.array([r["zn"]["zn_nt8"] if cond == "uned_a3c" else r["zn"]["zn_nt12"] for r in rr])
        nearest = [r["zn"]["nearest_nt"] for r in rr]
    x = i + jitter(5, 500 + i)
    ax.scatter(x, zn_min, s=46, color=COL[cond], edgecolors="white", linewidths=0.8, zorder=5,
               label="ZN→closest RNA atom" if i == 0 else None)
    ax.plot([i - 0.24, i + 0.24], [np.median(zn_min)] * 2, color=COL[cond], lw=2.4, zorder=6)
    lab = f"{zn_min.min():.1f}–{zn_min.max():.1f} Å\n" + ",".join(f"nt{n}" for n in sorted(set(nearest)))
    ax.text(i, zn_min.max() + 2.2, lab, ha="center", va="bottom", fontsize=5.5)
    ax.scatter(i + jitter(5, 550 + i), nt3_vals, s=30, facecolors="white", edgecolors=COL[cond],
               linewidths=1.0, marker="^", zorder=4)
    ax.scatter(i + jitter(5, 580 + i), cob378_vals, s=26, color="#666666", marker="x", zorder=4)
ax.scatter([], [], s=30, facecolors="white", edgecolors="#444444", marker="^", label="ZN→substituted position-3 nt (C3/A3)")
ax.scatter([], [], s=26, color="#666666", marker="x", label="ZN→cob 378 (nt12 edit bg / nt8 uned bg)")
ax.set_xticks(range(len(ORDER)))
ax.set_xticklabels([LAB[c] for c in ORDER], fontsize=5.5)
ax.set_ylabel("ZN ion distance (Å)", fontsize=7.8)
ax.set_title("C  ZN geometry — closest is 3′-terminal nt11–12(A), not substituted nt3(C)",
             loc="left", fontweight="bold", fontsize=8.4)
ax.set_ylim(0, 92)
ax.set_xlim(-0.55, len(ORDER) - 0.45)
ax.grid(axis="y", alpha=0.16)
for s in ("top", "right"):
    ax.spines[s].set_visible(False)
ax.legend(fontsize=5.4, frameon=False, loc="upper left", bbox_to_anchor=(0.0, 0.985), handletextpad=0.4)
ax.text(0.985, 0.965,
        "Uned_A3C: closest nt11(A) 2/5, nt12(A) 3/5; nt3(C) 0/5 (36.2–41.5 Å)\n"
        "Zn–RNA 21.05 vs Edit_C3A 48.36 Å = background+seed, NOT A3C\n"
        "vs Uned parent 10.96 Å: A3C is +10.09 Å FARTHER",
        transform=ax.transAxes, fontsize=5.5, va="top", ha="right", color="#7A2F1C",
        bbox=dict(boxstyle="round,pad=0.30", fc="#FBEFE8", ec="#B04A32", lw=0.7))

# ---------- D: PAE minimum A->RNA (summary) ----------
ax = fig.add_subplot(gs[1, 1])
dot_panel(ax, paemin, "PAE minimum A→RNA (Å; summary, lower = better)",
          "D  PAE minimum A→RNA — C-bearing lower than A-bearing in both backgrounds",
          (2.5, 8.0), "{:.2f}", note=None)

fig.suptitle("AF3 #142 v1.3.0 supplement — cross-substitution Edit_C3A / Uned_A3C (10 new + 20 main models, template-free)",
             fontsize=9.2, fontweight="bold", y=0.978)
fig.text(0.5, 0.030,
         "v1.3.0 AF3 supplement: 2 conditions × 5 models = 10 new models (template-free; A = protein 576 aa, B = ZN, C = 12-nt RNA; has_clash = 0.0 10/10, yet 10/10 protein–RNA pairs < 2.0 Å).\n"
         "Each condition: ONE seed (142001 edit background; 142003 uned background); 5 diffusion samples = pseudo-replicates; windows overlap 8 nt (cob 371–378); background confounded with seed. NO inferential p-values.\n"
         "Source: results/supplement_v1_3_0.json + results/verified_numbers.json (parent rows). PAE min medians (summary): Edit 3.54→5.38 Å (worse); Uned 4.46→3.38 Å (better).\nParent E: nt3 71.5–75.7 Å; parent U: nt3 32.3–39.5, nt8 20.9–30.4 Å; Edit_C3A nt3(A) 71.6–76.7 Å; cob378 = nt12 (edit bg) / nt8 (uned bg).",
         ha="center", va="center", fontsize=5.5, color="#555555", linespacing=1.35)

out = os.path.join(FIG, "fig4_cross_substitution_controls")
fig.savefig(out + ".png", dpi=300)
fig.savefig(out + ".pdf")
print("wrote", out + ".png / .pdf")
