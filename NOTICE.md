# NOTICE — attribution, AF3 terms, prior-work respect and licence scope

**Version 1.0.0 · 업데이트: 2026-12-28 16:15 KST**

> **Status note.** This is a **public preprint package** — GitHub [jacobach5025-blip/conj142-ppr-deaminase-audit](https://github.com/jacobach5025-blip/conj142-ppr-deaminase-audit) (Release [`v1.0.0`](https://github.com/jacobach5025-blip/conj142-ppr-deaminase-audit/releases/tag/v1.0.0), id 500478475; tag → `5a21302`) · Zenodo record [25708579](https://zenodo.org/records/25708579) (v1.0.0 Version DOI [10.5281/zenodo.25708579](https://doi.org/10.5281/zenodo.25708579); Concept DOI [10.5281/zenodo.25708578](https://doi.org/10.5281/zenodo.25708578)). **Four** AlphaFold Server complex jobs were executed by the author (each 5 models, 20 models in total): `AF3_142_G13975_cob378edit_ZN` (seed **142001**), `AF3_142_G13975_cob378shuf_ZN` (seed **142002**), `AF3_142_G13975_cob382unedA_ZN` (seed **142003**) and `AF3_142_G13975_apo_ZN` (seed **142004**), all `useStructureTemplate: false`.

## 1. Scope

This package is the record of a computational preprint prepared on 2026-12-28 (KST) that independently audits Claude Conjecture #142 (*A parasitic dinoflagellate may use the plant PPR code to select adenosines for mitochondrial RNA editing*, Version 1). It contains no new wet-lab data and has not been peer reviewed. **Author:** Gilboda (@gilboda1), Ph.D. · **ORCID:** [0009-0007-7658-6561](https://orcid.org/0009-0007-7658-6561). **Status:** public preprint — GitHub Release v1.0.0 (id 500478475) · Zenodo record 25708579 (Version DOI [10.5281/zenodo.25708579](https://doi.org/10.5281/zenodo.25708579); Concept DOI [10.5281/zenodo.25708578](https://doi.org/10.5281/zenodo.25708578)).

## 2. AI collaboration notice

The analysis scripts, figures, manuscript text and this notice were prepared by Gilboda (@gilboda1), Ph.D., working with an AI research assistant (Claude-based agent, Anthropic) in the Gilboda one-person laboratory as a computational and editorial aid. All quantitative statements are traceable to the scripts in `scripts/` and the JSON in `results/` and can be recomputed from public data and the local raw AF3 outputs. The author is responsible for all scientific claims, interpretations and errors. AI tools were not authors and are not listed as such.

## 3. Prior independent work — respect and citation

Conjecture #142 was searched in public indexes on 2026-12-28 (14:26 KST; Zenodo, DataCite, GitHub repositories and issues, Europe PMC, Crossref; OpenAlex returned HTTP 429): **no prior independent audit was found (0 teams)** within those indexes. This is a scoped index statement, not a priority claim. We explicitly acknowledge:

- **Anthropic** — *Claude Conjectures — Conjecture #142: A parasitic dinoflagellate may use the plant PPR code to select adenosines for mitochondrial RNA editing*, Version 1, 17 Dec 2026, <https://conjectures.claude.com/genome-gazing/142> (status conjecture/Open; section gene-editors; content_sha256 97dfaa3d…0989a).
- **Jackson, C.J. et al.** — *The Mitochondrial Genome and Transcriptome of the Basal Dinoflagellate Hematodinium sp.*, Genome Biol. Evol. 2012, doi:10.1093/gbe/evr122; **Mungpakdee, S. et al.** — Genome Biol. Evol. 2014, doi:10.1093/gbe/evu109; **Liew, Y.J. et al.** — PLoS Genet. 2017, doi:10.1371/journal.pgen.1006619; **Berdieva, M. et al.** — Int. J. Mol. Sci. 2026, PMC12787238.
- **Valach, M. et al.** — bioRxiv 2026, doi:10.64898/2026.09.04.749523; **Barkan, A. et al.** — PLoS Genet. 2012, doi:10.1371/journal.pgen.1002910; **Yan, J. et al.** — Nucleic Acids Res. 2019, doi:10.1093/nar/gkz075.
- **EukProt v3 EP00397** (*Hematodinium* sp. SG-2012; GEMP01 TSA, NCBI TSA master `GEMP00000000.1`, PRJNA317731); **GenBank** `HE610721`–`HE610773`; **Pfam** `PF14424`, `PF13041`, `PF01535`, `PF12854`, `PF13812`; **AlphaFold DB** `A0A813FCG5`, `A0A1Q4R5D6`.
- **Abramson, J. et al.** — *Nature* **630**, 493–500 (2024) — AlphaFold 3; **Google DeepMind** — AlphaFold Server Output Terms of Use (`terms_of_use.md`).
- **Phase 1 audit report by the same author** — `docs/phase1-audit-2026-12-28.md` (2026-12-28 14:30 KST) and its machine-readable snapshots `data/phase1/`.
- **Companion methodology preprint (same author)** — *Independent Computational Auditing of AI-Generated Biological Conjectures: A 13-Preprint Protocol, Failure-Mode Taxonomy, and Corpus*, DOI [10.5281/zenodo.25705162](https://doi.org/10.5281/zenodo.25705162) (cited as reference [10]).

Prior-work files were read for comparison only; their content remains under their authors' terms, and nothing from them is relicensed here.

## 4. AlphaFold terms and AF3 status

- **AlphaFold Server output (four completed complex jobs, 5 models each, 20 models total; seeds 142001, 142002, 142003, 142004).** The summary confidence metrics (ipTM/pTM, ranking_score, chain-pair ipTM, chain-pair PAE minimum, fraction_disordered, has_clash), full-data PAE matrix minima and medians, pLDDT values, distances, contacts, ZN geometry and clash statistics reported in `MANUSCRIPT.md`, `MANUSCRIPT_KO.pdf`, `results/verified_numbers.json` and `figures/fig1…fig3` are derived from AlphaFold Server output and remain subject to the **AlphaFold Server Output Terms of Use** (`terms_of_use.md`; <https://alphafoldserver.com/output-terms>). Our use is non-commercial academic research with open publication; no commercial use, no automated ligand-docking, no model training. **No AF3 output coordinates (mmCIF), full-data JSON, PAE matrices or MSAs are redistributed.** AF3 reports neither ΔΔG nor binding affinity. AF3 does not prove binding or catalysis: **in vitro RNA binding, Zn-dependent deamination and RNA editing were not tested.**
- **Template-free and chain-verification status.** All 4 submitted job requests have `useStructureTemplate: false`; no output folder contains a `templates/` directory; all 20 model mmCIFs have 0 `_ma_template` rows. Chain identity was asserted per model from the output mmCIF sequences and full-data token/atom counts: **A = 576-aa protein, B = ZN (1 atom), C = 12-nt RNA (RNA jobs)**. In the three RNA jobs AF3 reordered the output chains relative to the submitted order (protein, RNA, ZN → **A = protein, B = ZN, C = RNA**); this is recorded in `results/verified_numbers.json → chain_verification`.
- **Honest-scope status.** (i) AF3 places the 12-nt RNA on the PPR-array face (A–RNA ipTM 0.66–0.80; PAE minimum 3.0–5.3 Å) — an interface, not specificity. (ii) **cob378edit vs cob378shuf**: edit outranks shuffle 25/25 with complete separation in PAE minimum/median, RNA pLDDT and PPR-array pLDDT (p = 1/252), **but A–RNA ipTM is not separated** (0.74–0.80 vs 0.73–0.74) and the **deaminase-module / ZN pLDDT is higher in the shuffle** — no base-specific recognition signature. (iii) **C=1 stabilisation** of the deaminase module (+14.4 / +15.8 vs apo; unedA −21.4) is a single-seed hypothesis, not a validated effect. (iv) **No active-site reach**: ZN→RNA 45.6–49.1 Å (edit), 32.2–39.7 Å (shuffle); unedA's 5.8–13.6 Å is an **unfolding illusion** (deaminase pLDDT 41.6–45.3, ZN 49.9–52.2). (v) **`has_clash = 0.0` in 20/20 models** despite sub-2.0 Å heavy-atom overlaps in 15/15 RNA models (151 pairs; 40 <1.5 Å; minimum 0.52 Å). (vi) The original author's custom scoring (3/17, 7/15, 5/16 matches) is not reproducible; the cob 378 RNA is a 1-mismatch hypothesis target.

## 5. Licence scope

- **Text, scripts, figures, derived data, AF3 input JSONs:** CC BY 4.0 (`LICENSE`, `LICENSE-DATA`), copyright 2026 Gilboda (@gilboda1), to the extent they are authored works of the author.
- **AF3-derived numbers/figures:** under the AlphaFold Server Output Terms of Use and **not relicensed** under CC BY 4.0.
- **Public database records cited:** remain subject to their providers' terms; not relicensed here.
- **Raw AF3 outputs** (mmCIF, full_data, summary_confidences, msas) are **not included** in this package.

## 6. Data and privacy

No secrets, tokens, API keys, phone numbers or personal contact details are included. The package contains only public database-derived sequences/metadata and locally computed derived numbers.

---

**업데이트: 2026-12-28 16:15 KST** · v1.0.0 · published preprint · Version DOI 10.5281/zenodo.25708579 (Concept DOI 10.5281/zenodo.25708578) · Gilboda (@gilboda1), Ph.D. · ORCID 0009-0007-7658-6561
