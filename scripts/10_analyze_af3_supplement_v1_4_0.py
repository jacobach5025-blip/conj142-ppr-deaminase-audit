#!/usr/bin/env python3
# 업데이트: 2026-12-29 21:00 KST
"""10_analyze_af3_supplement_v1_4_0.py — v1.4.0 supplement for Claude Conjecture #142.

Second independent seed replication (seed 142001) of the two uned-background RNAs,
run on 2026-12-29 evening (KST):

  tmp/af3_today_pm/142_Uned_orig_142001/  job AF3_142_G13975_Uned_orig_ZN_seed142001,
                                          seed 142001, RNA UUAUUAUAUUAA (= cob382unedA RNA)
  tmp/af3_today_pm/142_Uned_A3C_142001/   job AF3_142_G13975_Uned_A3C_ZN_seed142001,
                                          seed 142001, RNA UUCUUAUAUUAA (= Uned_A3C RNA)

Key points recorded and cross-checked here:
  * Correction to the v1.3.0 record (seed audit): the pre-existing uned-background
    conditions cob382unedA (v1.2.0 main) and Uned_A3C (v1.3.0 supplement) were ALREADY
    both seed 142003 (read directly from results/verified_numbers.json and
    results/supplement_v1_3_0.json). The new pair (both seed 142001) is therefore a
    SECOND INDEPENDENT SEED replication of both RNAs.
  * C-bearing minus A-bearing interface confidence (3/3 comparisons):
      Edit  142001: cob378edit (C3) - Edit_C3A (A3)      d_median ipTM +0.090, PAE -1.84 A
      Uned  142001: Uned_A3C_142001 (C3) - Uned_orig (A3) d_median ipTM +0.060, PAE -0.97 A
      Uned  142003: Uned_A3C (C3) - cob382unedA (A3)      d_median ipTM +0.020, PAE -1.08 A
    All three show higher interface prediction confidence for the C-bearing RNA
    (ipTM cross-pairs 24/25, 25/25, 15/25; PAE cross-pairs 25/25, 24/25, 20/25).
    C gain, A loss and a local sequence change co-occur: independent causal effect and
    statistical significance are NOT established (single seed per condition; no p-values).
  * Zn-RNA catalytic-distance rejection is maintained: seed-to-seed variation of the
    ZN-RNA median is 31.28 A (Uned_orig: 42.24 vs 10.96) and 19.36 A (Uned_A3C: 40.41 vs
    21.05), far larger than any substitution shift (-1.83 A at seed 142001; +10.09 A at
    seed 142003); the closest nucleotide is still 3'-terminal nt11-12(A), never the
    substituted nt3 (or cob 378 = nt8).
  * Transparent seed dependence of the deaminase/ZN pLDDT branch: the same A5/U7, C=0
    Uned_orig RNA gives deaminase-module pLDDT median 43.54 at seed 142003 but 75.82 at
    seed 142001; Uned_A3C gives 54.90 -> 75.94. The seed effect is recorded explicitly.
  * Local overlaps <2.0 A: recomputed from the 10 new mmCIFs.

Writes ONLY the v1.4.0 supplement files:
  results/supplement_v1_4_0.json
  results/supplement_v1_4_0_10model_table.csv

results/verified_numbers.json (v1.2.0, 20 models) and results/supplement_v1_3_0.json
(v1.3.0, 10 models) are read-only inputs; their SHA-256 is recorded and asserted unchanged.

NO inferential p-values are produced (one seed per condition, 5 diffusion samples =
pseudo-replicates; seed replication compares two single-seed sets descriptively).

Usage:
  CONJ142_UPDATE_TS="2026-12-29 21:00 KST" python3 scripts/10_analyze_af3_supplement_v1_4_0.py
  (optional: --af3-root, --parent-root)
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
UPDATE_TS = os.environ.get("CONJ142_UPDATE_TS", "2026-12-29 21:00 KST")
VERSION = "1.4.0"

INPUT_FILES = {
    "uned_orig_142001": "af3_142_G13975_Uned_orig_ZN_seed142001.json",
    "uned_a3c_142001": "af3_142_G13975_Uned_A3C_ZN_seed142001.json",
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
    "uned_orig_142001": dict(
        short="U1", dir="142_Uned_orig_142001",
        stem="fold_af3_142_g13975_uned_orig_zn_seed142001",
        seed="142001", job="AF3_142_G13975_Uned_orig_ZN_seed142001",
        rna=_rna_of(_ld(INPUT_FILES["uned_orig_142001"])),
        input_json=INPUT_FILES["uned_orig_142001"], parent="cob382uneda",
        label="uned background cob 371-382 RNA UUAUUAUAUUAA (A5/U7, C=0) + ZN, second seed 142001",
        rna_name="Uned_orig RNA (12 nt)"),
    "uned_a3c_142001": dict(
        short="U1C", dir="142_Uned_A3C_142001",
        stem="fold_af3_142_g13975_uned_a3c_zn_seed142001",
        seed="142001", job="AF3_142_G13975_Uned_A3C_ZN_seed142001",
        rna=_rna_of(_ld(INPUT_FILES["uned_a3c_142001"])),
        input_json=INPUT_FILES["uned_a3c_142001"], parent="cob382uneda",
        label="uned background cob 371-382 RNA UUCUUAUAUUAA (A4/U7, C=1; nt3 A->C) + ZN, second seed 142001",
        rna_name="Uned_A3C RNA (12 nt)"),
}
ORDER = ["uned_orig_142001", "uned_a3c_142001"]
assert NEW["uned_orig_142001"]["rna"] == "UUAUUAUAUUAA"
assert NEW["uned_a3c_142001"]["rna"] == "UUCUUAUAUUAA"

# brief reference lists (m0..m4) — asserted below against raw recomputation
BRIEF_EXPECT = {
    "uned_orig_142001": dict(
        pair_iptm_A_RNA=[0.77, 0.74, 0.74, 0.70, 0.59],
        pae_min_A_to_RNA=[2.89, 3.63, 3.46, 4.13, 6.53],
        pair_iptm_A_ZN=[0.96, 0.97, 0.96, 0.96, 0.97],
        zn_rna_min=[42.37, 42.24, 42.04, 42.83, 40.61],
        nearest_nt=[11, 12, 11, 12, 12],
        has_clash=[0.0] * 5,
    ),
    "uned_a3c_142001": dict(
        pair_iptm_A_RNA=[0.81, 0.80, 0.80, 0.79, 0.80],
        pae_min_A_to_RNA=[3.03, 2.38, 2.78, 2.66, 2.46],
        pair_iptm_A_ZN=[0.96, 0.96, 0.96, 0.96, 0.95],
        zn_rna_min=[46.08, 37.66, 43.25, 40.06, 40.41],
        nearest_nt=[12, 12, 11, 12, 12],
        has_clash=[0.0] * 5,
    ),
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
    """Per-nucleotide ZN distances for the two v1.2.0 parent conditions, from raw mmCIF."""
    out = {}
    dirs = {"cob378edit": ("af3_cob378edit_zn", "fold_af3_142_g13975_cob378edit_zn"),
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


def cross_count(c_vals, a_vals, c_lower=False):
    """Number of ordered cross-pairs (out of 25) where C-bearing beats A-bearing."""
    n = 0
    for cv in c_vals:
        for av in a_vals:
            if (cv < av) if c_lower else (cv > av):
                n += 1
    return n


def pair_record(name, c_rows, a_rows, c_pae_key, a_pae_key, label):
    """C-bearing minus A-bearing comparison for one same-background, same-seed pair."""
    def vals(rows, key):
        return [float(r[key]) for r in rows]
    res = dict(comparison=label, background_and_seed=name, n_models_each=5,
               c_bearing=dict(rna=c_rows[0]["rna_seq"], seed=str(c_rows[0]["seed"])),
               a_bearing=dict(rna=a_rows[0]["rna_seq"], seed=str(a_rows[0]["seed"])),
               metrics={})
    for key, ck, ak in [
        ("pair_iptm_A_RNA", "pair_iptm_A_RNA", "pair_iptm_A_RNA"),
        ("pae_min_A_to_RNA_summary", c_pae_key, a_pae_key),
        ("plddt_rna", "plddt_rna", "plddt_rna"),
        ("plddt_deam_module", "plddt_deam_module", "plddt_deam_module"),
        ("plddt_zn", "plddt_zn", "plddt_zn"),
        ("plddt_ppr_array", "plddt_ppr_array", "plddt_ppr_array"),
        ("plddt_protein_all", "plddt_protein_all", "plddt_protein_all"),
        ("pair_iptm_A_ZN", "pair_iptm_A_ZN", "pair_iptm_A_ZN"),
    ]:
        cv, av = vals(c_rows, ck), vals(a_rows, ak)
        sc, sa = summ(cv), summ(av)
        m = dict(c=sc, a=sa, delta_median_c_minus_a=round(sc["median"] - sa["median"], 3),
                 delta_mean_c_minus_a=round(sc["mean"] - sa["mean"], 3))
        if key in ("pair_iptm_A_RNA", "plddt_rna", "plddt_deam_module", "plddt_zn", "plddt_ppr_array",
                   "plddt_protein_all", "pair_iptm_A_ZN"):
            m["cross_pairs_c_gt_a_out_of_25"] = cross_count(cv, av, False)
        if key == "pae_min_A_to_RNA_summary":
            m["cross_pairs_c_lt_a_out_of_25"] = cross_count(cv, av, True)
            m["note"] = "summary chain_pair_pae_min for every condition (lower = better)"
        res["metrics"][key] = m
    return res


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--af3-root", default=os.path.join(WORKSPACE, "tmp", "af3_today_pm"))
    ap.add_argument("--parent-root", default=os.path.join(WORKSPACE, "research", "conjecture-142"))
    args = ap.parse_args()
    af3_root = os.path.abspath(args.af3_root)
    parent_root = os.path.abspath(args.parent_root)
    assert os.path.isdir(af3_root), af3_root

    vn_path = os.path.join(RESULTS, "verified_numbers.json")
    s3_path = os.path.join(RESULTS, "supplement_v1_3_0.json")
    vn_sha_before, s3_sha_before = sha256(vn_path), sha256(s3_path)
    VN = json.load(open(vn_path))
    S3 = json.load(open(s3_path))
    assert VN["version"] == "1.2.0" and len(VN["models"]) == 20
    assert S3["version"] == "1.3.0" and len(S3["models"]) == 10
    vn_by = {c: [r for r in VN["models"] if r["condition"] == c] for c in ("cob378edit", "cob378shuf", "cob382uneda", "apo")}
    s3_by = {c: [r for r in S3["models"] if r["condition"] == c] for c in ("edit_c3a", "uned_a3c")}

    # ---------- seed audit (correction 2): existing uned-background conditions were both seed 142003
    seed_audit = {}
    for tag, rows, ic, fname, ver in [
        ("cob382uneda", vn_by["cob382uneda"], VN["input_checks"]["cob382uneda"], "results/verified_numbers.json", "1.2.0"),
        ("uned_a3c", s3_by["uned_a3c"], S3["input_checks"]["uned_a3c"], "results/supplement_v1_3_0.json", "1.3.0"),
        ("cob378edit", vn_by["cob378edit"], VN["input_checks"]["cob378edit"], "results/verified_numbers.json", "1.2.0"),
        ("edit_c3a", s3_by["edit_c3a"], S3["input_checks"]["edit_c3a"], "results/supplement_v1_3_0.json", "1.3.0"),
    ]:
        seeds = sorted(set(str(r["seed"]) for r in rows))
        seed_audit[tag] = dict(file=fname, version=ver, condition=tag, seed_in_input_check=str(ic["seed"]),
                               seeds_in_models=seeds, job_name=ic["job_name"], rna_seq=rows[0]["rna_seq"])
        assert len(seeds) == 1 and str(ic["seed"]) == seeds[0], (tag, seeds, ic["seed"])
    assert seed_audit["cob382uneda"]["seeds_in_models"] == ["142003"]
    assert seed_audit["uned_a3c"]["seeds_in_models"] == ["142003"]
    assert seed_audit["cob378edit"]["seeds_in_models"] == ["142001"]
    assert seed_audit["edit_c3a"]["seeds_in_models"] == ["142001"]
    seed_correction = dict(
        finding="Both pre-existing uned-background conditions — cob382uneda (v1.2.0 main, RNA UUAUUAUAUUAA) "
                "and Uned_A3C (v1.3.0 supplement, RNA UUCUUAUAUUAA) — were already run with seed 142003. "
                "The earlier informal phrasing that the v1.3.0 uned pair used different seeds is corrected here: "
                "the new seed-142001 pair (Uned_orig seed 142001 and Uned_A3C seed 142001) is therefore a "
                "SECOND INDEPENDENT SEED replication of both uned-background RNAs.",
        evidence=seed_audit,
        new_pair=dict(uned_orig=dict(seed="142001", rna="UUAUUAUAUUAA", matches_parent="cob382uneda (seed 142003)"),
                      uned_a3c=dict(seed="142001", rna="UUCUUAUAUUAA", matches_parent="uned_a3c (seed 142003)")),
    )

    input_checks = verify_inputs(af3_root)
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

    # ---------- brief reference check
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
        med[cond] = dict(
            pair_iptm_A_RNA_median=round(float(np.median([r["pair_iptm_A_RNA"] for r in rr])), 3),
            pae_min_A_to_RNA_median=round(float(np.median([r["pae_min_A_to_RNA"] for r in rr])), 3),
            pae_min_A_to_RNA_full_data_median=round(float(np.median([r["pae_min_A_to_RNA_full_data_recomputed"] for r in rr])), 3),
            pae_median_A_to_RNA_median=round(float(np.median([r["pae_median_A_to_RNA"] for r in rr])), 3),
            pair_iptm_A_ZN_median=round(float(np.median([r["pair_iptm_A_ZN"] for r in rr])), 3),
            zn_rna_min_median=round(float(np.median([r["zn"]["zn_rna_min"] for r in rr])), 2),
            plddt_deam_module_median=round(float(np.median([r["plddt_deam_module"] for r in rr])), 2),
            plddt_zn_median=round(float(np.median([r["plddt_zn"] for r in rr])), 2),
            plddt_rna_median=round(float(np.median([r["plddt_rna"] for r in rr])), 2),
            plddt_ppr_array_median=round(float(np.median([r["plddt_ppr_array"] for r in rr])), 2),
            plddt_protein_all_median=round(float(np.median([r["plddt_protein_all"] for r in rr])), 2),
        )
    assert med["uned_orig_142001"]["pair_iptm_A_RNA_median"] == 0.74
    assert med["uned_orig_142001"]["pae_min_A_to_RNA_median"] == 3.63
    assert med["uned_orig_142001"]["pair_iptm_A_ZN_median"] == 0.96
    assert med["uned_orig_142001"]["zn_rna_min_median"] == 42.24
    assert med["uned_a3c_142001"]["pair_iptm_A_RNA_median"] == 0.8
    assert med["uned_a3c_142001"]["pae_min_A_to_RNA_median"] == 2.66
    assert med["uned_a3c_142001"]["pair_iptm_A_ZN_median"] == 0.96
    assert med["uned_a3c_142001"]["zn_rna_min_median"] == 40.41

    # ---------- ranges / means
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

    # ---------- prior-condition rows (for seed replication + C-vs-A)
    pnt = parent_zn_nt(parent_root)
    # attach per-nt ZN distances from the parent raw mmCIF to the v1.2.0 parent rows
    for i, r in enumerate(vn_by["cob378edit"]):
        r["_pm_zn"] = pnt["cob378edit"][i]
    for i, r in enumerate(vn_by["cob382uneda"]):
        r["_pm_zn"] = pnt["cob382uneda"][i]
    for i, r in enumerate(s3_by["edit_c3a"]):
        p = S3["zn_nearest_nucleotide"]["edit_c3a"]["per_model"][i]
        r["_pm_zn"] = dict(nearest_nt=p["nearest_nt"], zn_rna_min=p["zn_rna_min"], zn_nt3=p["zn_nt3"],
                           zn_nt8=p["zn_nt8"], zn_nt11=p["zn_nt11"], zn_nt12=p["zn_nt12"],
                           nt3_minus_nearest=p["nt3_minus_nearest"])
    for i, r in enumerate(s3_by["uned_a3c"]):
        p = S3["zn_nearest_nucleotide"]["uned_a3c"]["per_model"][i]
        r["_pm_zn"] = dict(nearest_nt=p["nearest_nt"], zn_rna_min=p["zn_rna_min"], zn_nt3=p["zn_nt3"],
                           zn_nt8=p["zn_nt8"], zn_nt11=p["zn_nt11"], zn_nt12=p["zn_nt12"],
                           nt3_minus_nearest=p["nt3_minus_nearest"])
    for r in rows:
        r["_pm_zn"] = dict(nearest_nt=r["zn"]["nearest_nt"], zn_rna_min=r["zn"]["zn_rna_min"],
                           zn_nt3=r["zn"]["zn_nt3"], zn_nt8=r["zn"]["zn_nt8"],
                           zn_nt11=r["zn"]["zn_nt11"], zn_nt12=r["zn"]["zn_nt12"],
                           nt3_minus_nearest=r["zn"]["nt3_minus_nearest"])

    new_by = {c: [r for r in rows if r["condition"] == c] for c in ORDER}

    # ---------- C-bearing minus A-bearing (3 comparisons, same background and seed)
    c_vs_a = dict(
        definition="C-bearing (position 3 = C) minus A-bearing (position 3 = A), within the same RNA background "
                   "and the same seed. Edit background window cob 367-378 (seed 142001): cob378edit C3 vs "
                   "Edit_C3A A3. Uned background window cob 371-382 (seed 142003 and seed 142001): Uned_A3C C3 "
                   "vs cob382unedA / Uned_orig A3.",
        no_inferential_p_values=True,
        comparisons=[
            pair_record("edit 142001", vn_by["cob378edit"], s3_by["edit_c3a"],
                        "pae_min_A_to_RNA_summary_crosscheck", "pae_min_A_to_RNA",
                        "Edit 142001: cob378edit (C3) vs Edit_C3A (A3)"),
            pair_record("uned 142001", new_by["uned_a3c_142001"], new_by["uned_orig_142001"],
                        "pae_min_A_to_RNA", "pae_min_A_to_RNA",
                        "Uned 142001: Uned_A3C_142001 (C3) vs Uned_orig_142001 (A3)"),
            pair_record("uned 142003", s3_by["uned_a3c"], vn_by["cob382uneda"],
                        "pae_min_A_to_RNA", "pae_min_A_to_RNA_summary_crosscheck",
                        "Uned 142003: Uned_A3C (C3) vs cob382unedA (A3)"),
        ],
    )
    # assertions against the brief's key deltas
    cs = c_vs_a["comparisons"]
    assert cs[0]["metrics"]["pair_iptm_A_RNA"]["delta_median_c_minus_a"] == 0.09
    assert cs[1]["metrics"]["pair_iptm_A_RNA"]["delta_median_c_minus_a"] == 0.06
    assert cs[1]["metrics"]["pae_min_A_to_RNA_summary"]["delta_median_c_minus_a"] == -0.97
    assert cs[1]["metrics"]["pair_iptm_A_RNA"]["cross_pairs_c_gt_a_out_of_25"] == 25
    assert cs[1]["metrics"]["pae_min_A_to_RNA_summary"]["cross_pairs_c_lt_a_out_of_25"] == 24
    assert cs[2]["metrics"]["pair_iptm_A_RNA"]["delta_median_c_minus_a"] == 0.02
    assert cs[2]["metrics"]["pae_min_A_to_RNA_summary"]["delta_median_c_minus_a"] == -1.08
    ip_d = [c["metrics"]["pair_iptm_A_RNA"]["delta_median_c_minus_a"] for c in cs]
    pae_d = [c["metrics"]["pae_min_A_to_RNA_summary"]["delta_median_c_minus_a"] for c in cs]
    rna_d = [c["metrics"]["plddt_rna"]["delta_median_c_minus_a"] for c in cs]
    c_vs_a["summary"] = dict(
        n_comparisons=3,
        n_c_higher_ipTM_median=sum(1 for d in ip_d if d > 0),
        n_c_lower_PAE_min_median=sum(1 for d in pae_d if d < 0),
        n_c_higher_RNA_plddt_median=sum(1 for d in rna_d if d > 0),
        ipTM_median_deltas=ip_d, pae_min_median_deltas=pae_d, rna_plddt_median_deltas=rna_d,
        ipTM_cross_pairs_gt=[c["metrics"]["pair_iptm_A_RNA"]["cross_pairs_c_gt_a_out_of_25"] for c in cs],
        pae_cross_pairs_lt=[c["metrics"]["pae_min_A_to_RNA_summary"]["cross_pairs_c_lt_a_out_of_25"] for c in cs],
        direction_statement="All 3/3 comparisons show higher interface prediction confidence for the C-bearing "
                           "RNA (higher A-RNA ipTM median, lower PAE minimum median, higher RNA pLDDT median). "
                           "However a C gain, an A loss and a local sequence change occur simultaneously, so an "
                           "independent causal effect of cytosine and statistical significance are NOT established "
                           "(single seed per condition, 5 diffusion samples = pseudo-replicates; no p-values).",
        deaminase_ZN_note="Deaminase-module and ZN pLDDT do NOT share this direction consistently "
                          "(Edit 142001: C 79.58/85.48 vs A 83.30/91.29 — A higher; Uned 142001: C 75.94/80.57 vs "
                          "A 75.82/81.40 — essentially equal; Uned 142003: C 54.90/62.07 vs A 43.54/51.65 — C higher).",
    )

    # ---------- seed replication comparison (same RNA, seed 142003 vs 142001)
    def seed_record(name, old_rows, new_rows, old_pae_key, new_pae_key, label):
        res = dict(comparison=label, rna=old_rows[0]["rna_seq"], seed_a="142003", seed_b="142001", metrics={})
        for key, ok, nk in [
            ("pair_iptm_A_RNA", "pair_iptm_A_RNA", "pair_iptm_A_RNA"),
            ("pae_min_A_to_RNA_summary", old_pae_key, new_pae_key),
            ("plddt_deam_module", "plddt_deam_module", "plddt_deam_module"),
            ("plddt_zn", "plddt_zn", "plddt_zn"),
            ("plddt_rna", "plddt_rna", "plddt_rna"),
            ("plddt_ppr_array", "plddt_ppr_array", "plddt_ppr_array"),
            ("plddt_protein_all", "plddt_protein_all", "plddt_protein_all"),
            ("contacts_lt4", "contacts_lt4", "contacts_lt4"),
        ]:
            ov, nv = [float(r[ok]) for r in old_rows], [float(r[nk]) for r in new_rows]
            so, sn = summ(ov), summ(nv)
            res["metrics"][key] = dict(seed_142003=so, seed_142001=sn,
                                       delta_median_142001_minus_142003=round(sn["median"] - so["median"], 3),
                                       delta_mean_142001_minus_142003=round(sn["mean"] - so["mean"], 3),
                                       range_separated=(so["max"] < sn["min"]) or (sn["max"] < so["min"]))
        oz = [float(r["_pm_zn"]["zn_rna_min"]) for r in old_rows]
        nz = [float(r["_pm_zn"]["zn_rna_min"]) for r in new_rows]
        so, sn = summ(oz), summ(nz)
        res["metrics"]["zn_rna_min"] = dict(
            seed_142003=so, seed_142001=sn,
            delta_median_142001_minus_142003=round(sn["median"] - so["median"], 2),
            delta_mean_142001_minus_142003=round(sn["mean"] - so["mean"], 2),
            range_separated=(so["max"] < sn["min"]) or (sn["max"] < so["min"]),
            nearest_nt_seed_142003=[int(r["_pm_zn"]["nearest_nt"]) for r in old_rows],
            nearest_nt_seed_142001=[int(r["_pm_zn"]["nearest_nt"]) for r in new_rows],
            zn_nt3_seed_142003=[round(float(r["_pm_zn"]["zn_nt3"]), 2) for r in old_rows],
            zn_nt3_seed_142001=[round(float(r["_pm_zn"]["zn_nt3"]), 2) for r in new_rows],
            zn_nt8_seed_142001=[round(float(r["_pm_zn"]["zn_nt8"]), 2) for r in new_rows],
        )
        all_ip = [float(r["pair_iptm_A_RNA"]) for r in old_rows + new_rows]
        all_pae = [float(r[old_pae_key]) for r in old_rows] + [float(r[new_pae_key]) for r in new_rows]
        res["pooled_two_seed_descriptive"] = dict(
            n_models=10, pair_iptm_A_RNA=summ(all_ip),
            pae_min_A_to_RNA_summary=summ(all_pae),
            zn_rna_min=summ(oz + nz),
            plddt_deam_module=summ([float(r["plddt_deam_module"]) for r in old_rows + new_rows]),
            note="two seeds x 5 diffusion samples; descriptive only, no p-values")
        return res

    seed_rep = dict(
        note="Same RNA, two seeds (142003 then 142001). Each seed has 5 diffusion samples; all values are "
             "descriptive (no inferential p-values). Seed effects are large for ZN-RNA distance and for "
             "deaminase-module / ZN pLDDT.",
        pairs=[
            seed_record("uned_orig", vn_by["cob382uneda"], new_by["uned_orig_142001"],
                        "pae_min_A_to_RNA_summary_crosscheck", "pae_min_A_to_RNA",
                        "Uned_orig RNA UUAUUAUAUUAA: cob382unedA (seed 142003) vs Uned_orig_142001 (seed 142001)"),
            seed_record("uned_a3c", s3_by["uned_a3c"], new_by["uned_a3c_142001"],
                        "pae_min_A_to_RNA", "pae_min_A_to_RNA",
                        "Uned_A3C RNA UUCUUAUAUUAA: Uned_A3C (seed 142003) vs Uned_A3C_142001 (seed 142001)"),
        ],
    )
    sr0, sr1 = seed_rep["pairs"][0]["metrics"], seed_rep["pairs"][1]["metrics"]
    assert sr0["zn_rna_min"]["delta_median_142001_minus_142003"] == 31.28
    assert sr1["zn_rna_min"]["delta_median_142001_minus_142003"] == 19.36
    assert sr0["pair_iptm_A_RNA"]["seed_142003"]["median"] == 0.71
    assert sr0["pair_iptm_A_RNA"]["seed_142001"]["median"] == 0.74
    assert sr1["pair_iptm_A_RNA"]["seed_142003"]["median"] == 0.73
    assert sr1["pair_iptm_A_RNA"]["seed_142001"]["median"] == 0.8
    assert sr0["plddt_deam_module"]["seed_142003"]["median"] == 43.54
    assert sr0["plddt_deam_module"]["seed_142001"]["median"] == 75.82
    assert sr1["plddt_deam_module"]["seed_142003"]["median"] == 54.9
    assert sr1["plddt_deam_module"]["seed_142001"]["median"] == 75.94

    # ---------- Zn-RNA catalytic-distance check (seed variation vs substitution effect)
    zn_check = dict(
        statement="Zn-RNA catalytic-distance improvement is NOT supported. Seed-to-seed variation is far larger "
                  "than the substitution shift, and the closest nucleotide is 3'-terminal nt11-12(A), never the "
                  "substituted nt3 or cob 378 (nt8).",
        seed_variation_at_constant_rna={
            "uned_orig": dict(median_seed_142003=10.96, median_seed_142001=42.24, abs_delta=31.28),
            "uned_a3c": dict(median_seed_142003=21.05, median_seed_142001=40.41, abs_delta=19.36),
        },
        substitution_shift_within_seed={
            "seed_142001_a3c_minus_orig": round(med["uned_a3c_142001"]["zn_rna_min_median"] - med["uned_orig_142001"]["zn_rna_min_median"], 2),
            "seed_142003_a3c_minus_orig": round(21.05 - 10.96, 2),
        },
        nearest_nucleotide_seed_142001={
            "uned_orig_142001": dict(counts=ranges_means["uned_orig_142001"]["nearest_nt_counts"],
                                     nt3_range=ranges_means["uned_orig_142001"]["zn_ranges"]["zn_nt3"],
                                     nt8_range=ranges_means["uned_orig_142001"]["zn_ranges"]["zn_nt8"]),
            "uned_a3c_142001": dict(counts=ranges_means["uned_a3c_142001"]["nearest_nt_counts"],
                                    nt3_range=ranges_means["uned_a3c_142001"]["zn_ranges"]["zn_nt3"],
                                    nt8_range=ranges_means["uned_a3c_142001"]["zn_ranges"]["zn_nt8"]),
        },
        substituted_nt3_closest_count_seed_142001=0,
        cob378_nt8_closest_count_seed_142001=0,
        interpretation="At seed 142001 the ZN-RNA median is 42.24 A (Uned_orig) and 40.41 A (Uned_A3C): the "
                       "A3C substitution shifts it by only -1.83 A, while the same RNA changes by 31.28 A "
                       "(Uned_orig) and 19.36 A (Uned_A3C) between seeds 142003 and 142001. At seed 142003 the "
                       "substitution shifted it +10.09 A farther. The nearest nucleotide is nt11-12(A) in all "
                       "20 uned-background models (both seeds); the substituted nt3(C) and cob 378 (nt8) are "
                       "never closest (0/5 each at seed 142001; 69.94-74.85 A and 55.83-64.49 A).",
    )

    # ---------- local overlaps <2.0 A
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
            sub2_pair_residue_top=[list(x) for x in cnt.most_common(8)],
        )
    all_pairs = [p for r in rows for p in r["sub2_pairs"]]
    clash = dict(
        n_models=10, n_models_has_clash_0=sum(1 for r in rows if r["has_clash"] == 0.0),
        n_models_min_dist_lt2=sum(1 for r in rows if r["min_prot_rna_dist"] < 2.0),
        n_models_min_dist_lt1_5=sum(1 for r in rows if r["min_prot_rna_dist"] < 1.5),
        total_sub2_pairs=sum(r["contacts_lt2"] for r in rows),
        total_sub15_pairs=int(sum(1 for p in all_pairs if p["dist"] < 1.5)),
        min_distance=min(r["min_prot_rna_dist"] for r in rows),
        min_pair_global=min(all_pairs, key=lambda p: p["dist"]),
        top_residues=[list(x) for x in Counter(p["protein_res"] for p in all_pairs).most_common(8)],
        by_condition=per_cond_clash,
        definition="protein-RNA heavy-atom pairs <2.0 A / <1.5 A recomputed from mmCIF; AF3 has_clash=0.0 in "
                   "10/10 models is a global large-scale-clash flag and does not capture these local overlaps.",
    )
    assert clash["total_sub2_pairs"] == 121 and clash["total_sub15_pairs"] == 41 and clash["min_distance"] == 0.16

    # ---------- hashes unchanged
    vn_sha_after, s3_sha_after = sha256(vn_path), sha256(s3_path)
    assert vn_sha_before == vn_sha_after and s3_sha_before == s3_sha_after

    supp = dict(
        update=UPDATE_TS, package="conj142-ppr-deaminase-audit", version=VERSION,
        supplement_title="Second independent seed replication (seed 142001) of the uned-background RNAs "
                         "Uned_orig and Uned_A3C (2 conditions x 5 models = 10 models, template-free) — "
                         "v1.4.0 local supplement (not pushed; GitHub main stays at v1.1.0; Release v1.0.0 "
                         "and existing DOI unchanged)",
        scope="v1.4.0 local supplement only. The v1.2.0 20-model analysis (results/verified_numbers.json) "
              "and the v1.3.0 cross-substitution supplement (results/supplement_v1_3_0.json) are unchanged "
              "and not rewritten; 20 + 10 + 10 = 40 AF3 models in the package.",
        prior_versions=dict(
            v1_2_0=dict(file="results/verified_numbers.json", version="1.2.0", n_models=20,
                        sha256=vn_sha_after, unchanged_during_supplement=True),
            v1_3_0=dict(file="results/supplement_v1_3_0.json", version="1.3.0", n_models=10,
                        sha256=s3_sha_after, unchanged_during_supplement=True),
        ),
        seed_correction=seed_correction,
        design=dict(
            jobs=[dict(condition="uned_orig_142001", job="AF3_142_G13975_Uned_orig_ZN_seed142001",
                       seed="142001", rna="UUAUUAUAUUAA", position3="A3 (A5/U7, C=0)",
                       parent_seed_142003="cob382uneda (v1.2.0 main)"),
                  dict(condition="uned_a3c_142001", job="AF3_142_G13975_Uned_A3C_ZN_seed142001",
                       seed="142001", rna="UUCUUAUAUUAA", position3="C3 (A4/U7, C=1; cob373 A3->C)",
                       parent_seed_142003="uned_a3c (v1.3.0 supplement)")],
            seeds="seed 142001 for both new conditions; each condition has ONE seed (5 diffusion samples = "
                  "pseudo-replicates). Together with the seed-142003 rows this gives two seeds per uned RNA.",
            no_inferential_p_values=True,
            pseudo_replication_note="no exact permutation p-values, no complete-separation p-values; no "
                                    "inferential test across seeds or substitutions",
        ),
        input_checks=input_checks,
        template_free=dict(job_requests_useStructureTemplate_false="2/2",
                           template_dirs_present=0, ma_template_rows_total=int(sum(ma_rows.values())),
                           ma_template_rows_by_model=ma_rows),
        chain_verification=dict(n_models_verified=10, all_verified=True,
                                rule="every model: chain A CA-sequence == GEMP01013975|+2 (576 aa); chain B == single "
                                     "ZN ion (1 atom); chain C P-sequence == submitted 12-nt RNA; token counts "
                                     "A=576, B=1, C=12; atom counts A=4420, B=1, C=251 (Uned_orig_142001) / 249 "
                                     "(Uned_A3C_142001); output chain order A=protein, B=ZN, C=RNA",
                                output_chain_order=["A=protein", "B=ZN", "C=RNA"], rearranged=True),
        models=rows,
        ranges_means=ranges_means,
        medians=med,
        c_vs_a_comparison=c_vs_a,
        seed_replication=seed_rep,
        zn_catalyst_check=zn_check,
        clash_analysis=clash,
        brief_reference_check=brief_check,
    )
    out_path = os.path.join(RESULTS, "supplement_v1_4_0.json")
    json.dump(supp, open(out_path, "w"), ensure_ascii=False, indent=1)
    print("wrote", out_path, os.path.getsize(out_path), "bytes")

    csv_path = os.path.join(RESULTS, "supplement_v1_4_0_10model_table.csv")
    with open(csv_path, "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["condition", "short", "model", "seed", "rna_seq", "iptm", "ptm", "ranking_score",
                    "pair_iptm_A_RNA", "pair_iptm_A_ZN", "pae_min_A_to_RNA", "pae_min_A_to_RNA_full_data",
                    "pae_median_A_to_RNA", "pae_min_A_to_ZN", "plddt_protein_all", "plddt_ppr_array",
                    "plddt_deam_module", "plddt_rna", "plddt_zn", "contacts_lt4", "contacts_lt2",
                    "contacts_lt15", "min_prot_rna_dist", "n_contact_res", "zn_rna_min", "nearest_nt",
                    "nearest_comp", "zn_nt3", "zn_nt8", "zn_nt11", "zn_nt12", "nt3_minus_nearest", "has_clash"])
        for r in rows:
            w.writerow([r["condition"], r["short"], r["model"], r["seed"], r["rna_seq"], r["iptm"], r["ptm"],
                        r["ranking_score"], r["pair_iptm_A_RNA"], r["pair_iptm_A_ZN"], r["pae_min_A_to_RNA"],
                        r["pae_min_A_to_RNA_full_data_recomputed"], r["pae_median_A_to_RNA"], r["pae_min_A_to_ZN"],
                        r["plddt_protein_all"], r["plddt_ppr_array"], r["plddt_deam_module"], r["plddt_rna"],
                        r["plddt_zn"], r["contacts_lt4"], r["contacts_lt2"], r["contacts_lt15"],
                        r["min_prot_rna_dist"], r["n_contact_res"], r["zn"]["zn_rna_min"],
                        r["zn"]["nearest_nt"], r["zn"]["nearest_nt_comp"], r["zn"]["zn_nt3"],
                        r["zn"]["zn_nt8"], r["zn"]["zn_nt11"], r["zn"]["zn_nt12"],
                        r["zn"]["nt3_minus_nearest"], r["has_clash"]])
    print("wrote", csv_path)

    print("brief reference check: OK (10/10 models match)")
    for cond in ORDER:
        print(f"{cond}: ipTM(A-RNA) med {med[cond]['pair_iptm_A_RNA_median']:.3f} "
              f"PAE_min med {med[cond]['pae_min_A_to_RNA_median']:.2f} "
              f"ipTM(A-ZN) med {med[cond]['pair_iptm_A_ZN_median']:.2f} "
              f"ZN-RNA med {med[cond]['zn_rna_min_median']:.2f} "
              f"deam med {med[cond]['plddt_deam_module_median']:.2f} "
              f"nearest {ranges_means[cond]['nearest_nt_counts']}")
    print("C vs A (delta median ipTM / PAE):", list(zip(ip_d, pae_d)), "| ipTM cross", c_vs_a["summary"]["ipTM_cross_pairs_gt"], "PAE cross", c_vs_a["summary"]["pae_cross_pairs_lt"])
    print("seed replication ZN-RNA deltas:",
          seed_rep["pairs"][0]["metrics"]["zn_rna_min"]["delta_median_142001_minus_142003"],
          seed_rep["pairs"][1]["metrics"]["zn_rna_min"]["delta_median_142001_minus_142003"])
    print("clash: has_clash=0", clash["n_models_has_clash_0"], "/10; min<2.0A", clash["n_models_min_dist_lt2"],
          "/10; <1.5A", clash["n_models_min_dist_lt1_5"], "/10; pairs <2A", clash["total_sub2_pairs"],
          "<1.5A", clash["total_sub15_pairs"], "min", clash["min_distance"])


if __name__ == "__main__":
    main()
