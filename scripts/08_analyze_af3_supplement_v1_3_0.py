#!/usr/bin/env python3
# 업데이트: 2026-12-29 13:30 KST
"""08_analyze_af3_supplement_v1_3_0.py — v1.3.0 supplement for Claude Conjecture #142.

Recomputes every AF3 metric for the two cross-substitution control jobs
(2 conditions x 5 models = 10 models) directly from the local raw AF3 output:

  tmp/af3_today/142_Edit_C3A/  (job AF3_142_G13975_Edit_C3A_ZN, seed 142001,
                                RNA AUAUUUAUUAUA = cob 367-378 with cob369 C3->A)
  tmp/af3_today/142_Uned_A3C/  (job AF3_142_G13975_Uned_A3C_ZN, seed 142003,
                                RNA UUCUUAUAUUAA = cob 371-382 with cob373 A3->C)

Writes ONLY the supplement files:
  results/supplement_v1_3_0.json
  results/supplement_10model_table.csv

It never writes results/verified_numbers.json (the v1.2.0 20-model analysis); the
SHA-256 of that file is recorded and compared before/after to confirm it is
untouched. Same-background before/after comparisons use the parent conditions
(cob378edit seed 142001; cob382unedA seed 142003) read from verified_numbers.json
and re-verified from the parent raw mmCIF where ZN-nucleotide distances are needed.

NO inferential p-values are produced for the supplement: each condition has one
seed (5 diffusion samples = pseudo-replicates), the two 12-nt RNA windows overlap
by 8 nt (cob 371-378), and background is confounded with seed (142001 vs 142003).

Optional cross-engine block: if the independent Boltz-2 run directory
(default ../../tmp/boltz2_batch7) exists, the medians are recomputed from its
confidence JSON / PDB and checked against the recorded audited reference.
Boltz-2 outputs are NOT redistributed and are NOT part of this AF3 package.

Usage:
  CONJ142_UPDATE_TS="2026-12-29 13:30 KST" python3 scripts/08_analyze_af3_supplement_v1_3_0.py
  (optional: --af3-root, --parent-root, --boltz-root)
"""
import argparse
import csv
import hashlib
import json
import os
from collections import Counter

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
PKG = os.path.dirname(HERE)
WORKSPACE = os.path.dirname(os.path.dirname(PKG))
RESULTS = os.path.join(PKG, "results")
UPDATE_TS = os.environ.get("CONJ142_UPDATE_TS", "2026-12-29 13:30 KST")
VERSION = "1.3.0"

INPUT_FILES = {
    "edit_c3a": "af3_142_G13975_Edit_C3A_ZN.json",
    "uned_a3c": "af3_142_G13975_Uned_A3C_ZN.json",
}
PARENT_INPUT_FILES = {
    "cob378edit": "af3_142_G13975_cob378edit_ZN.json",
    "cob378shuf": "af3_142_G13975_cob378shuf_ZN.json",
    "cob382uneda": "af3_142_G13975_cob382unedA_ZN.json",
    "apo": "af3_142_G13975_apo_ZN.json",
}
_ld = lambda rel: json.load(open(os.path.join(PKG, "inputs", rel)))[0]
_pl = lambda k: _ld(PARENT_INPUT_FILES[k])
PROTEIN = [s for s in _pl("cob378edit")["sequences"] if "proteinChain" in s][0]["proteinChain"]["sequence"]
assert len(PROTEIN) == 576


def _rna_of(job):
    r = [s for s in job["sequences"] if "rnaSequence" in s]
    return r[0]["rnaSequence"]["sequence"] if r else None


NEW = {
    "edit_c3a": dict(
        short="E3A", dir="142_Edit_C3A", stem="fold_af3_142_g13975_edit_c3a_zn",
        seed="142001", job="AF3_142_G13975_Edit_C3A_ZN", rna=_rna_of(_ld(INPUT_FILES["edit_c3a"])),
        input_json=INPUT_FILES["edit_c3a"], parent="cob378edit",
        label="cob 367-378 RNA with cob369 C3->A substitution (AUAUUUAUUAUA) + ZN",
        rna_name="Edit_C3A RNA (12 nt)"),
    "uned_a3c": dict(
        short="U3C", dir="142_Uned_A3C", stem="fold_af3_142_g13975_uned_a3c_zn",
        seed="142003", job="AF3_142_G13975_Uned_A3C_ZN", rna=_rna_of(_ld(INPUT_FILES["uned_a3c"])),
        input_json=INPUT_FILES["uned_a3c"], parent="cob382uneda",
        label="cob 371-382 RNA with cob373 A3->C substitution (UUCUUAUAUUAA) + ZN",
        rna_name="Uned_A3C RNA (12 nt)"),
}
ORDER = ["edit_c3a", "uned_a3c"]
PARENT_RNA = ["cob378edit", "cob378shuf", "cob382uneda"]

# brief reference lists (m0..m4) — asserted below against raw recomputation
BRIEF_EXPECT = {
    "edit_c3a": dict(pair_iptm_A_RNA=[0.74, 0.72, 0.67, 0.59, 0.56],
                     pae_min_A_to_RNA=[4.20, 4.23, 5.38, 6.57, 7.02],
                     pair_iptm_A_ZN=[0.97, 0.97, 0.97, 0.97, 0.97],
                     zn_rna_min=[48.36, 48.95, 49.03, 46.72, 46.08],
                     nearest_nt=[12, 12, 12, 12, 12], has_clash=[0.0] * 5),
    "uned_a3c": dict(pair_iptm_A_RNA=[0.75, 0.75, 0.73, 0.73, 0.72],
                     pae_min_A_to_RNA=[3.38, 3.22, 3.25, 3.83, 3.76],
                     pair_iptm_A_ZN=[0.93, 0.92, 0.92, 0.92, 0.92],
                     zn_rna_min=[21.35, 21.06, 14.07, 21.05, 12.71],
                     nearest_nt=[11, 12, 11, 12, 12], has_clash=[0.0] * 5),
}

AA3 = {"ALA": "A", "ARG": "R", "ASN": "N", "ASP": "D", "CYS": "C", "GLN": "Q", "GLU": "E", "GLY": "G",
       "HIS": "H", "ILE": "I", "LEU": "L", "LYS": "K", "MET": "M", "PHE": "F", "PRO": "P", "SER": "S",
       "THR": "T", "TRP": "W", "TYR": "Y", "VAL": "V"}
NT1 = {"A": "A", "C": "C", "G": "G", "U": "U"}


def load_cif(path):
    lines = open(path).read().splitlines()
    i0 = lines.index("_atom_site.group_PDB")
    cols = []
    j = i0
    while lines[j].startswith("_atom_site."):
        cols.append(lines[j].strip())
        j += 1
    atoms = []
    for l in lines[j:]:
        if l.startswith("#"):
            break
        f = l.split()
        if len(f) < len(cols):
            continue
        d = dict(zip(cols, f))
        g = lambda k: d[k].strip('"')
        atoms.append(dict(rec=d["_atom_site.group_PDB"], el=d["_atom_site.type_symbol"],
                          atom=g("_atom_site.label_atom_id"), comp=g("_atom_site.label_comp_id"),
                          chain=d["_atom_site.label_asym_id"],
                          res=(int(d["_atom_site.label_seq_id"]) if d["_atom_site.label_seq_id"] != "." else 0),
                          x=float(d["_atom_site.Cartn_x"]), y=float(d["_atom_site.Cartn_y"]),
                          z=float(d["_atom_site.Cartn_z"]), plddt=float(d["_atom_site.B_iso_or_equiv"])))
    return atoms


