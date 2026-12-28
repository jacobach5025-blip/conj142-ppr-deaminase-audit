# scripts/ — #142 로컬 프리프린트 패키지 재현 스크립트

**업데이트: 2026-12-28 23:20 KST** · Version 1.2.0 (local revision — not pushed; GitHub main stays at v1.1.0; Release v1.0.0 and existing DOI unchanged)

실행 순서:

| # | 스크립트 | 입력 → 출력 |
| :-: | --- | --- |
| 01 | `01_analyze_af3_20models.py` | `../../research/conjecture-142/af3_{cob378edit,cob378shuf,cob382uneda,apo}_zn/` 원시 AF3 출력 → `results/verified_numbers.json`, `results/af3_20model_table.csv`, `results/per_residue_plddt_min_dist.csv` |
| 02 | `02_make_fig1_domain_ppr.py` | `results/verified_numbers.json` → `figures/fig1_domain_and_ppr_scores.{png,pdf}` (도메인 아키텍처 + deam/ZN/PPR pLDDT 양방향 분기) |
| 03 | `03_make_fig2_rna_interface.py` | → `figures/fig2_rna_interface_and_pae.{png,pdf}` (A–RNA ipTM, PAE 최소/중앙값, RNA pLDDT) |
| 04 | `04_make_fig3_zn_clash.py` | → `figures/fig3_zn_distance_and_clash_audit.{png,pdf}` (ZN→RNA 거리·착시 경고, has_clash vs <2.0 Å, 겹침 쌍 수, pLDDT–거리 산점도) |
| 05 | `05_build_ko_pdf.py` | `results/verified_numbers.json` + `figures/fig1–fig3.png` → `MANUSCRIPT_KO.pdf` (국문) |
| 06 | `06_verify_package.py` | 패키지 무결성·PDF·금지어·시크릿·git 검사 (JSON 리포트 옵션 `--out`; 커밋 수 ≥1 허용) |
| 07 | `07_write_manuscript_md.py` | `scripts/MANUSCRIPT_template_v1_2_0.md` + `CONJ142_UPDATE_TS` → `MANUSCRIPT.md` (v1.2.0; v1.0.0/DOI pending 회귀 없음) |

- 01은 원시 출력을 직접 파싱하며, 템플릿 `_ma_template` 0행, 체인 서열·토큰·원자 수를 모델마다 assert하고 summary confidence의 chain_pair_pae_min을 full-data PAE 재계산 값과 교차 확인한다.
- 모든 스크립트의 `업데이트` 시각은 `CONJ142_UPDATE_TS` 환경변수(기본 `2026-12-28 23:20 KST`)로 일괄 지정한다.
- 요구 패키지: `requirements.txt` (numpy, matplotlib, reportlab, pymupdf, pypdf, fonttools, pillow). 폰트: `reports/assets/fonts/Noto*KR*.ttf` (저장소 루트 기준).
