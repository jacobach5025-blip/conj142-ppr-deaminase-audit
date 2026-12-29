#!/usr/bin/env python3
# 업데이트: 2026-12-29 21:00 KST
"""06_verify_package.py — verify the #142 local preprint package.

Checks (no network, read-only except an optional --out JSON report):
  * required files exist; 5 figures (PNG 300 dpi + PDF); 8 input JSONs
  * results/verified_numbers.json internal consistency (4 conditions x 5 = 20 models,
    template-free, chain rearrangement 3 RNA conditions, clash totals 20/20 has_clash=0,
    15/15 RNA min<2.0 A, 151 pairs, 40 pairs <1.5 A, delta-vs-apo branch; v1.2.0 unchanged)
  * results/supplement_v1_3_0.json internal consistency (v1.3.0 supplement: 2 conditions x 5 = 10
    models, template-free, 10/10 has_clash=0 yet 10/10 min<2.0 A, 113 pairs, 29 pairs <1.5 A,
    min 0.17 A, same-background Edit 0.760->0.670 / Uned 0.710->0.730, ZN-RNA +0.01 / +10.09 A,
    nearest ZN nucleotide nt11-12(A) not nt3(C 0/5), brief reference match, no p-values)
  * results/supplement_v1_4_0.json internal consistency (v1.4.0 supplement: 2 conditions x 5 = 10
    models at seed 142001, template-free, 10/10 has_clash=0 yet 10/10 min<2.0 A, 121 pairs,
    41 pairs <1.5 A, min 0.16 A, medians Uned_orig 0.740/3.63/0.96/42.24 and Uned_A3C
    0.800/2.66/0.96/40.41, seed correction (cob382uneda and uned_a3c both 142003),
    C-bearing minus A-bearing 3/3 positive, seed variation 31.28/19.36 A, deaminase pLDDT
    seed shift 43.54->75.82 and 54.90->75.94, parents' SHA unchanged, no p-values)
  * MANUSCRIPT_KO.pdf: pages, bytes, SHA-256, per-page update stamp, text margin check,
    glyph coverage per embedded font (0 missing), forbidden string / secret scan
  * text files: update stamp, forbidden degree/exaggeration strings (0 hits), secret patterns (0 hits)
  * git (if repo present): clean working tree, tracked file count, any n_commits >= 1 (v1.2.0)

Usage:
  python3 scripts/06_verify_package.py [--out /path/outside/repo.json]
Exit code 0 if all checks pass, 1 otherwise.
"""
import argparse
import hashlib
import json
import os
import re
import subprocess
import sys

from fontTools.ttLib import TTFont

HERE = os.path.dirname(os.path.abspath(__file__))
PKG = os.path.dirname(HERE)
ROOT = os.path.dirname(os.path.dirname(PKG))
FONT_DIR = os.path.join(ROOT, "reports", "assets", "fonts")
UPDATE_TS = os.environ.get("CONJ142_UPDATE_TS", "2026-12-29 21:00 KST")
STAMP = f"업데이트: {UPDATE_TS}"

# built from code points so that the literal strings never occur in this package
FORBIDDEN = ["Pharm\u002eD\u002e", "\uc138\uacc4 \ucd5c\ucd08", "\ucd5c\ucd08", "world\u0027s first", "\ubaa8\uc21c", "contra\u0064iction"]
# residual mechanism wording that must not remain in the derived JSON / PDF (v1.2.0 terminology cleanup)
RESIDUAL_TERMS = ["stabilis", "unfolded", "unfolding", "\ud3f4\ub529 \ud480\ub9bc"]