def coords(atomlist):
    return np.array([[a["x"], a["y"], a["z"]] for a in atomlist], dtype=float)


def dmat(X, Y):
    if len(X) == 0 or len(Y) == 0:
        return np.zeros((len(X), len(Y)))
    return np.sqrt(((X[:, None, :] - Y[None, :, :]) ** 2).sum(-1))


def seq_from_atoms(atoms, chain):
    seen = {}
    for a in atoms:
        if a["chain"] != chain or a["res"] in seen:
            continue
        if a["atom"] == "CA":
            seen[a["res"]] = AA3[a["comp"]]
        elif a["atom"] == "P":
            seen[a["res"]] = NT1[a["comp"]]
    return "".join(seen[k] for k in sorted(seen))


def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def summ(v):
    v = [float(x) for x in v if x is not None]
    return dict(min=round(min(v), 3), max=round(max(v), 3),
                median=round(float(np.median(v)), 3), mean=round(float(np.mean(v)), 3))


def verify_inputs(af3_root):
    checks = {}
    for cond in ORDER:
        c = NEW[cond]
        raw = json.load(open(os.path.join(af3_root, c["dir"], c["stem"] + "_job_request.json")))
        jr = (raw if isinstance(raw, list) else [raw])[0]
        packaged = json.load(open(os.path.join(PKG, "inputs", c["input_json"])))
        pj = (packaged if isinstance(packaged, list) else [packaged])[0]
        prot = [s for s in jr["sequences"] if "proteinChain" in s][0]["proteinChain"]
        nuc = [s for s in jr["sequences"] if "rnaSequence" in s]
        ions = [s for s in jr["sequences"] if "ion" in s]
        entry = dict(condition=cond, job_name=jr["name"], seed=str(jr["modelSeeds"][0]),
                     seed_expected=c["seed"], name_expected=c["job"],
                     input_file=c["input_json"], input_sha256=sha256(os.path.join(PKG, "inputs", c["input_json"])),
                     packaged_input_identical=(packaged == raw),
                     protein_len=len(prot["sequence"]), protein_equals_ORF=(prot["sequence"] == PROTEIN),
                     useStructureTemplate=prot.get("useStructureTemplate"),
                     n_proteinChain=sum(1 for s in jr["sequences"] if "proteinChain" in s),
                     n_rnaSequence=len(nuc), n_ions=len(ions),
                     ion=(ions[0]["ion"]["ion"] if ions else None),
                     rna_seq=nuc[0]["rnaSequence"]["sequence"] if nuc else None,
                     rna_seq_matches=(nuc[0]["rnaSequence"]["sequence"] == c["rna"]) if nuc else False,
                     rna_len=len(nuc[0]["rnaSequence"]["sequence"]) if nuc else 0,
                     template_dir_present=os.path.isdir(os.path.join(af3_root, c["dir"], "templates")),
                     dialect=jr.get("dialect"), version=jr.get("version"), n_sequences=len(jr["sequences"]))
        checks[cond] = entry
        assert entry["job_name"] == c["job"] and entry["seed"] == c["seed"], entry
        assert entry["packaged_input_identical"], ("packaged input differs from job_request", cond)
        assert entry["protein_equals_ORF"] and entry["useStructureTemplate"] is False, entry
        assert entry["template_dir_present"] is False, ("templates dir present", cond)
        assert entry["dialect"] == "alphafoldserver" and entry["version"] == 3, entry
        assert entry["n_ions"] == 1 and entry["ion"] == "ZN"
        assert entry["n_rnaSequence"] == 1 and entry["rna_seq_matches"]
    return checks


def zn_nt_distances(atoms_by_chain):
    R = atoms_by_chain["C"]
    Z = atoms_by_chain["B"]
    XZ = coords(Z)
    XR = coords(R)
    dR = np.sqrt(((XR - XZ) ** 2).sum(1))
    per_nt, per_nt_atom = {}, {}
    for nt in range(1, 13):
        jj = [j for j, a in enumerate(R) if a["res"] == nt]
        k = jj[int(np.argmin(dR[jj]))]
        per_nt[nt] = round(float(dR[k]), 2)
        per_nt_atom[nt] = dict(comp=R[k]["comp"], atom=R[k]["atom"])
    ib = int(dR.argmin())
    nearest = dict(rna_res=int(R[ib]["res"]), rna_comp=R[ib]["comp"], rna_atom=R[ib]["atom"],
                   dist=round(float(dR.min()), 2))
    return per_nt, per_nt_atom, nearest


