#!/usr/bin/env python3
# 업데이트: 2026-12-28 23:20 KST
"""01_analyze_af3_20models.py — Claude Conjecture #142 (Hematodinium PPR-deaminase fusion)

Recomputes every AF3 metric for the four completed complex jobs (4 conditions x 5 models
= 20 models) directly from the local raw AF3 output. Reads only local files; writes
results/verified_numbers.json, results/af3_20model_table.csv and
results/per_residue_plddt_min_dist.csv.

Raw AF3 output (default root ../../research/conjecture-142; override with --af3-root):
  af3_cob378edit_zn/   GEMP01013975 576 aa + RNA AUCUUUAUUAUA (cob 378 edited-A) + ZN   seed 142001
  af3_cob378shuf_zn/   GEMP01013975 576 aa + RNA UUUUAUUAUCAA (composition shuffle) + ZN seed 142002
  af3_cob382uneda_zn/  GEMP01013975 576 aa + RNA UUAUUAUAUUAA (unedited-A cob 382) + ZN  seed 142003
  af3_apo_zn/          GEMP01013975 576 aa + ZN (no RNA)                                seed 142004

Chain identity is asserted from each output mmCIF (label_asym_id + residue sequences + atom
elements) and from the full-data token counts — NOT assumed from the input order. In all
four jobs AF3 reordered the output chains relative to the job request: the ZN ion submitted
as the last entity is emitted as chain B:

  input order (job request)            output order (mmCIF / summary_confidences)
  protein, rna, ZN                     A = protein (576 aa), B = ZN (1 atom), C = RNA (12 nt)
  protein, ZN           (apo job)      A = protein (576 aa), B = ZN (1 atom)

Operational region definitions (all-atom mean pLDDT over the stated residue interval):
  PPR array          residues 50-265   (216 aa = 6 PF13041 repeats, ~36 aa each;
                                        state-7 anchors 52/88/123/159/196/232 from Phase 1)
  deaminase module   residues 450-576  (127 aa C-terminal module containing the PF14424 hit
                                        534-569 and the Zn motif HAE524 ... CISC549-552)
  ZN pLDDT           the single ZN ion atom (chain B)
  RNA pLDDT          all atoms of chain C (12 nt), RNA jobs only

Output: results/verified_numbers.json (all per-model values, ranges, comparisons,
delta-vs-apo branch, ZN geometry, has_clash-vs-distance analysis, chain verification,
templates), plus CSV tables.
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
RESULTS = os.path.join(PKG, "results")
os.makedirs(RESULTS, exist_ok=True)

UPDATE_TS = os.environ.get("CONJ142_UPDATE_TS", "2026-12-28 23:20 KST")

# ------------------------------------------------------------------ sequences from the packaged inputs
INPUT_JSON = {
    "cob378edit": "af3_142_G13975_cob378edit_ZN.json",
    "cob378shuf": "af3_142_G13975_cob378shuf_ZN.json",
    "cob382uneda": "af3_142_G13975_cob382unedA_ZN.json",
    "apo": "af3_142_G13975_apo_ZN.json",
}
_j = lambda k: json.load(open(os.path.join(PKG, "inputs", INPUT_JSON[k])))[0]
PROTEIN = [s for s in _j("cob378edit")["sequences"] if "proteinChain" in s][0]["proteinChain"]["sequence"]
assert len(PROTEIN) == 576
assert all([s for s in _j(k)["sequences"] if "proteinChain" in s][0]["proteinChain"]["sequence"] == PROTEIN
           for k in INPUT_JSON)

RNA = {}
for _k in ("cob378edit", "cob378shuf", "cob382uneda"):
    _s = [s for s in _j(_k)["sequences"] if "rnaSequence" in s]
    assert len(_s) == 1
    RNA[_k] = _s[0]["rnaSequence"]["sequence"]
    assert len(RNA[_k]) == 12
assert RNA["cob378edit"] == "AUCUUUAUUAUA"
assert RNA["cob378shuf"] == "UUUUAUUAUCAA"
assert RNA["cob382uneda"] == "UUAUUAUAUUAA"
assert sorted(RNA["cob378edit"]) == sorted(RNA["cob378shuf"])  # composition-matched shuffle

# phase-1 facts recorded in the audit report (for the domain architecture block)
PPR_ARRAY = (50, 265)
DEAM_MODULE = (450, 576)
PF14424_HIT = (534, 569)
ZN_MOTIF = dict(H="H524", E="E526", C1="C549", C2="C552")
ZN_MOTIF_RESIDUES = [524, 526, 549, 552]
ZN_NONCOORD_HIS = 546

CONDITIONS = {
    "cob378edit": dict(
        short="E", dir="af3_cob378edit_zn", stem="fold_af3_142_g13975_cob378edit_zn",
        seed="142001", job="AF3_142_G13975_cob378edit_ZN",
        input_json=INPUT_JSON["cob378edit"], has_rna=True, rna_seq=RNA["cob378edit"],
        expected_tokens={"A": 576, "B": 1, "C": 12}, expected_atoms_A=4420,
        label="cob 367-378 RNA with edited A at 378 (AUCUUUAUUAUA) + ZN",
        rna_name="cob378edit RNA (12 nt)"),
    "cob378shuf": dict(
        short="S", dir="af3_cob378shuf_zn", stem="fold_af3_142_g13975_cob378shuf_zn",
        seed="142002", job="AF3_142_G13975_cob378shuf_ZN",
        input_json=INPUT_JSON["cob378shuf"], has_rna=True, rna_seq=RNA["cob378shuf"],
        expected_tokens={"A": 576, "B": 1, "C": 12}, expected_atoms_A=4420,
        label="composition-matched shuffled RNA (UUUUAUUAUCAA) + ZN",
        rna_name="composition-matched shuffle (12 nt)"),
    "cob382uneda": dict(
        short="U", dir="af3_cob382uneda_zn", stem="fold_af3_142_g13975_cob382uneda_zn",
        seed="142003", job="AF3_142_G13975_cob382unedA_ZN",
        input_json=INPUT_JSON["cob382uneda"], has_rna=True, rna_seq=RNA["cob382uneda"],
        expected_tokens={"A": 576, "B": 1, "C": 12}, expected_atoms_A=4420,
        label="cob 371-382 RNA with unedited A at 382 (UUAUUAUAUUAA) + ZN",
        rna_name="cob382unedA RNA (12 nt)"),
    "apo": dict(
        short="A", dir="af3_apo_zn", stem="fold_af3_142_g13975_apo_zn",
        seed="142004", job="AF3_142_G13975_apo_ZN",
        input_json=INPUT_JSON["apo"], has_rna=False, rna_seq=None,
        expected_tokens={"A": 576, "B": 1}, expected_atoms_A=4420,
        label="apo protein + ZN only (no RNA)",
        rna_name=None),
}
ORDER = ["cob378edit", "cob378shuf", "cob382uneda", "apo"]
RNA_CONDS = ["cob378edit", "cob378shuf", "cob382uneda"]

AA3 = {"ALA": "A", "ARG": "R", "ASN": "N", "ASP": "D", "CYS": "C", "GLN": "Q", "GLU": "E", "GLY": "G",
       "HIS": "H", "ILE": "I", "LEU": "L", "LYS": "K", "MET": "M", "PHE": "F", "PRO": "P", "SER": "S",
       "THR": "T", "TRP": "W", "TYR": "Y", "VAL": "V"}
NT1 = {"A": "A", "C": "C", "G": "G", "U": "U"}


def load_cif(path):
    """Parse the _atom_site loop of an AF3 mmCIF (quoted atom names cleaned)."""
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
        atoms.append(dict(
            rec=d["_atom_site.group_PDB"], el=d["_atom_site.type_symbol"],
            atom=g("_atom_site.label_atom_id"), comp=d["_atom_site.label_comp_id"],
            chain=d["_atom_site.label_asym_id"],
            res=(int(d["_atom_site.label_seq_id"]) if d["_atom_site.label_seq_id"] != "." else 0),
            x=float(d["_atom_site.Cartn_x"]), y=float(d["_atom_site.Cartn_y"]),
            z=float(d["_atom_site.Cartn_z"]),
            plddt=float(d["_atom_site.B_iso_or_equiv"])))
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


def verify_inputs(af3_root):
    """Check the 4 packaged input JSONs against the submitted job_request.json and the rules."""
    checks = {}
    for cond in ORDER:
        c = CONDITIONS[cond]
        d = os.path.join(af3_root, c["dir"])
        jr_path = os.path.join(d, c["stem"] + "_job_request.json")
        raw = json.load(open(jr_path))
        jr = (raw if isinstance(raw, list) else [raw])[0]
        packaged = json.load(open(os.path.join(PKG, "inputs", c["input_json"])))
        pj = (packaged if isinstance(packaged, list) else [packaged])[0]
        prot = [s for s in jr["sequences"] if "proteinChain" in s][0]["proteinChain"]
        nuc = [s for s in jr["sequences"] if "rnaSequence" in s]
        ions = [s for s in jr["sequences"] if "ion" in s]
        tdir = os.path.join(d, "templates")
        entry = dict(
            condition=cond, job_name=jr["name"], seed=str(jr["modelSeeds"][0]),
            seed_expected=c["seed"], name_expected=c["job"],
            input_file=c["input_json"], input_sha256=sha256(os.path.join(PKG, "inputs", c["input_json"])),
            packaged_input_identical=(packaged == raw),
            protein_len=len(prot["sequence"]), protein_equals_ORF=(prot["sequence"] == PROTEIN),
            useStructureTemplate=prot.get("useStructureTemplate"),
            n_proteinChain=sum(1 for s in jr["sequences"] if "proteinChain" in s),
            n_rnaSequence=len(nuc), n_ions=len(ions),
            ion=(ions[0]["ion"]["ion"] if ions else None),
            template_dir_present=os.path.isdir(tdir),
            dialect=jr.get("dialect"), version=jr.get("version"),
            n_sequences=len(jr["sequences"]))
        if c["has_rna"]:
            entry["rna_seq_matches"] = nuc[0]["rnaSequence"]["sequence"] == c["rna_seq"]
            entry["rna_len"] = len(nuc[0]["rnaSequence"]["sequence"])
        else:
            entry["rna_len"] = 0
        checks[cond] = entry
        assert entry["job_name"] == c["job"] and entry["seed"] == c["seed"], entry
        assert entry["packaged_input_identical"], ("packaged input differs from job_request", cond)
        assert entry["protein_equals_ORF"] and entry["useStructureTemplate"] is False, entry
        assert entry["template_dir_present"] is False, ("templates dir present", cond)
        assert entry["dialect"] == "alphafoldserver" and entry["version"] == 3, entry
        assert entry["n_ions"] == 1 and entry["ion"] == "ZN"
        assert entry["n_rnaSequence"] == (1 if c["has_rna"] else 0)
        if c["has_rna"]:
            assert entry["rna_seq_matches"]
    return checks


def analyze_model(af3_root, cond, m):
    c = CONDITIONS[cond]
    d = os.path.join(af3_root, c["dir"])
    stem = c["stem"]
    s = json.load(open(os.path.join(d, f"{stem}_summary_confidences_{m}.json")))
    fd = json.load(open(os.path.join(d, f"{stem}_full_data_{m}.json")))
    cif_path = os.path.join(d, f"{stem}_model_{m}.cif")
    cif_text = open(cif_path).read()
    atoms = load_cif(cif_path)

    # ------------------------------------------------------------------ chain verification
    by_chain = {}
    for a in atoms:
        by_chain.setdefault(a["chain"], []).append(a)
    out_chain_ids = sorted(by_chain.keys())
    seqs, comps, heavy = {}, {}, {}
    for ch, al in by_chain.items():
        if any(a["el"] == "ZN" for a in al):
            seqs[ch] = "ZN"
        else:
            seqs[ch] = seq_from_atoms(atoms, ch)
        comps[ch] = dict(Counter(a["comp"] for a in al))
        heavy[ch] = len(al)

    assert seqs["A"] == PROTEIN, (cond, m, "chain A sequence mismatch")
    assert seqs["B"] == "ZN" and heavy["B"] == 1, (cond, m, "chain B is not a single ZN ion")
    if c["has_rna"]:
        assert seqs["C"] == c["rna_seq"], (cond, m, "chain C RNA sequence mismatch")
    assert out_chain_ids == (["A", "B", "C"] if c["has_rna"] else ["A", "B"]), (cond, m, out_chain_ids)

    chain_to_role = {"A": "protein", "B": "zn"}
    if c["has_rna"]:
        chain_to_role["C"] = "rna"
    input_order = ["protein", "rna", "zn"] if c["has_rna"] else ["protein", "zn"]
    output_order_by_id = [chain_to_role[ch] for ch in out_chain_ids]
    rearranged = output_order_by_id != input_order

    # token / atom counts from full_data
    tokch = np.array(fd["token_chain_ids"])
    atomch = np.array(fd["atom_chain_ids"])
    token_counts = {ch: int((tokch == ch).sum()) for ch in out_chain_ids}
    atom_counts_fd = {ch: int((atomch == ch).sum()) for ch in out_chain_ids}
    assert token_counts == c["expected_tokens"], (cond, m, token_counts, c["expected_tokens"])
    assert atom_counts_fd == heavy, (cond, m, atom_counts_fd, heavy)
    assert atom_counts_fd["A"] == c["expected_atoms_A"], (cond, m, atom_counts_fd["A"])
    assert list(s["chain_ids"]) == out_chain_ids, (cond, m, s["chain_ids"], out_chain_ids)

    # ------------------------------------------------------------------ summary confidence
    cidx = {ch: i for i, ch in enumerate(out_chain_ids)}
    cpi = s["chain_pair_iptm"]
    cpm = s["chain_pair_pae_min"]

    def pair_iptm(ch1, ch2):
        i, j = cidx[ch1], cidx[ch2]
        v = cpi[i][j]
        return None if v is None else float(v)

    def pair_pae_sum(ch1, ch2):
        i, j = cidx[ch1], cidx[ch2]
        v = cpm[i][j]
        return None if v is None else float(v)

    chain_iptm = {ch: float(s["chain_iptm"][cidx[ch]]) for ch in out_chain_ids}
    chain_ptm = {ch: (None if s["chain_ptm"][cidx[ch]] is None else float(s["chain_ptm"][cidx[ch]]))
                 for ch in out_chain_ids}

    # PAE matrix minima / medians (from full_data; rows = token i, columns = token j)
    pae = np.array(fd["pae"], dtype=float)
    tok_idx = {ch: np.where(tokch == ch)[0] for ch in out_chain_ids}
    A_tok = tok_idx["A"]
    Z_tok = tok_idx["B"]

    if c["has_rna"]:
        R_tok = tok_idx["C"]
        pae_min_A_to_RNA = round(float(pae[np.ix_(A_tok, R_tok)].min()), 2)
        pae_min_RNA_to_A = round(float(pae[np.ix_(R_tok, A_tok)].min()), 2)
        pae_median_A_to_RNA = round(float(np.median(pae[np.ix_(A_tok, R_tok)])), 2)
        pae_median_RNA_to_A = round(float(np.median(pae[np.ix_(R_tok, A_tok)])), 2)
        crosscheck_A_to_RNA = round(float(pair_pae_sum("A", "C")), 2)
        assert abs(crosscheck_A_to_RNA - pae_min_A_to_RNA) <= 0.15, (cond, m, crosscheck_A_to_RNA, pae_min_A_to_RNA)
    else:
        pae_min_A_to_RNA = pae_min_RNA_to_A = pae_median_A_to_RNA = pae_median_RNA_to_A = None
        crosscheck_A_to_RNA = None
    pae_min_A_to_ZN = round(float(pae[np.ix_(A_tok, Z_tok)].min()), 2)
    pae_min_ZN_to_A = round(float(pae[np.ix_(Z_tok, A_tok)].min()), 2)
    pae_median_A_to_ZN = round(float(np.median(pae[np.ix_(A_tok, Z_tok)])), 2)
    crosscheck_A_to_ZN = round(float(pair_pae_sum("A", "B")), 2)
    assert abs(crosscheck_A_to_ZN - pae_min_A_to_ZN) <= 0.15, (cond, m, crosscheck_A_to_ZN, pae_min_A_to_ZN)

    # ------------------------------------------------------------------ atoms by role
    A = by_chain["A"]
    Z = by_chain["B"]
    R = by_chain["C"] if c["has_rna"] else []

    XA = coords(A)
    XZ = coords(Z)
    XR = coords(R) if R else np.zeros((0, 3))

    # ---- pLDDT
    plddt_protein_all = round(float(np.mean([a["plddt"] for a in A])), 2)
    plddt_protein_CA = round(float(np.mean([a["plddt"] for a in A if a["atom"] == "CA"])), 2)
    plddt_ppr_array = round(float(np.mean([a["plddt"] for a in A if PPR_ARRAY[0] <= a["res"] <= PPR_ARRAY[1]])), 2)
    plddt_deam_module = round(float(np.mean([a["plddt"] for a in A if DEAM_MODULE[0] <= a["res"] <= DEAM_MODULE[1]])), 2)
    plddt_pf14424_hit = round(float(np.mean([a["plddt"] for a in A if PF14424_HIT[0] <= a["res"] <= PF14424_HIT[1]])), 2)
    plddt_zn = round(float(Z[0]["plddt"]), 2)
    plddt_rna = round(float(np.mean([a["plddt"] for a in R])), 2) if R else None
    plddt_rna_p = round(float(np.mean([a["plddt"] for a in R if a["atom"] == "P"])), 2) if R else None

    # ---- protein-RNA contacts (all heavy atoms)
    if R:
        D = dmat(XA, XR)
        contacts_lt4 = int((D < 4.0).sum())
        contacts_lt2 = int((D < 2.0).sum())
        contacts_lt15 = int((D < 1.5).sum())
        min_idx = np.unravel_index(int(D.argmin()), D.shape)
        min_dist = round(float(D[min_idx]), 2)
        pa = A[min_idx[0]]
        ra = R[min_idx[1]]
        min_pair = dict(protein_res=int(pa["res"]), protein_aa=pa["comp"], protein_atom=pa["atom"],
                        rna_res=int(ra["res"]), rna_comp=ra["comp"], rna_atom=ra["atom"], dist=min_dist)
        sub2 = []
        for i, j in np.argwhere(D < 2.0):
            p2 = A[i]
            r2 = R[j]
            sub2.append(dict(protein_res=int(p2["res"]), protein_aa=p2["comp"], protein_atom=p2["atom"],
                             rna_res=int(r2["res"]), rna_comp=r2["comp"], rna_atom=r2["atom"],
                             dist=round(float(D[i, j]), 2)))
        sub2.sort(key=lambda x: x["dist"])
        contact_res = sorted(set(int(A[i]["res"]) for i, j in np.argwhere(D < 4.0)))
        contact_nts = sorted(set(int(R[j]["res"]) for i, j in np.argwhere(D < 4.0)))
        per_rna_nt_contacts = {}
        for nt in range(1, 13):
            jj = [j for j, a in enumerate(R) if a["res"] == nt]
            per_rna_nt_contacts[str(nt)] = int((D[:, jj] < 4.0).sum()) if jj else 0
        # interaction energy-like interface size: min distance per RNA nucleotide
        per_rna_nt_min = {}
        for nt in range(1, 13):
            jj = [j for j, a in enumerate(R) if a["res"] == nt]
            per_rna_nt_min[str(nt)] = round(float(D[:, jj].min()), 2) if jj else None
    else:
        D = None
        contacts_lt4 = contacts_lt2 = contacts_lt15 = None
        min_dist = None
        min_pair = None
        sub2 = []
        contact_res = []
        contact_nts = []
        per_rna_nt_contacts = None
        per_rna_nt_min = None

    # ---- ZN geometry
    Zn = Z[0]
    XZn = np.array([[Zn["x"], Zn["y"], Zn["z"]]])
    dA = np.sqrt(((XA - XZn) ** 2).sum(1))
    zn_protein_min = round(float(dA.min()), 2)
    pbest = A[int(dA.argmin())]
    zn_protein_min_pair = dict(res=int(pbest["res"]), aa=pbest["comp"], atom=pbest["atom"], dist=zn_protein_min)
    zn_shell_lt3A = sorted(
        [dict(res=int(a["res"]), aa=a["comp"], atom=a["atom"], dist=round(float(d), 2))
         for a, d in zip(A, dA) if d < 3.0], key=lambda x: x["dist"])

    def zn_to_res(res):
        sel = [(a, float(d)) for a, d in zip(A, dA) if a["res"] == res]
        if not sel:
            return None
        a, d = min(sel, key=lambda t: t[1])
        return dict(min=round(d, 2), atom=a["atom"], aa=a["comp"])
    def zn_to_atom(res, atom):
        sel = [(a, float(d)) for a, d in zip(A, dA) if a["res"] == res and a["atom"] == atom]
        if not sel:
            return None
        return round(sel[0][1], 2)

    zn_res = {f"res{r}": zn_to_res(r) for r in ZN_MOTIF_RESIDUES + [ZN_NONCOORD_HIS]}
    zn_cxxc_min = round(min(zn_res["res549"]["min"], zn_res["res552"]["min"]), 2)
    zn_hae_min = round(min(zn_res["res524"]["min"], zn_res["res526"]["min"]), 2)
    if R:
        dR = np.sqrt(((XR - XZn) ** 2).sum(1))
        zn_rna_min = round(float(dR.min()), 2)
        rbest = R[int(dR.argmin())]
        zn_rna_min_pair = dict(rna_res=int(rbest["res"]), rna_comp=rbest["comp"], rna_atom=rbest["atom"], dist=zn_rna_min)
    else:
        zn_rna_min = None
        zn_rna_min_pair = None

    # ---- residue profile (protein)
    prof_plddt = []
    prof_mindist = []
    for r in range(1, 577):
        ia = [i for i, a in enumerate(A) if a["res"] == r]
        prof_plddt.append(round(float(np.mean([A[i]["plddt"] for i in ia])), 2))
        if R:
            # keep the unrounded per-model minimum distance; thresholds (contact frequency)
            # and the condition mean are computed from this raw value and rounded only for output
            # (v1.2.0 fix: rounding before thresholding misclassified 3 residues: cob378shuf 96, 275;
            #  cob382unedA 166)
            prof_mindist.append(float(D[ia].min()))
        else:
            prof_mindist.append(None)

    row = dict(
        condition=cond, short=c["short"], model=m, seed=c["seed"], job_name=c["job"], label=c["label"],
        rna_seq=c["rna_seq"],
        n_models_condition=5,
        iptm=float(s["iptm"]), ptm=float(s["ptm"]), ranking_score=float(s.get("ranking_score")),
        has_clash=float(s["has_clash"]), fraction_disordered=float(s.get("fraction_disordered", 0.0)),
        chain_ids=list(s["chain_ids"]), output_chain_order_by_id=output_order_by_id,
        input_chain_order=input_order, chain_order_rearranged=bool(rearranged),
        chain_map={ch: chain_to_role[ch] for ch in out_chain_ids},
        seqs_from_cif=seqs, token_counts=token_counts, atom_counts=atom_counts_fd,
        chain_iptm=chain_iptm, chain_ptm=chain_ptm,
        pair_iptm_A_ZN=pair_iptm("A", "B"),
        pair_iptm_A_RNA=(pair_iptm("A", "C") if c["has_rna"] else None),
        pair_iptm_ZN_RNA=(pair_iptm("B", "C") if c["has_rna"] else None),
        pair_pae_min_A_to_ZN=pair_pae_sum("A", "B"),
        pair_pae_min_A_to_RNA=(pair_pae_sum("A", "C") if c["has_rna"] else None),
        pae_min_A_to_RNA=pae_min_A_to_RNA, pae_min_RNA_to_A=pae_min_RNA_to_A,
        pae_median_A_to_RNA=pae_median_A_to_RNA, pae_median_RNA_to_A=pae_median_RNA_to_A,
        pae_min_A_to_RNA_summary_crosscheck=crosscheck_A_to_RNA,
        pae_min_A_to_ZN=pae_min_A_to_ZN, pae_min_ZN_to_A=pae_min_ZN_to_A,
        pae_median_A_to_ZN=pae_median_A_to_ZN,
        pae_min_A_to_ZN_summary_crosscheck=crosscheck_A_to_ZN,
        plddt_protein_all=plddt_protein_all, plddt_protein_CA=plddt_protein_CA,
        plddt_ppr_array=plddt_ppr_array, plddt_deam_module=plddt_deam_module,
        plddt_pf14424_hit=plddt_pf14424_hit,
        plddt_rna=plddt_rna, plddt_rna_P=plddt_rna_p, plddt_zn=plddt_zn,
        contacts_lt4=contacts_lt4, contacts_lt2=contacts_lt2, contacts_lt15=contacts_lt15,
        min_prot_rna_dist=min_dist, min_prot_rna_pair=min_pair,
        n_contact_res=(len(contact_res) if R else None), contact_res=contact_res,
        contact_nts=contact_nts, per_rna_nt_contacts=per_rna_nt_contacts,
        per_rna_nt_min=per_rna_nt_min, sub2_pairs=sub2,
        zn=dict(
            zn_plddt=plddt_zn,
            zn_protein_min=zn_protein_min, zn_protein_min_pair=zn_protein_min_pair,
            zn_protein_shell_lt3A=zn_shell_lt3A,
            zn_rna_min=zn_rna_min, zn_rna_min_pair=zn_rna_min_pair,
            zn_H524=zn_res["res524"], zn_E526=zn_res["res526"], zn_H546=zn_res["res546"],
            zn_C549=zn_res["res549"], zn_C552=zn_res["res552"],
            zn_cxxc_min=zn_cxxc_min, zn_hae_min=zn_hae_min,
            zn_H524_NE2=zn_to_atom(524, "NE2"), zn_E526_OE1=zn_to_atom(526, "OE1"),
            zn_C549_SG=zn_to_atom(549, "SG"), zn_C552_SG=zn_to_atom(552, "SG"),
        ),
    )
    return row, dict(plddt=prof_plddt, min_dist_rna=prof_mindist)


def rng(v):
    v = [x for x in v if x is not None]
    if not v:
        return None
    return [round(float(min(v)), 3), round(float(max(v)), 3)]


def rnd_mean(v):
    v = [x for x in v if x is not None]
    if not v:
        return None
    return round(float(np.mean(v)), 3)


SCALAR_METRICS = [
    "iptm", "ptm", "ranking_score", "pair_iptm_A_ZN", "pair_iptm_A_RNA", "pair_iptm_ZN_RNA",
    "pae_min_A_to_ZN", "pae_min_ZN_to_A", "pae_median_A_to_ZN",
    "pae_min_A_to_RNA", "pae_min_RNA_to_A", "pae_median_A_to_RNA", "pae_median_RNA_to_A",
    "plddt_protein_all", "plddt_protein_CA", "plddt_ppr_array", "plddt_deam_module",
    "plddt_pf14424_hit", "plddt_rna", "plddt_rna_P", "plddt_zn",
    "contacts_lt4", "contacts_lt2", "contacts_lt15", "min_prot_rna_dist", "n_contact_res",
]
ZN_METRICS = ["zn_protein_min", "zn_rna_min", "zn_cxxc_min", "zn_hae_min"]
ZN_RES_METRICS = ["zn_H524", "zn_E526", "zn_H546", "zn_C549", "zn_C552"]


def condition_summary(rows):
    out = {}
    for cond in ORDER:
        rr = [r for r in rows if r["condition"] == cond]
        s = {"n_models": len(rr), "ranges": {}, "means": {}}

        def put(key, vals):
            vals = [v for v in vals if v is not None]
            if not vals:
                s["ranges"][key] = None
                s["means"][key] = None
                return
            s["ranges"][key] = rng(vals)
            s["means"][key] = round(float(np.mean(vals)), 3)

        for k in SCALAR_METRICS:
            put(k, [r.get(k) for r in rr])
        for k in ZN_METRICS:
            put(k, [r["zn"].get(k) for r in rr])
        for k in ZN_RES_METRICS:
            put(k, [r["zn"][k]["min"] if r["zn"].get(k) else None for r in rr])
        s["contact_res_union"] = sorted(set(x for r in rr for x in (r["contact_res"] or [])))
        s["contact_res_core_all5"] = (sorted(set.intersection(*[set(r["contact_res"]) for r in rr]))
                                      if rr and all(r["contact_res"] is not None for r in rr) else [])
        s["contact_nts_union"] = sorted(set(x for r in rr for x in (r["contact_nts"] or [])))
        s["sub2_model_count"] = int(sum(1 for r in rr if (r["contacts_lt2"] or 0) > 0))
        s["sub2_pair_total"] = int(sum(r["contacts_lt2"] or 0 for r in rr))
        s["models_min_lt2"] = [r["model"] for r in rr if r["min_prot_rna_dist"] is not None and r["min_prot_rna_dist"] < 2.0]
        s["models_min_lt1_5"] = [r["model"] for r in rr if r["min_prot_rna_dist"] is not None and r["min_prot_rna_dist"] < 1.5]
        s["models_has_clash_nonzero"] = [r["model"] for r in rr if r["has_clash"] != 0.0]
        out[cond] = s
    return out


COMPARE_METRICS = [
    "iptm", "ptm", "ranking_score", "pair_iptm_A_ZN", "pair_iptm_A_RNA",
    "pae_min_A_to_ZN", "pae_min_A_to_RNA", "pae_min_RNA_to_A",
    "pae_median_A_to_RNA", "pae_median_RNA_to_A",
    "plddt_protein_all", "plddt_protein_CA", "plddt_ppr_array", "plddt_deam_module",
    "plddt_pf14424_hit", "plddt_rna", "plddt_zn",
    "contacts_lt4", "contacts_lt2", "min_prot_rna_dist", "n_contact_res",
    "zn_protein_min", "zn_rna_min", "zn_cxxc_min",
]
DIRECTION = {
    "iptm": 1, "ptm": 1, "ranking_score": 1, "pair_iptm_A_ZN": 1, "pair_iptm_A_RNA": 1,
    "pae_min_A_to_ZN": -1, "pae_min_A_to_RNA": -1, "pae_min_RNA_to_A": -1,
    "pae_median_A_to_RNA": -1, "pae_median_RNA_to_A": -1,
    "plddt_protein_all": 1, "plddt_protein_CA": 1, "plddt_ppr_array": 1, "plddt_deam_module": 1,
    "plddt_pf14424_hit": 1, "plddt_rna": 1, "plddt_zn": 1,
    "contacts_lt4": 1, "contacts_lt2": -1, "min_prot_rna_dist": 1, "n_contact_res": 1,
    "zn_protein_min": 1, "zn_rna_min": -1, "zn_cxxc_min": -1,
}


def get_val(r, k):
    if k in ZN_METRICS:
        return r["zn"].get(k)
    if k in ZN_RES_METRICS:
        return r["zn"][k]["min"] if r["zn"].get(k) else None
    return r.get(k)


def compare(rows, a, b, metrics=None):
    """Compare condition a vs b over 5 models each (different single seeds; pseudo-replicates)."""
    metrics = metrics or COMPARE_METRICS
    ra = [r for r in rows if r["condition"] == a]
    rb = [r for r in rows if r["condition"] == b]
    out = {"condition_a": a, "condition_b": b}
    for k in metrics:
        va = [get_val(r, k) for r in ra if get_val(r, k) is not None]
        vb = [get_val(r, k) for r in rb if get_val(r, k) is not None]
        if len(va) != 5 or len(vb) != 5:
            continue
        ma, mb = float(np.mean(va)), float(np.mean(vb))
        sep = (min(va) > max(vb)) or (max(va) < min(vb))
        n_a_gt_b = int(sum(1 for x in va for y in vb if x > y))
        n_a_lt_b = int(sum(1 for x in va for y in vb if x < y))
        item = dict(mean_a=round(ma, 3), mean_b=round(mb, 3),
                    range_a=[round(float(min(va)), 3), round(float(max(va)), 3)],
                    range_b=[round(float(min(vb)), 3), round(float(max(vb)), 3)],
                    higher_mean=("a" if ma > mb else ("b" if mb > ma else "tie")),
                    complete_separation=bool(sep),
                    n_cross_pairs_a_gt_b=n_a_gt_b, n_cross_pairs_total=25,
                    a_range_outside_b=bool(sep and (min(va) > max(vb))),
                    b_range_outside_a=bool(sep and (max(va) < min(vb))))
        d = DIRECTION.get(k)
        if d is not None:
            item["direction"] = d
            item["a_better_in_n_of_25_pairs"] = int(n_a_gt_b if d > 0 else n_a_lt_b)
        out[k] = item
    out["exact_permutation_p_one_sided_if_complete_separation"] = round(1 / 252, 5)
    out["exact_permutation_p_two_sided_if_complete_separation"] = round(2 / 252, 5)
    out["note"] = "5 models per condition share one seed per job; models are pseudo-replicates, not biological replicates"
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--af3-root", default=os.path.join(os.path.dirname(os.path.dirname(PKG)),
                                                       "research", "conjecture-142"))
    args = ap.parse_args()
    af3_root = os.path.abspath(args.af3_root)
    assert os.path.isdir(af3_root), af3_root

    input_checks = verify_inputs(af3_root)

    # templates check across all 20 CIFs and output dirs
    template_dirs = [cond for cond in ORDER
                     if os.path.isdir(os.path.join(af3_root, CONDITIONS[cond]["dir"], "templates"))]
    ma_rows = {}
    cif_files = []
    for cond in ORDER:
        c = CONDITIONS[cond]
        for m in range(5):
            p = os.path.join(af3_root, c["dir"], f"{c['stem']}_model_{m}.cif")
            cif_files.append(p)
            ma_rows[f"{cond}_m{m}"] = sum(1 for l in open(p).read().splitlines() if "_ma_template" in l)
    assert len(template_dirs) == 0 and sum(ma_rows.values()) == 0 and len(cif_files) == 20

    rows, profiles = [], {cond: {"plddt": [], "min_dist_rna": []} for cond in ORDER}
    for cond in ORDER:
        for m in range(5):
            row, prof = analyze_model(af3_root, cond, m)
            rows.append(row)
            profiles[cond]["plddt"].append(prof["plddt"])
            profiles[cond]["min_dist_rna"].append(prof["min_dist_rna"])
    assert len(rows) == 20

    rearranged = {}
    for cond in ORDER:
        rr = [r for r in rows if r["condition"] == cond]
        rearranged[cond] = dict(
            input_chain_order=rr[0]["input_chain_order"],
            output_chain_order_by_id=rr[0]["output_chain_order_by_id"],
            chain_map=rr[0]["chain_map"],
            all_5_models_identical=bool(len(set(json.dumps(r["chain_map"], sort_keys=True) for r in rr)) == 1),
            rearranged=bool(rr[0]["chain_order_rearranged"]))

    summaries = condition_summary(rows)

    # residue profiles: condition means across 5 models
    res_profiles = {}
    for cond in ORDER:
        P = np.array(profiles[cond]["plddt"])
        rp = dict(
            plddt_mean=[round(float(x), 2) for x in P.mean(0)],
            plddt_min=[round(float(x), 2) for x in P.min(0)],
            plddt_max=[round(float(x), 2) for x in P.max(0)],
        )
        if CONDITIONS[cond]["has_rna"]:
            Dm = np.array(profiles[cond]["min_dist_rna"])  # unrounded per-model minima (5 x 576)
            rp["min_dist_rna_mean"] = [round(float(x), 2) for x in Dm.mean(0)]
            rp["contact_freq_lt4"] = [round(float(x), 2) for x in (Dm < 4.0).mean(0)]
            rp["contact_freq_lt2"] = [round(float(x), 2) for x in (Dm < 2.0).mean(0)]
        res_profiles[cond] = rp

    # comparisons
    comparisons = {
        "edit_vs_shuf": compare(rows, "cob378edit", "cob378shuf"),
        "edit_vs_uneda": compare(rows, "cob378edit", "cob382uneda"),
        "shuf_vs_uneda": compare(rows, "cob378shuf", "cob382uneda"),
        "edit_vs_apo": compare(rows, "cob378edit", "apo"),
        "shuf_vs_apo": compare(rows, "cob378shuf", "apo"),
        "uneda_vs_apo": compare(rows, "cob382uneda", "apo"),
    }

    # delta-vs-apo stability branch (mean difference of condition mean minus apo mean)
    def cmean(cond, k):
        return summaries[cond]["means"][k]
    delta_vs_apo = {
        "note": "per-condition mean minus apo mean; 5 pseudo-replicated models per condition, single seed each; "
                "unpaired (different seeds) — descriptive branch, not a significance test",
        "deam_module_plddt": {c: round(cmean(c, "plddt_deam_module") - cmean("apo", "plddt_deam_module"), 2)
                              for c in RNA_CONDS},
        "zn_plddt": {c: round(cmean(c, "plddt_zn") - cmean("apo", "plddt_zn"), 2) for c in RNA_CONDS},
        "ppr_array_plddt": {c: round(cmean(c, "plddt_ppr_array") - cmean("apo", "plddt_ppr_array"), 2)
                            for c in RNA_CONDS},
        "plddt_deam_module": {c: dict(cond_mean=cmean(c, "plddt_deam_module"),
                                       apo_mean=cmean("apo", "plddt_deam_module"),
                                       delta_mean=round(cmean(c, "plddt_deam_module") - cmean("apo", "plddt_deam_module"), 2),
                                       cond_range=summaries[c]["ranges"]["plddt_deam_module"],
                                       apo_range=summaries["apo"]["ranges"]["plddt_deam_module"])
                              for c in RNA_CONDS},
        "direction": {"cob378edit": "increased prediction confidence relative to apo (+14.4; observed RNA-condition-associated)",
                      "cob378shuf": "increased prediction confidence relative to apo (+15.8; observed RNA-condition-associated)",
                      "cob382uneda": "reduced prediction confidence relative to apo (-21.4; observed RNA-condition-associated)"},
    }

    # ---- clash analysis summary (protein-RNA heavy atoms; AF3 has_clash flag vs recomputed)
    clash = dict(
        n_models=20, n_models_with_rna=15,
        n_models_has_clash_0=sum(1 for r in rows if r["has_clash"] == 0.0),
        n_models_min_dist_lt2=sum(1 for r in rows if r["min_prot_rna_dist"] is not None and r["min_prot_rna_dist"] < 2.0),
        n_models_min_dist_lt1_5=sum(1 for r in rows if r["min_prot_rna_dist"] is not None and r["min_prot_rna_dist"] < 1.5),
        n_models_sub2_pairs_gt0=sum(1 for r in rows if (r["contacts_lt2"] or 0) > 0),
        total_sub2_pairs=sum(r["contacts_lt2"] or 0 for r in rows),
        total_sub15_pairs=sum(r["contacts_lt15"] or 0 for r in rows),
        by_condition={cond: dict(
            n_models=len([r for r in rows if r["condition"] == cond]),
            has_rna=CONDITIONS[cond]["has_rna"],
            n_models_has_clash_0=sum(1 for r in rows if r["condition"] == cond and r["has_clash"] == 0.0),
            n_models_min_dist_lt2=sum(1 for r in rows if r["condition"] == cond and r["min_prot_rna_dist"] is not None and r["min_prot_rna_dist"] < 2.0),
            n_models_sub2_pairs_gt0=sum(1 for r in rows if r["condition"] == cond and (r["contacts_lt2"] or 0) > 0),
            sub2_pairs_total=sum(r["contacts_lt2"] or 0 for r in rows if r["condition"] == cond),
            min_prot_rna_dist_range=rng([r["min_prot_rna_dist"] for r in rows if r["condition"] == cond]),
            sub2_pairs_range=rng([r["contacts_lt2"] for r in rows if r["condition"] == cond]),
            models=[dict(model=r["model"], min_prot_rna_dist=r["min_prot_rna_dist"],
                         contacts_lt2=r["contacts_lt2"], contacts_lt15=r["contacts_lt15"],
                         has_clash=r["has_clash"], min_prot_rna_pair=r["min_prot_rna_pair"])
                    for r in rows if r["condition"] == cond],
        ) for cond in ORDER},
        definition="heavy-atom protein-RNA atom pairs within 2.0 A (AF3 summary has_clash is 0.0 for all 20 models; "
                   "the apo job has no RNA so no protein-RNA pairs). The flag does not detect these overlaps.",
        sub2_pair_residue_counts=(dict(Counter(p["protein_res"] for r in rows for p in (r["sub2_pairs"] or [])))),
        sub2_pair_residue_top=sorted(
            [(res, int(n)) for res, n in Counter(p["protein_res"] for r in rows for p in (r["sub2_pairs"] or [])).items()],
            key=lambda x: (-x[1], x[0]))[:12],
    )

    # ---- ZN geometry summary
    zn_geometry = dict(
        note="ZN ion (chain B) distances to the Zn-coordinating motif HAE524/E526 and C549/C552 (CISC motif), "
             "to H546 (not coordinating), to the closest protein atom and to the RNA (chain C) when present.",
        per_model={f"{r['condition']}_m{r['model']}": r["zn"] for r in rows},
        ranges_by_condition={cond: {k: summaries[cond]["ranges"].get(k) for k in
                                    ["zn_protein_min", "zn_rna_min", "zn_cxxc_min", "zn_hae_min",
                                     "zn_H524", "zn_E526", "zn_H546", "zn_C549", "zn_C552", "plddt_zn"]}
                             for cond in ORDER},
        zn_rna_min_by_condition={cond: summaries[cond]["ranges"].get("zn_rna_min") for cond in RNA_CONDS},
        cxxc_zn_min_by_condition={cond: summaries[cond]["ranges"].get("zn_cxxc_min") for cond in ORDER},
    )

    # ---- phase 1 snapshot
    p1_dir = os.path.join(PKG, "data", "phase1")
    phase1 = {}
    for fn, key in [("fusion_family_summary_13.json", "fusion_family_summary_13"),
                    ("template_circularity.json", "template_circularity"),
                    ("af3_input_validation.json", "af3_input_validation"),
                    ("novelty_audit_2026-12-28.json", "novelty_audit"),
                    ("mt_edits_genbank.json", "mt_edits_genbank"),
                    ("pf14424_hits.json", "pf14424_hits")]:
        p = os.path.join(p1_dir, fn)
        if os.path.isfile(p):
            phase1[key] = json.load(open(p))

    domain_architecture = dict(
        protein="GEMP01013975|+2 576 aa (GEMP01 TSA; EukProt v3 EP00397; Hematodinium sp. SG-2012)",
        ppr_array=dict(start=PPR_ARRAY[0], end=PPR_ARRAY[1], length=PPR_ARRAY[1] - PPR_ARRAY[0] + 1,
                       note="6 PF13041 repeats (~36 aa each); state-7 anchors 52/88/123/159/196/232 (Phase 1)"),
        deam_module=dict(start=DEAM_MODULE[0], end=DEAM_MODULE[1], length=DEAM_MODULE[1] - DEAM_MODULE[0] + 1,
                         note="C-terminal deaminase module; includes the PF14424 hit 534-569 and the Zn motif"),
        pf14424_hit=dict(start=PF14424_HIT[0], end=PF14424_HIT[1], dom_score_bits=12.3,
                         note="PF14424 toxin-deaminase HMM domain score 12.3 bits (12.2966)"),
        zn_motif=dict(H524="HAE524", E526="HAE526", C549="CISC549", C552="CISC552",
                      H546="HRPC546 (not Zn-coordinating; 7.8-8.5 A in the RNA jobs)"),
        plddt_definitions=dict(
            ppr_array="all-atom mean pLDDT over residues 50-265",
            deam_module="all-atom mean pLDDT over residues 450-576",
            pf14424_hit="all-atom mean pLDDT over residues 534-569",
            zn="pLDDT of the single ZN ion atom (chain B)",
            rna="all-atom mean pLDDT of chain C (12 nt), RNA jobs only",
            protein_all="all-atom mean pLDDT over all 576 residues (chain A)",
            protein_CA="C-alpha mean pLDDT over all 576 residues (chain A)"),
    )

    # conjecture metadata from the page JSON
    page = json.load(open(os.path.join(os.path.dirname(os.path.dirname(PKG)), "research", "conjecture-142",
                                       "data", "page-142-v1.json")))
    body = page.get("body", {})
    conjecture = dict(
        id=str(page.get("id")), version=page.get("version"), status=page.get("status"),
        released_at=page.get("released_at"), content_sha256=page.get("content_sha256"),
        title=body.get("title"), url="https://conjectures.claude.com/genome-gazing/142",
        section="gene-editors",
        related=body.get("related"))

    verified = dict(
        update=UPDATE_TS,
        package="conj142-ppr-deaminase-audit",
        version="1.2.0",
        v1_2_0_corrections=dict(
            contact_freq_rounding="residue-profile contact frequencies and mean min distances are now computed from "
                                  "unrounded per-model heavy-atom distances (rounded only at output). Fixed: cob378shuf "
                                  "res96 contact_freq_lt4 0.6->0.8 (model m2 3.9983 A); cob378shuf res275 contact_freq_lt4 "
                                  "0.2->0.4 (model m3 3.9983 A); cob382unedA res166 contact_freq_lt2 0.0->0.2 (model m1 1.9966 A). "
                                  "Mean min distances recomputed from the same unrounded values (rounding-only differences of "
                                  "0.01 A at some residues).",
            delta_direction_wording="delta_vs_apo.direction re-worded: 'stabilised'/'destabilised' -> 'increased'/'reduced "
                                   "prediction confidence' (observed RNA-condition-associated).",
            condition_label="cob382uneda label corrected: 'cob 371-378' -> 'cob 371-382'.",
            raw_af3_outputs="raw AF3 coordinates, summary_confidences, full_data and the 20 per-model values are unchanged."),
        conjecture=conjecture,
        protein=dict(name="GEMP01013975|+2", length=576,
                     sha256=sha256(os.path.join(PKG, "inputs", "FUSION_142_GEMP01013975_verified.fasta")),
                     sequence=PROTEIN),
        rna=dict(cob378edit=RNA["cob378edit"], cob378shuf=RNA["cob378shuf"], cob382uneda=RNA["cob382uneda"],
                 compositions=dict(cob378edit=dict(Counter(RNA["cob378edit"])),
                                   cob378shuf=dict(Counter(RNA["cob378shuf"])),
                                   cob382uneda=dict(Counter(RNA["cob382uneda"])))),
        domain_architecture=domain_architecture,
        af3_design=dict(
            n_conditions=4, n_models_per_condition=5, n_models_total=20,
            all_useStructureTemplate_false=all(v["useStructureTemplate"] is False for v in input_checks.values()),
            n_template_dirs=len(template_dirs), ma_template_rows_total=int(sum(ma_rows.values())),
            ma_template_rows_by_model=ma_rows,
            conditions={cond: dict(dir=CONDITIONS[cond]["dir"], job=CONDITIONS[cond]["job"],
                                   seed=CONDITIONS[cond]["seed"], has_rna=CONDITIONS[cond]["has_rna"],
                                   rna_seq=CONDITIONS[cond]["rna_seq"],
                                   label=CONDITIONS[cond]["label"],
                                   input_json=CONDITIONS[cond]["input_json"],
                                   expected_tokens=CONDITIONS[cond]["expected_tokens"],
                                   output_chain_order_by_id=rearranged[cond]["output_chain_order_by_id"],
                                   input_chain_order=rearranged[cond]["input_chain_order"],
                                   chain_map=rearranged[cond]["chain_map"],
                                   rearranged=rearranged[cond]["rearranged"]) for cond in ORDER},
        ),
        input_checks=input_checks,
        chain_verification=dict(
            rule="every model: chain A CA-sequence == GEMP01013975|+2 (576 aa); chain B == single ZN ion (1 atom); "
                 "chain C (RNA jobs) P-sequence == job RNA (12 nt); token counts asserted against full_data "
                 "(A=576, B=1, C=12; apo A=576, B=1); atom counts from mmCIF == full_data atom_chain_ids.",
            n_models_verified=20, all_verified=True,
            rearrangement=rearranged,
            rearrangement_note="In all four jobs the submitted order was protein, rna, ZN (or protein, ZN for apo); "
                               "the output mmCIF has A = protein (576 aa), B = ZN (1 atom), C = RNA (12 nt; RNA jobs). "
                               "All metrics use this verified role map, not the input order."),
        models=rows,
        ranges_means=summaries,
        comparisons=comparisons,
        delta_vs_apo=delta_vs_apo,
        zn_geometry=zn_geometry,
        clash_analysis=clash,
        residue_profiles=res_profiles,
        phase1=phase1,
        hashes=dict(input_files={v["condition"]: dict(file=v["input_file"], sha256=v["input_sha256"])
                                 for v in input_checks.values()}),
    )

    out_path = os.path.join(RESULTS, "verified_numbers.json")
    json.dump(verified, open(out_path, "w"), ensure_ascii=False, indent=1)
    print("wrote", out_path, os.path.getsize(out_path), "bytes")

    # ---- CSV: 20-model table
    csv_path = os.path.join(RESULTS, "af3_20model_table.csv")
    with open(csv_path, "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["condition", "short", "model", "seed", "iptm", "ptm", "ranking_score",
                    "pair_iptm_A_ZN", "pair_iptm_A_RNA",
                    "pae_min_A_to_RNA", "pae_median_A_to_RNA", "pae_min_RNA_to_A",
                    "pae_min_A_to_ZN", "plddt_protein_all", "plddt_protein_CA",
                    "plddt_ppr_array", "plddt_deam_module", "plddt_pf14424_hit",
                    "plddt_rna", "plddt_zn", "contacts_lt4", "contacts_lt2", "contacts_lt15",
                    "min_prot_rna_dist", "n_contact_res", "zn_rna_min", "zn_cxxc_min",
                    "has_clash", "chain_order"])
        for r in rows:
            w.writerow([r["condition"], r["short"], r["model"], r["seed"], r["iptm"], r["ptm"],
                        r["ranking_score"], r["pair_iptm_A_ZN"], r["pair_iptm_A_RNA"],
                        r["pae_min_A_to_RNA"], r["pae_median_A_to_RNA"], r["pae_min_RNA_to_A"],
                        r["pae_min_A_to_ZN"], r["plddt_protein_all"], r["plddt_protein_CA"],
                        r["plddt_ppr_array"], r["plddt_deam_module"], r["plddt_pf14424_hit"],
                        r["plddt_rna"], r["plddt_zn"], r["contacts_lt4"], r["contacts_lt2"],
                        r["contacts_lt15"], r["min_prot_rna_dist"], r["n_contact_res"],
                        r["zn"]["zn_rna_min"], r["zn"]["zn_cxxc_min"], r["has_clash"],
                        ">".join(r["output_chain_order_by_id"])])
    print("wrote", csv_path)

    # ---- CSV: per-residue pLDDT and min distance to RNA (mean across 5 models per condition)
    csv_path2 = os.path.join(RESULTS, "per_residue_plddt_min_dist.csv")
    with open(csv_path2, "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["residue", "plddt_mean_edit", "plddt_mean_shuf", "plddt_mean_uneda", "plddt_mean_apo",
                    "min_dist_rna_edit", "min_dist_rna_shuf", "min_dist_rna_uneda"])
        for i in range(576):
            w.writerow([i + 1,
                        res_profiles["cob378edit"]["plddt_mean"][i],
                        res_profiles["cob378shuf"]["plddt_mean"][i],
                        res_profiles["cob382uneda"]["plddt_mean"][i],
                        res_profiles["apo"]["plddt_mean"][i],
                        res_profiles["cob378edit"]["min_dist_rna_mean"][i],
                        res_profiles["cob378shuf"]["min_dist_rna_mean"][i],
                        res_profiles["cob382uneda"]["min_dist_rna_mean"][i]])
    print("wrote", csv_path2)

    # ---- console summary
    print("models:", len(rows), "| templates dirs:", len(template_dirs),
          "| _ma_template rows:", sum(ma_rows.values()))
    print("rearranged conditions:", [c for c in ORDER if rearranged[c]["rearranged"]])
    print("\n== ranges ==")
    for cond in ORDER:
        s = summaries[cond]
        print(f"{cond:12s} ipTM {s['ranges']['iptm']} A-RNA ipTM {s['ranges']['pair_iptm_A_RNA']} "
              f"A-ZN ipTM {s['ranges']['pair_iptm_A_ZN']} PAE A->RNA {s['ranges']['pae_min_A_to_RNA']} "
              f"med {s['ranges']['pae_median_A_to_RNA']} deam {s['ranges']['plddt_deam_module']} "
              f"PPR {s['ranges']['plddt_ppr_array']} ZN {s['ranges']['plddt_zn']} RNA {s['ranges']['plddt_rna']}")
    print("\n== delta vs apo (deam module pLDDT) ==", delta_vs_apo["deam_module_plddt"])
    print("== delta vs apo (ZN pLDDT) ==", delta_vs_apo["zn_plddt"])
    print("== delta vs apo (PPR pLDDT) ==", delta_vs_apo["ppr_array_plddt"])
    print("\n== clash ==")
    print(f"has_clash==0: {clash['n_models_has_clash_0']}/20; RNA models min<2A: "
          f"{clash['n_models_min_dist_lt2']}/{clash['n_models_with_rna']}; <1.5A: {clash['n_models_min_dist_lt1_5']}; "
          f"pairs<2A total {clash['total_sub2_pairs']}; pairs<1.5A total {clash['total_sub15_pairs']}")


if __name__ == "__main__":
    main()