REQUIRED = [
    "MANUSCRIPT.md", "MANUSCRIPT_KO.pdf", "README.md", "CITATION.cff", "LICENSE", "LICENSE-DATA",
    "NOTICE.md", "terms_of_use.md", ".gitignore", "requirements.txt",
    "results/verified_numbers.json", "results/af3_20model_table.csv", "results/per_residue_plddt_min_dist.csv",
    "results/independent_audit_v1_2_0.json", "results/supplement_v1_3_0.json",
    "results/supplement_10model_table.csv",
    "results/supplement_v1_4_0.json", "results/supplement_v1_4_0_10model_table.csv",
    "scripts/MANUSCRIPT_template_v1_3_0.md", "scripts/MANUSCRIPT_template_v1_4_0.md",
    "data/phase1/fusion_family_summary_13.json", "data/phase1/template_circularity.json",
    "data/phase1/af3_input_validation.json", "data/phase1/novelty_audit_2026-12-28.json",
    "data/phase1/mt_edits_genbank.json", "data/phase1/pf14424_hits.json",
    "docs/phase1-audit-2026-12-28.md",
    "inputs/README_inputs.md", "inputs/FUSION_142_GEMP01013975_verified.fasta",
    "inputs/AF3_142_sequence_metadata.json",
    "inputs/af3_142_G13975_cob378edit_ZN.json", "inputs/af3_142_G13975_cob378shuf_ZN.json",
    "inputs/af3_142_G13975_cob382unedA_ZN.json", "inputs/af3_142_G13975_apo_ZN.json",
    "inputs/af3_142_G13975_Edit_C3A_ZN.json", "inputs/af3_142_G13975_Uned_A3C_ZN.json",
    "inputs/af3_142_G13975_Uned_orig_ZN_seed142001.json", "inputs/af3_142_G13975_Uned_A3C_ZN_seed142001.json",
    "scripts/01_analyze_af3_20models.py", "scripts/02_make_fig1_domain_ppr.py",
    "scripts/03_make_fig2_rna_interface.py", "scripts/04_make_fig3_zn_clash.py",
    "scripts/05_build_ko_pdf.py", "scripts/06_verify_package.py", "scripts/07_write_manuscript_md.py",
    "scripts/08_analyze_af3_supplement_v1_3_0.py", "scripts/09_make_fig4_cross_substitution.py",
    "scripts/10_analyze_af3_supplement_v1_4_0.py", "scripts/11_make_fig5_two_seed.py",
    "scripts/README.md",
    "figures/fig1_domain_and_ppr_scores.png", "figures/fig1_domain_and_ppr_scores.pdf",
    "figures/fig2_rna_interface_and_pae.png", "figures/fig2_rna_interface_and_pae.pdf",
    "figures/fig3_zn_distance_and_clash_audit.png", "figures/fig3_zn_distance_and_clash_audit.pdf",
    "figures/fig4_cross_substitution_controls.png", "figures/fig4_cross_substitution_controls.pdf",
    "figures/fig5_v140_two_seed_c_vs_a.png", "figures/fig5_v140_two_seed_c_vs_a.pdf",
]

TEXT_FILES = ["MANUSCRIPT.md", "README.md", "NOTICE.md", "CITATION.cff", "LICENSE", "LICENSE-DATA",
              "terms_of_use.md", "inputs/README_inputs.md", "scripts/README.md", "scripts/06_verify_package.py",
              "scripts/01_analyze_af3_20models.py", "scripts/05_build_ko_pdf.py", "scripts/07_write_manuscript_md.py",
              "scripts/02_make_fig1_domain_ppr.py", "scripts/03_make_fig2_rna_interface.py",
              "scripts/04_make_fig3_zn_clash.py", "requirements.txt", ".gitignore",
              "results/independent_audit_v1_2_0.json", "scripts/MANUSCRIPT_template_v1_3_0.md",
              "scripts/MANUSCRIPT_template_v1_4_0.md",
              "scripts/08_analyze_af3_supplement_v1_3_0.py", "scripts/09_make_fig4_cross_substitution.py",
              "scripts/10_analyze_af3_supplement_v1_4_0.py", "scripts/11_make_fig5_two_seed.py"]

SECRET_PATTERNS = {
    "github_token": r"\b(?:ghp|gho|ghu|ghs|ghr)_[A-Za-z0-9]{30,}\b|\bgithub_pat_[A-Za-z0-9_]{30,}\b",
    "openai_sk": r"\bsk-[A-Za-z0-9]{20,}\b",
    "slack_token": r"\bxox[baprs]-[A-Za-z0-9-]{10,}\b",
    "aws_key": r"\bAKIA[0-9A-Z]{16}\b",
    "zenodo_token": r"(?i)zenodo[_-]?token\s*[:=]\s*[A-Za-z0-9]{10,}",
    "phone_kr": r"(?:\+82[ -]?10[ -]?\d{3,4}[ -]?\d{4})|\b010[ -]?\d{4}[ -]?\d{4}\b",
    "email": r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}",
}