def analyze_new(af3_root, cond, m):
    c = NEW[cond]
    d = os.path.join(af3_root, c["dir"])
    stem = c["stem"]
    s = json.load(open(os.path.join(d, f"{stem}_summary_confidences_{m}.json")))
    fd = json.load(open(os.path.join(d, f"{stem}_full_data_{m}.json")))
    cif_path = os.path.join(d, f"{stem}_model_{m}.cif")
    atoms = load_cif(cif_path)
    by_chain = {}
    for a in atoms:
        by_chain.setdefault(a["chain"], []).append(a)
    out_chain_ids = sorted(by_chain.keys())
    assert out_chain_ids == ["A", "B", "C"], (cond, m, out_chain_ids)
    assert seq_from_atoms(atoms, "A") == PROTEIN, (cond, m, "chain A sequence mismatch")
    assert seq_from_atoms(atoms, "C") == c["rna"], (cond, m, "chain C RNA mismatch")
    assert len(by_chain["B"]) == 1 and by_chain["B"][0]["el"] == "ZN" and by_chain["B"][0]["comp"] == "ZN", (cond, m, "chain B not single ZN")
    tokch = np.array(fd["token_chain_ids"])
    atomch = np.array(fd["atom_chain_ids"])
    token_counts = {ch: int((tokch == ch).sum()) for ch in out_chain_ids}
    atom_counts = {ch: int((atomch == ch).sum()) for ch in out_chain_ids}
    assert token_counts == {"A": 576, "B": 1, "C": 12}, (cond, m, token_counts)
    assert atom_counts == {ch: len(by_chain[ch]) for ch in out_chain_ids}, (cond, m)
    assert atom_counts["A"] == 4420 and atom_counts["B"] == 1, (cond, m, atom_counts)
    assert list(s["chain_ids"]) == out_chain_ids

    cidx = {ch: i for i, ch in enumerate(out_chain_ids)}
    cpi, cpm = s["chain_pair_iptm"], s["chain_pair_pae_min"]
    chain_iptm = {ch: float(s["chain_iptm"][cidx[ch]]) for ch in out_chain_ids}
    chain_ptm = {ch: (None if s["chain_ptm"][cidx[ch]] is None else float(s["chain_ptm"][cidx[ch]]))
                 for ch in out_chain_ids}

    pae = np.array(fd["pae"], dtype=float)
    tok_idx = {ch: np.where(tokch == ch)[0] for ch in out_chain_ids}
    A_tok, Z_tok, R_tok = tok_idx["A"], tok_idx["B"], tok_idx["C"]
    pae_min_A_to_RNA_full = round(float(pae[np.ix_(A_tok, R_tok)].min()), 2)
    pae_min_A_to_RNA = round(float(cpm[0][2]), 2)   # summary chain-pair PAE minimum (brief reference values)
    pae_min_RNA_to_A = round(float(pae[np.ix_(R_tok, A_tok)].min()), 2)
    pae_median_A_to_RNA = round(float(np.median(pae[np.ix_(A_tok, R_tok)])), 2)
    pae_median_RNA_to_A = round(float(np.median(pae[np.ix_(R_tok, A_tok)])), 2)
    pae_min_A_to_ZN_full = round(float(pae[np.ix_(A_tok, Z_tok)].min()), 2)
    pae_min_A_to_ZN = round(float(cpm[0][1]), 2)    # summary chain-pair PAE minimum
    pae_median_A_to_ZN = round(float(np.median(pae[np.ix_(A_tok, Z_tok)])), 2)
    assert abs(float(cpm[0][2]) - pae_min_A_to_RNA_full) <= 0.15, (cond, m, cpm[0][2], pae_min_A_to_RNA_full)
    assert abs(float(cpm[0][1]) - pae_min_A_to_ZN_full) <= 0.15, (cond, m, cpm[0][1], pae_min_A_to_ZN_full)

    A, Z, R = by_chain["A"], by_chain["B"], by_chain["C"]
    XA, XZ, XR = coords(A), coords(Z), coords(R)
    D = dmat(XA, XR)
    contacts_lt4 = int((D < 4.0).sum())
    contacts_lt2 = int((D < 2.0).sum())
    contacts_lt15 = int((D < 1.5).sum())
    mi = np.unravel_index(int(D.argmin()), D.shape)
    pa, ra = A[mi[0]], R[mi[1]]
    min_pair = dict(protein_res=int(pa["res"]), protein_aa=pa["comp"], protein_atom=pa["atom"],
                    rna_res=int(ra["res"]), rna_comp=ra["comp"], rna_atom=ra["atom"], dist=round(float(D[mi]), 2))
    sub2 = []
    for i, j in np.argwhere(D < 2.0):
        p2, r2 = A[i], R[j]
        sub2.append(dict(protein_res=int(p2["res"]), protein_aa=p2["comp"], protein_atom=p2["atom"],
                         rna_res=int(r2["res"]), rna_comp=r2["comp"], rna_atom=r2["atom"],
                         dist=round(float(D[i, j]), 2)))
    sub2.sort(key=lambda x: x["dist"])
    contact_res = sorted(set(int(A[i]["res"]) for i, j in np.argwhere(D < 4.0)))
    contact_nts = sorted(set(int(R[j]["res"]) for i, j in np.argwhere(D < 4.0)))

    per_nt, per_nt_atom, nearest = zn_nt_distances(by_chain)

    Zn = Z[0]
    dA = np.sqrt(((XA - XZ) ** 2).sum(1))
    zn_protein_min = round(float(dA.min()), 2)
    pbest = A[int(dA.argmin())]
    zn_res = {}
    for rr in [524, 526, 546, 549, 552]:
        sel = [(a, float(dd)) for a, dd in zip(A, dA) if a["res"] == rr]
        a, dd = min(sel, key=lambda t: t[1])
        zn_res[rr] = dict(min=round(dd, 2), atom=a["atom"], aa=a["comp"])
    def zn_to_atom(res, atom):
        sel = [float(dd) for a, dd in zip(A, dA) if a["res"] == res and a["atom"] == atom]
        return round(sel[0], 2) if sel else None

    row = dict(
        condition=cond, short=c["short"], model=m, seed=c["seed"], job_name=c["job"],
        label=c["label"], rna_seq=c["rna"], n_models_condition=5,
        iptm=float(s["iptm"]), ptm=float(s["ptm"]), ranking_score=float(s.get("ranking_score")),
        has_clash=float(s["has_clash"]), fraction_disordered=float(s.get("fraction_disordered", 0.0)),
        chain_ids=list(s["chain_ids"]), output_chain_order_by_id=["protein", "zn", "rna"],
        input_chain_order=["protein", "rna", "zn"], chain_order_rearranged=True,
        chain_map={"A": "protein", "B": "zn", "C": "rna"},
        seqs_from_cif={"A": PROTEIN, "B": "ZN", "C": c["rna"]},
        token_counts=token_counts, atom_counts=atom_counts,
        chain_iptm=chain_iptm, chain_ptm=chain_ptm,
        pair_iptm_A_ZN=float(cpi[0][1]), pair_iptm_A_RNA=float(cpi[0][2]), pair_iptm_ZN_RNA=float(cpi[1][2]),
        pair_pae_min_A_to_ZN=float(cpm[0][1]), pair_pae_min_A_to_RNA=float(cpm[0][2]),
        pae_min_A_to_ZN=pae_min_A_to_ZN, pae_median_A_to_ZN=pae_median_A_to_ZN,
        pae_min_A_to_ZN_full_data_recomputed=pae_min_A_to_ZN_full,
        pae_min_A_to_RNA=pae_min_A_to_RNA, pae_min_A_to_RNA_full_data_recomputed=pae_min_A_to_RNA_full,
        pae_min_RNA_to_A=pae_min_RNA_to_A,
        pae_median_A_to_RNA=pae_median_A_to_RNA, pae_median_RNA_to_A=pae_median_RNA_to_A,
        pae_min_A_to_RNA_summary_crosscheck=pae_min_A_to_RNA,
        pae_min_A_to_ZN_summary_crosscheck=pae_min_A_to_ZN,
        plddt_protein_all=round(float(np.mean([a["plddt"] for a in A])), 2),
        plddt_protein_CA=round(float(np.mean([a["plddt"] for a in A if a["atom"] == "CA"])), 2),
        plddt_ppr_array=round(float(np.mean([a["plddt"] for a in A if 50 <= a["res"] <= 265])), 2),
        plddt_deam_module=round(float(np.mean([a["plddt"] for a in A if 450 <= a["res"] <= 576])), 2),
        plddt_pf14424_hit=round(float(np.mean([a["plddt"] for a in A if 534 <= a["res"] <= 569])), 2),
        plddt_rna=round(float(np.mean([a["plddt"] for a in R])), 2),
        plddt_rna_P=round(float(np.mean([a["plddt"] for a in R if a["atom"] == "P"])), 2),
        plddt_zn=round(float(Zn["plddt"]), 2),
        contacts_lt4=contacts_lt4, contacts_lt2=contacts_lt2, contacts_lt15=contacts_lt15,
        min_prot_rna_dist=round(float(D.min()), 2), min_prot_rna_pair=min_pair,
        n_contact_res=len(contact_res), contact_res=contact_res, contact_nts=contact_nts,
        sub2_pairs=sub2,
        zn=dict(zn_plddt=round(float(Zn["plddt"]), 2),
                zn_protein_min=zn_protein_min,
                zn_protein_min_pair=dict(res=int(pbest["res"]), aa=pbest["comp"], atom=pbest["atom"], dist=zn_protein_min),
                zn_rna_min=round(float(nearest["dist"]), 2), zn_rna_min_pair=nearest,
                zn_H524=zn_res[524], zn_E526=zn_res[526], zn_H546=zn_res[546],
                zn_C549=zn_res[549], zn_C552=zn_res[552],
                zn_cxxc_min=round(min(zn_res[549]["min"], zn_res[552]["min"]), 2),
                zn_hae_min=round(min(zn_res[524]["min"], zn_res[526]["min"]), 2),
                zn_H524_NE2=zn_to_atom(524, "NE2"), zn_E526_OE1=zn_to_atom(526, "OE1"),
                zn_C549_SG=zn_to_atom(549, "SG"), zn_C552_SG=zn_to_atom(552, "SG"),
                zn_nt={str(k): per_nt[k] for k in per_nt},
                zn_nt_atoms={str(k): per_nt_atom[k] for k in per_nt},
                zn_nt3=per_nt[3], zn_nt8=per_nt[8], zn_nt11=per_nt[11], zn_nt12=per_nt[12],
                nearest_nt=int(nearest["rna_res"]), nearest_nt_comp=nearest["rna_comp"],
                nt3_minus_nearest=round(per_nt[3] - float(nearest["dist"]), 2)),
    )
    return row


