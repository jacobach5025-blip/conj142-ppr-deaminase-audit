# Independent computational audit of Claude Conjecture #142 — *Hematodinium* PPR–deaminase fusion GEMP01013975: a four-condition, 20-model AlphaFold 3 template-free test of edited-A, shuffled and unedited-A 12-nt RNAs against an apo-ZN baseline — with a v1.3.0 cross-substitution supplement (Edit_C3A / Uned_A3C, 10 models)

**업데이트: 2026-12-29 13:30 KST** · **Version 1.3.0 — local supplement (not pushed; GitHub main remains v1.1.0; Release v1.0.0 and existing DOI unchanged; no v1.2.0/v1.3.0 Release or Zenodo record)** · **Published record: v1.0.0 (Release v1.0.0 · Zenodo record 25708579)** · **Resource type: Preprint (computational; not peer reviewed; no wet-lab data)**  
**Author:** Gilboda (@gilboda1), Ph.D. · ORCID [0009-0007-7658-6561](https://orcid.org/0009-0007-7658-6561)  
**DOI:** [10.5281/zenodo.25708579](https://doi.org/10.5281/zenodo.25708579) (v1.0.0 Version DOI; Concept DOI [10.5281/zenodo.25708578](https://doi.org/10.5281/zenodo.25708578); Zenodo record <https://zenodo.org/records/25708579>)  
**Status:** published record v1.0.0 — GitHub [jacobach5025-blip/conj142-ppr-deaminase-audit](https://github.com/jacobach5025-blip/conj142-ppr-deaminase-audit), Release `v1.0.0` (id 500478475); Zenodo record [25708579](https://zenodo.org/records/25708579) (v1.0.0, Preprint). **v1.2.0 local revision (2026-12-28 23:20 KST; not pushed — GitHub main stays at v1.1.0; Release v1.0.0 and existing DOI 10.5281/zenodo.25708579 unchanged; no v1.2.0 Release or Zenodo record):** independent-audit corrections — the same-spacing 1-mismatch (4/5) claim for the 576-aa protein is **retracted** (the 4/5 match belongs to the 610-aa sibling GEMP01010681 reading frame; 576 aa · same spacing = `CUUUAU` 2/5; §3.8); editing-site audit updated (15 A→G retained; 4 cox1 C→U candidates; cob 523/588 recommended excluded — 289-nt gapped alignment; cox3 670 deferred; cob 378 confirmed in HE610756 and HE610757); 970-candidate selection-bias null analysis added (§3.8); repository/code corrections (deaminase cross-pair 2/25, residue contact-frequency rounding, PF14424 29/44 with E ≤ 1e-3, representative-selection wording, residual 'stabilised'/'unfolded' wording removed, rebuild/validator fixes); planned follow-up controls Edit_C3A and Uned_A3C listed as pending — NOT yet run (§4.9). AF3 20-model numbers unchanged except the derived contact-frequency rounding fixes. Prior v1.1.0 major revision on GitHub main (2026-12-28 20:45 KST): terminology corrected (pLDDT changes framed as increased/reduced prediction confidence; RNA-condition differences framed as observed RNA-condition-associated change, with the confound caveat), `has_clash = 0.0` re-framed as local overlaps below the global clash thresholds, single-seed limitation (effectively n = 1 per condition) stated first, the catalytic Zn→RNA distance 45.6–49.1 Å elevated as the lead mechanistic counter-point, C=0 arm = single RNA species limitation added. **v1.3.0 local supplement (2026-12-29 13:30 KST; not pushed — GitHub main stays at v1.1.0; Release v1.0.0 and existing DOI unchanged; no v1.3.0 Release or Zenodo record):** two cross-substitution AF3 controls (2 conditions × 5 models = 10 models, all template-free, chain-verified, `has_clash = 0.0`): **Edit_C3A** (edit background cob 367–378 with cob369 nt3 C→A; `AUAUUUAUUAUA`; seed 142001) and **Uned_A3C** (uned background cob 371–382 with cob373 nt3 A→C; `UUCUUAUAUUAA`; seed 142003). Same-background before/after: cob378edit A–RNA ipTM median **0.760** (mean 0.770; README median typo corrected from 0.77 to 0.76) → Edit_C3A **0.670**, ZN→RNA **48.35 → 48.36 Å (+0.01 Å)**; cob382unedA **0.710** → Uned_A3C **0.730**, ZN→RNA **10.96 → 21.05 Å (+10.09 Å, farther)**. The nearest nucleotide to ZN is 3′-terminal **nt11–12(A)** (nt3(C) 0/5; 36.21–41.48 Å); the **27.31 Å Edit_C3A–Uned_A3C difference reflects different RNA backgrounds and seeds and is NOT an A3C effect**. Deaminase/ZN pLDDT tracks the background, not position 3 (edit background C3 79.58 / A3 83.30; uned background A3 43.54 / C3 54.90). No inferential p-values (single seed, pseudo-replicates, 8-nt window overlap). Boltz-2 cross-engine: global ipTM median +0.014 (mean −0.023, sign reversed), pair [1][0] median 0.781 identical, Zn geometry not reproduced (§3.9).
**Companion methodology preprint (cited as reference [10]):** DOI [10.5281/zenodo.25705162](https://doi.org/10.5281/zenodo.25705162) — *Independent Computational Auditing of AI-Generated Biological Conjectures: A 13-Preprint Protocol, Failure-Mode Taxonomy, and Corpus*.  
**Licence:** text, tables, figures, scripts, derived data CC BY 4.0 (`LICENSE`, `LICENSE-DATA`) · AlphaFold Server output under the AlphaFold Server Output Terms of Use (`terms_of_use.md`)  
**Companion files:** `README.md` · `MANUSCRIPT_KO.pdf` (Korean typeset version) · `results/verified_numbers.json` · `figures/` · `inputs/` · `scripts/` · `docs/phase1-audit-2026-12-28.md`

> **AlphaFold Server Output Terms of Use** apply to all AF3-derived numbers and figures (<https://alphafoldserver.com/output-terms>). No AF3 output coordinates (mmCIF), full-data JSON, PAE matrices or MSAs are redistributed.

---

## Abstract

**Single-seed limitation (stated first).** Each of the four conditions was run with one seed (142001–142004); the 5 models per condition are 5 diffusion samples of that single seed, i.e. effectively n = 1 per condition. Condition effects and seed effects are not separated; every 5/5 or 25/25 statement in this paper is an exploratory descriptive separation, not a count of independent validations. All pLDDT and PAE values are AF3 prediction-confidence metrics, not binding or catalytic measurements.

**Background.** Claude Conjecture #142 (Version 1, released 2026-12-17T16:20:24Z, <https://conjectures.claude.com/genome-gazing/142>; `content_sha256 97dfaa3d…0989a`; status conjecture/Open, section gene-editors) proposes that the parasitic dinoflagellate *Hematodinium* may use the plant pentatricopeptide repeat (PPR) code to select adenosines for mitochondrial RNA editing via PPR–deaminase fusion proteins [1]. The Phase-1 audit of the same author [9] re-verified the public record: a 6-frame scan of the GEMP01 transcriptome (222,656 transcripts, EukProt v3 EP00397) recovered **13 fusion families** carrying a PPR array (PF13041) + PF14424 deaminase + a H-x-E … C-x-x-C zinc motif; the representative **GEMP01013975|+2 is 576 aa** with six PF13041 repeats, a PF14424 deaminase hit (12.3 bits) and the motif **HAE524…CISC549**; and alignments of GenBank mRNA/DNA (HE610721–HE610773) independently re-confirmed **15 A→G editing sites** (including **cob 378** — DNA A in both HE610756 and HE610757 — **cox1 592** and **cox1 1048**) plus **4 cox1 C→U candidate sites** (§3.8; cob 523/588 recommended excluded, cox3 670 deferred). No prior independent audit of #142 was found on 2026-12-28 in the searched public indexes (0 teams; scoped index statement, not a priority claim).

**Methods.** Four AlphaFold Server v3 complex jobs, all `useStructureTemplate: false`, 5 models each = **20 models**: (E) **cob378edit** — 576-aa GEMP01013975 + 12-nt RNA `AUCUUUAUUAUA` (cob 367–378, edited A at 378) + one ZN ion, seed **142001**; (S) **cob378shuf** — same protein + composition-matched shuffled RNA `UUUUAUUAUCAA` (A4/U7/C1) + ZN, seed **142002**; (U) **cob382unedA** — same protein + unedited-A RNA `UUAUUAUAUUAA` (cob 371–382, A382 unedited, C=0) + ZN, seed **142003**; (A) **apo_ZN** — protein + ZN, no RNA, seed **142004**. There was no `templates/` directory in any of the 4 output folders and **0 `_ma_template` rows in 20/20 mmCIF files**. Chain identity was asserted per model from mmCIF sequences and full-data token/atom counts: **A = 576-aa protein, B = ZN (1 atom), C = 12-nt RNA** (RNA jobs) — in all three RNA jobs AF3 **reordered the chains** relative to the submitted order (protein, RNA, ZN → A = protein, B = ZN, C = RNA). All metrics were recomputed from the mmCIF coordinates, full-data JSON and summary confidences. The 12-nt cob378edit RNA follows the conjecture page's layout (edited A at 378 plus a 3-nt spacer); it is a hypothesis RNA, not a validated readout match to the 576-aa protein (§3.8). Each condition has a single seed: the 5 models are 5 diffusion samples from that seed (effectively n = 1 per condition).

**Results.** (1) **Catalytic placement is not reproduced — the Zn site does not reach the RNA.** The closest ZN→RNA heavy-atom distance is **45.6–49.1 Å** in cob378edit and **32.2–39.7 Å** in cob378shuf (apo has no RNA): the catalytic Zn sits far from the proposed target base, so the models do not show the adenosine positioned at the deaminase active site. The shorter unedA distances (5.8–13.6 Å) occur only with a low-confidence deaminase module (pLDDT 41.6–45.3; ZN 49.9–52.2) and are a low-confidence-deaminase artefact, not catalytic engagement. (2) **Prediction-confidence branch relative to apo (pLDDT).** The C-terminal deaminase module (residues 450–576, all-atom mean pLDDT) is **79.6 (78.6–80.4)** in cob378edit and **80.9 (80.3–81.8)** in cob378shuf (both A4/U7/C1 RNA) but only **65.1 (64.7–65.6)** in apo_ZN, and its prediction confidence is reduced to **43.8 (41.6–45.3)** in cob382unedA (A5/U7, C=0 RNA): **+14.4 / +15.8 vs −21.4** pLDDT relative to apo. The ZN ion pLDDT follows the same branch (84.4–86.2 / 85.8–88.3 / 73.1–73.8 / 49.9–52.2; +11.7 / +13.4 / −22.4). The PPR array (residues 50–265) stays folded in all four conditions (86.9–91.9) and is highest in cob378edit (91.0–91.9 vs 87.9–89.0 shuffle; complete range separation, exploratory descriptive). Edit and shuffle (A4/U7/C1) vs unedited (A5/U7, C=0) differ simultaneously in base composition, base order/context and seed (142001/142002 vs 142003), and the C=0 arm is a single RNA species, so an effect specific to cytosine cannot be separated from these factors; the difference is an observed RNA-condition-associated change. (3) **RNA interface.** A–RNA chain-pair ipTM is 0.74–0.80 (edit), 0.73–0.74 (shuf) and 0.66–0.75 (unedA); PAE A→RNA minimum 3.0–3.8 / 4.3–4.6 / 3.3–5.3 Å; PAE A→RNA median 10.6–12.1 / 13.3–14.1 / 11.6–13.6 Å; RNA pLDDT 63.1–72.4 / 57.9–60.2 / 55.2–64.1. **cob378edit shows higher interface prediction confidence than cob378shuf in PAE minimum, PAE median, RNA pLDDT, PPR-array pLDDT and whole-protein pLDDT** (complete range separation in each, exploratory descriptive; exact permutation p = 1/252 where separated), **but not in A–RNA ipTM** (ranges overlap at 0.74; 23/25 cross-pairs) and **the deaminase-module / ZN pLDDT is higher in the shuffle** (80.3–81.8 vs 78.6–80.4). (4) **`has_clash = 0.0` is a global-threshold flag, not a clash-free certificate:** 20/20 models report `has_clash = 0.0` (AF3 raises the flag only for large-scale clashes — >50% of a chain's atoms or >100 clashing atoms), yet 15/15 RNA models carry protein–RNA heavy-atom pairs <2.0 Å (11/15 <1.5 Å; 151 pairs <2.0 Å, 40 <1.5 Å; minimum 0.52 Å in edit m0, I49 CD1–U2 C4); pair totals edit 42, shuffle 38, unedA 71; top overlap residues W120 (59 pairs), I49 (14), H267 (8), M300 (8), R521 (7) — local overlaps below the global clash thresholds. **(5) Correction (v1.2.0) — reading-frame retraction.** The earlier "same-spacing 1-mismatch (4/5) target of the 576-aa protein" claim is **retracted**: the 4/5 match `AUCUUUAU` belongs to the 610-aa sibling's reading frame (GEMP01010681); applying it to the 576-aa AF3 input shifts the RNA window by 2 nt, so the 576-aa same-spacing window is `CUUUAU` (2/5). With window end −3 the match is `UUUAUU` (1/5); with spacing 5 it is `AUCUUU` (4/5). cob 378 was already named in the original conjecture (ranked first for an H. perezi fusion and second for its Hematodinium sp. ortholog), not an independent novel prediction. A 970-candidate selection-bias null analysis shows that simple mismatch-based target selection lacks statistical specificity (11-spacing scan 98.48% random match; observed 3 vs expected 3.58, P(≥3) = 73.71%) — it does not falsify the original conjecture's custom ranking test.

**(6) v1.3.0 supplement — cross-substitution controls (10 models, template-free).** Two additional AF3 jobs tested the reciprocal position-3 substitutions: **Edit_C3A** (edit background cob 367–378, cob369 nt3 C→A; `AUAUUUAUUAUA`; seed 142001; 5 models) and **Uned_A3C** (uned background cob 371–382, cob373 nt3 A→C; `UUCUUAUAUUAA`; seed 142003; 5 models); the windows overlap by 8 nt (cob 371–378), each condition has one seed (5 diffusion samples = pseudo-replicates) and no inferential p-values are reported. Same-background before/after (medians): cob378edit A–RNA ipTM **0.760** (mean 0.770) → Edit_C3A **0.670**, ZN→RNA **48.35 → 48.36 Å (+0.01 Å)**; cob382unedA **0.710** → Uned_A3C **0.730**, ZN→RNA **10.96 → 21.05 Å (+10.09 Å, farther from ZN)**. The **27.31 Å difference between Edit_C3A (48.36 Å) and Uned_A3C (21.05 Å) reflects different RNA backgrounds and seeds and must not be read as an A3C effect**. The nearest nucleotide to ZN in Uned_A3C is the 3′-terminal **nt11–12(A)** (nt11 2/5, nt12 3/5; 12.71–21.35 Å), never the substituted **nt3(C)** (0/5; 36.21–41.48 Å, 19.52–26.82 Å farther); cob 378 in the uned window is **nt8(A)** (23.90–33.95 Å). In Edit_C3A the nearest nucleotide is nt12(A) 5/5 and substituted nt3(A) is 71.55–76.67 Å away. Deaminase-module/ZN pLDDT tracks the RNA background (edit background: C3 79.58, A3 83.30; uned background: A3 43.54, C3 54.90; apo 65.14/73.53), not position-3 base identity; interface metrics shift in opposite directions across backgrounds. All 10 new models have `has_clash = 0.0` yet 10/10 contain protein–RNA pairs <2.0 Å (113 pairs; 29 <1.5 Å; minimum 0.17 Å, Edit_C3A m3 W120 CZ3–U5 N3). In an independent Boltz-2 run the global ipTM median difference was +0.014 (mean −0.023, sign reversed), pair [1][0] medians were identical (0.781) and ZN–RNA geometry was not reproduced across engines (39.65 vs 32.00 Å; AF3 48.36 vs 21.05 Å).

**Conclusion.** AF3 places a 12-nt RNA on the PPR-array face of GEMP01013975 (A–RNA ipTM 0.66–0.80, PAE minimum 3.0–5.3 Å), but **the catalytic Zn site does not reach the RNA** (closest ZN→RNA 45.6–49.1 Å in cob378edit; 32.2–39.7 Å in shuffle): catalytic placement is **not reproduced**, and the short unedA distances (5.8–13.6 Å) are a low-confidence-deaminase artefact (deaminase pLDDT 41.6–45.3). Relative to apo, the pLDDT branch is associated with the observed RNA condition — **increased prediction confidence in the C-terminal deaminase module and Zn for the two A4/U7/C1 RNAs (edit +14.4, shuffle +15.8)** and **reduced prediction confidence for the A5/U7, C=0 unedited-A RNA (−21.4)** — but the conditions differ simultaneously in base composition, base order/context and seed, so this is an observed RNA-condition-associated change, not an effect specific to cytosine, and the C=0 arm is a single RNA species. The data do **not** show base-specific recognition: edit and shuffle share the same A–RNA ipTM range (0.74–0.80 vs 0.73–0.74), the shuffle's deaminase-module pLDDT is higher than the edit's, and the Zn remains 45.6–49.1 Å from the RNA in cob378edit. The cob 378 RNA is a hypothesis RNA built from the original page's layout; the earlier **1-mismatch (4/5) hypothesis target** description for the 576-aa protein is **retracted** (§3.8): the 4/5 match belongs to the 610-aa sibling's reading frame, while the 576-aa same-spacing readout gives `CUUUAU` (2/5). The original author's custom scoring (3/17, 7/15, 5/16 matches) is not reproducible from the public page. The precise supported claim is: *"in silico, an A4/U7/C1 12-nt RNA condition correlates with higher prediction confidence of a PPR–deaminase module in which the Zn site is intact, but the Zn site is 45.6–49.1 Å from the RNA and the model does not demonstrate base-specific RNA recognition, active-site placement, or catalysis."* No wet-lab data.

**Keywords:** Claude Conjecture #142 · *Hematodinium* · PPR–deaminase fusion · PF13041 · PF14424 · GEMP01013975 · HAE524…CISC549 · mitochondrial RNA editing · AlphaFold 3 · AlphaFold Server · template-free · composition-matched shuffle control · apo baseline · structural audit

---

### Document information

| Item | Value |
| --- | --- |
| Title | Independent computational audit of Claude Conjecture #142 — *Hematodinium* PPR–deaminase fusion GEMP01013975: a four-condition, 20-model AlphaFold 3 template-free test of edited-A, shuffled and unedited-A 12-nt RNAs against an apo-ZN baseline — with a v1.3.0 cross-substitution supplement (Edit_C3A / Uned_A3C, 10 models) |
| Author | Gilboda (@gilboda1), Ph.D. · ORCID 0009-0007-7658-6561 |
| Version · resource type | v1.3.0 (local supplement — not pushed; GitHub main stays at v1.1.0; Release v1.0.0 and existing DOI unchanged; published record v1.0.0; no v1.2.0/v1.3.0 Release or Zenodo record) · **Preprint** (computational; not peer reviewed; no wet-lab data) |
| DOI | [10.5281/zenodo.25708579](https://doi.org/10.5281/zenodo.25708579) (v1.0.0 Version DOI) · [10.5281/zenodo.25708578](https://doi.org/10.5281/zenodo.25708578) (Concept DOI) |
| Status | Published record v1.0.0 — GitHub [jacobach5025-blip/conj142-ppr-deaminase-audit](https://github.com/jacobach5025-blip/conj142-ppr-deaminase-audit), Release `v1.0.0` (id 500478475); Zenodo record [25708579](https://zenodo.org/records/25708579) (v1.0.0, Preprint). v1.1.0 major revision on GitHub main (2026-12-28 20:45 KST). v1.2.0 local revision (2026-12-28 23:20 KST; not pushed; Release v1.0.0 and existing DOI unchanged; no v1.2.0 Release/Zenodo): reading-frame retraction, editing-site audit, 970-candidate null analysis and code corrections (§3.8). v1.3.0 local supplement (2026-12-29 13:30 KST; not pushed; Release v1.0.0 and existing DOI unchanged): AF3 cross-substitution controls Edit_C3A and Uned_A3C (2 conditions × 5 models = 10 models, template-free) added (§3.9); 20-model v1.2.0 values unchanged. |
| **업데이트: 2026-12-29 13:30 KST** | **업데이트: 2026-12-29 13:30 KST** |
| Data date | 2026-12-28 (KST): Phase-1 public snapshot + four main AF3 jobs (outputs saved 2026-12-28); 2026-12-29 (KST): two v1.3.0 supplement AF3 jobs (outputs saved 2026-12-29) |
| Conjecture | Claude Conjecture #142, Version 1, released 2026-12-17T16:20:24Z, status conjecture (Open), section gene-editors, content_sha256 `97dfaa3dcb8f992d543e3be781dfd8a21893b7d70157d0113f035a79d240989a` |
| Representative protein | `GEMP01013975|+2` (GEMP01 TSA; EukProt v3 EP00397, *Hematodinium* sp. SG-2012), 576 aa; six PF13041 repeats (state-7 anchors 52/88/123/159/196/232); PF14424 deaminase hit 534–569 (12.3 bits); Zn motif HAE524…CISC549–552. Selection rule: stop-free 576-aa member of family 12 (contains the original's cob 378–associated 610-aa sibling GEMP01010681); not the shortest stop-free fusion (GEMP01026414|+2, 548 aa, is shorter) |
| AF3 inputs | **6 submitted job-request JSONs** (v3, dialect `alphafoldserver`, all `useStructureTemplate: false`): main **4** — cob378edit (**142001**), cob378shuf (**142002**), cob382unedA (**142003**), apo_ZN (**142004**) — 5 models each = **20 models**; v1.3.0 supplement **2** — Edit_C3A (**142001**, `AUAUUUAUUAUA`) and Uned_A3C (**142003**, `UUCUUAUAUUAA`) — 5 models each = **10 models**; package total **30 models** |
| Templates | **No `templates/` directory in any of the 6 output folders; 0 `_ma_template` rows in 30/30 mmCIF files**; `useStructureTemplate: false` in 6/6 job requests |
| Chain map (verified per model) | **A = protein (576 aa) · B = ZN (1 atom) · C = 12-nt RNA (RNA jobs)** — AF3 reordered the chains in all three RNA jobs (submitted order protein, RNA, ZN → output A = protein, B = ZN, C = RNA); apo_ZN: A = protein, B = ZN |
| Licence | text, tables, figures, scripts, derived data CC BY 4.0 (`LICENSE`, `LICENSE-DATA`); AF3-derived metrics under the AlphaFold Server Output Terms of Use (`terms_of_use.md`) |
| Honest-scope note | 0 prior audits in the searched public indexes (scoped; not a priority claim); no wet-lab data; **cob 378 RNA is a hypothesis RNA — the earlier same-spacing 1-mismatch (4/5) claim for the 576-aa protein is retracted (§3.8: 576 aa same spacing CUUUAU 2/5; the 4/5 belongs to the 610-aa sibling); cob 378 was already named in the original conjecture (not an independent novel prediction)**; **single seed per condition (5 diffusion samples = effectively n = 1 per condition; 5/5 and 25/25 are exploratory descriptive separations, not independent validation counts)**; edit vs shuffle **not** separated by A–RNA ipTM and deaminase/ZN pLDDT favours shuffle; **Zn→RNA 45.6–49.1 Å in edit — catalytic placement not reproduced (no active-site reach)**; unedA Zn→RNA 5.8–13.6 Å is a low-confidence-deaminase artefact (deaminase pLDDT 41.6–45.3); edit/shuffle (A4/U7/C1) vs unedited (A5/U7, C=0) differ simultaneously in base composition, order/context and seed, and the C=0 arm is a single RNA species — observed RNA-condition-associated change, not specific to cytosine; `has_clash = 0.0` is a global-threshold flag and does not mean clash-free (local overlaps <2.0 Å below global clash thresholds in 15/15 RNA models); original 3/17, 7/15, 5/16 match statistics not reproducible (custom scoring not public); 970-candidate null checks show simple mismatch-based selection lacks statistical specificity (not a falsification of the original custom ranking test); editing sites: 15 A→G retained, 4 cox1 C→U candidates, cob 523/588 recommended excluded, cox3 670 deferred; **v1.3.0 supplement:** single seed per condition, 8-nt window overlap (cob 371–378), background confounded with seed, no inferential p-values; A3C moves ZN→RNA +10.09 Å farther vs parent (Edit_C3A +0.01 Å), nearest nucleotide is nt11–12(A) not substituted nt3(C), 27.31 Å Edit_C3A–Uned_A3C difference is background/seed not A3C; 10/10 `has_clash = 0.0` yet 10/10 local overlaps <2.0 Å (113 pairs; min 0.17 Å); Boltz-2 Zn geometry not reproduced across engines |

**Version history**

| Version | Date · update | Changes |
| --- | --- | --- |
| **v1.3.0** | 2026-12-29 · **업데이트: 2026-12-29 13:30 KST** | **Local supplement (not pushed; GitHub main stays at v1.1.0; Release v1.0.0 and existing DOI unchanged; no v1.3.0 Release/Zenodo).** AF3 cross-substitution controls Edit_C3A (edit background, cob369 nt3 C→A, `AUAUUUAUUAUA`, seed 142001) and Uned_A3C (uned background, cob373 nt3 A→C, `UUCUUAUAUUAA`, seed 142003), 2 conditions × 5 models = 10 models, template-free, chain-verified; published as §3.9 with Figure 4; machine-readable `results/supplement_v1_3_0.json` + `results/supplement_10model_table.csv`; scripts 08/09; inputs 2 JSONs added. Same-background before/after: Edit ipTM 0.760→0.670, ZN→RNA 48.35→48.36 Å (+0.01); Uned ipTM 0.710→0.730, ZN→RNA 10.96→21.05 Å (+10.09 Å farther); nearest ZN nucleotide nt11–12(A), substituted nt3(C) 0/5; deaminase/ZN pLDDT tracks background not position 3; 27.31 Å Edit_C3A–Uned_A3C difference is background+seed, not A3C; no inferential p-values; 10/10 has_clash=0.0 yet 10/10 local overlaps <2 Å (113 pairs, 29 <1.5 Å, min 0.17 Å); README ipTM median typo 0.77→0.76 (mean 0.77) corrected; Boltz-2 cross-engine ipTM +0.014 median / −0.023 mean sign reversal, pair [1][0] 0.781 identical, Zn geometry not reproduced. v1.2.0 20-model values unchanged. |
| **v1.2.0** | 2026-12-28 · **업데이트: 2026-12-28 23:20 KST** | **Local revision (not pushed; GitHub main stays at v1.1.0; Release v1.0.0 and existing DOI unchanged; no v1.2.0 Release/Zenodo).** Independent-audit corrections: (i) reading-frame retraction — the same-spacing 1-mismatch (4/5) claim for the 576-aa protein is withdrawn (610 aa AUCUUUAU 4/5; 576 aa same spacing CUUUAU 2/5; 576 aa end −3 UUUAUU 1/5; 576 aa spacing 5 AUCUUU 4/5); cob 378 was already a known candidate in the original conjecture; (ii) editing-site audit — 15 A→G retained (cob 378 confirmed in HE610756 and HE610757), 4 cox1 C→U candidates, cob 523/588 recommended excluded (289-nt gapped alignment; HE610757 matches cDNA 31/31), cox3 670 deferred; (iii) 970-candidate selection-bias / false-positive null analysis added (does not falsify the original conjecture's custom ranking test); (iv) code fixes — deaminase cross-pair 0/25→2/25, residue contact-frequency rounding (res 96, 275, 166) and mean distances recomputed from unrounded distances, PF14424 44 domains with 29/44 at E ≤ 1e-3, representative-selection wording corrected (GEMP01026414|+2 548 aa is shorter), residual 'stabilised'/'unfolded' wording removed from figures/JSON, 07 rebuild and 06 validator fixed; (v) planned follow-up controls Edit_C3A (AUAUUUAUUAUA, seed 142001) and Uned_A3C (UUCUUAUAUUAA, seed 142003) listed as pending — NOT yet run (§4.9). AF3 20-model values unchanged apart from the rounding-derived residue-profile fixes. |
| **v1.1.0** | 2026-12-28 · **업데이트: 2026-12-28 20:45 KST** | **Major revision on GitHub main (Release v1.0.0 and existing DOI unchanged; no v1.1.0 Release/Zenodo; published record remains v1.0.0).** Terminology: pLDDT differences re-worded as increased/reduced prediction confidence; RNA-condition differences re-worded as observed RNA-condition-associated changes (with the explicit caveat that edit/shuffle A4/U7/C1 vs unedited A5/U7, C=0 differ simultaneously in base composition, order/context and seed, and the C=0 arm is a single RNA species). `has_clash = 0.0` re-framed as local overlaps below the global clash thresholds. Single-seed limitation (5 diffusion samples = effectively n = 1; condition and seed effects not separated) stated at the top of the abstract. Catalytic Zn→RNA distance 45.6–49.1 Å elevated as the lead mechanistic counter-point (catalytic placement not reproduced) ahead of the pLDDT change. Scientific numbers unchanged; the Korean PDF (`MANUSCRIPT_KO.pdf`) was rebuilt with the v1.1.0 terminology and body text. |
| **v1.0.0** | 2026-12-28 · **업데이트: 2026-12-28 16:15 KST** | First build of the #142 package (single commit; subsequently published as GitHub Release v1.0.0 (id 500478475, tag on `5a21302`) and Zenodo record 25708579 — v1.0.0 Version DOI 10.5281/zenodo.25708579; Concept DOI 10.5281/zenodo.25708578). Phase-1 re-verification snapshot (13 fusion families; GEMP01013975|+2 576 aa, PF13041 6 repeats, PF14424 12.3 bits, HAE524…CISC549; 15 A→G + 7 C→U GenBank-confirmed edits; 0 prior audits in searched public indexes). Four AF3 conditions × 5 models = **20 models** (cob378edit 142001; cob378shuf 142002; cob382unedA 142003; apo_ZN 142004), all template-free (`_ma_template` 0 rows), chain identity verified per model including the chain reordering (B = ZN, C = RNA). All metrics recomputed from mmCIF/full-data/summary confidences into `results/verified_numbers.json` (+ CSV tables). Figures 1–3 (300 dpi PNG + PDF), 20-model table (Appendix A), verdict table (Appendix B), Korean typeset `MANUSCRIPT_KO.pdf`. |
| — | **2026-12-28 16:15 KST** | Metadata update (DOI recorded): v1.0.0 published as GitHub Release (id 500478475) and Zenodo record 25708579 (Version DOI 10.5281/zenodo.25708579; Concept DOI 10.5281/zenodo.25708578) in README, CITATION.cff, NOTICE, MANUSCRIPT, LICENSE and LICENSE-DATA — metadata only; scientific text, numbers, scripts, figures and PDF unchanged. |

---

## 1. Introduction

### 1.1 What Conjecture #142 claims and what the public record shows

Claude Conjecture #142 [1] is titled *"A parasitic dinoflagellate may use the plant PPR code to select adenosines for mitochondrial RNA editing"* (Version 1, 2026-12-17T16:20:24Z, status conjecture/Open, section gene-editors; card: *"Candidate mitochondrial RNA editors — Under the RNA recognition code known from plants, the repeats of a few fusion proteins match the bases just upstream of edited adenosines."*). Its summary states that the mitochondrial mRNAs of *Hematodinium* are extensively edited [2], that a role for PPR proteins remains unresolved [3–5], that plant PPR repeats specify the RNA sequence just upstream of the edit [9,11], and that the plant code was applied to PPR–deaminase fusions in one *Hematodinium* transcriptome to predict which of ~1,100 mitochondrial adenosines each fusion would select. With three repeat-finding programs the authors report **3/17, 7/15 and 5/16 fusions** matching an edited adenosine (expected 0.56, 1.0–1.5, 0.37 by chance), with recurring sites at **cox1 427, 592, 1048**; the page does not report the fusion sequences, repeat boundaries, scoring function or null distribution, and it reports **no structure prediction**.

The Phase-1 audit [9] (packaged as `docs/phase1-audit-2026-12-28.md`; machine-readable snapshots in `data/phase1/`) recovered the primary sequences and re-checked the public record: EukProt v3 EP00397 is the GEMP01 TSA (222,656 transcripts; 246.5 Mb); a 6-frame PF14424 scan followed by PF13041/PF01535/PF12854/PF13812 scanning recovered **13 fusion families** (PF13041 ≥4 repeats + PF14424 ≥10 bits + H-x-E … C-x-x-C), together with deaminase-only and unfused-PPR candidates. The representative selected for AF3 is **GEMP01013975|+2**, a **576-aa** ORF (internal stop 0) with six PF13041 repeats (state-7 anchors 52/88/123/159/196/232), a **PF14424 domain hit of 12.3 bits** (residues 534–569), the zinc motif **HAE524…CISC549**, and a conservative 7-pair code readout of `5′-AUCU?C-3′`. The GenBank DNA/mRNA pairs HE610721–HE610773 independently confirm **15 A→G editing sites** (incl. cob 378, cox1 592, cox1 1048) and **4 cox1 C→U candidate sites** (§3.8; cob 523/588 recommended excluded, cox3 670 deferred); an AFDB template-circularity check found only non-deaminase templates (5A79, 1ZU1) for A0A813FCG5 and reproduced TM-align **0.816 / 0.551** against the toxin-type deaminase A0A1Q4R5D6. **The author's custom ranking statistics (3/17, 7/15, 5/16) were not reproduced** because the scoring program and null model are not public.

### 1.2 Scope of this audit — 4 conditions × 5 models = 20 models

This is the Phase-2 computational test of the structural part of the conjecture. We ran **four AlphaFold Server (AF3) [6] complex jobs × 5 models = 20 models**, every job template-free, and recomputed every number from the output mmCIF coordinates, full-data JSON and summary confidences with the scripts packaged here. The design has three RNA jobs with different 12-nt RNAs (one seed per condition; all with one ZN ion): **cob378edit** (edited-A target hypothesis, A4/U7/C1), **cob378shuf** (composition-matched shuffle, A4/U7/C1) and **cob382unedA** (unedited-A control, A5/U7, C=0), plus an **apo_ZN** baseline (protein + ZN, no RNA) that anchors the pLDDT branch. Edit/shuffle vs unedited therefore differ simultaneously in base composition, base order/context and seed (142001/142002 vs 142003).

**v1.3.0 supplement.** Two additional AF3 jobs (Edit_C3A, Uned_A3C; 2 conditions × 5 models = 10 models; §3.9) test the reciprocal position-3 substitutions against the same two parent conditions; the v1.2.0 20-model analysis is unchanged and 30 AF3 models are now packaged in total.

**Scoped prior-audit statement.** Public indexes were searched in Phase 1 on 2026-12-28 (14:26 KST; Zenodo, DataCite, GitHub repositories/issues, Europe PMC, Crossref; OpenAlex returned HTTP 429): **no prior independent audit of #142 was found (0 teams)**. This is a scoped index statement, not a priority claim.

## 2. Methods

### 2.1 Phase 1 — public-record re-verification (packaged snapshot)

Phase 1 queried ENA/NCBI TSA (GEMP01 = GEMP01000001–GEMP01222656), NCBI GenBank (`HE610721`–`HE610773`), the Pfam HMMs (PF14424, PF13041, PF01535, PF12854, PF13812), AlphaFold DB (`A0A813FCG5`, `A0A1Q4R5D6`) and the conjecture page JSON (`page-142-v1.json`), and ran local HMM scans (pyhmmer), 6-frame translation, ORF recovery, clustering and alignment analyses. Every Phase-1 number in §3.1 is read from the `data/phase1/` snapshots and the Phase-1 audit report; none was re-typed by hand.

### 2.2 AlphaFold Server jobs, inputs, template-free verification and chain identity

Four complex jobs were submitted to AlphaFold Server (dialect `alphafoldserver`, version 3), one protein chain per job, `useStructureTemplate: false`, 5 models per job. The 4 packaged `inputs/` JSONs are parse-equal to each run's `job_request.json` (4/4; `results/verified_numbers.json → input_checks`).

**Table 3. AF3 inputs and output chains for the four conditions (5 models each = 20 models); all `useStructureTemplate: false`.**

| Key | Job name · seed | Input → output chain (mmCIF-verified) | Sequence · features | Tokens | Models |
| --- | --- | --- | --- | --- | --- |
| **E** | `AF3_142_G13975_cob378edit_ZN` · **142001** | protein + RNA 12 nt + ZN → **A=protein · B=ZN · C=RNA** (reordered) | cob 367–378 edited-A RNA `AUCUUUAUUAUA` (A4/U7/C1) | 589 | 5 |
| **S** | `AF3_142_G13975_cob378shuf_ZN` · **142002** | protein + RNA 12 nt + ZN → **A=protein · B=ZN · C=RNA** (reordered) | composition-matched shuffle `UUUUAUUAUCAA` (A4/U7/C1) | 589 | 5 |
| **U** | `AF3_142_G13975_cob382unedA_ZN` · **142003** | protein + RNA 12 nt + ZN → **A=protein · B=ZN · C=RNA** (reordered) | cob 371–382 unedited-A RNA `UUAUUAUAUUAA` (A5/U7, C=0) | 589 | 5 |
| **A** | `AF3_142_G13975_apo_ZN` · **142004** | protein + ZN → **A=protein · B=ZN** | apo protein + one ZN ion (no RNA) | 577 | 5 |

**Sequences.** Protein (576 aa, GEMP01013975|+2; SHA-256 of the ORF sequence `ba4321834674d9c27d9dc54db2119ad40b88eabed59cc0e00b5b8dd19081069e`): `NEGMFFITYFAEVSLALGSEKEKTVTCLHYALEVLRRLQARRGVRADVISYSAAMTACEKGGAPWTVAVGLLRDMQYNAITPNAIAFNACISACEKQHNWHQALALLDEMGTAGVRPDIWSFNACISACEKGGESTRALRLLQHSMKESEVRPTVMTFNACISACEKRRQWQHALRIFHSMQSAPYRLVPDVITFDALMSACEKGRQWGMAVELLGRMDHEYHIKPSAISFNACISACEKAHQWQHALSLLNRMRRNTVAPTAVSYHAAMSACEKGKAGMDIVMHLLDDMGAHRVAPTLMVCNMALRATAVSASGWEQALRILGRMKGGVHRGRATGAEFSNGGIEYNVTPDAVSFDNVIRITARADIGVAVRLEAQQMAAKWARGSAPCFITEPLAAVQLLQTLGPKDAPPIFTEKVGEWVLGQAVKALRQGNTIALRRLGVPNLGPLTRRALDALGIHEFDATAARSKVALIGAPAKCDDVRARDVFAHVKTNAVDRVVRYGFTSTSDALPSVYLDHDRSAHAERQALLQILDAEGDVELYITHRPCISCIAAMAAFQSPRVKLKVMFDELDDD`. RNA (12 nt each): cob378edit `AUCUUUAUUAUA` (cob 367–378; cob 378 is the GenBank-confirmed edited A in both HE610756 and HE610757), cob378shuf `UUUUAUUAUCAA` (same composition A4/U7/C1), cob382unedA `UUAUUAUAUUAA` (cob 371–382, A382 unedited, A5/U7). **Reading-frame correction (v1.2.0):** the earlier statement that the edit-target 8-mer (cob 367–374 `ATCTTTAT`) matches the conservative readout `AUCU?C??` at 4/5 decodable positions (1 mismatch, 372 C↔U) described the **610-aa sibling** reading frame (GEMP01010681), not the 576-aa AF3 input protein. Applying the 610-aa frame to the 576-aa protein shifts the RNA window by 2 nt; the 576-aa same-spacing readout gives `CUUUAU` (2/5, not 1-mismatch; §3.8, Table 10A). The 12-nt RNA is therefore a **hypothesis RNA** built from the original page's layout (edited A 378 plus a 3-nt spacer), not a validated readout match to the 576-aa protein.

**Template-free verification.** `useStructureTemplate: false` in 4/4 submitted job requests; no `templates/` directory in any of the 4 output folders; the string `_ma_template` occurs **0 times** in all 20 model mmCIFs (checked row-by-row by script).

**Table 4. Chain identity verification — confirmed from output mmCIF sequences and full-data token/atom counts (20/20 models).**

| Role | Output chain (mmCIF) | Evidence (20/20 models) | Tokens · atoms | Verdict |
| --- | --- | --- | --- | --- |
| Protein | A | CA atom sequence = GEMP01013975|+2 (576 aa) exactly | 576 · 4420 | pass |
| ZN ion | B | exactly one ZN atom (element ZN) per model | 1 · 1 | pass |
| RNA (E, S, U) | C | P atom sequence = input 12-nt RNA (A/C/G/U) | 12 · 249 (251 for U) | pass |

**Chain reordering caught.** In the three RNA jobs (seeds 142001–142003) the submitted order was protein, RNA, ZN (three entities), but the output mmCIF is **A = protein, B = ZN (1 atom), C = RNA (12 nt)**. The apo job keeps A = protein, B = ZN. Every role-based metric (protein–RNA, ZN–RNA, ZN–protein) is computed from this verified role map without assuming input order.

**v1.3.0 supplement jobs (2 conditions × 5 models = 10 models).** `AF3_142_G13975_Edit_C3A_ZN` (seed 142001; 12-nt RNA `AUAUUUAUUAUA` = cob 367–378 with cob369 nt3 C→A) and `AF3_142_G13975_Uned_A3C_ZN` (seed 142003; 12-nt RNA `UUCUUAUAUUAA` = cob 371–382 with cob373 nt3 A→C). Both input JSONs are packaged in `inputs/` and are parse-equal to their `job_request.json` (2/2; `results/supplement_v1_3_0.json → input_checks`); `useStructureTemplate: false` 2/2; no `templates/` directory; 0 `_ma_template` rows in 10/10 mmCIF; chains verified per model (A = 576-aa protein, B = ZN 1 atom, C = 12-nt RNA; tokens 576/1/12; A atoms 4420; C atoms 251 for Edit_C3A and 249 for Uned_A3C). **PAE metric in the supplement.** Supplement PAE minima are the summary `chain_pair_pae_min` values and agree with full-data recomputation within 0.07 Å. **No inferential p-values** are computed for the supplement: one seed per condition (5 diffusion samples = pseudo-replicates), the two 12-nt windows overlap by 8 nt (cob 371–378), and background is confounded with seed (142001 vs 142003).

### 2.3 Metrics, contact definitions and statistics

All metrics are recomputed by `scripts/01_analyze_af3_20models.py` with NumPy from the local AF3 output and stored in `results/verified_numbers.json`. **AF3 confidence:** ipTM, pTM, ranking_score, `has_clash`, `fraction_disordered`, chain_iptm, chain-pair ipTM and chain-pair PAE minimum from summary_confidences. PAE minima are recomputed from the full-data PAE matrix (tokens A × RNA and A × ZN) and cross-checked against summary (agreement within 0.15 Å in 20/20 models); the **PAE median** over the A×RNA matrix is reported as well. **pLDDT:** from mmCIF B-factors. Operational regions (all-atom mean pLDDT over the residue interval): **PPR array 50–265** (216 aa = 6 PF13041 repeats), **deaminase module 450–576** (127 aa, contains PF14424 hit 534–569 and the Zn motif), **PF14424 hit 534–569**, **ZN ion** (single atom, chain B), **RNA** (all atoms of chain C, 12 nt), whole protein (all atoms and Cα). **Distances and contacts:** Euclidean heavy-atom distances (no hydrogens) from mmCIF. "Contact <4.0 Å" = protein–RNA heavy-atom pairs; "overlap" = pairs <2.0 Å and <1.5 Å; per-model minimum atom distance is recorded. **ZN geometry:** distance from the ZN ion to the motif residues H524, E526, C549, C552 (HAE…CISC, coordinating), H546 (HRPC, non-coordinating), the closest protein atom, and the closest RNA atom (ZN→RNA). **Statistics:** the 5 models per condition share one seed (5 diffusion samples = effectively n = 1 per condition) and are pseudo-replicates, not biological replicates; 5/5 and 25/25 counts are exploratory descriptive separations, not counts of independent validations. Two-condition (5 vs 5) comparisons report ranges, means, complete separation (non-overlapping 5-model ranges), the number of directional cross-pairs out of 25, and — only when separated — the exact permutation probability under exchangeability (one-sided 1/252 = 0.00397, two-sided 2/252 = 0.00794). No p-value is attached to non-separated metrics. **Phase 1** numbers are not recomputed here; they are read from the `data/phase1/` snapshots. **Residue profiles (v1.2.0 fix).** Per-residue contact frequencies (`<4 Å`, `<2 Å`) and mean minimum protein–RNA distances are computed from unrounded per-model heavy-atom distances and rounded only at output; this fixes three threshold misclassifications from rounding (cob378shuf residue 96 contact_freq_lt4 0.6→0.8, residue 275 0.2→0.4; cob382unedA residue 166 contact_freq_lt2 0.0→0.2) and recomputes mean minimum distances from the same unrounded values.

## 3. Results

### 3.1 Phase 1 — what the public record establishes (summary)

**Table 5. Phase 1 key facts (source: `docs/phase1-audit-2026-12-28.md` and `data/phase1/` snapshots).**

| Item | Verified value |
| --- | --- |
| Conjecture #142 | Version 1 · 2026-12-17T16:20:24Z · status conjecture (Open) · `content_sha256 97dfaa3d…0989a` · section gene-editors · related 174, 93, 84, 148 |
| Prior independent audit | 0 teams (2026-12-28 14:26 KST; Zenodo, DataCite, GitHub repos/issues, Europe PMC, Crossref; OpenAlex HTTP 429) — scoped, not a priority claim |
| Primary transcriptome | EukProt v3 EP00397 = GEMP01 TSA: 222,656 transcripts, 246,463,055 nt; 121,534 transcripts ≥600 nt → 423,143,794 aa in 6 frames |
| PF14424 scan | 44 domains (max E 0.020; **29/44 with E ≤ 1e-3**), 9 above the 29.6-bit gathering threshold (domain score), 28 with domain score ≥17 bits |
| Fusion families | **13** (PF13041 ≥4 repeats + PF14424 ≥10 bits + H-x-E … C-x-x-C); 28 sequence clusters (90% identity) before the motif filter; 4 deaminase-only top hits (42.0/41.6/40.6/40.5 bits) lack a PPR array |
| Representative fusion | **GEMP01013975|+2**: 576 aa, no internal stop; PF13041 6 repeats (state-7 anchors 52/88/123/159/196/232); PF14424 **12.3 bits** (534–569); Zn motif **HAE524…CISC549**; conservative code readout `5′-AUCU?C-3′` |
| Sibling | GEMP01010681|+2 610 aa (258 internal stop) identical over 576/610 aa; the stop-free 576-aa form is the representative. The 4/5 `AUCU?C??` readout belongs to this 610-aa sibling's reading frame (§3.8) |
| Mitochondrial edits (GenBank DNA, alignment score ≥500) | **A→G 15 sites retained** — cox1 574, 592, 754, 805, 1048, 1227, 1303; cob 283, 301, 378, 442, 565, 715, 832, 957; **C→U: 4 cox1 candidate sites retained** — cox1 476, 720, 1229, 1304; cob 523 and 588 recommended excluded (289-nt gapped alignment; HE610757 matches the cDNA 31/31 at both positions); cox3 670 unresolved/deferred (§3.8, Table 10B; recomputed from `data/phase1/mt_edits_genbank.json`) |
| Edit-target anchors | cox1 592, cox1 1048, cob 378 confirmed A→G (cob 378: DNA A in both HE610756 and HE610757); cox1 427 is G in mRNA but no GenBank DNA fragment covers the window (original used SRA reads) |
| Template circularity | AFDB A0A813FCG5 62–262 mean pLDDT **73.73** (original 74), templates only 5A79 (BSMV cryo-EM) and 1ZU1 (Xenopus ZFa) → not a deaminase template; A0A1Q4R5D6 131 aa pLDDT 90.62 (original 91), templates APOBEC3G structures; TM-align **0.816 / 0.551**, 125 aligned (original 0.81/0.55, 124) |
| Not reproduced | original matching statistics **3/17, 7/15, 5/16** (custom scoring and null distribution not public); 8-site RNA/DNA read fractions (57% vs 0.3%) not re-queried (SRA reads out of scope); unfused PPR family count 45–65 not clustered |

**Representative selection rule (corrected in v1.2.0).** GEMP01013975|+2 is the stop-free 576-aa member of family 12 — the family that also contains the original's cob 378–associated 610-aa sibling GEMP01010681|+2 (identical over 576/610 aa; the 610-aa form has an internal stop at 258) — chosen because the original conjecture named cob 378 and because 576 aa gives token headroom (589 tokens including RNA and ZN, vs 623 for the 610-aa form). It is **not** the shortest stop-free fusion: GEMP01026414|+2 (548 aa, 5 PF13041 repeats, PF14424 17.3 bits) is shorter.

### 3.2 Template-free verification and chain mapping

`useStructureTemplate: false` in 4/4 job requests; 0 `templates/` directories; 0 `_ma_template` rows in 20/20 mmCIF files. Every model was asserted to have **A = 576-aa GEMP01013975** (CA sequence identical), **B = one ZN atom**, and **C = the submitted 12-nt RNA** (P-atom sequence), with token counts A=576, B=1, C=12 (apo: A=576, B=1) and atom counts from mmCIF equal to `full_data.atom_chain_ids`. In the RNA jobs the submitted order (protein, RNA, ZN) differs from the output order **(A = protein, B = ZN, C = RNA)** — an AF3 chain reordering found in 15/15 RNA models; all role-based metrics use the verified role map.

### 3.3 Domain architecture and the bidirectional pLDDT branch relative to apo_ZN (Figure 1)

**Table 6. pLDDT and interface confidence by condition (5 models each; ranges; means in parentheses).**

| Metric | **E** cob378edit (142001) | **S** cob378shuf (142002) | **U** cob382unedA (142003) | **A** apo_ZN (142004) |
| --- | --- | --- | --- | --- |
| deaminase module pLDDT (450–576) | **78.6–80.4** (79.6) | **80.3–81.8** (80.9) | **41.5–45.2** (43.8) | 64.7–65.6 (65.1) |
| Δ deaminase module vs apo (mean) | **+14.4** | **+15.8** | **-21.4** | — |
| ZN ion pLDDT (chain B) | **84.4–86.2** | **85.8–88.3** | **49.9–52.2** | 73.1–73.8 |
| Δ ZN vs apo (mean) | +11.8 | +13.4 | -22.4 | — |
| PPR array pLDDT (50–265) | **91.0–91.9** | 87.9–89.0 | 87.9–88.8 | 86.9–87.2 |
| PF14424 hit pLDDT (534–569) | 88.0–88.8 | 87.7–89.0 | 58.7–61.5 | 79.5–80.2 |
| whole protein pLDDT all-atom (Cα) | 81.8–82.6 (85.9–86.6) | 76.6–77.7 (80.7–81.7) | 70.7–72.2 (74.3–76.0) | 74.7–74.8 (78.6–78.7) |
| global ipTM / pTM | 0.70–0.75 / 0.63–0.64 | 0.68–0.70 / 0.55–0.60 | 0.62–0.71 / 0.64–0.66 | 0.94–0.95 / 0.55–0.55 |
| chain-pair ipTM A–ZN | **0.96–0.97** | **0.96–0.96** | **0.87–0.89** | 0.94–0.95 |
| chain-pair ipTM A–RNA | **0.74–0.80** | 0.73–0.74 | 0.66–0.75 | — |
| PAE min A→ZN (median) Å | 1.4–1.5 (21.3–23.0) | 1.5–1.6 (25.1–28.0) | 3.5–4.0 (22.0–23.8) | 1.8–2.0 (23.5–23.9) |
| PAE min A→RNA (median) Å | **3.0–3.8** (10.6–12.1) | 4.3–4.6 (13.3–14.1) | 3.3–5.3 (11.6–13.6) | — |
| RNA pLDDT (all atoms) | **63.1–72.4** | 57.9–60.2 | 55.2–64.1 | — |
| contacts <4 Å / <2 Å / <1.5 Å | 283–398 / 4–18 / 0–6 | 277–443 / 3–12 / 0–4 | 406–569 / 3–23 / 0–8 | — |
| min protein–RNA distance (Å) | 0.52–1.78 | 0.71–1.58 | 0.75–1.57 | — |
| contact residues <4 Å | 37–43 | 37–44 | 43–54 | — |
| ZN→RNA closest distance (Å) | **45.6–49.1** | **32.2–39.7** | **5.8–13.6** (illusion) | — |

**The deaminase module shows a bidirectional prediction-confidence branch around the apo baseline (Figure 1B).** Both A4/U7/C1 RNAs (E and S) are associated with increased deaminase-module prediction confidence — **+14.4 (E) and +15.8 (S)** pLDDT units above apo_ZN — while the A5/U7, C=0 unedited-A RNA (U) shows **reduced prediction confidence, −21.4** (41.6–45.3 vs 64.7–65.6). The same branch is seen for the ZN ion (+11.7 / +13.4 / −22.4) and for the whole-protein all-atom pLDDT (E 81.9–82.6, S 76.6–77.7, U 70.7–72.2, A 74.7). The **PPR array itself (50–265) remains folded in all four conditions** (E 91.0–91.9; S 87.9–89.0; U 87.9–88.8; A 86.9–87.2), so the reduced prediction confidence is confined to the C-terminal 127-aa deaminase module. **Confound note:** E/S (A4/U7/C1) and U (A5/U7, C=0) differ simultaneously in base composition, base order/context and seed (E/S: 142001/142002; U: 142003), and the C=0 arm is a single RNA species (cob382unedA); the observed branch is therefore an observed RNA-condition-associated change, not a causal effect specific to cytosine.

**Honest reading of the branch.** The branch is associated with the observed RNA condition (E and S: A4/U7/C1; U: A5/U7, C=0), but edit and shuffle **share** the same composition (A4/U7/C1) and the shuffle is *not* weaker on this metric — its deaminase-module pLDDT (80.3–81.8) and ZN pLDDT (85.8–88.3) are **higher** than the edit's (78.6–80.4; 84.4–86.2; 2/25 and 2/25 cross-pairs in favour of edit). With one seed per condition (5 diffusion samples = effectively n = 1; 5 pseudo-replicated models), the observed difference between A4/U7/C1 and A5/U7, C=0 RNAs is a **hypothesis** (an observed RNA-condition-associated change in prediction confidence), not a base-specific effect; it cannot be separated from base composition, base order/context, seed-to-seed variation or the single C=0 RNA species without additional seeds or wet-lab tests.

### 3.4 RNA interface — ipTM, PAE and RNA pLDDT (Figure 2)

**Table 7. A–RNA interface metrics, 5 models each (ranges; means in parentheses).**

| Metric | **E** cob378edit | **S** cob378shuf | **U** cob382unedA |
| --- | --- | --- | --- |
| chain-pair ipTM A–RNA | **0.74–0.80** (0.770) | 0.73–0.74 (0.734) | 0.66–0.75 (0.714) |
| PAE min A→RNA (Å) | **3.0–3.8** | 4.3–4.6 | 3.3–5.3 |
| PAE median A→RNA (Å) | **10.6–12.1** | 13.3–14.1 | 11.6–13.6 |
| PAE min RNA→A (Å) | 3.0–4.3 | 3.4–4.6 | 2.9–5.1 |
| RNA pLDDT (all atoms) | **63.1–72.4** | 57.9–60.2 | 55.2–64.1 |
| RNA pLDDT (P atoms) | 63.6–72.9 | 58.1–60.6 | 56.3–65.2 |
| contacts <4 Å | 283–398 | 277–443 | 406–569 |
| contact residues <4 Å | 37–43 | 37–44 | 43–54 |

All three 12-nt RNAs contact the PPR-array face (37–54 protein residues within 4 Å; RNA nucleotides 1–12 all contacted except nt 12 in edit). The interface is moderately confident in all three RNA jobs (A–RNA ipTM 0.66–0.80; PAE minimum 3.0–5.3 Å), but the **specificity contrast between edit and shuffle is split**: edit is better in PAE minimum (3.0–3.8 vs 4.3–4.6 Å; complete separation, 25/25 cross-pairs, exact permutation p = 1/252), PAE median (10.6–12.1 vs 13.3–14.1 Å; complete separation), RNA pLDDT (63.1–72.4 vs 57.9–60.2; complete separation), PPR-array pLDDT (91.0–91.9 vs 87.9–89.0; complete separation) and whole-protein pLDDT; **A–RNA ipTM is not separated** (0.74–0.80 vs 0.73–0.74; 23/25 cross-pairs, ranges overlap at 0.74) and the shuffle's deaminase-module/ZN pLDDT is higher. unedA is worse than edit on RNA pLDDT (24/25 cross-pairs; 55.2–64.1) but its A–RNA ipTM overlaps both (0.66–0.75), and it has **the largest contact area** (488 contacts <4 Å) because its low-confidence (pLDDT 41.5–45.2) deaminase module contacts the RNA non-specifically.

### 3.5 ZN coordination geometry and the ZN→RNA distance (Figure 3A, D)

**Table 8. ZN ion geometry, 5 models each (ranges, Å; pLDDT in units).**

| ZN distance (Å) | **E** cob378edit | **S** cob378shuf | **U** cob382unedA | **A** apo_ZN |
| --- | --- | --- | --- | --- |
| ZN–H524 (HAE) | 1.72–2.12 | 1.83–2.14 | 2.23–3.92 | 2.04–3.82 |
| ZN–E526 (HAE) | 2.67–2.94 | 2.81–3.30 | 3.33–4.14 | 3.50–3.98 |
| ZN–C549 (CISC) | 2.30–2.51 | 2.27–2.32 | 1.85–2.47 | 2.15–2.80 |
| ZN–C552 (CISC) | 1.68–2.08 | 1.68–2.18 | 1.85–2.31 | 1.79–2.44 |
| ZN–H546 (HRPC, non-coordinating) | 8.21–8.50 | 7.78–8.19 | 6.60–9.47 | 5.40–5.73 |
| ZN–closest protein atom | 1.68–1.85 | 1.68–1.98 | 1.85–2.31 | 1.79–2.20 |
| **ZN–closest RNA atom** | **45.63–49.10** | **32.18–39.68** | **5.83–13.57** | — |
| ZN pLDDT | 84.4–86.2 | 85.8–88.3 | 49.9–52.2 | 73.1–73.8 |

**The Zn site is intact where the deaminase module has high prediction confidence.** In E, S and apo the ZN ion is coordinated by the HAE (H524, E526) and CISC (C549, C552) motif (closest protein atom 1.68–2.20 Å; CxxC 1.79–2.18 Å; H546 7.8–8.5 Å away, not coordinating). In unedA the coordination loosens (closest 1.85–2.31 Å; H524 2.23–3.92 Å; E526 3.33–4.14 Å) together with the reduced pLDDT (reduced prediction confidence).

**Catalytic placement is not reproduced — no active-site reach to RNA (lead mechanistic counter-point).** In the higher-confidence edit and shuffle models the ZN ion stays **45.6–49.1 Å** (E) and **32.2–39.7 Å** (S) from the closest RNA atom — the RNA sits on the PPR array, the deaminase module is a separate C-terminal module away from it, and the Zn is far from the proposed target base. The shorter unedA distances (**5.8–13.6 Å**) are a **low-confidence-deaminase artefact**: unedA's deaminase module has pLDDT 41.6–45.3 and ZN pLDDT 49.9–52.2, so the Zn sits near the RNA within a low-confidence chain rather than engaging it (Figure 3D: short ZN→RNA distance occurs only where the deaminase-module pLDDT is ~43).

### 3.6 `has_clash = 0.0` global flag versus heavy-atom overlaps <2.0 Å — local overlaps below the global clash thresholds (Figure 3B, C)

**Table 9. `has_clash` flag and recomputed protein–RNA heavy-atom overlaps — 20 models (15 RNA models).**

| Condition | has_clash = 0 | models with min <2.0 Å | pairs <2.0 Å (sum) | pairs <1.5 Å (sum) | min distance range (Å) | pairs/model range |
| --- | :-: | :-: | :-: | :-: | --- | --- |
| E cob378edit | 5/5 | 5/5 | 42 | 9 | 0.52–1.78 | 4–18 |
| S cob378shuf | 5/5 | 5/5 | 38 | 10 | 0.71–1.58 | 3–12 |
| U cob382unedA | 5/5 | 5/5 | 71 | 21 | 0.75–1.57 | 3–23 |
| A apo_ZN (no RNA) | 5/5 | — | — | — | — | — |
| **Total (20 models; 15 with RNA)** | **20/20** | **15/15** | **151** | **40** | **0.52** | 3–23 |

• AF3 `summary_confidences.has_clash` is **0.0 in 20/20 models** (`fraction_disordered` 0.00–0.02). Under the official AF3 definition `has_clash` is a global large-scale-clash flag (raised only when >50% of a chain's atoms or >100 clashing atoms clash in a chain pair), so it is not expected to flag small local overlaps; a value of 0.0 is not a clash-free certificate, and the <2.0 Å pairs below are local overlaps below the global clash thresholds.
• Recomputed from mmCIF heavy-atom coordinates, **15/15 RNA models have protein–RNA atom pairs <2.0 Å** (151 pairs), **11/15 have pairs <1.5 Å** (40 pairs), and the global minimum is **0.52 Å** (cob378edit m0: I49 CD1 – U2 C4). Per condition: edit 42 pairs (4–18/model; min 0.52–1.78 Å), shuffle 38 (3–12; 0.71–1.58 Å), unedA 71 (3–23; 0.75–1.57 Å). The apo job has no RNA and therefore no protein–RNA pairs.
• Top clash residues across the 151 pairs: **W120 (59)**, I49 (14), H267 (8), M300 (8), R521 (7), K240 (5), I85 (4), E95 (4), I193 (4), R486 (4). Typical examples: edit m0 I49 CD1–U2 C4 0.52 Å; edit m2 K204 NZ–A10 OP1 1.17 Å; shuffle m4 I85 CG2–U3 O2 0.71 Å; unedA m1 R521 NH2–A12 N1 0.75 Å; unedA m2 W120 CZ3–A3 N1 0.77 Å.
• Therefore the `has_clash` global flag does not capture these local overlaps (below the global clash thresholds); static AF3 interfaces should not be read literally as clash-free.

### 3.7 Cross-condition comparisons and exact permutation statistics

**Table 10. Two-condition comparisons (5 vs 5 models; complete separation = non-overlapping ranges; exact permutation p = 1/252 one-sided only when separated).**

| Comparison | Metric | A range (mean) | B range (mean) | Complete separation | cross-pairs A>B / 25 |
| --- | --- | --- | --- | :-: | :-: |
| E vs S | pair_iptm_A_RNA | 0.74–0.80 (0.77) | 0.73–0.74 (0.73) | no | 23 |
| E vs S | pae_min_A_to_RNA | 3.0–3.8 (3.42) | 4.3–4.6 (4.46) | **yes** | 0 |
| E vs S | pae_median_A_to_RNA | 10.6–12.1 (11.42) | 13.3–14.1 (13.78) | **yes** | 0 |
| E vs S | plddt_rna | 63.1–72.4 (67.92) | 57.9–60.2 (59.02) | **yes** | 25 |
| E vs S | plddt_ppr_array | 91.0–91.9 (91.53) | 87.9–89.0 (88.47) | **yes** | 25 |
| E vs S | plddt_deam_module | 78.6–80.4 (79.56) | 80.3–81.8 (80.93) | no | 2 |
| E vs S | plddt_zn | 84.4–86.2 (85.28) | 85.8–88.3 (86.93) | no | 2 |
| E vs S | pair_iptm_A_ZN | 0.96–0.97 (0.96) | 0.96–0.96 (0.96) | no | 5 |
| E vs S | zn_rna_min | 45.6–49.1 (47.66) | 32.2–39.7 (37.32) | **yes** | 25 |
| E vs U | pair_iptm_A_RNA | 0.74–0.80 (0.77) | 0.66–0.75 (0.71) | no | 23 |
| E vs U | pae_min_A_to_RNA | 3.0–3.8 (3.42) | 3.3–5.3 (4.26) | no | 4 |
| E vs U | pae_median_A_to_RNA | 10.6–12.1 (11.42) | 11.6–13.6 (12.44) | no | 4 |
| E vs U | plddt_rna | 63.1–72.4 (67.92) | 55.2–64.1 (59.31) | no | 24 |
| E vs U | plddt_ppr_array | 91.0–91.9 (91.53) | 87.9–88.8 (88.38) | **yes** | 25 |
| E vs U | plddt_deam_module | 78.6–80.4 (79.56) | 41.5–45.2 (43.75) | **yes** | 25 |
| E vs U | plddt_zn | 84.4–86.2 (85.28) | 49.9–52.2 (51.15) | **yes** | 25 |
| E vs U | pair_iptm_A_ZN | 0.96–0.97 (0.96) | 0.87–0.89 (0.88) | **yes** | 25 |
| E vs U | zn_rna_min | 45.6–49.1 (47.66) | 5.8–13.6 (10.29) | **yes** | 25 |
| S vs U | pair_iptm_A_RNA | 0.73–0.74 (0.73) | 0.66–0.75 (0.71) | no | 15 |
| S vs U | pae_min_A_to_RNA | 4.3–4.6 (4.46) | 3.3–5.3 (4.26) | no | 12 |
| S vs U | pae_median_A_to_RNA | 13.3–14.1 (13.78) | 11.6–13.6 (12.44) | no | 22 |
| S vs U | plddt_rna | 57.9–60.2 (59.02) | 55.2–64.1 (59.31) | no | 14 |
| S vs U | plddt_ppr_array | 87.9–89.0 (88.47) | 87.9–88.8 (88.38) | no | 16 |
| S vs U | plddt_deam_module | 80.3–81.8 (80.93) | 41.5–45.2 (43.75) | **yes** | 25 |
| S vs U | plddt_zn | 85.8–88.3 (86.93) | 49.9–52.2 (51.15) | **yes** | 25 |
| S vs U | pair_iptm_A_ZN | 0.96–0.96 (0.96) | 0.87–0.89 (0.88) | **yes** | 25 |
| S vs U | zn_rna_min | 32.2–39.7 (37.32) | 5.8–13.6 (10.29) | **yes** | 25 |
| E vs A | plddt_ppr_array | 91.0–91.9 (91.53) | 86.9–87.2 (87.02) | **yes** | 25 |
| E vs A | plddt_deam_module | 78.6–80.4 (79.56) | 64.7–65.6 (65.14) | **yes** | 25 |
| E vs A | plddt_zn | 84.4–86.2 (85.28) | 73.1–73.8 (73.53) | **yes** | 25 |
| E vs A | pair_iptm_A_ZN | 0.96–0.97 (0.96) | 0.94–0.95 (0.95) | **yes** | 25 |
| U vs A | plddt_ppr_array | 87.9–88.8 (88.38) | 86.9–87.2 (87.02) | **yes** | 25 |
| U vs A | plddt_deam_module | 41.5–45.2 (43.75) | 64.7–65.6 (65.14) | **yes** | 0 |
| U vs A | plddt_zn | 49.9–52.2 (51.15) | 73.1–73.8 (73.53) | **yes** | 0 |
| U vs A | pair_iptm_A_ZN | 0.87–0.89 (0.88) | 0.94–0.95 (0.95) | **yes** | 0 |

Where ranges are completely separated the exact permutation probability under exchangeability is p = 1/252 = 0.00397 (one-sided) or 2/252 = 0.00794 (two-sided); non-separated metrics carry no p-value. The 5 models per condition are pseudo-replicates sharing one seed.

### 3.8 Independent-audit corrections in v1.2.0 — reading-frame retraction, editing-site audit and selection-bias null analysis

This subsection records the corrections made in the v1.2.0 local revision following the independent mathematical/statistical audit of the v1.1.0 package (audited commit `cffb921b`; reported 2026-12-28 21:59 KST; machine-readable copy in `results/independent_audit_v1_2_0.json`). The reading-frame table, the editing-site records and the PF14424 counts were re-verified locally from the packaged data; the 970-candidate null table is cited from the independent audit and was not recomputed in this package.

**3.8.1 Reading-frame retraction — the "same-spacing 1-mismatch (4/5) target of the 576-aa protein" is withdrawn.** The conservative 8-column readout `AUCU?C??` was decoded from the **610-aa sibling** GEMP01010681|+2 (family 12; state-37) and applied to the 576-aa AF3 input protein GEMP01013975|+2. Applying the 610-aa reading frame to the 576-aa protein shifted the RNA window by 2 nt. The 576-aa protein's own readout is `AUCU?C` (6 columns). For the cob378edit 12-mer `AUCUUUAUUAUA` the verified reading table is:

**Table 10A. Reading-frame verification for cob 378 (cob378edit 12-mer `AUCUUUAUUAUA`, positions 1–12; readout `AUCU?C??` for 610 aa and `AUCU?C` for 576 aa).**

| Reading frame · spacing | RNA window | Positions | Match | Applies to |
| --- | --- | --- | :-: | --- |
| 610 aa · existing spacing | `AUCUUUAU` | 1–8 | **4/5** | 610-aa sibling GEMP01010681 only — NOT the 576-aa AF3 input |
| 576 aa · existing spacing | `CUUUAU` | 3–8 | **2/5** | 576-aa same-spacing readout — NOT 1-mismatch |
| 576 aa · end −3 | `UUUAUU` | 4–9 | 1/5 | window-end alternative |
| 576 aa · spacing 5 | `AUCUUU` | 1–6 | 4/5 | requires a 5-nt spacing (not the 3-nt spacing used to build the RNA) |

Accordingly, the statement that the 576-aa protein has a same-spacing 1-mismatch (4/5) target is **retracted**; the 12-nt RNA is a hypothesis RNA built from the original page's layout (edited A at 378, 3-nt spacer). In addition, cob 378 was **already a known candidate** in the original conjecture — it ranked first for an *H. perezi* fusion and second for its *Hematodinium* sp. ortholog (conjecture page, ev-map block) — so it is **not** an independent novel prediction of this audit.

**3.8.2 Editing-site audit update.** Independent re-alignment of the three GenBank mRNAs against 26 DNA fragments (156 alignment scores, all matching the packaged `data/phase1/mt_edits_genbank.json`) gave the following verdicts:

**Table 10B. Editing-site audit update (GenBank DNA vs mRNA; alignment score ≥500).**

| Candidate | v1.1.0 count | v1.2.0 verdict | Basis |
| --- | --- | --- | --- |
| A→G | 15 sites | **all 15 retained** | independent re-alignment; cob 378 DNA A confirmed in both HE610756 (dna_pos 280) and HE610757 (dna_pos 261) |
| cox1 C→U | 4 (476, 720, 1229, 1304) | **4 retained as candidate sites** | Jackson et al. 2012 counts 4 C→U sites in total, but the full coordinates are unpublished, so exact identity cannot be asserted |
| cob 523, 588 | part of the former 7 C→U | **recommended EXCLUDED** | arises from alignments carrying a 289-nt gap (HE610744, HE610763); HE610757 covers both positions gap-free and matches the cDNA 31/31 at each |
| cox3 670 | part of the former 7 C→U | **unresolved / deferred** | single short alignment (HE610746, score 591) |

**3.8.3 Selection-bias and false-positive null analysis (970-candidate mitochondrial transcriptome).** The independent audit constructed 970 candidate positions in the mitochondrial transcriptome and computed exact probabilities preserving per-gene edit counts:

**Table 10C. Random-match probability of simple mismatch-based target selection (970 candidates; cited from the independent audit — not recomputed here).**

| Null model | P(random match) |
| --- | ---: |
| Uniform single window | 1.56% |
| Composition + terminal A fixed | 3.18% |
| Actual context + 15-site scan | 34.09% |
| + codon phase preserved | 37.75% |
| + local context preserved | 25.00% |
| 11-spacing scan | 98.48% (observed 3 vs expected 3.58; P(≥3) = 73.71%) |
| Repeat-symbol permutation + 15-site + 11-spacing | 99.64% |

**Framing.** These numbers show that simple mismatch-based target selection lacks statistical specificity. They do **not** falsify the original conjecture's custom ranking test.

### 3.9 v1.3.0 supplement — AF3 cross-substitution controls Edit_C3A and Uned_A3C (10 models; template-free)

Two follow-up AlphaFold Server jobs designed in the independent audit (2026-12-28 21:59 KST) were run on 2026-12-29 and are reported here as the v1.3.0 local supplement (§4.9; Figure 4; `results/supplement_v1_3_0.json`; `results/supplement_10model_table.csv`). The v1.2.0 20-model values are unchanged. All 10 new models are template-free (`useStructureTemplate: false` 2/2; no `templates/`; 0 `_ma_template` rows in 10/10 mmCIF), chain-verified per model (A = 576-aa protein, B = ZN, C = 12-nt RNA; tokens 589; atoms A 4420, B 1, C 251/249) and report `has_clash = 0.0` (10/10). Both substitute the same window position (base 3, flanked by U) reciprocally between the edit-background window (cob 367–378; cob378 = **nt12**; substituted nt3 = **cob369**) and the uned-background window (cob 371–382; cob378 = **nt8**; substituted nt3 = **cob373**; cob382 = nt12).

**Design — 2×2 cross-substitution (background × position-3 base).**

| Background window (seed) | Position 3 = C | Position 3 = A |
| --- | --- | --- |
| edit: cob 367–378 (seed 142001) | **E cob378edit** `AUCUUUAUUAUA` (A4/U7/C1) [v1.2.0] | **Edit_C3A** `AUAUUUAUUAUA` (A5/U7/C0) [v1.3.0] |
| uned: cob 371–382 (seed 142003) | **Uned_A3C** `UUCUUAUAUUAA` (A4/U7/C1) [v1.3.0] | **U cob382unedA** `UUAUUAUAUUAA` (A5/U7/C0) [v1.2.0] |

**Design caveats (stated before the numbers).** The two 12-nt windows overlap by **8 nt** (cob 371–378: `UUAUUAUA` in E, Edit_C3A and U; `UUCUUAUA` in Uned_A3C because cob373 = nt3 of the uned window is substituted inside the overlap), so the backgrounds are not independent sequence contexts. Each condition keeps its background's paired seed (142001 vs 142003): background and seed remain confounded. Each condition has **one seed** (5 diffusion samples = pseudo-replicates). **No inferential p-values are reported** — no exact permutation p, no complete-separation p; ranges, medians and means are descriptive only. Because composition and position-3 identity are coupled (C gain = A loss), these controls cannot isolate an independent causal effect of cytosine.

**Table S1. Same-background before/after comparisons (medians; 5-model range in parentheses).**

| Comparison | RNA | A–RNA ipTM | ZN→RNA closest (Å) | Nearest nt to ZN (5 models) | Deaminase pLDDT | ZN pLDDT | RNA pLDDT | PAE min A→RNA (Å)† |
| --- | --- | ---: | ---: | --- | ---: | ---: | ---: | ---: |
| cob378edit (Edit parent, 142001) | `AUCUUUAUUAUA` | **0.760** (0.74–0.80; mean 0.770) | **48.35** (45.63–49.10) | nt12(A) 5/5 | 79.58 | 85.48 | 67.04 | 3.54 (3.05–3.77) |
| **Edit_C3A** (142001) | `AUAUUUAUUAUA` | **0.670** (0.56–0.74; mean 0.656) | **48.36** (46.08–49.03) | nt12(A) 5/5 | 83.30 | 91.29 | 59.23 | 5.38 (4.20–7.02) |
| **Δ Edit_C3A − cob378edit** | cob369 C3→A | **−0.090** | **+0.01 Å** | nt3 0/5 (71.55–76.67 Å) | +3.72 | +5.81 | −7.81 | +1.84 |
| cob382unedA (Uned parent, 142003) | `UUAUUAUAUUAA` | **0.710** (0.66–0.75; mean 0.714) | **10.96** (5.83–13.57) | nt11(A) 3/5, nt12(A) 2/5 | 43.54 | 51.65 | 58.45 | 4.46 (3.29–5.28) |
| **Uned_A3C** (142003) | `UUCUUAUAUUAA` | **0.730** (0.72–0.75; mean 0.736) | **21.05** (12.71–21.35) | nt11(A) 2/5, nt12(A) 3/5 | 54.90 | 62.07 | 64.96 | 3.38 (3.22–3.83) |
| **Δ Uned_A3C − cob382unedA** | cob373 A3→C | **+0.020** | **+10.09 Å (farther)** | nt3 0/5 (36.21–41.48 Å) | +11.36 | +10.42 | +6.51 | −1.08 |

† Summary `chain_pair_pae_min` (brief reference values); full-data recomputation agrees within 0.07 Å (e.g. Edit_C3A full-data 4.20, 4.20, 5.40, 6.60, 7.00 → median 5.40). The v1.2.0 tables report full-data recomputed PAE minima.

**Table S2. All five RNA conditions (medians; 5 models each; `*` marks the two new v1.3.0 conditions).**

| Condition | Background / pos3 | A–RNA ipTM | PAE min (Å)† | RNA pLDDT | Deam pLDDT | ZN pLDDT | PPR pLDDT | ZN→RNA (Å) | Nearest nt |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- |
| cob378edit (E) | edit / C3 | 0.760 | 3.54 | 67.04 | 79.58 | 85.48 | 91.61 | 48.35 | nt12(A) 5/5 |
| Edit_C3A* | edit / A3 | 0.670 | 5.38 | 59.23 | 83.30 | 91.29 | 91.22 | 48.36 | nt12(A) 5/5 |
| cob378shuf (S) | shuffle | 0.730 | 4.46 | 58.91 | 80.70 | 86.75 | 88.78 | 38.73 | nt12(A) 5/5 |
| cob382unedA (U) | uned / A3 | 0.710 | 4.46 | 58.45 | 43.54 | 51.65 | 88.32 | 10.96 | nt11 3/5, nt12 2/5 |
| Uned_A3C* | uned / C3 | 0.730 | 3.38 | 64.96 | 54.90 | 62.07 | 87.79 | 21.05 | nt11 2/5, nt12 3/5 |

**Table S3. ZN geometry at the nucleotide level — the closest base is 3′-terminal nt11–12(A), not the substituted nt3(C).**

| Model | Edit_C3A closest nt (Å) | Edit_C3A nt3(A) (Å) | Uned_A3C closest nt (Å) | Uned_A3C nt3(C) (Å) | Uned_A3C nt8 = cob378 (Å) | Uned_A3C nt3 − closest (Å) |
| :-: | --- | ---: | --- | ---: | ---: | ---: |
| m0 | nt12(A) 48.36 | 76.67 | nt11(A) 21.35 | 40.87 | 32.11 | +19.52 |
| m1 | nt12(A) 48.95 | 76.35 | nt12(A) 21.06 | 41.48 | 32.14 | +20.42 |
| m2 | nt12(A) 49.03 | 75.01 | nt11(A) 14.07 | 40.89 | 26.22 | +26.82 |
| m3 | nt12(A) 46.72 | 73.50 | nt12(A) 21.05 | 40.97 | 33.95 | +19.92 |
| m4 | nt12(A) 46.08 | 71.55 | nt12(A) 12.71 | 36.21 | 23.90 | +23.50 |

**Findings.** (i) **The 27.31 Å difference between Edit_C3A (48.36 Å) and Uned_A3C (21.05 Å) is NOT an A3C effect**: the two conditions differ in RNA background and seed, and within the same uned background A3C moves ZN→RNA **+10.09 Å farther** from the parent (10.96 → 21.05 Å); within the edit background C3→A changes ZN→RNA by **+0.01 Å** (48.35 → 48.36 Å). (ii) **The nucleotide closest to ZN in Uned_A3C is the 3′-terminal nt11–12(A)** (nt11 2/5, nt12 3/5; 12.71–21.35 Å), never the substituted **nt3(C)** (0/5; 36.21–41.48 Å; 19.52–26.82 Å farther than the closest terminal A); cob 378 in the uned window is **nt8(A)** (23.90–33.95 Å). In Edit_C3A the closest nucleotide is nt12(A) 5/5 (46.08–49.03 Å) and substituted nt3(A) is 71.55–76.67 Å away (parent E nt3 71.55–75.68 Å; parent U nt3 32.33–39.48 Å, nt8 20.85–30.43 Å). Neither substitution brings the substituted base to the Zn active site — there is no active-site reach. (iii) **Deaminase-module/ZN prediction confidence tracks the background (and paired seed), not position 3**: edit-background conditions are high whether position 3 is C (79.58 / 85.48) or A (83.30 / 91.29), while uned-background conditions stay low or intermediate whether position 3 is A (43.54 / 51.65) or C (54.90 / 62.07), below apo (65.14 / 73.53). Composition alone does not explain the branch (same C1/A4 composition: E 79.58 vs Uned_A3C 54.90; same C0/A5 composition: U 43.54 vs Edit_C3A 83.30). The hypothesis that a C at position 3 raises deaminase-module confidence is therefore **not supported** by these controls; context vs seed cannot be separated because they remain confounded. (iv) **Interface metrics shift in opposite directions**: edit background C3→A worsens A–RNA ipTM (0.760→0.670), PAE min (3.54→5.38 Å; ranges non-overlapping) and RNA pLDDT (67.04→59.23) while deaminase/ZN pLDDT rises; uned background A3→C improves ipTM (0.710→0.730), PAE min (4.46→3.38 Å) and RNA pLDDT (58.45→64.96) while deaminase/ZN remains low. There is no consistent substitution direction; none is read as a single-base effect. (v) **`has_clash = 0.0` again is not a clash-free certificate**: 10/10 models report `has_clash = 0.0`, yet 10/10 contain protein–RNA heavy-atom pairs <2.0 Å (113 pairs; 29 <1.5 Å; minimum **0.17 Å**, Edit_C3A m3 W120 CZ3–U5 N3; Edit_C3A 64 pairs / 18 <1.5 Å; Uned_A3C 49 pairs / 11 <1.5 Å); 9/10 models have pairs <1.5 Å. (vi) **Boltz-2 cross-engine note (independent run; not part of this package).** In the 2026-12-29 Boltz-2 Scientific run of the same two RNAs (one run per condition, 5 diffusion samples; raw not redistributed), the global ipTM median was 0.734 (Edit_C3A) vs 0.748 (Uned_A3C), a difference of **+0.014**, but the means were 0.744 vs 0.722 (**−0.023; the sign reverses between median and mean**); pair [1][0] medians were **identical (0.781 vs 0.781)**, pair [0][1] differed by +0.070 (0.531 vs 0.601) and Zn [2][0] was 0.9805 in both. **ZN–RNA geometry was not reproduced across engines** (AF3 48.36 vs 21.05 Å; Boltz-2 39.65 vs 32.00 Å; nearest nucleotides also differ). Within one engine, confidence, pLDDT and ipTM are not independent evidence (confidence is their weighted combination), and Boltz-2's Zn confidence of 0.98 is not evidence of active-site placement.

**Table S4. Boltz-2 cross-engine comparison for the same two cross-substitution RNAs (independent run; verified locally; raw not packaged).**

| Metric | Edit_C3A (Boltz-2) | Uned_A3C (Boltz-2) | Comparison |
| --- | ---: | ---: | --- |
| Global ipTM median | 0.734 | 0.748 | +0.014 |
| Global ipTM mean | 0.744 | 0.722 | −0.023 (sign reverses) |
| pair [1][0] median | 0.781 | 0.781 | identical |
| pair [0][1] median | 0.531 | 0.601 | +0.070 |
| Zn [2][0] median | 0.9805 | 0.9805 | identical |
| ZN–RNA closest median (range) Å | 39.65 (36.30–49.40) | 32.00 (24.33–37.00) | AF3: 48.36 vs 21.05 → **not reproduced** |
| Nearest nt (5 models) | nt2, nt12, nt12, nt1, nt12 | nt1, nt2, nt12, nt2, nt12 | **not reproduced** |

**Figure 4.** `figures/fig4_cross_substitution_controls.png` — (A) A–RNA ipTM, (B) deaminase-module and ZN pLDDT by background, (C) ZN geometry (closest atom; substituted nt3; cob 378), (D) PAE minimum A→RNA for the five RNA conditions.

## 4. Discussion — what AF3 supports and what it does not

**1. Catalytic placement is not reproduced — no active-site reach (lead mechanistic counter-point).** Even in the best-supported condition (cob378edit) the ZN ion is **45.6–49.1 Å from the closest RNA atom** (shuffle 32.2–39.7 Å; apo has no RNA). The catalytic Zn site therefore does not contact the RNA, the Zn is far from the proposed target base, and the model does not show the adenosine positioned at the deaminase active site. The short unedA ZN→RNA distances (5.8–13.6 Å) are a consequence of the low-confidence deaminase module (pLDDT 41.6–45.3) being dragged over the RNA; they are **not** evidence of catalysis. Any claim of "active-site reach" from these 20 models would be false.

**2. What is supported (prediction confidence only).** AF3 gives a coherent, well-folded PPR array (residues 50–265, pLDDT 86.9–91.9) and places a 12-nt RNA on its inner face in all three RNA jobs (A–RNA ipTM 0.66–0.80; PAE minimum 3.0–5.3 Å; 37–54 protein residues and 11–12 RNA nucleotides in contact). The Zn site of the C-terminal deaminase module is structurally intact in edit, shuffle and apo (H524 1.7–2.1 Å, E526 2.7–3.3 Å, C549 2.3–2.5 Å, C552 1.7–2.2 Å; CxxC 1.68–2.18 Å). Relative to apo, the deaminase module shows **increased prediction confidence when the 12-nt RNA condition is A4/U7/C1** (+14.4 pLDDT in edit, +15.8 in shuffle, vs apo 65.1) and **reduced prediction confidence when the RNA condition is A5/U7, C=0** (unedA 41.6–45.3, −21.4; ZN 49.9–52.2). This is an observed RNA-condition-associated change, not a causal effect specific to cytosine: edit/shuffle and unedited differ simultaneously in base composition, base order/context and seed, and the C=0 arm is a single RNA species.

**3. What is not supported — base-specific recognition.** The edit-target RNA and the composition-matched shuffle share the same base composition and the same A–RNA ipTM range (0.74–0.80 vs 0.73–0.74; 23/25 cross-pairs, overlapping ranges). The edit is higher than the shuffle in PAE minimum/median, RNA pLDDT and PPR-array pLDDT (complete range separation; exploratory descriptive, p = 1/252 where separated), but **lower in deaminase-module and ZN pLDDT** (2/25 and 2/25 cross-pairs) and not different in contact counts (321 vs 351 pairs <4 Å). Thus the interface metrics that do favour edit describe a modest improvement in interface geometry, not a specific recognition signature. The earlier 1-mismatch (4/5) readout match for the 576-aa protein is retracted (§3.8); the 4/5 match belongs to the 610-aa sibling reading frame. The unedited-A RNA (A5/U7, C=0) shows the largest contact area (488 pairs) because its low-confidence deaminase module wraps non-specifically over the RNA — a geometry that must not be read as stronger binding.

**4. Self-falsification item — observed RNA-condition association vs single-seed variability and confounds.** The ±14–16 vs −21 branch is based on a single seed per condition (5 diffusion samples = effectively n = 1; 5 pseudo-replicated models each). The two A4/U7/C1 conditions (edit, shuffle) give +14.4 and +15.8 while the A5/U7, C=0 condition (seed 142003) gives −21.4, but without additional seeds and wet-lab RNA-binding assays this remains a **hypothesis** (an observed RNA-condition-associated increase or reduction in prediction confidence), not a validated effect. Edit/shuffle (A4/U7/C1) vs unedited (A5/U7, C=0) differ simultaneously in base composition, base order/context and seed (142001/142002 vs 142003), and the C=0 control is only one RNA species (cob382unedA); the contribution of cytosine presence cannot be separated from these factors. It also does not distinguish base-specific recognition: both A4/U7/C1 RNAs raise the module prediction confidence equally.

**5. Self-falsification item — `has_clash = 0.0` is not clash-free.** All 20 models report `has_clash = 0.0`, yet all 15 RNA models contain protein–RNA heavy-atom pairs <2.0 Å (151 pairs; 40 <1.5 Å; minimum 0.52 Å). Under the official AF3 definition `has_clash` is a global large-scale-clash flag (>50% of a chain's atoms or >100 clashing atoms), so these are local overlaps below the global clash thresholds; the AF3 clash flag cannot be used as evidence that the static interface is stereochemically clean.

**6. Phase-1 reproducibility limit — original statistics not reproduced.** The conjecture page reports **3/17, 7/15 and 5/16** fusion matches against 0.56, 1.0–1.5 and 0.37 expected, and 8-site RNA/DNA read fractions (57% vs 0.3%). The repeat-finding programs, scoring function and null distributions are not public, so these statistics cannot be reproduced from the page; the 8-site SRA read counts were not re-queried here. What Phase 1 did reproduce is the sequence-level evidence: 13 fusion families, GEMP01013975|+2 (576 aa, 6 PF13041 repeats, PF14424 12.3 bits, HAE524…CISC549), and **15 A→G editing sites** (incl. cob 378, cox1 592 and cox1 1048) plus **4 cox1 C→U candidate sites** (§3.8, Table 10B).

**7. Reading-frame retraction — what the cob 378 RNA is and is not.** The 12-nt edit RNA is built from cob 367–378 with the edited A at 378 and a 3-nt spacer (the plant spacing-4 rule minus one), following the conjecture page's layout. The earlier claim that its upstream bases match the conservative code readout `AUCU?C??` at 4/5 decodable positions (1 mismatch, 372 C↔U) is **retracted for the 576-aa protein**: that readout belongs to the 610-aa sibling GEMP01010681, and applying the 610-aa reading frame to the 576-aa protein shifts the RNA window by 2 nt (Table 10A; 576 aa same spacing `CUUUAU` 2/5; end −3 `UUUAUU` 1/5; spacing 5 `AUCUUU` 4/5). cob 378 was already ranked first for an *H. perezi* fusion and second for its *Hematodinium* sp. ortholog in the original conjecture, so it is not an independent novel prediction. The AF3 results are therefore a compatibility test of a hypothesis RNA, not independent confirmation of the PPR code. A 12-nt RNA is also short for an evaluation of a multi-repeat PPR code (six repeats, ~6 bases), and the model cannot resolve the 3-nt spacing rule.

**7b. Selection-bias and false-positive null — simple mismatch-based selection lacks specificity.** In a 970-candidate mitochondrial transcriptome null analysis (cited from the independent audit; §3.8, Table 10C) the random-match probability rises from 1.56% (uniform single window) to 34.09% with the actual context and a 15-site scan, 37.75% with codon phase preserved, 25.00% with local context preserved, 98.48% with an 11-spacing scan (observed 3 hits vs expected 3.58; P(≥3) = 73.71%) and 99.64% with repeat-symbol permutation plus 15-site and 11-spacing scans. Simple mismatch-based target selection therefore has no demonstrated statistical specificity. This does **not** falsify the original conjecture's custom ranking test (3/17, 7/15, 5/16), which remains unreproducible because its scoring code and null model are not public.

**8. What would move the claim forward.** (i) Same-protein AF3 jobs with additional seeds per condition (to test the observed RNA-condition association) — the reciprocal base-3 controls Edit_C3A and Uned_A3C have been run (v1.3.0 supplement, §3.9); single-seed status is unchanged; (ii) zero-mismatch targets from a decoded repeat array using the 576-aa reading frame; (iii) full-length, physiologically spaced RNA substrates (≥ the array footprint) and mutated-repeat controls; (iv) **wet-lab RNA binding (EMSA), Zn-dependent deaminase activity and editing assays** — AF3 reports neither ΔG nor catalysis; (v) release of the author's repeat-finding/scoring code so the 3/17, 7/15, 5/16 statistics can be recomputed.

### 4.9 Follow-up controls — executed in the v1.3.0 supplement (§3.9)

Two follow-up AlphaFold Server jobs were designed (independent audit, 2026-12-28 21:59 KST) and were **run on 2026-12-29** as the v1.3.0 local supplement (§3.9; 2 conditions × 5 models = 10 models; packaged input JSONs `inputs/af3_142_G13975_Edit_C3A_ZN.json` and `inputs/af3_142_G13975_Uned_A3C_ZN.json`). The v1.2.0 record listed them as pending; that status is superseded.

**Table 10D. Follow-up controls — RUN (2026-12-29) in v1.3.0; see §3.9.**

| Control | Background RNA | Substitution | Resulting RNA | Composition | Seed | Run status |
| --- | --- | :-: | --- | :-: | ---: | --- |
| **Edit_C3A** | cob378edit `AUCUUUAUUAUA` | cob369 C3→A | `AUAUUUAUUAUA` | A5/U7/C0 | 142001 | **run** (10 models total with Uned_A3C; all template-free) |
| **Uned_A3C** | cob382unedA `UUAUUAUAUUAA` | cob373 A3→C | `UUCUUAUAUUAA` | A4/U7/C1 | 142003 | **run** (cob378 = nt8 in this window) |

**Outcome against the pre-specified reading:** a vanish of the deaminase/ZN pLDDT branch difference is not observed in the direction expected for a shared position-3 C effect — edit-background C3 (79.58) and A3 (83.30) are both high, uned-background A3 (43.54) and C3 (54.90) both low/intermediate; the branch tracks background (and paired seed), not position 3. Edit_C3A ipTM 0.760→0.670 and ZN→RNA 48.35→48.36 Å (+0.01); Uned_A3C ipTM 0.710→0.730 and ZN→RNA 10.96→21.05 Å (+10.09 Å farther). The nearest ZN nucleotide is nt11–12(A), not substituted nt3(C). No inferential p-values (single seed, pseudo-replicates, 8-nt overlap, background–seed confounded).

## 5. Limitations and honest-scope statement

1. **No wet-lab data.** AF3 scores (ipTM/pTM/PAE/pLDDT) are confidence estimates, not affinities; binding, Zn-dependent deamination and RNA editing were not tested.
2. **One seed per condition;** the 5 models per job are 5 diffusion samples of that seed (effectively n = 1 per condition) and pseudo-replicates, not independent biological replicates. Exact permutation p = 1/252 applies only where 5-model ranges are completely separated and under an exchangeability assumption; 5/5 and 25/25 are exploratory descriptive separations, not counts of independent validations.
3. **Main 20-model package: 4 conditions only** (three 12-nt RNA jobs + apo_ZN); the v1.3.0 supplement adds 2 cross-substitution conditions × 5 models = 10 models (total **6 conditions, 30 models**). No mutation-of-repeat control, no other fusion family (e.g. GEMP01029709, PF14424 34.9 bits), no longer RNA substrates, and no multiple seeds per condition were run.
4. **The cob 378 RNA is a hypothesis RNA; the same-spacing 1-mismatch (4/5) claim for the 576-aa protein is retracted** (§3.8, Table 10A: 576-aa same spacing `CUUUAU` 2/5; the 4/5 match belongs to the 610-aa sibling); the 3-nt spacing rule and 6-repeat readout are not structurally resolved by a 12-nt RNA.
5. **The original matching statistics (3/17, 7/15, 5/16) and 8-site SRA read counts are not reproduced** — the custom programs are not public and SRA reads were out of scope.
6. **Observed RNA-condition association is a hypothesis, and the C=0 arm is a single RNA species.** Edit and shuffle (A4/U7/C1) vs unedited (A5/U7, C=0) differ simultaneously in base composition, base order/context and seed (142001/142002 vs 142003); the C=0 control is only one RNA species (cob382unedA). Although the two A4/U7/C1 conditions (edit 142001, shuffle 142002) give +14.4/+15.8 while the A5/U7, C=0 condition (142003) gives −21.4, single-seed variation, base composition/order and the single C=0 RNA cannot be separated; this is an observed RNA-condition-associated change, not an effect specific to cytosine.
7. **No active-site reach:** ZN→RNA 45.6–49.1 Å (edit), 32.2–39.7 Å (shuffle); the unedA 5.8–13.6 Å is a low-confidence-deaminase artefact (deaminase pLDDT 41.6–45.3).
8. **`has_clash = 0.0` does not mean clash-free:** 15/15 RNA models have protein–RNA pairs <2.0 Å (151 pairs; minimum 0.52 Å) — local overlaps below the global clash thresholds (AF3 flags only large-scale clashes: >50% of a chain's atoms or >100 clashing atoms).
9. **AF3 chain reordering** (B = ZN, C = RNA) was caught from output mmCIF and token counts; all metrics use the verified role map. Templates were not used (`_ma_template` 0 rows; no `templates/` folder).
10. **Not a priority claim.** The "0 prior audits" statement is scoped to the public indexes searched on 2026-12-28 (Zenodo, DataCite, GitHub repositories/issues, Europe PMC, Crossref; OpenAlex returned HTTP 429).
11. **Local AF3 raw outputs are not redistributed** (AlphaFold Server Output Terms of Use); all derived numbers are in `results/verified_numbers.json` (no coordinates, PAE matrices or MSAs). This package is a **published record v1.0.0** (GitHub Release v1.0.0, id 500478475; Zenodo record 25708579, Version DOI 10.5281/zenodo.25708579) with the v1.1.0 major revision on GitHub main, the v1.2.0 local revision and this v1.3.0 local supplement (not pushed; Release v1.0.0 and existing DOI unchanged; no v1.2.0/v1.3.0 Release/Zenodo).
12. **v1.2.0 corrections.** Reading-frame retraction (§3.8, Table 10A); editing-site audit (15 A→G retained; 4 cox1 C→U candidates; cob 523/588 recommended excluded; cox3 670 deferred; Table 10B); 970-candidate selection-bias null (cited; Table 10C — does not falsify the original conjecture's custom ranking test); residue contact-frequency rounding fixes. The two follow-up controls (Edit_C3A, Uned_A3C) listed as pending in v1.2.0 are now run in the v1.3.0 supplement (§3.9, §4.9).
13. **v1.3.0 supplement limitations.** 2 conditions × 5 models = 10 models; one seed per condition (142001, 142003; 5 diffusion samples = pseudo-replicates); 8-nt window overlap (cob 371–378); background confounded with seed; **no inferential p-values**; A3C moves ZN→RNA +10.09 Å farther from the Uned parent (Edit_C3A +0.01 Å), closest nucleotide is nt11–12(A) not substituted nt3(C), cob 378 = nt8 in the uned window; deaminase/ZN pLDDT tracks background, not position 3; 10/10 `has_clash = 0.0` yet 10/10 local overlaps <2.0 Å (113 pairs; 29 <1.5 Å; min 0.17 Å); Boltz-2 cross-engine global ipTM median +0.014 / mean −0.023 (sign reversed), pair [1][0] 0.781 identical, Zn geometry not reproduced; README ipTM median typo 0.77→0.76 (mean 0.77) corrected.

## 6. Data and code availability

- **Package:** `publish/conj142-ppr-deaminase-audit/` — public preprint: GitHub [jacobach5025-blip/conj142-ppr-deaminase-audit](https://github.com/jacobach5025-blip/conj142-ppr-deaminase-audit), Release v1.0.0 (id 500478475); Zenodo v1.0.0 Version DOI [10.5281/zenodo.25708579](https://doi.org/10.5281/zenodo.25708579) (Concept DOI [10.5281/zenodo.25708578](https://doi.org/10.5281/zenodo.25708578); record [25708579](https://zenodo.org/records/25708579)).
- **Single derived-numbers file:** `results/verified_numbers.json` — 20 per-model rows, per-condition ranges and means, 6 pairwise comparisons, delta-vs-apo branch, ZN geometry, `has_clash` vs overlap analysis, residue profiles, chain verification/reordering record, input checks, Phase-1 snapshots (`data/phase1/`).
- **CSV tables:** `results/af3_20model_table.csv`, `results/per_residue_plddt_min_dist.csv`.
- **Independent-audit corrections record (v1.2.0):** `results/independent_audit_v1_2_0.json` — reading-frame table, editing-site audit, 970-candidate null table (cited), follow-up controls were pending in v1.2.0 and are now run in v1.3.0 (§3.9).
- **v1.3.0 supplement records:** `results/supplement_v1_3_0.json` (10 per-model rows, same-background before/after, 2×2 design, ZN nearest-nucleotide analysis, clash analysis, Boltz-2 cross-engine block, brief reference check), `results/supplement_10model_table.csv`, `figures/fig4_cross_substitution_controls.{png,pdf}`, `scripts/08_analyze_af3_supplement_v1_3_0.py`, `scripts/09_make_fig4_cross_substitution.py`.
- **Scripts:** `scripts/01_analyze_af3_20models.py` (recomputation; `--af3-root` to point at the raw AF3 output), `scripts/02_make_fig1_domain_ppr.py`, `scripts/03_make_fig2_rna_interface.py`, `scripts/04_make_fig3_zn_clash.py` (figures 1–3, 300 dpi PNG + PDF), `scripts/08_analyze_af3_supplement_v1_3_0.py` (v1.3.0 supplement recomputation), `scripts/09_make_fig4_cross_substitution.py` (figure 4), `scripts/05_build_ko_pdf.py` (Korean PDF), `scripts/06_verify_package.py` (package verification), `scripts/07_write_manuscript_md.py` (this file).
- **Inputs:** `inputs/` — the **six** submitted AF3 job-request JSONs (4 main + 2 supplement; parse-equal to each `job_request.json`), `FUSION_142_GEMP01013975_verified.fasta`, `AF3_142_sequence_metadata.json`, `README_inputs.md`.
- **Figures:** `figures/fig1_domain_and_ppr_scores.{png,pdf}`, `figures/fig2_rna_interface_and_pae.{png,pdf}`, `figures/fig3_zn_distance_and_clash_audit.{png,pdf}`, `figures/fig4_cross_substitution_controls.{png,pdf}`.
- **Phase-1 report:** `docs/phase1-audit-2026-12-28.md`; machine-readable snapshots: `data/phase1/` (fusion_family_summary_13.json, template_circularity.json, af3_input_validation.json, novelty_audit_2026-12-28.json, mt_edits_genbank.json, pf14424_hits.json).
- **Terms:** `terms_of_use.md` (AlphaFold Server Output Terms of Use).

## 7. References

[1] Anthropic — *Claude Conjectures — Conjecture #142: A parasitic dinoflagellate may use the plant PPR code to select adenosines for mitochondrial RNA editing*, Version 1, 2026-12-17T16:20:24Z, <https://conjectures.claude.com/genome-gazing/142> (status conjecture/Open; section gene-editors; content_sha256 `97dfaa3dcb8f992d543e3be781dfd8a21893b7d70157d0113f035a79d240989a`).  
[2] Jackson, C.J., Norman, J.E., Schnare, M.N., Gray, M.W., Giegé, P. et al. — *The Mitochondrial Genome and Transcriptome of the Basal Dinoflagellate Hematodinium sp.*, Genome Biol. Evol. 2012, doi:10.1093/gbe/evr122.  
[3] Mungpakdee, S. et al. — *Massive Gene Transfer and Extensive RNA Editing of a Symbiotic Dinoflagellate Plastid Genome*, Genome Biol. Evol. 2014, doi:10.1093/gbe/evu109.  
[4] Liew, Y.J. et al. — *Condition-specific RNA editing in the coral symbiont Symbiodinium microadriaticum*, PLoS Genet. 2017, doi:10.1371/journal.pgen.1006619.  
[5] Berdieva, M. et al. — *RNA-Binding Proteins in Dinoflagellates*, Int. J. Mol. Sci. 2026, <https://pmc.ncbi.nlm.nih.gov/articles/PMC12787238/>.  
[6] Abramson, J. et al. — *Accurate structure prediction of biomolecular interactions with AlphaFold 3*, Nature 630, 493–500 (2024), doi:10.1038/s41586-024-07487-w.  
[7] Valach, M. et al. — *A microeukaryotic PPR-DYW protein supports multisite C- and A-deamination RNA editing*, bioRxiv 2026, doi:10.64898/2026.09.04.749523.  
[8] Barkan, A. et al. — *A combinatorial amino acid code for RNA recognition by pentatricopeptide repeat proteins*, PLoS Genet. 2012, doi:10.1371/journal.pgen.1002910; Yan, J. et al. — *Delineation of pentatricopeptide repeat codes for target RNA prediction*, Nucleic Acids Res. 2019, doi:10.1093/nar/gkz075.  
[9] Gilboda (@gilboda1) — *Claude Conjecture #142 — Hematodinium PPR–deaminase 융합 · 1단계 정밀 해부 · AF3 입력 준비*, Phase-1 audit report, 2026-12-28 14:30 KST (packaged as `docs/phase1-audit-2026-12-28.md`; machine-readable snapshot `data/phase1/`).  
[10] Gilboda (@gilboda1), Ph.D. — *Independent Computational Auditing of AI-Generated Biological Conjectures: A 13-Preprint Protocol, Failure-Mode Taxonomy, and Corpus*, v1.0.0, 2026-12-28, DOI [10.5281/zenodo.25705162](https://doi.org/10.5281/zenodo.25705162).  
[11] EukProt v3 EP00397 (*Hematodinium* sp. SG-2012; GEMP01 TSA, NCBI TSA master `GEMP00000000.1`, PRJNA317731, 222,656 transcripts), NCBI/ENA; GenBank `HE610721`–`HE610773` (*Hematodinium* sp. cox1, cob, cox3 mRNA and DNA fragments); Pfam `PF14424`, `PF13041`, `PF01535`, `PF12854`, `PF13812`; AlphaFold DB `A0A813FCG5`, `A0A1Q4R5D6` — 2026-12-28 access.  
[12] Google DeepMind — *AlphaFold Server Output Terms of Use*, <https://alphafoldserver.com/output-terms> (packaged as `terms_of_use.md`).  

---

## Appendix A — 20-model table (all values from `results/verified_numbers.json → models`)

**Table 11. AF3 20-model table — conditions: E = cob378edit, S = cob378shuf, U = cob382unedA, A = apo_ZN. pair ipTM = chain-pair ipTM (A–RNA for RNA jobs, A–ZN); PAE in Å; <2 Å = protein–RNA heavy-atom pairs <2.0 Å; deam = deaminase module pLDDT (450–576); PPR = PPR-array pLDDT (50–265); RNA = chain C pLDDT; ZN = ZN ion pLDDT; ZN→RNA = closest ZN–RNA distance (Å). All 20 models have has_clash = 0.0.**

| Cond | Model | Seed | ipTM | A–RNA ipTM | A–ZN ipTM | PAE min A→RNA | PAE med A→RNA | deam pLDDT | PPR pLDDT | RNA pLDDT | ZN pLDDT | <4 Å | <2 Å | min Å | ZN→RNA Å | has_clash |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| **E** | m0 | 142001 | 0.75 | 0.80 | 0.96 | 3.0 | 10.6 | 78.6 | 91.4 | 72.4 | 84.4 | 398 | 18 | 0.52 | 45.6 | 0.0 |
| **E** | m1 | 142001 | 0.75 | 0.79 | 0.96 | 3.2 | 11.0 | 79.5 | 91.6 | 71.9 | 84.8 | 312 | 5 | 1.37 | 48.6 | 0.0 |
| **E** | m2 | 142001 | 0.72 | 0.76 | 0.96 | 3.5 | 11.8 | 80.4 | 91.9 | 65.1 | 86.2 | 304 | 6 | 1.17 | 48.4 | 0.0 |
| **E** | m3 | 142001 | 0.72 | 0.76 | 0.97 | 3.8 | 11.6 | 79.7 | 91.0 | 67.0 | 85.5 | 308 | 4 | 1.78 | 46.7 | 0.0 |
| **E** | m4 | 142001 | 0.70 | 0.74 | 0.96 | 3.6 | 12.1 | 79.6 | 91.8 | 63.1 | 85.5 | 283 | 9 | 1.53 | 49.1 | 0.0 |
| **S** | m0 | 142002 | 0.70 | 0.74 | 0.96 | 4.3 | 13.6 | 81.8 | 89.0 | 57.9 | 88.3 | 277 | 8 | 1.38 | 39.7 | 0.0 |
| **S** | m1 | 142002 | 0.70 | 0.74 | 0.96 | 4.6 | 13.3 | 80.3 | 88.8 | 60.2 | 85.8 | 342 | 5 | 1.31 | 39.7 | 0.0 |
| **S** | m2 | 142002 | 0.68 | 0.73 | 0.96 | 4.6 | 13.8 | 81.5 | 88.8 | 58.8 | 87.8 | 304 | 3 | 1.58 | 36.3 | 0.0 |
| **S** | m3 | 142002 | 0.69 | 0.73 | 0.96 | 4.3 | 14.1 | 80.3 | 87.9 | 58.9 | 86.1 | 389 | 12 | 0.92 | 32.2 | 0.0 |
| **S** | m4 | 142002 | 0.68 | 0.73 | 0.96 | 4.5 | 14.1 | 80.7 | 88.0 | 59.4 | 86.8 | 443 | 10 | 0.71 | 38.7 | 0.0 |
| **U** | m0 | 142003 | 0.71 | 0.75 | 0.88 | 3.3 | 11.9 | 43.3 | 88.3 | 64.1 | 51.6 | 497 | 9 | 1.48 | 11.0 | 0.0 |
| **U** | m1 | 142003 | 0.71 | 0.75 | 0.89 | 3.6 | 11.6 | 43.5 | 88.8 | 61.9 | 50.1 | 569 | 23 | 0.75 | 9.3 | 0.0 |
| **U** | m2 | 142003 | 0.67 | 0.71 | 0.89 | 4.6 | 11.8 | 41.5 | 87.9 | 56.8 | 49.9 | 511 | 16 | 0.77 | 5.8 | 0.0 |
| **U** | m3 | 142003 | 0.66 | 0.70 | 0.87 | 4.5 | 13.3 | 45.2 | 88.8 | 58.5 | 51.9 | 406 | 3 | 1.57 | 11.8 | 0.0 |
| **U** | m4 | 142003 | 0.62 | 0.66 | 0.88 | 5.3 | 13.6 | 45.1 | 88.2 | 55.2 | 52.2 | 458 | 20 | 0.80 | 13.6 | 0.0 |
| **A** | m0 | 142004 | 0.95 | — | 0.95 | — | — | 65.2 | 87.2 | — | 73.8 | — | — | — | — | 0.0 |
| **A** | m1 | 142004 | 0.95 | — | 0.95 | — | — | 65.6 | 87.0 | — | 73.8 | — | — | — | — | 0.0 |
| **A** | m2 | 142004 | 0.95 | — | 0.95 | — | — | 65.4 | 86.9 | — | 73.3 | — | — | — | — | 0.0 |
| **A** | m3 | 142004 | 0.95 | — | 0.95 | — | — | 64.7 | 86.9 | — | 73.1 | — | — | — | — | 0.0 |
| **A** | m4 | 142004 | 0.94 | — | 0.94 | — | — | 64.9 | 87.2 | — | 73.8 | — | — | — | — | 0.0 |

## Appendix B — Claim-by-claim verdict table

**Table 12. Claim-by-claim verdict table — supported / not supported / open separated.**

| # | Claim | Test in this package | Result | Verdict |
| --- | --- | --- | --- | --- |
| B1 | GEMP01 encodes PPR–deaminase fusions (PF13041 ≥4 + PF14424 + H-x-E…C-x-x-C) | Phase-1 HMM scan [9] | 13 fusion families; representative GEMP01013975|+2 576 aa, 6 repeats, PF14424 12.3 bits, HAE524…CISC549 | **Supported (Phase 1)** |
| B2 | *Hematodinium* mitochondrial mRNAs are A→G edited at the named sites | Phase-1 GenBank DNA/mRNA alignment | 15 A→G retained (cob 378 DNA A confirmed in both HE610756 and HE610757; cox1 592, cox1 1048); 4 cox1 C→U candidate sites; cob 523/588 recommended excluded (289-nt gapped alignment; HE610757 matches cDNA 31/31); cox3 670 deferred; cox1 427 not covered by GenBank DNA | **Supported (15 A→G; 4 cox1 C→U candidates; cox1 427 unverified)** |
| B3 | Original fusion-match statistics 3/17, 7/15, 5/16 | — | custom programs not public; not reproducible from the page | **Not reproduced** |
| B4 | The 12-nt RNA contacts the PPR-array face | AF3 E/S/U, 15 models | A–RNA ipTM 0.74–0.80 / 0.73–0.74 / 0.66–0.75; PAE min 3.0–3.8 / 4.3–4.6 / 3.3–5.3 Å; 37–54 contact residues | **Supported (interface confidence, not specificity)** |
| B5 | The edited-A RNA shows higher interface prediction confidence than a composition-matched shuffle | AF3 E vs S, 5+5 models | PAE min/med, RNA pLDDT, PPR pLDDT: edit higher in 25/25, complete range separation (p = 1/252; exploratory descriptive); **A–RNA ipTM not separated** (0.74–0.80 vs 0.73–0.74); deaminase/ZN pLDDT higher in shuffle | **Partly supported — not base-specific** |
| B6 | Observed RNA-condition association: A4/U7/C1 RNA (edit, shuffle) shows increased deaminase-module prediction confidence vs apo; A5/U7, C=0 unedited-A shows reduced prediction confidence | AF3 E/S/U vs apo, 20 models | deaminase module 78.6–80.4 / 80.3–81.8 vs apo 64.7–65.6 vs unedA 41.6–45.3 (+14.4/+15.8/−21.4); ZN pLDDT same branch; arms differ in base composition, order/context and seed; C=0 is one RNA species | **Observed in silico (single seed; hypothesis; not specific to cytosine)** |
| B7 | The Zn site engages the RNA / catalysis is implied | ZN→RNA distance | edit 45.6–49.1 Å, shuffle 32.2–39.7 Å; unedA 5.8–13.6 Å is a low-confidence-deaminase artefact (deam pLDDT 41.6–45.3) | **Not supported — catalytic placement not reproduced (no active-site reach)** |
| B8 | AF3 models are clash-free (`has_clash = 0.0`) | recomputed heavy-atom distances, 20 models | 15/15 RNA models <2.0 Å; 11/15 <1.5 Å; 151 pairs; minimum 0.52 Å — local overlaps below the global clash thresholds (flag is a global large-scale-clash criterion) | **Not a clash-free certificate (global-threshold flag only)** |
| B9 | PPR-code-directed A→G editing in vivo | — | no wet-lab data; 12-nt RNA is a hypothesis RNA (same-spacing 1-mismatch claim for 576 aa retracted — Table 10A) | **Open** |
| B10 | The 576-aa protein has a same-spacing 1-mismatch (4/5) cob 378 target | Re-read 576-aa readout `AUCU?C` on the 12-nt RNA | 610 aa AUCUUUAU 4/5; 576 aa same spacing CUUUAU 2/5; 576 aa end −3 UUUAUU 1/5; 576 aa spacing 5 AUCUUU 4/5; cob 378 already named in the original conjecture | **RETRACTED (v1.2.0)** |
| B11 | Simple mismatch-based target selection has statistical specificity | 970-candidate null (cited; Table 10C) | uniform 1.56%; composition+terminal A 3.18%; actual context+15-site scan 34.09%; +codon phase 37.75%; +local context 25.00%; 11-spacing scan 98.48% (obs 3 vs exp 3.58; P≥3 = 73.71%); repeat permutation 99.64% | **Not supported — does not falsify the original custom ranking test** |
| B12 | cob 378 is an independent novel prediction of this audit | Original conjecture page (ev-map) | ranked first for an H. perezi fusion and second for its Hematodinium sp. ortholog | **Not independent (already known candidate)** |
| B13 | A C at position 3 drives the deaminase-module/ZN confidence branch (A4/U7/C1 vs A5/U7, C=0) | AF3 cross-substitution 2×2, Edit_C3A + Uned_A3C, 10 models (§3.9) | Edit background C3 79.58 vs A3 83.30 (both high); uned background A3 43.54 vs C3 54.90 (both low/intermediate); same composition differs by background; no consistent position-3 effect; background and seed confounded | **Not supported as position-3-specific (v1.3.0; descriptive, no p-values)** |
| B14 | A3C substitution brings ZN close to the substituted nt3(C) | ZN–nucleotide distances (§3.9 Table S3) | ZN→RNA 10.96→21.05 Å (+10.09 Å farther vs Uned parent); closest nucleotide nt11–12(A), nt3(C) 0/5 (36.21–41.48 Å); 27.31 Å Edit_C3A–Uned_A3C difference = background+seed; cob 378 = nt8(A) 23.90–33.95 Å | **Not supported — no active-site reach; closest is 3′-terminal A11–12** |

## Appendix C — Glossary

- **ipTM / pTM / PAE / pLDDT** — AlphaFold 3 interface predicted TM-score, predicted TM-score, predicted aligned error (Å; min and median given), per-residue confidence (0–100).
- **E / S / U / A** — cob378edit (edited-A RNA, C=1), cob378shuf (composition-matched shuffle, C=1), cob382unedA (unedited-A RNA, C=0), apo_ZN (no RNA).
- **deaminase module** — residues 450–576 of GEMP01013975|+2 (127 aa; contains PF14424 hit 534–569 and the Zn motif HAE524…CISC549–552); pLDDT is the all-atom mean over the interval.
- **PPR array** — residues 50–265 (216 aa = 6 PF13041 repeats; state-7 anchors 52/88/123/159/196/232); pLDDT is the all-atom mean over the interval.
- **ZN geometry** — distances from the single ZN ion (chain B) to H524, E526, C549, C552 (coordinating), H546 (non-coordinating), the closest protein atom and the closest RNA atom (ZN→RNA).
- **Complete separation** — the 5-model ranges of two conditions do not overlap; under exchangeability the exact permutation probability is 1/252 (one-sided) (exploratory descriptive separation; one seed per condition — not an independent validation count).
- **Observed RNA-condition-associated** — wording used for the pLDDT difference between conditions; the arms differ simultaneously in base composition, base order/context and seed, and the C=0 arm is a single RNA species, so no causal claim specific to cytosine is made.
- **Low-confidence-deaminase artefact** — a short ZN→RNA distance that arises only where the deaminase module has low prediction confidence (pLDDT 41.6–45.3) and sits close to the RNA; it is not active-site engagement. (Replaces the earlier 'unfolding illusion' wording; v1.2.0 terminology cleanup.)
- **Reading-frame retraction (v1.2.0)** — the 4/5 (1-mismatch) readout match applied only to the 610-aa sibling reading frame; for the 576-aa protein the same-spacing window is `CUUUAU` (2/5).
- **970-candidate selection-bias null** — exact-probability null analysis showing simple mismatch-based target selection lacks statistical specificity (cited from the independent audit; does not falsify the original conjecture's custom ranking test).
- **v1.3.0 cross-substitution supplement** — two AF3 conditions Edit_C3A (edit background, cob369 nt3 C→A, seed 142001) and Uned_A3C (uned background, cob373 nt3 A→C, seed 142003), 10 models, template-free; 8-nt window overlap (cob 371–378); no inferential p-values.
- **nt3 / cob coordinates (v1.3.0)** — in the edit window (cob 367–378), nt3 = cob369 and cob378 = nt12; in the uned window (cob 371–382), nt3 = cob373, cob378 = nt8 and cob382 = nt12; the two windows share cob 371–378 (8 nt; `UUAUUAUA` in E, Edit_C3A and U).
- **nt11–12(A) (v1.3.0)** — the 3′-terminal adenosines; in Uned_A3C they are the nucleotides closest to the ZN ion (nt11 2/5, nt12 3/5), not the substituted nt3(C) (0/5).
- **[not reproduced]** — a value not reproduced in this package (original statistics, non-public data).


## Appendix D — v1.3.0 supplement 10-model table (all values from `results/supplement_v1_3_0.json → models`)

**Table S5. AF3 v1.3.0 cross-substitution supplement — E3A = Edit_C3A (seed 142001, `AUAUUUAUUAUA`), U3C = Uned_A3C (seed 142003, `UUCUUAUAUUAA`). ipTM = chain-pair A–RNA ipTM; PAE min = summary `chain_pair_pae_min` (Å); deam = deaminase module pLDDT (450–576); PPR = PPR-array pLDDT (50–265); RNA = chain C pLDDT; ZN = ZN ion pLDDT; ZN→RNA = closest ZN–RNA distance (Å); nearest = closest RNA nucleotide; nt3 = ZN–substituted position-3 nucleotide (Å); <4 Å / <2 Å = protein–RNA heavy-atom pairs; min Å = minimum protein–RNA distance. All 10 models have has_clash = 0.0.**

| Cond | Model | Seed | ipTM | PAE min | deam pLDDT | PPR pLDDT | RNA pLDDT | ZN pLDDT | <4 Å | <2 Å | min Å | ZN→RNA Å | nearest | nt3 Å | has_clash |
| --- | :-: | :-: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | :-: |
| **E3A** | m0 | 142001 | 0.74 | 4.20 | 84.4 | 91.2 | 64.0 | 91.5 | 334 | 10 | 1.20 | 48.36 | nt12(A) | 76.67 | 0.0 |
| **E3A** | m1 | 142001 | 0.72 | 4.23 | 83.3 | 91.3 | 61.3 | 91.5 | 325 | 8 | 1.14 | 48.95 | nt12(A) | 76.35 | 0.0 |
| **E3A** | m2 | 142001 | 0.67 | 5.38 | 82.7 | 91.3 | 59.2 | 89.9 | 478 | 14 | 0.76 | 49.03 | nt12(A) | 75.01 | 0.0 |
| **E3A** | m3 | 142001 | 0.59 | 6.57 | 83.2 | 91.1 | 51.4 | 90.9 | 452 | 19 | 0.17 | 46.72 | nt12(A) | 73.50 | 0.0 |
| **E3A** | m4 | 142001 | 0.56 | 7.02 | 83.6 | 90.5 | 48.7 | 91.3 | 423 | 13 | 1.11 | 46.08 | nt12(A) | 71.55 | 0.0 |
| **U3C** | m0 | 142003 | 0.75 | 3.38 | 55.0 | 88.8 | 65.2 | 60.5 | 343 | 7 | 0.91 | 21.35 | nt11(A) | 40.87 | 0.0 |
| **U3C** | m1 | 142003 | 0.75 | 3.22 | 53.5 | 88.2 | 65.3 | 61.3 | 374 | 17 | 1.01 | 21.06 | nt12(A) | 41.48 | 0.0 |
| **U3C** | m2 | 142003 | 0.73 | 3.25 | 54.9 | 86.7 | 65.0 | 62.1 | 361 | 6 | 1.48 | 14.07 | nt11(A) | 40.89 | 0.0 |
| **U3C** | m3 | 142003 | 0.73 | 3.83 | 55.3 | 87.8 | 65.0 | 63.9 | 399 | 7 | 1.51 | 21.05 | nt12(A) | 40.97 | 0.0 |
| **U3C** | m4 | 142003 | 0.72 | 3.76 | 54.1 | 87.0 | 60.9 | 63.0 | 444 | 12 | 0.70 | 12.71 | nt12(A) | 36.21 | 0.0 |

---

*업데이트: 2026-12-29 13:30 KST · v1.3.0 로컬 보충(미배포; GitHub main은 v1.1.0; Release v1.0.0·기존 DOI 유지; published record v1.0.0: Version DOI 10.5281/zenodo.25708579; Concept DOI 10.5281/zenodo.25708578) · Gilboda (@gilboda1), Ph.D. · ORCID 0009-0007-7658-6561 · 본편 AF3 지표는 `scripts/01_analyze_af3_20models.py` → `results/verified_numbers.json`, 보충 지표는 `scripts/08_analyze_af3_supplement_v1_3_0.py` → `results/supplement_v1_3_0.json`.*
