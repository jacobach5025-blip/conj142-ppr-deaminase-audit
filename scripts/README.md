# scripts/ — #142 로컬 프리프린트 패키지 재현 스크립트

**업데이트: 2026-12-29 21:00 KST** · Version 1.4.0 (local supplement — not pushed; GitHub main stays at v1.1.0; Release v1.0.0 and existing DOI unchanged; main 20-model v1.2.0 and v1.3.0 supplement values unchanged)

실행 순서:

| # | 스크립트 | 입력 → 출력 |
| :-: | --- | --- |
| 01 | `01_analyze_af3_20models.py` | `../../research/conjecture-142/af3_{cob378edit,cob378shuf,cob382uneda,apo}_zn/` 원시 AF3 출력 → `results/verified_numbers.json` (v1.2.0, 무변경), `results/af3_20model_table.csv`, `results/per_residue_plddt_min_dist.csv` |
| 02 | `02_make_fig1_domain_ppr.py` | `results/verified_numbers.json` → `figures/fig1_domain_and_ppr_scores.{png,pdf}` (도메인 아키텍처 + deam/ZN/PPR pLDDT 양방향 분기) |
| 03 | `03_make_fig2_rna_interface.py` | → `figures/fig2_rna_interface_and_pae.{png,pdf}` (A–RNA ipTM, PAE 최소/중앙값, RNA pLDDT) |
| 04 | `04_make_fig3_zn_clash.py` | → `figures/fig3_zn_distance_and_clash_audit.{png,pdf}` (ZN→RNA 거리·착시 경고, has_clash vs <2.0 Å, 겹침 쌍 수, pLDDT–거리 산점도) |
| 05 | `05_build_ko_pdf.py` | `results/verified_numbers.json` + `results/supplement_v1_3_0.json` + `results/supplement_v1_4_0.json` + `figures/fig1–fig5.png` → `MANUSCRIPT_KO.pdf` (국문, 부록 D = v1.3.0 보충, 부록 E = v1.4.0 보충) |
| 06 | `06_verify_package.py` | 패키지 무결성·PDF·금지어·시크릿·보충 JSON(v1.3.0·v1.4.0)·git 검사 (JSON 리포트 옵션 `--out`; `--allow-dirty`는 커밋 전 QA용; 커밋 수 ≥1 허용) |
| 07 | `07_write_manuscript_md.py` | `scripts/MANUSCRIPT_template_v1_4_0.md` + `CONJ142_UPDATE_TS` → `MANUSCRIPT.md` (v1.4.0; §3.9·§3.10 보충, 부록 D·E; v1.0.0/DOI pending 회귀 없음) |
| 08 | `08_analyze_af3_supplement_v1_3_0.py` | `../../tmp/af3_today/142_{Edit_C3A,Uned_A3C}/` 원시 출력 + 부모 원시 mmCIF(`../../research/conjecture-142`) → `results/supplement_v1_3_0.json`, `results/supplement_10model_table.csv` (선택: `../../tmp/boltz2_batch7`가 있으면 Boltz-2 교차 엔진 값 로컬 재검산) |
| 09 | `09_make_fig4_cross_substitution.py` | `results/supplement_v1_3_0.json` + `results/verified_numbers.json`(부모 행) → `figures/fig4_cross_substitution_controls.{png,pdf}` |
| 10 | `10_analyze_af3_supplement_v1_4_0.py` | `../../tmp/af3_today_pm/142_{Uned_orig_142001,Uned_A3C_142001}/` 원시 출력 + 기존 v1.2.0/v1.3.0 JSON(부모 seed 142003 행) + 부모 원시 mmCIF → `results/supplement_v1_4_0.json`, `results/supplement_v1_4_0_10model_table.csv` (seed 정정, C 보유군−A 보유군 3건 비교, seed 재현, ZN 촉매 검사) |
| 11 | `11_make_fig5_two_seed.py` | `results/supplement_v1_4_0.json` + `results/supplement_v1_3_0.json` + `results/verified_numbers.json` → `figures/fig5_v140_two_seed_c_vs_a.{png,pdf}` |

- 01은 원시 출력을 직접 파싱하며, 템플릿 `_ma_template` 0행, 체인 서열·토큰·원자 수를 모델마다 assert하고 summary confidence의 chain_pair_pae_min을 full-data PAE 재계산 값과 교차 확인한다.
- 08은 v1.3.0 보충 10모델을 재계산하며, **`results/verified_numbers.json`(v1.2.0, 20모델)은 쓰지 않고 SHA-256으로 무변경을 확인**한다. brief 기준 리스트(ipTM·PAE_min·Prot–ZN ipTM·ZN–RNA·최근접 염기·has_clash)를 assert하고, **추론적 p-값 없이** 기술 통계(범위·중앙값·평균)만 산출한다. 부모 조건의 ZN–염기별 거리는 원시 mmCIF에서 교차 재계산한다.
- 10은 v1.4.0 보충 10모델(seed 142001)을 재계산하며, **`results/verified_numbers.json`(v1.2.0)과 `results/supplement_v1_3_0.json`(v1.3.0)은 쓰지 않고 SHA-256으로 무변경을 확인**한다. `cob382uneda`·`uned_a3c`가 둘 다 seed 142003임을 직접 확인해 `seed_correction`에 기록하고, brief 기준 리스트를 assert하며, **추론적 p-값 없이** C 보유군−A 보유군 3건 비교·seed 재현·ZN 촉매 검사·겹침 통계만 산출한다.
- 05·06·07·08·09·10·11의 `업데이트` 시각은 `CONJ142_UPDATE_TS` 환경변수(기본 `2026-12-29 21:00 KST`)로 지정한다. 01–04는 v1.2.0 본편 스크립트/기본 스탬프(`2026-12-28 23:20 KST`)를 유지한다(재실행하지 않음).
- 요구 패키지: `requirements.txt` (numpy, matplotlib, reportlab, pymupdf, pypdf, fonttools, pillow). 폰트: `reports/assets/fonts/Noto*KR*.ttf` (저장소 루트 기준).