def parent_zn_nt(parent_root):
    """Per-nucleotide ZN distances for the three v1.2.0 RNA conditions, from raw mmCIF."""
    out = {}
    dirs = {"cob378edit": ("af3_cob378edit_zn", "fold_af3_142_g13975_cob378edit_zn"),
            "cob378shuf": ("af3_cob378shuf_zn", "fold_af3_142_g13975_cob378shuf_zn"),
            "cob382uneda": ("af3_cob382uneda_zn", "fold_af3_142_g13975_cob382uneda_zn")}
    for cond, (d, stem) in dirs.items():
        rows = []
        for m in range(5):
            atoms = load_cif(os.path.join(parent_root, d, f"{stem}_model_{m}.cif"))
            by = {}
            for a in atoms:
                by.setdefault(a["chain"], []).append(a)
            per_nt, per_nt_atom, nearest = zn_nt_distances(by)
            rows.append(dict(model=m, nearest_nt=int(nearest["rna_res"]), nearest_nt_comp=nearest["rna_comp"],
                             zn_rna_min=round(float(nearest["dist"]), 2),
                             zn_nt3=per_nt[3], zn_nt8=per_nt[8], zn_nt11=per_nt[11], zn_nt12=per_nt[12],
                             zn_nt={str(k): per_nt[k] for k in per_nt},
                             nt3_minus_nearest=round(per_nt[3] - float(nearest["dist"]), 2)))
        out[cond] = rows
    return out


def compare(rows_a, rows_b, metrics):
    out = dict(note="descriptive only — NO inferential p-values: one seed per condition, 5 diffusion samples = "
                    "pseudo-replicates; the two 12-nt RNA windows overlap by 8 nt (cob 371-378); background is "
                    "confounded with seed (142001 vs 142003).", metrics={})
    for k in metrics:
        va = [r.get(k) for r in rows_a if r.get(k) is not None]
        vb = [r.get(k) for r in rows_b if r.get(k) is not None]
        if len(va) != 5 or len(vb) != 5:
            continue
        sa, sb = summ(va), summ(vb)
        out["metrics"][k] = dict(a=sa, b=sb,
                                 delta_median_b_minus_a=round(sb["median"] - sa["median"], 3),
                                 delta_mean_b_minus_a=round(sb["mean"] - sa["mean"], 3),
                                 range_separated=(sa["max"] < sb["min"]) or (sb["max"] < sa["min"]))
    return out