def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", default=None, help="optional path (outside the repo) to write the JSON report")
    ap.add_argument("--allow-dirty", action="store_true", help="skip the git clean-working-tree check (pre-commit QA)")
    args = ap.parse_args()

    report = {"package": PKG, "update": UPDATE_TS, "checks": {}, "ok": True}

    # ---------- required files
    missing = [p for p in REQUIRED if not os.path.isfile(os.path.join(PKG, p))]
    report["checks"]["required_files"] = {"n_required": len(REQUIRED), "missing": missing, "ok": not missing}
    if missing:
        report["ok"] = False

    # ---------- figures
    figs = {}
    try:
        from PIL import Image
        for name in ["fig1_domain_and_ppr_scores", "fig2_rna_interface_and_pae", "fig3_zn_distance_and_clash_audit", "fig4_cross_substitution_controls", "fig5_v140_two_seed_c_vs_a"]:
            p = os.path.join(PKG, "figures", name + ".png")
            im = Image.open(p)
            dpi = im.info.get("dpi", (0, 0))
            figs[name] = {"pixels": im.size, "dpi": [round(float(dpi[0]), 1), round(float(dpi[1]), 1)],
                          "bytes": os.path.getsize(p), "png_ok": im.format == "PNG" and round(float(dpi[0])) == 300,
                          "pdf_bytes": os.path.getsize(os.path.join(PKG, "figures", name + ".pdf"))}
        figs_ok = all(v["png_ok"] and v["pdf_bytes"] > 20000 for v in figs.values())
    except Exception as e:  # noqa
        figs_ok = False
        figs["error"] = repr(e)
    report["checks"]["figures"] = {"figures": figs, "ok": figs_ok}
    if not figs_ok:
        report["ok"] = False

    # ---------- verified_numbers.json
    D = json.load(open(os.path.join(PKG, "results", "verified_numbers.json")))
    n_models = len(D["models"])
    conds = sorted(set(m["condition"] for m in D["models"]))
    ma_rows = D["af3_design"]["ma_template_rows_total"]
    n_tdirs = D["af3_design"]["n_template_dirs"]
    all_tf = D["af3_design"]["all_useStructureTemplate_false"]
    clash = D["clash_analysis"]
    rearr = sorted(c for c, v in D["chain_verification"]["rearrangement"].items() if v.get("rearranged"))
    inputs_ok = all(v.get("packaged_input_identical") and v.get("useStructureTemplate") is False
                    and v.get("protein_equals_ORF") and v.get("template_dir_present") is False
                    for v in D["input_checks"].values())
    dv = D["delta_vs_apo"]["deam_module_plddt"]
    json_ok = (n_models == 20 and len(conds) == 4 and ma_rows == 0 and n_tdirs == 0 and all_tf
               and D["chain_verification"].get("n_models_verified") == 20
               and D["chain_verification"].get("all_verified") is True
               and all(m["has_clash"] == 0.0 for m in D["models"])
               and clash["n_models_has_clash_0"] == 20 and clash["n_models_min_dist_lt2"] == 15
               and clash["n_models_min_dist_lt1_5"] == 11 and clash["total_sub2_pairs"] == 151
               and clash["total_sub15_pairs"] == 40
               and rearr == ["cob378edit", "cob378shuf", "cob382uneda"]
               and len(D["input_checks"]) == 4 and inputs_ok
               and abs(dv["cob378edit"] - 14.42) < 0.05 and abs(dv["cob378shuf"] - 15.78) < 0.05
               and abs(dv["cob382uneda"] + 21.39) < 0.05
               and D.get("version") == "1.2.0" and "v1_2_0_corrections" in D
               and not any(t in json.dumps(D["delta_vs_apo"]["direction"]).lower() for t in ("stabilis", "unfolded"))
               and abs(D["residue_profiles"]["cob378shuf"]["contact_freq_lt4"][95] - 0.8) < 1e-9
               and abs(D["residue_profiles"]["cob378shuf"]["contact_freq_lt4"][274] - 0.4) < 1e-9
               and abs(D["residue_profiles"]["cob382uneda"]["contact_freq_lt2"][165] - 0.2) < 1e-9
               and D["comparisons"]["edit_vs_shuf"]["plddt_deam_module"]["n_cross_pairs_a_gt_b"] == 2
               and D["comparisons"]["edit_vs_shuf"]["plddt_zn"]["n_cross_pairs_a_gt_b"] == 2)
    report["checks"]["verified_numbers"] = {
        "n_models": n_models, "conditions": conds, "n_conditions": len(conds),
        "ma_template_rows_total": ma_rows, "n_template_dirs": n_tdirs, "all_useStructureTemplate_false": all_tf,
        "has_clash_zero_models": clash["n_models_has_clash_0"],
        "min_dist_lt2_models": clash["n_models_min_dist_lt2"], "min_dist_lt1_5_models": clash["n_models_min_dist_lt1_5"],
        "sub2_pairs_total": clash["total_sub2_pairs"], "sub15_pairs_total": clash["total_sub15_pairs"],
        "rearranged_conditions": rearr, "n_input_checks": len(D["input_checks"]),
        "delta_vs_apo_deam": dv, "ok": bool(json_ok)}
    if not json_ok:
        report["ok"] = False

    # ---------- supplement_v1_3_0.json (v1.3.0)
    S = json.load(open(os.path.join(PKG, "results", "supplement_v1_3_0.json")))
    s_models = S["models"]
    s_conds = sorted(set(m["condition"] for m in s_models))
    s_med = S["medians"]
    s_sb = S["same_background"]
    s_clash = S["clash_analysis"]
    s_zn = S["zn_nearest_nucleotide"]
    s_boltz = S["cross_engine_boltz2"]
    s_inputs_ok = all(v.get("packaged_input_identical") and v.get("useStructureTemplate") is False
                      and v.get("protein_equals_ORF") and v.get("rna_seq_matches")
                      and v.get("template_dir_present") is False
                      for v in S["input_checks"].values())
    s_brief_ok = all(v.get("matches") is True for v in S["brief_reference_check"].values())
    s_med_ok = (s_med["edit_c3a"] == dict(pair_iptm_A_RNA_median=0.67, pae_min_A_to_RNA_median=5.38,
                                          pair_iptm_A_ZN_median=0.97, zn_rna_min_median=48.36)
                and s_med["uned_a3c"] == dict(pair_iptm_A_RNA_median=0.73, pae_min_A_to_RNA_median=3.38,
                                              pair_iptm_A_ZN_median=0.92, zn_rna_min_median=21.05))
    s_sb_ok = (s_sb["edit"]["metrics"]["pair_iptm_A_RNA"]["parent"]["median"] == 0.76
               and s_sb["edit"]["metrics"]["pair_iptm_A_RNA"]["parent"]["mean"] == 0.77
               and s_sb["edit"]["metrics"]["pair_iptm_A_RNA"]["new"]["median"] == 0.67
               and s_sb["edit"]["metrics"]["zn_rna_min"]["delta_median"] == 0.01
               and s_sb["uned"]["metrics"]["pair_iptm_A_RNA"]["parent"]["median"] == 0.71
               and s_sb["uned"]["metrics"]["pair_iptm_A_RNA"]["new"]["median"] == 0.73
               and s_sb["uned"]["metrics"]["zn_rna_min"]["delta_median"] == 10.09)
    s_zn_ok = (s_zn["edit_c3a"]["nearest_counts"] == {"nt12(A)": 5}
               and s_zn["uned_a3c"]["nearest_counts"] == {"nt11(A)": 2, "nt12(A)": 3}
               and all("nearest_nt" in p and p["nearest_nt"] in (11, 12) for p in s_zn["uned_a3c"]["per_model"])
               and all(p["zn_nt3"] >= 36.2 for p in s_zn["uned_a3c"]["per_model"])
               and all(p["nearest_nt"] in (11, 12) for p in s_zn["parent"]["cob382uneda"]["per_model"]))
    s_boltz_ok = (s_boltz["comparison"]["global_iptm_median_diff_plus"] == 0.014
                  and s_boltz["comparison"]["pair_1_0_median_identical"] == 0.781
                  and s_boltz["edit_c3a"]["global_iptm_median"] == 0.734
                  and s_boltz["uned_a3c"]["global_iptm_median"] == 0.748
                  and s_boltz.get("recomputed_from_raw") is True)
    vn_sha = sha256(os.path.join(PKG, "results", "verified_numbers.json"))
    supp_ok = (S.get("version") == "1.3.0" and len(s_models) == 10 and s_conds == ["edit_c3a", "uned_a3c"]
               and S["template_free"]["ma_template_rows_total"] == 0
               and S["template_free"]["template_dirs_present"] == 0
               and S["template_free"]["job_requests_useStructureTemplate_false"] == "2/2"
               and S["chain_verification"]["n_models_verified"] == 10 and S["chain_verification"]["all_verified"] is True
               and len(S["input_checks"]) == 2 and s_inputs_ok
               and all(m["has_clash"] == 0.0 for m in s_models)
               and len(S["brief_reference_check"]) == 2 and s_brief_ok and s_med_ok
               and s_sb_ok and s_zn_ok and s_boltz_ok
               and s_clash["n_models_has_clash_0"] == 10 and s_clash["n_models_min_dist_lt2"] == 10
               and s_clash["n_models_min_dist_lt1_5"] == 9 and s_clash["total_sub2_pairs"] == 113
               and s_clash["total_sub15_pairs"] == 29 and s_clash["min_distance"] == 0.17
               and S["design"]["no_inferential_p_values"] is True
               and S["window_overlap"]["shared_nt"] == 8
               and S["parent_v1_2_0"]["sha256"] == vn_sha and S["parent_v1_2_0"]["version"] == "1.2.0"
               and S["parent_v1_2_0"]["n_models"] == 20)
    report["checks"]["supplement_v1_3_0"] = {
        "n_models": len(s_models), "conditions": s_conds, "medians": s_med,
        "same_background_delta_edit": s_sb["edit"]["metrics"]["pair_iptm_A_RNA"]["delta_median"],
        "same_background_delta_uned": s_sb["uned"]["metrics"]["pair_iptm_A_RNA"]["delta_median"],
        "zn_rna_delta_edit": s_sb["edit"]["metrics"]["zn_rna_min"]["delta_median"],
        "zn_rna_delta_uned": s_sb["uned"]["metrics"]["zn_rna_min"]["delta_median"],
        "has_clash0": s_clash["n_models_has_clash_0"], "min_lt2": s_clash["n_models_min_dist_lt2"],
        "sub2_pairs": s_clash["total_sub2_pairs"], "sub15_pairs": s_clash["total_sub15_pairs"],
        "min_distance": s_clash["min_distance"], "brief_match": s_brief_ok,
        "parent_v1_2_0_sha_unchanged": S["parent_v1_2_0"]["sha256"] == vn_sha,
        "boltz2_recomputed": s_boltz.get("recomputed_from_raw"), "ok": bool(supp_ok)}
    if not supp_ok:
        report["ok"] = False

    # ---------- supplement_v1_4_0.json (v1.4.0)
    s3_sha = sha256(os.path.join(PKG, "results", "supplement_v1_3_0.json"))
    S4 = json.load(open(os.path.join(PKG, "results", "supplement_v1_4_0.json")))
    m4 = S4["models"]
    c4 = sorted(set(m["condition"] for m in m4))
    med4 = S4["medians"]
    cva = S4["c_vs_a_comparison"]
    sr = S4["seed_replication"]
    zc = S4["zn_catalyst_check"]
    sc = S4["seed_correction"]
    cl4 = S4["clash_analysis"]
    in4_ok = all(v.get("packaged_input_identical") and v.get("useStructureTemplate") is False
                 and v.get("protein_equals_ORF") and v.get("rna_seq_matches")
                 and v.get("template_dir_present") is False
                 and str(v.get("seed")) == "142001"
                 for v in S4["input_checks"].values())
    br4_ok = all(v.get("matches") is True for v in S4["brief_reference_check"].values())
    med4_ok = (med4["uned_orig_142001"]["pair_iptm_A_RNA_median"] == 0.74
               and med4["uned_orig_142001"]["pae_min_A_to_RNA_median"] == 3.63
               and med4["uned_orig_142001"]["pair_iptm_A_ZN_median"] == 0.96
               and med4["uned_orig_142001"]["zn_rna_min_median"] == 42.24
               and med4["uned_a3c_142001"]["pair_iptm_A_RNA_median"] == 0.8
               and med4["uned_a3c_142001"]["pae_min_A_to_RNA_median"] == 2.66
               and med4["uned_a3c_142001"]["pair_iptm_A_ZN_median"] == 0.96
               and med4["uned_a3c_142001"]["zn_rna_min_median"] == 40.41)
    sc_ok = (sc["evidence"]["cob382uneda"]["seeds_in_models"] == ["142003"]
             and sc["evidence"]["uned_a3c"]["seeds_in_models"] == ["142003"]
             and sc["evidence"]["cob378edit"]["seeds_in_models"] == ["142001"]
             and sc["evidence"]["edit_c3a"]["seeds_in_models"] == ["142001"])
    cva_s = cva["summary"]
    cva_ok = (cva_s["n_comparisons"] == 3 and cva_s["n_c_higher_ipTM_median"] == 3
              and cva_s["n_c_lower_PAE_min_median"] == 3 and cva_s["n_c_higher_RNA_plddt_median"] == 3
              and cva_s["ipTM_median_deltas"] == [0.09, 0.06, 0.02]
              and cva_s["pae_min_median_deltas"] == [-1.84, -0.97, -1.08]
              and cva_s["ipTM_cross_pairs_gt"] == [24, 25, 15]
              and cva_s["pae_cross_pairs_lt"] == [25, 24, 20]
              and cva["no_inferential_p_values"] is True)
    sr0, sr1 = sr["pairs"][0]["metrics"], sr["pairs"][1]["metrics"]
    sr_ok = (sr0["zn_rna_min"]["delta_median_142001_minus_142003"] == 31.28
             and sr1["zn_rna_min"]["delta_median_142001_minus_142003"] == 19.36
             and sr0["pair_iptm_A_RNA"]["seed_142003"]["median"] == 0.71
             and sr0["pair_iptm_A_RNA"]["seed_142001"]["median"] == 0.74
             and sr1["pair_iptm_A_RNA"]["seed_142003"]["median"] == 0.73
             and sr1["pair_iptm_A_RNA"]["seed_142001"]["median"] == 0.8
             and sr0["plddt_deam_module"]["seed_142003"]["median"] == 43.54
             and sr0["plddt_deam_module"]["seed_142001"]["median"] == 75.82
             and sr1["plddt_deam_module"]["seed_142003"]["median"] == 54.9
             and sr1["plddt_deam_module"]["seed_142001"]["median"] == 75.94)
    zc_ok = (zc["substitution_shift_within_seed"]["seed_142001_a3c_minus_orig"] == -1.83
             and zc["substitution_shift_within_seed"]["seed_142003_a3c_minus_orig"] == 10.09
             and zc["substituted_nt3_closest_count_seed_142001"] == 0
             and zc["cob378_nt8_closest_count_seed_142001"] == 0)
    cl4_ok = (cl4["n_models_has_clash_0"] == 10 and cl4["n_models_min_dist_lt2"] == 10
              and cl4["n_models_min_dist_lt1_5"] == 8 and cl4["total_sub2_pairs"] == 121
              and cl4["total_sub15_pairs"] == 41 and cl4["min_distance"] == 0.16)
    par4_ok = (S4["prior_versions"]["v1_2_0"]["sha256"] == vn_sha
               and S4["prior_versions"]["v1_3_0"]["sha256"] == s3_sha
               and S4["prior_versions"]["v1_2_0"]["version"] == "1.2.0"
               and S4["prior_versions"]["v1_3_0"]["version"] == "1.3.0")
    supp4_ok = (S4.get("version") == "1.4.0" and len(m4) == 10
                and c4 == ["uned_a3c_142001", "uned_orig_142001"]
                and S4["template_free"]["ma_template_rows_total"] == 0
                and S4["template_free"]["template_dirs_present"] == 0
                and S4["template_free"]["job_requests_useStructureTemplate_false"] == "2/2"
                and S4["chain_verification"]["n_models_verified"] == 10
                and S4["chain_verification"]["all_verified"] is True
                and len(S4["input_checks"]) == 2 and in4_ok
                and all(m["has_clash"] == 0.0 for m in m4)
                and len(S4["brief_reference_check"]) == 2 and br4_ok and med4_ok
                and sc_ok and cva_ok and sr_ok and zc_ok and cl4_ok and par4_ok
                and S4["design"]["no_inferential_p_values"] is True)
    report["checks"]["supplement_v1_4_0"] = {
        "n_models": len(m4), "conditions": c4, "medians": med4,
        "seed_correction_cob382uneda": sc["evidence"]["cob382uneda"]["seeds_in_models"],
        "seed_correction_uned_a3c": sc["evidence"]["uned_a3c"]["seeds_in_models"],
        "c_vs_a_direction": {
            "ipTM": cva_s["n_c_higher_ipTM_median"], "pae": cva_s["n_c_lower_PAE_min_median"],
            "rna_plddt": cva_s["n_c_higher_RNA_plddt_median"],
            "ipTM_deltas": cva_s["ipTM_median_deltas"], "pae_deltas": cva_s["pae_min_median_deltas"]},
        "seed_zn_deltas": [sr0["zn_rna_min"]["delta_median_142001_minus_142003"],
                           sr1["zn_rna_min"]["delta_median_142001_minus_142003"]],
        "seed_deam_shift": [sr0["plddt_deam_module"]["seed_142003"]["median"],
                            sr0["plddt_deam_module"]["seed_142001"]["median"],
                            sr1["plddt_deam_module"]["seed_142003"]["median"],
                            sr1["plddt_deam_module"]["seed_142001"]["median"]],
        "has_clash0": cl4["n_models_has_clash_0"], "min_lt2": cl4["n_models_min_dist_lt2"],
        "sub2_pairs": cl4["total_sub2_pairs"], "sub15_pairs": cl4["total_sub15_pairs"],
        "min_distance": cl4["min_distance"], "brief_match": br4_ok,
        "parents_sha_unchanged": par4_ok, "ok": bool(supp4_ok)}
    if not supp4_ok:
        report["ok"] = False

    # ---------- PDF
    import pymupdf
    pdf_path = os.path.join(PKG, "MANUSCRIPT_KO.pdf")
    doc = pymupdf.open(pdf_path)
    pages = doc.page_count
    W, H = doc[0].rect.width, doc[0].rect.height
    full_text = []
    stamp_pages = 0
    margin_bad = []
    glyph_missing = {}
    fonts_needed = {}
    for f in os.listdir(FONT_DIR):
        if f.startswith("Noto") and f.endswith(".ttf") and "KR" in f:
            cm = set(TTFont(os.path.join(FONT_DIR, f)).getBestCmap().keys())
            fonts_needed[f[:-4]] = cm
    for i, page in enumerate(doc):
        t = page.get_text()
        full_text.append(t)
        if STAMP in t:
            stamp_pages += 1
        for b in page.get_text("blocks"):
            x0, y0, x1, y1 = b[:4]
            if x0 < 38 or x1 > W - 38 or y0 < 28 or y1 > H - 24:
                margin_bad.append({"page": i + 1, "bbox": [round(x0, 1), round(y0, 1), round(x1, 1), round(y1, 1)],
                                   "text": b[4][:40]})
        d = page.get_text("dict")
        for blk in d["blocks"]:
            for line in blk.get("lines", []):
                for span in line.get("spans", []):
                    fname = span["font"].split("+")[-1]
                    cm = fonts_needed.get(fname)
                    for ch in span["text"]:
                        if ch in "\n\r\t \u00a0":
                            continue
                        if ord(ch) == 0 or ch == "\ufffd" or (cm is not None and ord(ch) not in cm):
                            key = f"{fname}: U+{ord(ch):04X}"
                            glyph_missing[key] = glyph_missing.get(key, 0) + 1
    pdf_text = "\n".join(full_text)
    forbidden_hits = {s: pdf_text.count(s) for s in FORBIDDEN}
    residual_hits = {s: pdf_text.lower().count(s) for s in RESIDUAL_TERMS}
    pdf_ok = (stamp_pages == pages and not margin_bad and not glyph_missing
              and all(v == 0 for v in forbidden_hits.values()) and all(v == 0 for v in residual_hits.values())
              and "\x00" not in pdf_text)
    report["checks"]["pdf"] = {
        "path": os.path.relpath(pdf_path, PKG), "pages": pages, "bytes": os.path.getsize(pdf_path),
        "sha256": sha256(pdf_path), "update_stamp_pages": f"{stamp_pages}/{pages}",
        "stamp_string": STAMP,
        "margin_out_of_bounds_blocks": len(margin_bad), "margin_examples": margin_bad[:5],
        "glyph_missing": glyph_missing, "forbidden_hits": forbidden_hits, "residual_term_hits": residual_hits, "nul_chars": pdf_text.count("\x00"),
        "first_page_title_snippet": full_text[0][:180].replace("\n", " "), "ok": bool(pdf_ok)}
    if not pdf_ok:
        report["ok"] = False

    # ---------- text files: stamp, forbidden, secrets
    text_report = {}
    all_text_for_secret = [pdf_text]
    for rel in TEXT_FILES:
        p = os.path.join(PKG, rel)
        if not os.path.isfile(p):
            continue
        t = open(p, errors="replace").read()
        if rel != "scripts/06_verify_package.py":
            all_text_for_secret.append(t)
        fh = {s: t.count(s) for s in FORBIDDEN}
        must_stamp = rel in ("README.md", "MANUSCRIPT.md")
        text_report[rel] = {"forbidden": fh, "has_stamp": STAMP in t, "stamp_required": must_stamp,
                            "forbidden_ok": all(v == 0 for v in fh.values()),
                            "stamp_ok": (STAMP in t) if must_stamp else True}
    text_ok = all(v["forbidden_ok"] and v["stamp_ok"] for v in text_report.values())
    report["checks"]["text_files"] = {"files": text_report, "ok": bool(text_ok)}
    if not text_ok:
        report["ok"] = False

    secret_hits = {}
    blob = "\n".join(all_text_for_secret)
    for name, pat in SECRET_PATTERNS.items():
        hits = re.findall(pat, blob)
        if hits:
            secret_hits[name] = len(hits)
    report["checks"]["secrets_scan"] = {"patterns": list(SECRET_PATTERNS), "hits": secret_hits, "ok": not secret_hits}
    if secret_hits:
        report["ok"] = False

    # ---------- git
    git_dir = os.path.join(PKG, ".git")
    git_report = {}
    if os.path.isdir(git_dir):
        def g(*a):
            return subprocess.run(["git", "-C", PKG, *a], capture_output=True, text=True).stdout.strip()
        commits = g("rev-list", "--count", "HEAD")
        sha = g("rev-parse", "HEAD")
        status = g("status", "--porcelain")
        tracked = g("ls-files").splitlines()
        git_report = {"repo": True, "n_commits": int(commits) if commits.isdigit() else commits, "HEAD": sha,
                      "status_clean": status == "", "tracked_files": len(tracked),
                      "branch": g("rev-parse", "--abbrev-ref", "HEAD")}
        git_ok = (git_report["status_clean"] or args.allow_dirty) and isinstance(git_report["n_commits"], int) and git_report["n_commits"] >= 1
    else:
        git_report = {"repo": False, "note": "no .git yet (commit after verification)"}
        git_ok = True
    report["checks"]["git"] = {**git_report, "ok": bool(git_ok)}
    if not git_ok:
        report["ok"] = False

    # ---------- sha256 manifest of all tracked/package files (excluding .git)
    manifest = {}
    for root, dirs, files in os.walk(PKG):
        dirs[:] = [d for d in dirs if d != ".git"]
        for fn in sorted(files):
            p = os.path.join(root, fn)
            manifest[os.path.relpath(p, PKG)] = sha256(p)
    report["sha256_manifest"] = manifest
    report["n_files_hashed"] = len(manifest)

    # ---------- print summary
    print("=" * 78)
    print("PACKAGE VERIFICATION —", PKG)
    print("=" * 78)
    print(f"overall: {'PASS' if report['ok'] else 'FAIL'}")
    for k, v in report["checks"].items():
        print(f"  [{'ok' if v.get('ok') else 'FAIL'}] {k}")
    p = report["checks"]["pdf"]
    print(f"\nPDF: pages={p['pages']} bytes={p['bytes']} sha256={p['sha256']}")
    print(f"     stamp {p['update_stamp_pages']} | margin violations {p['margin_out_of_bounds_blocks']} | glyph missing {len(p['glyph_missing'])} | forbidden {p['forbidden_hits']} | residual {p['residual_term_hits']}")
    j = report["checks"]["verified_numbers"]
    print(f"JSON: models={j['n_models']} conditions={j['n_conditions']} ma_template={j['ma_template_rows_total']} "
          f"template_dirs={j['n_template_dirs']} has_clash0={j['has_clash_zero_models']}/20 "
          f"min<2A={j['min_dist_lt2_models']}/15 min<1.5A={j['min_dist_lt1_5_models']}/15 sub2={j['sub2_pairs_total']} sub1.5={j['sub15_pairs_total']} rearranged={j['rearranged_conditions']}")
    sp = report["checks"]["supplement_v1_3_0"]
    print(f"SUPPLEMENT v1.3.0: models={sp['n_models']} conds={sp['conditions']} has_clash0={sp['has_clash0']}/10 min<2A={sp['min_lt2']}/10 pairs<2A={sp['sub2_pairs']} pairs<1.5A={sp['sub15_pairs']} min={sp['min_distance']} brief={sp['brief_match']} parent_sha_unchanged={sp['parent_v1_2_0_sha_unchanged']} boltz2={sp['boltz2_recomputed']}")
    sp4 = report["checks"]["supplement_v1_4_0"]
    print(f"SUPPLEMENT v1.4.0: models={sp4['n_models']} conds={sp4['conditions']} seed_correction={sp4['seed_correction_cob382uneda']}/{sp4['seed_correction_uned_a3c']} C-vs-A={sp4['c_vs_a_direction']} seed_zn_deltas={sp4['seed_zn_deltas']} seed_deam_shift={sp4['seed_deam_shift']} has_clash0={sp4['has_clash0']}/10 min<2A={sp4['min_lt2']}/10 pairs<2A={sp4['sub2_pairs']} pairs<1.5A={sp4['sub15_pairs']} min={sp4['min_distance']} brief={sp4['brief_match']} parents_sha_unchanged={sp4['parents_sha_unchanged']}")
    print("TEXT:", {k: v["forbidden"] for k, v in text_report.items() if any(v["forbidden"].values())} or "forbidden 0 in all scanned text files")
    print("SECRETS:", secret_hits or "0 hits")
    print("GIT:", git_report)
    print(f"FILES HASHED: {report['n_files_hashed']}")

    if args.out:
        with open(args.out, "w") as f:
            json.dump(report, f, ensure_ascii=False, indent=1)
        print("wrote", args.out)
    return 0 if report["ok"] else 1


if __name__ == "__main__":
    sys.exit(main())