def boltz2_cross_engine(boltz_root):
    """Record the independent Boltz-2 cross-engine medians (verified from raw if present)."""
    ref = dict(
        source="independent Boltz-2 Scientific run 2026-12-29 (Boltz-community 2.10.12; 5 diffusion samples per job; "
               "not part of this AF3 package; raw outputs not redistributed)",
        edit_c3a=dict(global_iptm_median=0.734, global_iptm_mean=0.744, iptm_0_1_median=0.531,
                      iptm_1_0_median=0.781, zn_2_0_median=0.9805, confidence_median=0.775,
                      complex_plddt_median=0.782, complex_ipae_median=9.69,
                      zn_rna_min_median=39.65, zn_rna_min_range=[36.30, 49.40], nearest_nt=[2, 12, 12, 1, 12]),
        uned_a3c=dict(global_iptm_median=0.748, global_iptm_mean=0.722, iptm_0_1_median=0.601,
                      iptm_1_0_median=0.781, zn_2_0_median=0.9805, confidence_median=0.772,
                      complex_plddt_median=0.777, complex_ipae_median=9.10,
                      zn_rna_min_median=32.00, zn_rna_min_range=[24.33, 37.00], nearest_nt=[1, 2, 12, 2, 12]),
        comparison=dict(global_iptm_median_diff_plus=0.014, global_iptm_mean_diff_minus=0.023,
                        pair_1_0_median_identical=0.781, pair_0_1_diff=0.070, zn_2_0_identical=0.9805,
                        zn_rna_median_diff=7.65),
        interpretation="Boltz-2 global ipTM median difference is +0.014 but the mean difference reverses sign "
                       "(-0.023); pair [1][0] medians are identical (0.781) while pair [0][1] differs by +0.070; "
                       "Zn confidence [2][0] is 0.9805 in both. ZN-RNA geometry is NOT reproduced across engines: "
                       "AF3 48.36 / 21.05 A vs Boltz-2 39.65 / 32.00 A, and the nearest nucleotide differs. "
                       "Confidence, pLDDT and ipTM inside one engine are not independent evidence (confidence is "
                       "their weighted combination); Boltz-2 Zn confidence is not active-site placement evidence.",
    )
    jobs = [("edit_c3a", "AF3_142_G13975_Edit_C3A_ZN"), ("uned_a3c", "AF3_142_G13975_Uned_A3C_ZN")]
    avail = all(os.path.isdir(os.path.join(boltz_root, j)) for _, j in jobs)
    ref["available_locally"] = bool(avail)
    ref["recomputed_from_raw"] = False
    if not avail:
        return ref
    rec = {}
    for cond, job in jobs:
        cjs = [json.load(open(os.path.join(boltz_root, job, "predictions", f"confidence_{job}_model_{m}.json")))
               for m in range(5)]
        rec[cond] = dict(
            global_iptm_median=round(float(np.median([c["iptm"] for c in cjs])), 3),
            global_iptm_mean=round(float(np.mean([c["iptm"] for c in cjs])), 3),
            iptm_0_1_median=round(float(np.median([c["pair_chains_iptm"]["0"]["1"] for c in cjs])), 3),
            iptm_1_0_median=round(float(np.median([c["pair_chains_iptm"]["1"]["0"] for c in cjs])), 3),
            zn_2_0_median=round(float(np.median([c["pair_chains_iptm"]["2"]["0"] for c in cjs])), 4),
            confidence_median=round(float(np.median([c["confidence_score"] for c in cjs])), 3),
            complex_plddt_median=round(float(np.median([c["complex_plddt"] for c in cjs])), 3),
            complex_ipae_median=round(float(np.median([c["complex_ipae"] for c in cjs])), 2),
        )
        # ZN geometry from PDB
        zrows = []
        for m in range(5):
            p = os.path.join(boltz_root, job, "predictions", f"{job}_model_{m}.pdb")
            rna, zn = [], []
            for l in open(p):
                if l.startswith(("ATOM", "HETATM")):
                    ch = l[21]
                    if ch == "B":
                        rna.append((int(l[22:26]), float(l[30:38]), float(l[38:46]), float(l[46:54])))
                    elif ch == "C":
                        zn.append((float(l[30:38]), float(l[38:46]), float(l[46:54])))
            XZ = np.array(zn[:1], dtype=float)
            XR = np.array([[r[1], r[2], r[3]] for r in rna], dtype=float)
            dR = np.sqrt(((XR - XZ) ** 2).sum(1))
            k = int(dR.argmin())
            zrows.append((round(float(dR.min()), 2), int(rna[k][0])))
        rec[cond]["zn_rna_min_median"] = round(float(np.median([z[0] for z in zrows])), 2)
        rec[cond]["zn_rna_min_range"] = [min(z[0] for z in zrows), max(z[0] for z in zrows)]
        rec[cond]["nearest_nt"] = [z[1] for z in zrows]
    # assert agreement with reference to the stated rounding
    for cond in ("edit_c3a", "uned_a3c"):
        for k in ("global_iptm_median", "iptm_0_1_median", "iptm_1_0_median", "zn_rna_min_median"):
            assert abs(rec[cond][k] - ref[cond][k]) <= 0.01, (cond, k, rec[cond][k], ref[cond][k])
    ref["recomputed_from_raw"] = True
    ref["raw_recompute"] = rec
    return ref


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--af3-root", default=os.path.join(WORKSPACE, "tmp", "af3_today"))
    ap.add_argument("--parent-root", default=os.path.join(WORKSPACE, "research", "conjecture-142"))
    ap.add_argument("--boltz-root", default=os.path.join(WORKSPACE, "tmp", "boltz2_batch7"))
    args = ap.parse_args()
    af3_root = os.path.abspath(args.af3_root)
    parent_root = os.path.abspath(args.parent_root)
    assert os.path.isdir(af3_root), af3_root

    vn_path = os.path.join(RESULTS, "verified_numbers.json")
    vn_sha_before = sha256(vn_path)
    parent = json.load(open(vn_path))
    assert parent["version"] == "1.2.0" and len(parent["models"]) == 20
    parent_rows = parent["models"]
    parent_by_cond = {c: [r for r in parent_rows if r["condition"] == c] for c in PARENT_INPUT_FILES}
    parent_rna_rows = {c: parent_by_cond[c] for c in PARENT_RNA}

    input_checks = verify_inputs(af3_root)
    # template verification
    ma_rows = {}
    for cond in ORDER:
        c = NEW[cond]
        for m in range(5):
            p = os.path.join(af3_root, c["dir"], f"{c['stem']}_model_{m}.cif")
            ma_rows[f"{cond}_m{m}"] = sum(1 for l in open(p).read().splitlines() if "_ma_template" in l)
    assert len(ma_rows) == 10 and sum(ma_rows.values()) == 0

    rows = []
    for cond in ORDER:
        for m in range(5):
            rows.append(analyze_new(af3_root, cond, m))
    assert len(rows) == 10

    # brief reference check
    brief_check = {}
    for cond in ORDER:
        rr = [r for r in rows if r["condition"] == cond]
        act = dict(pair_iptm_A_RNA=[round(r["pair_iptm_A_RNA"], 2) for r in rr],
                   pae_min_A_to_RNA=[round(r["pae_min_A_to_RNA"], 2) for r in rr],
                   pair_iptm_A_ZN=[round(r["pair_iptm_A_ZN"], 2) for r in rr],
                   zn_rna_min=[round(r["zn"]["zn_rna_min"], 2) for r in rr],
                   nearest_nt=[int(r["zn"]["nearest_nt"]) for r in rr],
                   has_clash=[round(r["has_clash"], 1) for r in rr])
        ok = all(act[k] == BRIEF_EXPECT[cond][k] for k in act)
        assert ok, (cond, act, BRIEF_EXPECT[cond])
        brief_check[cond] = dict(expected=BRIEF_EXPECT[cond], actual=act, matches=True)
    med = {}
    for cond in ORDER:
        rr = [r for r in rows if r["condition"] == cond]
        med[cond] = dict(pair_iptm_A_RNA_median=round(float(np.median([r["pair_iptm_A_RNA"] for r in rr])), 3),
                         pae_min_A_to_RNA_median=round(float(np.median([r["pae_min_A_to_RNA"] for r in rr])), 3),
                         pair_iptm_A_ZN_median=round(float(np.median([r["pair_iptm_A_ZN"] for r in rr])), 3),
                         zn_rna_min_median=round(float(np.median([r["zn"]["zn_rna_min"] for r in rr])), 2))
    assert med["edit_c3a"] == dict(pair_iptm_A_RNA_median=0.67, pae_min_A_to_RNA_median=5.38,
                                   pair_iptm_A_ZN_median=0.97, zn_rna_min_median=48.36), med
    assert med["uned_a3c"] == dict(pair_iptm_A_RNA_median=0.73, pae_min_A_to_RNA_median=3.38,
                                   pair_iptm_A_ZN_median=0.92, zn_rna_min_median=21.05), med

    # ranges / means
    SCALARS = ["iptm", "ptm", "ranking_score", "pair_iptm_A_ZN", "pair_iptm_A_RNA", "pair_iptm_ZN_RNA",
               "pae_min_A_to_ZN", "pae_median_A_to_ZN", "pae_min_A_to_RNA", "pae_min_RNA_to_A",
               "pae_median_A_to_RNA", "pae_median_RNA_to_A", "plddt_protein_all", "plddt_protein_CA",
               "plddt_ppr_array", "plddt_deam_module", "plddt_pf14424_hit", "plddt_rna", "plddt_rna_P",
               "plddt_zn", "contacts_lt4", "contacts_lt2", "contacts_lt15", "min_prot_rna_dist", "n_contact_res"]
    ZN_M = ["zn_protein_min", "zn_rna_min", "zn_cxxc_min", "zn_hae_min", "zn_nt3", "zn_nt8", "zn_nt11", "zn_nt12"]
    ranges_means = {}
    for cond in ORDER:
        rr = [r for r in rows if r["condition"] == cond]
        ranges_means[cond] = dict(
            n_models=5,
            ranges={k: [round(min(r[k] for r in rr), 3), round(max(r[k] for r in rr), 3)] for k in SCALARS},
            means={k: round(float(np.mean([r[k] for r in rr])), 3) for k in SCALARS},
            medians={k: round(float(np.median([r[k] for r in rr])), 3) for k in SCALARS},
            zn_ranges={k: [round(min(r["zn"][k] for r in rr), 3), round(max(r["zn"][k] for r in rr), 3)] for k in ZN_M},
            zn_medians={k: round(float(np.median([r["zn"][k] for r in rr])), 3) for k in ZN_M},
            nearest_nt_counts=dict(Counter(f"nt{r['zn']['nearest_nt']}({r['zn']['nearest_nt_comp']})" for r in rr)),
        )

    # comparisons (no p-values)
    CMP_METRICS = ["pair_iptm_A_RNA", "pair_iptm_A_ZN", "pae_min_A_to_RNA", "pae_median_A_to_RNA",
                   "plddt_rna", "plddt_deam_module", "plddt_zn", "plddt_ppr_array", "plddt_protein_all",
                   "contacts_lt4", "contacts_lt2", "min_prot_rna_dist", "n_contact_res"]
    def zn_metric_rows(rr):
        def gz(r, k):
            z = r.get("zn")
            return z[k] if isinstance(z, dict) and k in z else r.get(k)
        out = []
        for r in rr:
            d = {k: r[k] for k in CMP_METRICS}
            if "pae_min_A_to_RNA_summary_crosscheck" in r:
                d["pae_min_A_to_RNA_full_data_recomputed"] = r.get("pae_min_A_to_RNA")
                d["pae_min_A_to_RNA"] = r.get("pae_min_A_to_RNA_summary_crosscheck")
            d.update(zn_rna_min=gz(r, "zn_rna_min"), zn_nt3=gz(r, "zn_nt3"), zn_nt8=gz(r, "zn_nt8"),
                     zn_nt11=gz(r, "zn_nt11"), zn_nt12=gz(r, "zn_nt12"),
                     nearest_nt=gz(r, "nearest_nt"), nt3_minus_nearest=gz(r, "nt3_minus_nearest"))
            out.append(d)
        return out
    new_rows_e = zn_metric_rows([r for r in rows if r["condition"] == "edit_c3a"])
    new_rows_u = zn_metric_rows([r for r in rows if r["condition"] == "uned_a3c"])
    pnt = parent_zn_nt(parent_root)
    parent_metric = {}
    for c in PARENT_RNA:
        parent_metric[c] = zn_metric_rows([dict(r, zn_nt3=pnt[c][i]["zn_nt3"], zn_nt8=pnt[c][i]["zn_nt8"],
                                                 zn_nt11=pnt[c][i]["zn_nt11"], zn_nt12=pnt[c][i]["zn_nt12"],
                                                 nearest_nt=pnt[c][i]["nearest_nt"],
                                                 nt3_minus_nearest=pnt[c][i]["nt3_minus_nearest"],
                                                 zn_rna_min=pnt[c][i]["zn_rna_min"],
                                                 pae_min_A_to_RNA_full_data_recomputed=r["pae_min_A_to_RNA"],
                                                 pae_min_A_to_RNA=r["pae_min_A_to_RNA_summary_crosscheck"])
                                          for i, r in enumerate(parent_rna_rows[c])])
    cmp_metrics = CMP_METRICS + ["zn_rna_min", "zn_nt3", "zn_nt8", "zn_nt11", "zn_nt12", "nt3_minus_nearest"]
    comparisons = dict(
        edit_c3a_vs_cob378edit=compare(parent_metric["cob378edit"], new_rows_e, cmp_metrics),
        uned_a3c_vs_cob382uneda=compare(parent_metric["cob382uneda"], new_rows_u, cmp_metrics),
        edit_c3a_vs_uned_a3c=compare(new_rows_e, new_rows_u, cmp_metrics),
        note="All comparisons are descriptive only; no inferential p-values (pseudo-replication, single seed per "
             "condition, 8-nt window overlap, background confounded with seed). edit_c3a_vs_uned_a3c contrasts "
             "different RNA backgrounds and seeds and must NOT be read as an A3C substitution effect.",
    )

    # same-background before/after key summary (steering mandatory)
    same_bg = dict(
        edit=dict(parent="cob378edit", new="edit_c3a", seed="142001",
                  parent_rna="AUCUUUAUUAUA", new_rna="AUAUUUAUUAUA", substitution="cob369 nt3 C->A",
                  nearest_parent="nt12(A) 5/5", nearest_new="nt12(A) 5/5", nt3_nearest_count_parent=0, nt3_nearest_count_new=0),
        uned=dict(parent="cob382uneda", new="uned_a3c", seed="142003",
                  parent_rna="UUAUUAUAUUAA", new_rna="UUCUUAUAUUAA", substitution="cob373 nt3 A->C",
                  nearest_parent="nt11(A) 3/5, nt12(A) 2/5", nearest_new="nt11(A) 2/5, nt12(A) 3/5",
                  nt3_nearest_count_parent=0, nt3_nearest_count_new=0),
    )
    for bg, pc, nc in [("edit", "cob378edit", "edit_c3a"), ("uned", "cob382uneda", "uned_a3c")]:
        rp = parent_metric[pc]; rn = new_rows_e if nc == "edit_c3a" else new_rows_u
        d = same_bg[bg]
        d["metrics"] = {}
        for k in ["pair_iptm_A_RNA", "zn_rna_min", "plddt_deam_module", "plddt_zn", "plddt_rna",
                  "pae_min_A_to_RNA", "pae_median_A_to_RNA", "contacts_lt4"]:
            a, b = summ([r[k] for r in rp]), summ([r[k] for r in rn])
            d["metrics"][k] = dict(parent=a, new=b, delta_median=round(b["median"] - a["median"], 3),
                                   delta_mean=round(b["mean"] - a["mean"], 3))
        assert d["metrics"]["zn_rna_min"]["delta_median"] == (0.01 if bg == "edit" else 10.09), d["metrics"]["zn_rna_min"]
        assert d["metrics"]["pair_iptm_A_RNA"]["parent"]["median"] == (0.76 if bg == "edit" else 0.71)
        assert d["metrics"]["pair_iptm_A_RNA"]["new"]["median"] == (0.67 if bg == "edit" else 0.73)
    assert same_bg["edit"]["metrics"]["pair_iptm_A_RNA"]["parent"]["mean"] == 0.77

    # ZN nearest nucleotide analysis for new conditions
    zn_nt_block = dict(
        edit_c3a=dict(per_model=[dict(model=r["model"], nearest_nt=r["zn"]["nearest_nt"],
                                      nearest_comp=r["zn"]["nearest_nt_comp"],
                                      nearest_atom=r["zn"]["zn_rna_min_pair"]["rna_atom"],
                                      zn_rna_min=r["zn"]["zn_rna_min"],
                                      zn_nt3=r["zn"]["zn_nt3"], zn_nt8=r["zn"]["zn_nt8"],
                                      zn_nt11=r["zn"]["zn_nt11"], zn_nt12=r["zn"]["zn_nt12"],
                                      nt3_minus_nearest=r["zn"]["nt3_minus_nearest"])
                             for r in rows if r["condition"] == "edit_c3a"],
                         nearest_counts=dict(Counter(f"nt{r['zn']['nearest_nt']}({r['zn']['nearest_nt_comp']})"
                                                     for r in rows if r["condition"] == "edit_c3a"))),
        uned_a3c=dict(per_model=[dict(model=r["model"], nearest_nt=r["zn"]["nearest_nt"],
                                      nearest_comp=r["zn"]["nearest_nt_comp"],
                                      nearest_atom=r["zn"]["zn_rna_min_pair"]["rna_atom"],
                                      zn_rna_min=r["zn"]["zn_rna_min"],
                                      zn_nt3=r["zn"]["zn_nt3"], zn_nt8=r["zn"]["zn_nt8"],
                                      zn_nt11=r["zn"]["zn_nt11"], zn_nt12=r["zn"]["zn_nt12"],
                                      nt3_minus_nearest=r["zn"]["nt3_minus_nearest"])
                             for r in rows if r["condition"] == "uned_a3c"],
                         nearest_counts=dict(Counter(f"nt{r['zn']['nearest_nt']}({r['zn']['nearest_nt_comp']})"
                                                     for r in rows if r["condition"] == "uned_a3c"))),
        parent={c: dict(nearest_counts=dict(Counter(f"nt{r['nearest_nt']}({'A'})" for r in parent_metric[c])),
                        zn_rna_min=[min(r["zn_rna_min"] for r in parent_metric[c]),
                                    max(r["zn_rna_min"] for r in parent_metric[c])],
                        zn_nt3=[min(r["zn_nt3"] for r in parent_metric[c]),
                                max(r["zn_nt3"] for r in parent_metric[c])],
                        zn_nt8=[min(r["zn_nt8"] for r in parent_metric[c]),
                                max(r["zn_nt8"] for r in parent_metric[c])],
                        zn_nt11=[min(r["zn_nt11"] for r in parent_metric[c]),
                                 max(r["zn_nt11"] for r in parent_metric[c])],
                        zn_nt12=[min(r["zn_nt12"] for r in parent_metric[c]),
                                 max(r["zn_nt12"] for r in parent_metric[c])],
                        per_model=[dict(model=i, zn_rna_min=r["zn_rna_min"], nearest_nt=r["nearest_nt"],
                                        zn_nt3=r["zn_nt3"], zn_nt8=r["zn_nt8"], zn_nt11=r["zn_nt11"],
                                        zn_nt12=r["zn_nt12"])
                                   for i, r in enumerate(parent_metric[c])])
                for c in PARENT_RNA},
        interpretation="In Uned_A3C the closest nucleotide to ZN is the 3-prime terminal nt11-12(A) "
                       "(nt11 2/5, nt12 3/5), NOT the substituted nt3(C) (0/5; ZN-nt3 36.21-41.48 A, 19.52-26.82 A "
                       "farther than the nearest terminal A). cob 378 in the uned window is nt8(A), 23.90-33.95 A "
                       "from ZN. In Edit_C3A the nearest nucleotide is nt12(A) 5/5 (46.08-49.03 A) and substituted "
                       "nt3(A) is 71.55-76.67 A away. The 27.31 A median Zn-RNA difference between Edit_C3A (48.36) "
                       "and Uned_A3C (21.05) is between different RNA backgrounds and seeds, NOT an A3C effect: "
                       "within the same uned background A3C moves Zn-RNA 10.09 A farther from the parent (10.96->21.05).",
    )

    # clash analysis
    per_cond_clash = {}
    for cond in ORDER:
        rr = [r for r in rows if r["condition"] == cond]
        cnt = Counter(p["protein_res"] for r in rr for p in r["sub2_pairs"])
        per_cond_clash[cond] = dict(
            n_models=5, n_has_clash_0=sum(1 for r in rr if r["has_clash"] == 0.0),
            n_models_min_lt2=sum(1 for r in rr if r["min_prot_rna_dist"] < 2.0),
            n_models_min_lt1_5=sum(1 for r in rr if r["min_prot_rna_dist"] < 1.5),
            sub2_pairs_total=sum(r["contacts_lt2"] for r in rr),
            sub15_pairs_total=int(sum(1 for r in rr for p in r["sub2_pairs"] if p["dist"] < 1.5)),
            min_dist_range=[min(r["min_prot_rna_dist"] for r in rr), max(r["min_prot_rna_dist"] for r in rr)],
            min_pair=min((p for r in rr for p in r["sub2_pairs"]), key=lambda p: p["dist"]),
            sub2_pair_residue_top=cnt.most_common(8),
        )
    clash = dict(
        n_models=10, n_models_has_clash_0=sum(1 for r in rows if r["has_clash"] == 0.0),
        n_models_min_dist_lt2=sum(1 for r in rows if r["min_prot_rna_dist"] < 2.0),
        n_models_min_dist_lt1_5=sum(1 for r in rows if r["min_prot_rna_dist"] < 1.5),
        total_sub2_pairs=sum(r["contacts_lt2"] for r in rows),
        total_sub15_pairs=int(sum(1 for r in rows for p in r["sub2_pairs"] if p["dist"] < 1.5)),
        min_distance=min(r["min_prot_rna_dist"] for r in rows),
        min_pair_global=min((p for r in rows for p in r["sub2_pairs"]), key=lambda p: p["dist"]),
        by_condition=per_cond_clash,
        definition="protein-RNA heavy-atom pairs <2.0 A / <1.5 A recomputed from mmCIF; AF3 has_clash=0.0 in 10/10 "
                   "models is a global large-scale-clash flag and does not capture these local overlaps.",
    )
    assert clash["total_sub2_pairs"] == 113 and clash["total_sub15_pairs"] == 29 and clash["min_distance"] == 0.17

    # coordinate map + window overlap
    coordinate_map = dict(
        edit_background=dict(window="cob 367-378", seed="142001",
                             positions={"cob367": "nt1", "cob368": "nt2", "cob369": "nt3 (Edit_C3A substitution C->A)",
                                        "cob370": "nt4", "cob371": "nt5 (start of 8-nt overlap)", "cob372": "nt6",
                                        "cob373": "nt7", "cob374": "nt8", "cob375": "nt9", "cob376": "nt10",
                                        "cob377": "nt11", "cob378": "nt12 (edited-A candidate)"}),
        uned_background=dict(window="cob 371-382", seed="142003",
                             positions={"cob371": "nt1 (start of 8-nt overlap)", "cob372": "nt2",
                                        "cob373": "nt3 (Uned_A3C substitution A->C)", "cob374": "nt4",
                                        "cob375": "nt5", "cob376": "nt6", "cob377": "nt7",
                                        "cob378": "nt8 (edited-A candidate)", "cob379": "nt9", "cob380": "nt10",
                                        "cob381": "nt11", "cob382": "nt12 (unedited A)"}),
        cross_check="cob 371-378 overlap sequence UUAUUAUA is identical in cob378edit, Edit_C3A and cob382unedA; "
                    "Uned_A3C differs at cob373 (nt3 A->C: UUCUUAUA). Confirmed against inputs/README_inputs.md, "
                    "inputs/AF3_142_sequence_metadata.json (HE610722.1 positions 367-378 / 371-382) and "
                    "data/phase1/mt_edits_genbank.json (cob mRNA_pos 378 A->G edit).",
    )
    overlap = dict(shared_nt=8, shared_range="cob 371-378",
                   shared_seq_in_original_pair="UUAUUAUA",
                   edit_rna_window="AUCUUUAUUAUA (cob 367-378; pos5-12 = UUAUUAUA)",
                   uned_rna_window="UUAUUAUAUUAA (cob 371-382; pos1-8 = UUAUUAUA)",
                   new_edit_rna="AUAUUUAUUAUA (pos3 cob369 C->A, outside the 8-nt overlap; overlap still UUAUUAUA)",
                   new_uned_rna="UUCUUAUAUUAA (pos3 cob373 A->C, inside the 8-nt overlap; overlap becomes UUCUUAUA)",
                   note="the two 12-nt windows are not independent sequence contexts; no inferential p-values")

    boltz = boltz2_cross_engine(os.path.abspath(args.boltz_root))

    # output
    vn_sha_after = sha256(vn_path)
    assert vn_sha_before == vn_sha_after
    supp = dict(
        update=UPDATE_TS, package="conj142-ppr-deaminase-audit", version=VERSION,
        supplement_title="AF3 cross-substitution controls Edit_C3A and Uned_A3C (2 conditions x 5 models = 10 models, "
                         "template-free) — v1.3.0 local supplement (not pushed; GitHub main stays at v1.1.0; "
                         "Release v1.0.0 and existing DOI unchanged)",
        scope="v1.3.0 local supplement only. The v1.2.0 20-model analysis (results/verified_numbers.json, "
              "version 1.2.0) is unchanged and not rewritten by this script; 20 + 10 = 30 AF3 models in the package.",
        parent_v1_2_0=dict(file="results/verified_numbers.json", version=parent["version"],
                           update=parent["update"], n_models=len(parent["models"]),
                           sha256=vn_sha_after, unchanged_during_supplement=True),
        design=dict(
            pairs=[dict(background="edit (cob 367-378, seed 142001)", pos3_C="cob378edit (E), AUCUUUAUUAUA, A4/U7/C1 [v1.2.0]",
                        pos3_A="Edit_C3A, AUAUUUAUUAUA, A5/U7/C0 [v1.3.0]"),
                   dict(background="uned (cob 371-382, seed 142003)", pos3_A="cob382unedA (U), UUAUUAUAUUAA, A5/U7/C0 [v1.2.0]",
                        pos3_C="Uned_A3C, UUCUUAUAUUAA, A4/U7/C1 [v1.3.0]")],
            two_by_two_table=dict(
                edit_bg_C3=dict(condition="cob378edit", rna="AUCUUUAUUAUA", seed="142001", freq="A4/U7/C1"),
                edit_bg_A3=dict(condition="edit_c3a", rna="AUAUUUAUUAUA", seed="142001", freq="A5/U7/C0"),
                uned_bg_A3=dict(condition="cob382uneda", rna="UUAUUAUAUUAA", seed="142003", freq="A5/U7/C0"),
                uned_bg_C3=dict(condition="uned_a3c", rna="UUCUUAUAUUAA", seed="142003", freq="A4/U7/C1")),
            composition_crossed=True,
            seeds="each condition has ONE seed (edit background 142001; uned background 142003); 5 models = 5 "
                  "diffusion samples of that seed = pseudo-replicates; background and seed are confounded",
            no_inferential_p_values=True,
            pseudo_replication_note="no exact permutation p-values, no complete-separation p-values; 8-nt window "
                                    "overlap and single-seed pseudo-replication make inferential tests invalid",
        ),
        coordinate_map=coordinate_map,
        window_overlap=overlap,
        input_checks=input_checks,
        template_free=dict(job_requests_useStructureTemplate_false="2/2",
                           template_dirs_present=0, ma_template_rows_total=int(sum(ma_rows.values())),
                           ma_template_rows_by_model=ma_rows),
        chain_verification=dict(n_models_verified=10, all_verified=True,
                                rule="every model: chain A CA-sequence == GEMP01013975|+2 (576 aa); chain B == single "
                                     "ZN ion (1 atom); chain C P-sequence == submitted 12-nt RNA; token counts "
                                     "A=576, B=1, C=12; atom counts A=4420, B=1, C=251 (Edit_C3A) / 249 (Uned_A3C)",
                                output_chain_order=["A=protein", "B=ZN", "C=RNA"], rearranged=True),
        models=rows,
        ranges_means=ranges_means,
        medians=med,
        comparisons=comparisons,
        same_background=same_bg,
        zn_nearest_nucleotide=zn_nt_block,
        clash_analysis=clash,
        cross_engine_boltz2=boltz,
        brief_reference_check=brief_check,
    )
    out_path = os.path.join(RESULTS, "supplement_v1_3_0.json")
    json.dump(supp, open(out_path, "w"), ensure_ascii=False, indent=1)
    print("wrote", out_path, os.path.getsize(out_path), "bytes")

    csv_path = os.path.join(RESULTS, "supplement_10model_table.csv")
    with open(csv_path, "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["condition", "short", "model", "seed", "rna_seq", "iptm", "ptm", "ranking_score",
                    "pair_iptm_A_RNA", "pair_iptm_A_ZN", "pae_min_A_to_RNA", "pae_median_A_to_RNA",
                    "pae_min_A_to_ZN", "plddt_protein_all", "plddt_ppr_array", "plddt_deam_module",
                    "plddt_rna", "plddt_zn", "contacts_lt4", "contacts_lt2", "contacts_lt15",
                    "min_prot_rna_dist", "n_contact_res", "zn_rna_min", "nearest_nt", "nearest_comp",
                    "zn_nt3", "zn_nt8", "zn_nt11", "zn_nt12", "nt3_minus_nearest", "has_clash"])
        for r in rows:
            w.writerow([r["condition"], r["short"], r["model"], r["seed"], r["rna_seq"], r["iptm"], r["ptm"],
                        r["ranking_score"], r["pair_iptm_A_RNA"], r["pair_iptm_A_ZN"], r["pae_min_A_to_RNA"],
                        r["pae_median_A_to_RNA"], r["pae_min_A_to_ZN"], r["plddt_protein_all"],
                        r["plddt_ppr_array"], r["plddt_deam_module"], r["plddt_rna"], r["plddt_zn"],
                        r["contacts_lt4"], r["contacts_lt2"], r["contacts_lt15"], r["min_prot_rna_dist"],
                        r["n_contact_res"], r["zn"]["zn_rna_min"], r["zn"]["nearest_nt"],
                        r["zn"]["nearest_nt_comp"], r["zn"]["zn_nt3"], r["zn"]["zn_nt8"],
                        r["zn"]["zn_nt11"], r["zn"]["zn_nt12"], r["zn"]["nt3_minus_nearest"], r["has_clash"]])
    print("wrote", csv_path)

    print("brief reference check: OK (10/10 models match)")
    for cond in ORDER:
        rr = [r for r in rows if r["condition"] == cond]
        print(f"{cond}: iptM(A-RNA) med {med[cond]['pair_iptm_A_RNA_median']:.3f} "
              f"PAE_min med {med[cond]['pae_min_A_to_RNA_median']:.2f} "
              f"iPTM(A-ZN) med {med[cond]['pair_iptm_A_ZN_median']:.2f} "
              f"ZN-RNA med {med[cond]['zn_rna_min_median']:.2f} "
              f"nearest {ranges_means[cond]['nearest_nt_counts']}")
    print("same-background deltas (median): edit_c3a vs cob378edit: "
          f"ipTM {same_bg['edit']['metrics']['pair_iptm_A_RNA']['delta_median']:+.3f}, "
          f"ZN-RNA {same_bg['edit']['metrics']['zn_rna_min']['delta_median']:+.2f} A | "
          "uned_a3c vs cob382uneda: "
          f"ipTM {same_bg['uned']['metrics']['pair_iptm_A_RNA']['delta_median']:+.3f}, "
          f"ZN-RNA {same_bg['uned']['metrics']['zn_rna_min']['delta_median']:+.2f} A")
    print("clash: has_clash=0", clash["n_models_has_clash_0"], "/10; min<2.0A", clash["n_models_min_dist_lt2"],
          "/10; <1.5A", clash["n_models_min_dist_lt1_5"], "/10; pairs <2A", clash["total_sub2_pairs"],
          "<1.5A", clash["total_sub15_pairs"], "min", clash["min_distance"])
    print("boltz2 cross-engine available locally:", boltz.get("available_locally"),
          "recomputed:", boltz.get("recomputed_from_raw"))


if __name__ == "__main__":
    main()
