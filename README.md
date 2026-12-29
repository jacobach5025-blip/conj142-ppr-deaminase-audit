# #142 *Hematodinium* PPR–deaminase 융합 GEMP01013975 — 독립 컴퓨테이션 프리프린트 패키지: 편집-A · 조성 동일 셔플 · 비편집-A 12-nt RNA vs apo_ZN, AF3 4조건 20모델 (template-free) (v1.0.0 공개 프리프린트; Zenodo Version DOI 10.5281/zenodo.25708579; Concept DOI 10.5281/zenodo.25708578) · v1.1.0 Major Revision GitHub main 반영 (2026-12-28 20:45 KST; Release v1.0.0·기존 DOI 유지) · v1.2.0 개정 (2026-12-28 23:20 KST; GitHub main 반영; Release v1.0.0·기존 DOI 유지) · v1.3.0 보충 (2026-12-29 13:30 KST; GitHub main 반영; Release v1.0.0·기존 DOI 유지) — AF3 교차 치환 대조 Edit_C3A · Uned_A3C 10모델 · v1.4.0 보충 (2026-12-29 21:47 KST; GitHub main 반영; Release v1.0.0·기존 DOI 유지) — 2번째 독립 seed(142001) 재현 Uned_orig · Uned_A3C 10모델

[![DOI](https://img.shields.io/badge/DOI-10.5281%2Fzenodo.25708579-brightgreen.svg)](https://doi.org/10.5281/zenodo.25708579)
[![Concept DOI](https://img.shields.io/badge/Concept%20DOI-10.5281%2Fzenodo.25708578-blue.svg)](https://doi.org/10.5281/zenodo.25708578)
[![ORCID](https://img.shields.io/badge/ORCID-0009--0007--7658--6561-A6CE39.svg)](https://orcid.org/0009-0007-7658-6561)

## 공개 상태 (한눈에)

| 구분 | 상태 |
| --- | --- |
| **GitHub `main`** | **v1.4.0 공개 반영 완료** — [jacobach5025-blip/conj142-ppr-deaminase-audit](https://github.com/jacobach5025-blip/conj142-ppr-deaminase-audit) `main` · v1.4.0 커밋 `b65a0bf` (원격 `main` 이력 위 bridge 커밋; v1.2.0 `369f2f0`·v1.3.0 `ff37dc2`도 각각 원격 위 bridge 커밋으로 반영; 이 상태표 교정 커밋이 그 위에 추가됨) |
| **GitHub Release** | **`v1.0.0`** (id 500478475 · tag `v1.0.0` → `5a21302`) — v1.1.0~v1.4.0은 새 Release 없음 |
| **Zenodo DOI** | **Version DOI `10.5281/zenodo.25708579`** (v1.0.0 · Zenodo record 25708579) · Concept DOI `10.5281/zenodo.25708578` — v1.1.0~v1.4.0은 새 Zenodo record·DOI 없음 |
| **무결성 검증 (SHA-256)** | `results/sha256_manifest.txt` — 패키지 파일 전체의 SHA-256이 GitHub `main` 파일과 1:1 일치 (파일 무결성만 의미) |
| **과학적 검증** | **별개 항목** — SHA-256 일치는 연구 가설의 정확성·대조군의 적절성·통계적 독립성·계산 정의의 타당성·일반화 가능성을 검증하지 않는다. 본 감사는 AF3 구조 예측 기반의 탐색적 기술통계(조건당 단일 seed), 습식 없음, 동료심사 전이다 |

> **세 줄 상태 구분:** 최신 본문(v1.4.0)은 GitHub `main`에 있고, GitHub Release `v1.0.0`과 Zenodo DOI `10.5281/zenodo.25708579`은 v1.0.0 시점 기록을 가리킨다.

**업데이트: 2026-12-29 21:47 KST** · **Version 1.4.0 — GitHub main 공개(commit b65a0bf; Release v1.0.0·기존 DOI 유지; v1.2.0·v1.3.0·v1.4.0 Release·Zenodo 없음)** · **공개 기록: v1.0.0** · **Resource type: Preprint (computational; not peer reviewed; no wet-lab data)** · **v1.0.0 Version DOI: [10.5281/zenodo.25708579](https://doi.org/10.5281/zenodo.25708579)** · **Concept DOI: [10.5281/zenodo.25708578](https://doi.org/10.5281/zenodo.25708578)** (all versions)
**Author:** Gilboda (@gilboda1), Ph.D. · ORCID [0009-0007-7658-6561](https://orcid.org/0009-0007-7658-6561)
**Status:** 공개 기록 v1.0.0 — GitHub [jacobach5025-blip/conj142-ppr-deaminase-audit](https://github.com/jacobach5025-blip/conj142-ppr-deaminase-audit) · Release [`v1.0.0`](https://github.com/jacobach5025-blip/conj142-ppr-deaminase-audit/releases/tag/v1.0.0) (id 500478475) · Zenodo record [25708579](https://zenodo.org/records/25708579) (v1.0.0, Preprint) · **동반 방법론 프리프린트: [10.5281/zenodo.25705162](https://doi.org/10.5281/zenodo.25705162)**. **v1.1.0 Major Revision (2026-12-28 20:45 KST; GitHub main 반영 — Release v1.0.0·기존 DOI 10.5281/zenodo.25708579 무변경, v1.1.0 Release·Zenodo 없음):** 용어 교정(pLDDT 변화 → 예측 신뢰도 상승/하락, RNA 조건 차이 → 관찰된 RNA 조건 연관 변화, 교란 명시), `has_clash = 0.0` → 전역 충돌 임계치 이하 국소 중첩, 단일 seed(실질 n=1) 한계 최상단 명시, 촉매 Zn→RNA 거리 45.6–49.1 Å를 pLDDT 변화보다 앞선 핵심 기전 반증 포인트로 격상, C=0 대조 단일 RNA 한계 추가. 과학 수치 무변경; `MANUSCRIPT_KO.pdf` 국문 PDF는 v1.1.0 용어·본문으로 재빌드(전 페이지 `업데이트: 2026-12-28 20:45 KST`). **v1.2.0 개정 (2026-12-28 23:20 KST; GitHub main 반영; Release v1.0.0·기존 DOI 무변경; v1.2.0 Release·Zenodo 없음):** 독립 수리·통계 감사 반영 — 576 aa 동일 간격 1-mismatch(4/5) 주장 철회(610 aa 판독열을 576 aa에 적용하면 2 nt 밀림: 610 aa AUCUUUAU 4/5 · 576 aa 동일 간격 CUUUAU 2/5 · 끝점 −3 UUUAUU 1/5 · 간격 5 AUCUUU 4/5; cob 378은 원문 기지 후보), 편집 부위 감사 갱신(A→G 15 유지 · cox1 C→U 4 후보 · cob 523/588 제외 권고 · cox3 670 보류 · cob 378 HE610756·HE610757 이중 확인), 970 후보 선택 편향 귀무분석 추가, 코드 오기 교정(교차쌍 2/25, 접촉 빈도 반올림 3잔기, PF14424 44 domain 중 29/44 E≤1e-3, 대표 선정 문구, `stabilised`/`unfolded` 잔존 용어 정리, 06·07 수정), 예정 대조 `Edit_C3A`·`Uned_A3C` 미실행 표기. **v1.3.0 보충 (2026-12-29 13:30 KST; GitHub main 반영; Release v1.0.0·기존 DOI 무변경; v1.3.0 Release·Zenodo 없음):** AF3 교차 치환 대조 2조건 × 5모델 = 10모델 추가(Edit_C3A seed 142001 `AUAUUUAUUAUA`; Uned_A3C seed 142003 `UUCUUAUAUUAA`; 둘 다 template-free, has_clash=0.0). 동일 배경 치환 전후: Edit 원본 ipTM **0.760**(평균 0.770) → Edit_C3A **0.670**, Zn–RNA **48.35 → 48.36 Å(+0.01 Å)**; Uned 원본 ipTM **0.710** → Uned_A3C **0.730**, Zn–RNA **10.96 → 21.05 Å(+10.09 Å — 오히려 멀어짐)**. 최근접 염기는 두 조건 모두 3′ 말단 **nt11–12(A)**(Uned 원본 nt11 3/5·nt12 2/5; Uned_A3C nt11 2/5·nt12 3/5; 치환 nt3 0/5, 36.21–41.48 Å). Edit_C3A–Uned_A3C의 **27.31 Å 차이는 서로 다른 RNA 배경·seed 차이이며 A3C 치환 효과가 아니다.** deaminase/ZN pLDDT는 위치 3 염기가 아니라 배경을 따름(Edit 배경 C3 79.6 / A3 83.3; Uned 배경 A3 43.5 / C3 54.9). cob 378은 편집 창 **nt12**, 비편집 창 **nt8**(치환 nt3 = 편집 cob369 / 비편집 cob373). 추론적 p-값 없음(단일 seed·의사반복). README §2.3 ipTM 중앙값 표기 오기(0.77→**0.76**, 평균 0.77) 교정. Boltz-2 교차 엔진: 전역 ipTM 중앙 차이 +0.014(평균 −0.023 방향 반전), pair [1][0] 중앙값 0.781 동일, Zn 기하학 미재현(§2.7).
**Licence:** 문서·스크립트·그림·파생 데이터·입력 JSON CC BY 4.0 (`LICENSE`, `LICENSE-DATA`) · AF3 파생 지표는 AlphaFold Server Output Terms of Use (`terms_of_use.md`) — AF3 원시 출력(mmCIF·full-data·PAE 행렬·MSA)은 재배포하지 않음
**v1.4.0 보충 (2026-12-29 21:47 KST; GitHub main 반영; Release v1.0.0·기존 DOI 무변경; v1.4.0 Release·Zenodo 없음):** 두 비편집 배경 RNA의 **두 번째 독립 seed(142001) 재현** 10모델(Uned_orig_142001 `UUAUUAUAUUAA`; Uned_A3C_142001 `UUCUUAUAUUAA`; 둘 다 template-free, 체인 검증, has_clash=0.0 10/10). **Seed 정정:** 기존 `cob382unedA`(v1.2.0)·`Uned_A3C`(v1.3.0)는 **둘 다 이미 seed 142003**이었음이 `results/verified_numbers.json`·`results/supplement_v1_3_0.json`에서 직접 확인됨 → 새 seed 142001 쌍은 두 RNA 모두의 **두 번째 독립 seed 재현**이다. **C 보유군 − A 보유군 계면 예측 신뢰도 3/3 양(+):** Edit 142001 ΔipTM +0.090·PAE −1.84 Å; Uned 142001 +0.060·−0.97 Å; Uned 142003 +0.020·−1.08 Å (ipTM 교차쌍 24/25·25/25·15/25; PAE 교차쌍 25/25·24/25·20/25; RNA pLDDT +7.81·+6.28·+6.51) — 단, C 증가·A 감소·국소 서열 변화 동시 발생, 단일 seed, 추론적 p-값 없음 → **독립 인과효과·통계적 유의성 미확정**. **`Zn–RNA` 촉매 거리 기각 유지:** seed 간 변동 Uned 31.28 Å(42.24 vs 10.96)·A3C 19.36 Å(40.41 vs 21.05) > 치환 효과(−1.83 Å at 142001 / +10.09 Å at 142003); 최근접 염기는 nt11–12(A), 치환 nt3·cob378(nt8) 0/5. **deaminase/ZN pLDDT는 seed 의존성 큼:** 같은 A5/U7·C=0 RNA가 deaminase 중앙 pLDDT 43.54(142003) → **75.82**(142001), Uned_A3C 54.90 → 75.94; seed 142001에서는 네 조건 모두 높다(75.8–83.3) → 낮은 unedA branch는 **seed 142003 특이적**. 10/10 `has_clash=0.0`이지만 10/10 <2.0 Å 국소 중첩(121쌍, 41쌍 <1.5 Å, 최소 0.16 Å Uned_orig_142001 m4 W120 CH2–A3 C6). v1.3.0 「인터페이스 지표는 배경에 따라 반대 방향 / 일관된 치환 방향이 없다」 문구를 C−A 방향 기준으로 교정(§2.8·MANUSCRIPT §3.10).
**English manuscript:** [`MANUSCRIPT.md`](MANUSCRIPT.md) · **Korean PDF:** [`MANUSCRIPT_KO.pdf`](MANUSCRIPT_KO.pdf) · **Audit notice:** [`NOTICE.md`](NOTICE.md) · **기계판독 수치:** [`results/verified_numbers.json`](results/verified_numbers.json) (본편 v1.2.0) · [`results/supplement_v1_3_0.json`](results/supplement_v1_3_0.json) (v1.3.0 보충) · [`results/supplement_v1_4_0.json`](results/supplement_v1_4_0.json) (v1.4.0 보충)

> **AlphaFold Server Output Terms of Use** apply to all AF3-derived numbers and figures (<https://alphafoldserver.com/output-terms>). No AF3 output coordinates (mmCIF), full-data JSON, PAE matrices or MSAs are redistributed.

---

## 1. 이 패키지는 무엇이고 무엇이 아닌가

**단일 seed 한계(우선 명시):** AF3 조건당 seed 1개(142001–142004), 5모델은 그 한 seed의 확산 표본 5개 — **실질 n=1/조건**이다. 조건 효과와 seed 효과는 분리되지 않으며, 이 문서의 5/5·25/25는 독립 검증 횟수가 아닌 **탐색적 기술 분리(exploratory descriptive separation)**다. 모든 pLDDT·PAE 값은 AF3 예측 신뢰도 지표이며 결합·촉매 측정값이 아니다.

**Claude Conjecture #142** (*A parasitic dinoflagellate may use the plant PPR code to select adenosines for mitochondrial RNA editing*, Version 1, 2026-12-17T16:20:24Z, <https://conjectures.claude.com/genome-gazing/142>, status conjecture/Open, section gene-editors, `content_sha256 97dfaa3d…0989a`)에 대한 **독립 컴퓨테이션 감사**다.

1. **Phase 1 — 공개 기록 재검증** (`docs/phase1-audit-2026-12-28.md`, 기계판독 스냅샷 `data/phase1/`): GEMP01 전사체(222,656 전사체; EukProt v3 EP00397) 6-frame 스캔에서 **융합 family 13개**(PF13041 ≥4 반복 + PF14424 ≥10 bits + H-x-E…C-x-x-C)를 회수. 대표 **GEMP01013975|+2는 576 aa**(내부 stop 0; PF13041 6반복, state-7 앵커 52/88/123/159/196/232; **PF14424 12.3 bits**, 534–569; Zn 모티프 **HAE524…CISC549**; 보수적 코드 판독 `5′-AUCU?C-3′`; 선정 규칙: family 12의 stop 없는 576 aa 판 — 원문 cob 378 관련 610 aa 형제 GEMP01010681 포함 family; 최단 stop-free 융합은 아니며 GEMP01026414|+2 548 aa가 더 짧음). GenBank DNA/mRNA 정렬(HE610721–HE610773)로 **A→G 15부위** 유지(cob 378은 HE610756·HE610757 이중 확인; cox1 592, cox1 1048 포함; cox1 427은 DNA 커버 없음) + **cox1 C→U 4부위 후보**(476, 720, 1229, 1304; Jackson et al. 2012는 C→U 총 4개로 집계하지만 전체 좌표 미공개로 동일성 단정 불가) — **cob 523·588 제외 권고**(289 nt 갭 정렬; HE610757은 두 위치 31/31 일치), **cox3 670 판정 보류**. AFDB 템플릿 순환성은 음성(A0A813FCG5 템플릿은 5A79·1ZU1뿐; TM-align **0.816/0.551**). 2026-12-28 공개 인덱스 검색에서 #142 선행 독립 감사 **0팀**(범위 한정; 우선권 주장 아님). **v1.2.0 철회:** 576 aa 단백질의 동일 간격 1-mismatch(4/5) 표적 주장은 철회 — 4/5(`AUCUUUAU`)는 610 aa 형제 판독열이며 576 aa에 적용하면 RNA 창이 2 nt 밀려 `CUUUAU`(2/5)다; cob 378은 원문에서 이미 *H. perezi* 융합 1위·*Hematodinium* sp. 상동체 2위 후보였다(§2.6).
2. **Phase 2 — AF3 4조건 × 5모델 = 20모델, 전부 `useStructureTemplate: false`** (+ **v1.3.0 보충 2조건 × 5모델 = 10모델** + **v1.4.0 보충 2조건 × 5모델 = 10모델**; 합계 8작업 40모델):

| 키 | 조건 | seed | 입력 체인 → 출력 체인 (mmCIF 검증) | 토큰 |
| :-: | --- | ---: | --- | ---: |
| **E** | cob 367–378 편집-A RNA `AUCUUUAUUAUA` (C=1) + ZN | 142001 | 단백질 + RNA + ZN → **A=단백질(576 aa) · B=ZN(1원자) · C=RNA(12 nt)** (재배치) | 589 |
| **S** | 조성 동일 셔플 `UUUUAUUAUCAA` (A4/U7/C1) + ZN | 142002 | 단백질 + RNA + ZN → **A · B=ZN · C=RNA** (재배치) | 589 |
| **U** | cob 371–382 비편집-A RNA `UUAUUAUAUUAA` (A5/U7, C=0) + ZN | 142003 | 단백질 + RNA + ZN → **A · B=ZN · C=RNA** (재배치) | 589 |
| **A** | apo_ZN (RNA 없음) | 142004 | 단백질 + ZN → **A=단백질 · B=ZN** | 577 |

- **템플릿-프리 검증:** `useStructureTemplate: false` 4/4; 출력 폴더 4개 모두 `templates/` 없음; **20/20 mmCIF에서 `_ma_template` 행 0**.
- **체인 검증(모델별 assert):** A = 576-aa GEMP01013975(CA 서열 일치); B = ZN 원자 1개; C = 제출한 12-nt RNA(P 서열). **AF3 체인 재배치**(제출 순서 protein, RNA, ZN → 출력 A, B=ZN, C=RNA)를 RNA 모델 15/15에서 적발.
- **모든 지표는 원시 출력에서 코드로 재계산** → `results/verified_numbers.json` (20모델 행, 조건별 범위·평균, 6쌍 비교, apo 대비 Δ 분기, ZN 기하, 겹침 분석, 잔기 프로파일, 체인 검증, 입력 검사, Phase 1 스냅샷) + CSV 2종.

**주장하지 않는 것:** 염기 특이적 RNA 인식; **촉매 배치(활성부위 도달·촉매 미재현 — edit에서도 ZN→RNA 45.6–49.1 Å)**; PPR 코드의 독립 확증(cob 378 RNA는 가설 RNA — 576 aa 동일 간격 1-mismatch(4/5) 주장은 v1.2.0에서 철회; §2.6); 원문 커스텀 통계(3/17·7/15·5/16)의 재현; `has_clash = 0.0`을 근거로 한 "겹침 없음"; 결합 강도·친화도; 습식 결합·탈아미노화·편집; 우선권. → `MANUSCRIPT.md` §4–5, `NOTICE.md` §4.
**v1.4.0 보충 요약(2026-12-29 저녁):** 기존 `cob382unedA`·`Uned_A3C`가 **둘 다 seed 142003**이었음을 확인하고, 같은 두 비편집 배경 RNA를 **seed 142001**로 재실행한 10모델을 추가했다(8작업 40모델). **C 보유군 − A 보유군 계면 예측 신뢰도는 3/3 비교 모두 C 우세**(ΔipTM +0.090/+0.060/+0.020; ΔPAE −1.84/−0.97/−1.08 Å)이나 C 증가·A 감소·국소 서열 변화가 동시에 일어나 인과효과·유의성은 미확정이다. **`Zn–RNA` 촉매 거리 기각은 유지**(seed 변동 31.28/19.36 Å ≫ 치환 효과 −1.83/+10.09 Å; 최근접 염기 nt11–12(A)). **deaminase/ZN pLDDT branch는 seed 142003 특이적**이었음이 드러났다(같은 RNA가 seed 142001에서 43.54→75.82, 54.90→75.94로 상승; 네 조건 모두 75.8–83.3). 상세 §2.8.

---

## 2. 핵심 결과 (4조건 × 5모델 = 20모델, 전부 template-free)

### 2.1 ZN→RNA 거리 — **촉매 배치 미재현(활성부위 도달 없음), 기전 반증 1순위**, unedA는 착시

| ZN 기하 (5모델 범위, Å) | **E** cob378edit | **S** cob378shuf | **U** cob382unedA | **A** apo_ZN |
| --- | ---: | ---: | ---: | ---: |
| ZN–H524 (HAE) | 1.72–2.12 | 1.83–2.14 | 2.23–3.92 | 2.04–3.82 |
| ZN–E526 (HAE) | 2.67–2.94 | 2.81–3.30 | 3.33–4.14 | 3.50–3.98 |
| ZN–C549 (CISC) | 2.30–2.51 | 2.27–2.32 | 1.85–2.47 | 2.15–2.80 |
| ZN–C552 (CISC) | 1.68–2.08 | 1.68–2.18 | 1.85–2.31 | 1.79–2.44 |
| ZN–H546 (HRPC, 비배위) | 8.21–8.50 | 7.78–8.19 | 6.60–9.47 | 5.40–5.73 |
| ZN–최근접 단백질 원자 | 1.68–1.85 | 1.68–1.98 | 1.85–2.31 | 1.79–2.20 |
| **ZN→RNA 최인접 거리** | **45.6–49.1** | **32.2–39.7** | **5.8–13.6** (착시) | — |

- **제안된 표적 염기에 대한 촉매 Zn 거리: edit에서도 ZN→RNA 45.6–49.1 Å**(shuffle 32.2–39.7 Å) — **촉매 배치는 재현되지 않았고 활성부위 도달이 없다. 이는 pLDDT 변화보다 앞선 핵심 기전 반증 포인트다.**
- Zn 자리는 deaminase 모듈의 예측 신뢰도가 높은 조건(E·S·apo)에서 온전: HAE·CISC가 ZN을 1.68–2.20 Å에 배위, H546은 7.8–8.5 Å로 비배위. unedA에서는 배위가 느슨해지며(closest 1.85–2.31 Å; H524 2.23–3.92 Å; E526 3.33–4.14 Å) pLDDT도 낮아진다(예측 신뢰도 하락).
- unedA의 5.8–13.6 Å는 **deaminase 모듈의 예측 신뢰도가 낮아(pLDDT 41.6–45.3, ZN 49.9–52.2) Zn이 RNA 쪽으로 끌려온 착시(해석 주의)**이며 촉매 증거가 아니다.

### 2.2 apo_ZN 대비 양방향 pLDDT 분기 — 관찰된 RNA 조건 연관 변화(A4/U7/C1 +14~16 vs A5/U7, C=0 −21)

| 지표 (5모델 범위) | **E** cob378edit | **S** cob378shuf | **U** cob382unedA | **A** apo_ZN |
| --- | ---: | ---: | ---: | ---: |
| **deaminase 모듈 pLDDT (450–576)** | **78.6–80.4** (79.6) | **80.3–81.8** (80.9) | **41.6–45.3** (43.8) | 64.7–65.6 (65.1) |
| **Δ vs apo (평균)** | **+14.4** | **+15.8** | **−21.4** | — |
| **ZN 이온 pLDDT (chain B)** | **84.4–86.2** | **85.8–88.3** | **49.9–52.2** | 73.1–73.8 |
| Δ vs apo (평균) | +11.7 | +13.4 | −22.4 | — |
| **PPR 배열 pLDDT (50–265)** | **91.0–91.9** | 87.9–89.0 | 87.9–88.8 | 86.9–87.2 |
| PF14424 hit pLDDT (534–569) | 88.0–88.8 | 87.7–89.0 | 58.7–61.5 | 79.5–80.2 |
| 단백질 pLDDT all-atom (Cα) | 81.9–82.6 (85.9–86.6) | 76.6–77.7 (80.7–81.7) | 70.7–72.2 (74.4–76.0) | 74.7–74.8 (78.6–78.7) |
| 전역 ipTM / pTM | 0.70–0.75 / 0.63–0.64 | 0.68–0.70 / 0.55–0.60 | 0.62–0.71 / 0.64–0.66 | 0.94–0.95 / 0.55 |
| chain-pair ipTM A–ZN | **0.96–0.97** | **0.96** | **0.87–0.89** | 0.94–0.95 |
| chain-pair ipTM A–RNA | **0.74–0.80** | 0.73–0.74 | 0.66–0.75 | — |

- **A4/U7/C1 RNA 두 조건(E·S)은 apo 대비 deaminase 모듈의 예측 신뢰도가 상승(+14.4 / +15.8 pLDDT)**, **A5/U7, C=0 비편집-A RNA(U)는 예측 신뢰도가 하락(−21.4)**. PPR 배열 자체는 4조건 모두 접혀 있어(86.9–91.9) 신뢰도 하락은 C-말단 127-aa deaminase 모듈에 국한.
- **교란(confound) 명시:** Edit·Shuffle(A4·U7·C1)과 Unedited(A5·U7, C=0)는 **염기 조성·염기 순서/문맥·seed가 동시에 다르고**(142001/142002 vs 142003), C=0 대조는 독립 RNA **1종**(cob382unedA)뿐이다. 따라서 이는 **관찰된 RNA 조건과 연관된 변화**이지 C 유무의 인과효과(C-특이적)가 아니다.
- **정직한 독해:** edit와 shuffle은 A4/U7/C1 조성을 공유하고 **셔플의 deaminase/ZN pLDDT가 오히려 더 높다**(edit 우세 교차쌍 2/25, 2/25). 조건당 한 seed(5 확산 표본 = 실질 n=1)이므로 **가설**이며 염기 특이적 효과와 분리되지 않는다.

### 2.3 RNA 계면 — PAE·RNA pLDDT는 edit 우세(탐색적 기술), 그러나 A–RNA ipTM은 미분리

| 지표 (5모델 범위) | **E** cob378edit | **S** cob378shuf | **U** cob382unedA |
| --- | ---: | ---: | ---: |
| chain-pair ipTM A–RNA | **0.74–0.80** (중앙값 **0.76**; 평균 0.77) | 0.73–0.74 (중앙값 0.73; 평균 0.73) | 0.66–0.75 (중앙값 0.71; 평균 0.71) |
| PAE 최소 A→RNA (Å) | **3.0–3.8** | 4.3–4.6 | 3.3–5.3 |
| PAE 중앙값 A→RNA (Å) | **10.6–12.1** | 13.3–14.1 | 11.6–13.6 |
| PAE 최소 RNA→A (Å) | 3.0–4.3 | 3.4–4.6 | 2.9–5.1 |
| RNA pLDDT (all atoms) | **63.1–72.4** | 57.9–60.2 | 55.2–64.1 |
| 접촉 <4 Å / <2 Å / <1.5 Å | 283–398 / 4–18 / 0–6 | 277–443 / 3–12 / 0–4 | 406–569 / 3–23 / 0–8 |
| 접촉 잔기 <4 Å | 37–43 | 37–44 | 43–54 |
| 최소 단백질–RNA 거리 (Å) | 0.52–1.78 | 0.71–1.58 | 0.75–1.57 |

- **v1.3.0 표기 교정:** 종전 README의 E ipTM 괄호 `0.77`은 **평균**이었는데 중앙값처럼 읽혔다. 5모델 중앙값은 **0.76**(0.74, 0.76, 0.76, 0.79, 0.80), 평균이 0.77(0.770)이다. S(중앙값 0.73, 평균 0.734)와 U(중앙값 0.71, 평균 0.714)는 중앙값과 평균의 반올림이 같다.
- **완전 범위 분리(5 vs 5; 분리 시 정확 순열확률 단측 1/252 = 0.00397; 탐색적 기술 분리로 독립 검증 횟수 아님):** PAE 최소(edit < shuf 25/25), PAE 중앙값(25/25), RNA pLDDT(edit > shuf 25/25), PPR pLDDT(25/25), 단백질 전체 pLDDT(25/25).
- **그러나:** **A–RNA ipTM은 분리되지 않는다**(0.74에서 겹침; edit > shuf 23/25). deaminase 모듈·ZN pLDDT는 **셔플 우세**. unedA는 접촉 면적이 가장 크지만(488접촉 <4 Å) 예측 신뢰도가 낮은 deaminase 모듈이 RNA에 비특이적으로 감긴 결과.
- 세 RNA 작업 모두 12-nt RNA가 PPR 배열 면에 접촉(37–54 잔기; RNA 뉴클레오타이드 1–12 대부분 접촉). 12-nt RNA는 짧은 가설 표적(6반복 PPR 코드, 3-nt 간격 규칙 미해상).

### 2.4 `has_clash = 0.0` 전역 플래그 vs 2.0 Å 미만 국소 겹침 — RNA 15/15 모델에서 전역 충돌 임계치 이하 국소 중첩

| 조건 | has_clash = 0 | 최소 거리 <2.0 Å 모델 | 겹침 <2 Å 쌍(합) | 겹침 <1.5 Å 쌍(합) | 최소 거리 범위 (Å) | 모델당 쌍 |
| --- | :-: | :-: | :-: | :-: | --- | :-: |
| E cob378edit | 5/5 | 5/5 | 42 | 9 | 0.52–1.78 | 4–18 |
| S cob378shuf | 5/5 | 5/5 | 38 | 10 | 0.71–1.58 | 3–12 |
| U cob382unedA | 5/5 | 5/5 | 71 | 21 | 0.75–1.57 | 3–23 |
| A apo_ZN (RNA 없음) | 5/5 | — | — | — | — | — |
| **합계 (20모델; RNA 15)** | **20/20** | **15/15** | **151** | **40** | **0.52** | 3–23 |

- AF3 공식 정의상 `has_clash`는 대규모 충돌 판정 플래그(한 체인 원자 50% 초과 또는 100개 초과 원자 충돌)다. 따라서 작은 국소 겹침은 포착하지 않으며, `has_clash = 0.0`은 겹침 없는 인증서가 아니다. 아래 <2.0 Å 쌍은 전역 충돌 임계치 이하의 국소 중첩이다.
- 겹침 다발 잔기: **W120 (59쌍)**, I49 (14), H267 (8), M300 (8), R521 (7), K240 (5), I85 (4), E95 (4), I193 (4), R486 (4). 예: edit m0 I49 CD1–U2 C4 0.52 Å; shuffle m4 I85 CG2–U3 O2 0.71 Å; unedA m1 R521 NH2–A12 N1 0.75 Å.
- `has_clash` 플래그는 이 국소 겹침을 포착하지 못함.

### 2.5 그림 3장 (300 dpi PNG + PDF)

- **그림 1** `figures/fig1_domain_and_ppr_scores.png` — (A) 도메인 아키텍처(PF13041 6반복 50–265 + linker + PF14424 534–569 + HAE524…CISC549–552, deaminase 모듈 450–576), (B) deaminase 모듈 pLDDT, (C) ZN pLDDT, (D) PPR 배열 pLDDT — 4조건 × 5모델, apo 대비 **+14.4 / +15.8 vs −21.4** 양방향 분기.
- **그림 2** `figures/fig2_rna_interface_and_pae.png` — cob378edit vs cob378shuf vs cob382unedA: A–RNA ipTM, PAE 최소/중앙값, RNA pLDDT.
- **그림 3** `figures/fig3_zn_distance_and_clash_audit.png` — ZN→RNA 최인접 거리(저신뢰 deaminase 경고 포함) + `has_clash=0.0` vs 재계산 최소 중원자 거리(2.0 Å 기준선) + 겹침 쌍 수 + pLDDT–거리 산점도.

### 2.6 v1.2.0 독립 감사 교정 — 판독틀 철회 · 편집 부위 감사 · 선택 편향 귀무분석

2026-12-28 21:59 KST 독립 수리·통계 감사(감사 기준 commit `cffb921b`)를 반영한 교정이다. 기계판독 기록: `results/independent_audit_v1_2_0.json`. 판독틀 표·편집 부위 기록·PF14424 evalue·접촉 빈도 반올림은 패키지 자료에서 로컬 재검증했고, 970 후보 귀무분석 표는 독립 감사 인용이며 이 패키지에서 재계산하지 않았다.

**① 판독틀 철회 — 576 aa 단백질의 "동일 간격 1-mismatch(4/5)" 주장 철회.** 보수적 8열 판독열 `AUCU?C??`는 **610 aa 형제** GEMP01010681|+2(family 12, state-37)에서 읽은 것이고, 이를 576 aa AF3 입력 단백질에 적용하면 RNA 창이 **2 nt 밀린다**. 576 aa 판독열은 `AUCU?C`(6열)이다. cob378edit 12-mer `AUCUUUAUUAUA`의 검증된 판독 표:

| 판독 조건 | RNA 창 | 위치(1-based) | 일치 | 적용 |
| --- | --- | :-: | :-: | --- |
| 610 aa · 기존 간격 | `AUCUUUAU` | 1–8 | **4/5** | 610 aa 형제 GEMP01010681 전용 — 576 aa AF3 입력 아님 |
| 576 aa · 기존 간격 | `CUUUAU` | 3–8 | **2/5** | 576 aa 동일 간격 판독 — 1-mismatch 아님 |
| 576 aa · 끝점 −3 | `UUUAUU` | 4–9 | 1/5 | 창 끝점 대안 |
| 576 aa · 간격 5 | `AUCUUU` | 1–6 | 4/5 | 간격 5가 필요(RNA 제작에 쓴 3-nt 간격 아님) |

또한 **cob 378은 원문 난제에서 이미 기지의 후보**였다 — *H. perezi* 융합에서 1위, *Hematodinium* sp. 상동체에서 2위(난제 페이지 ev-map) — 따라서 이 감사의 독립 신규 예측이 아니다.

**② 편집 부위 감사 갱신.** GenBank DNA vs mRNA 재정렬(정렬 점수 156개 모두 저장 JSON과 일치): **A→G 15부위 전부 유지**, **cox1 C→U 4부위 후보 유지**(476, 720, 1229, 1304; Jackson et al. 2012는 C→U 총 4개 집계이지만 전체 좌표 미공개로 동일성 단정 불가), **cob 523·588 제외 권고**(HE610744·HE610763 정렬에 289 nt 갭; 다른 단편 HE610757은 두 위치 무갭으로 cDNA와 31/31 일치), **cox3 670 판정 보류**(HE610746 짧은 정렬, score 591), **cob 378은 HE610756(dna_pos 280)·HE610757(dna_pos 261) 두 단편에서 DNA A가 독립 확인**되어 근거 강화.

**③ 선택 편향·위양성 귀무분석(970 후보; 독립 감사 인용, 로컬 재계산 아님).** 미토콘드리아 전사체 970 후보 위치, 유전자별 편집 부위 수를 보존한 정확확률:

| 귀무모형 | 우연 일치 확률 |
| --- | ---: |
| 균등 단일 창 | 1.56% |
| 조성·말단 A 고정 | 3.18% |
| 실제 문맥·15부위 탐색 | 34.09% |
| 코돈 위상 추가 보존 | 37.75% |
| 국소 문맥 추가 보존 | 25.00% |
| 11개 간격 탐색 | 98.48% (관측 3 vs 기대 3.58; ≥3일 확률 73.71%) |
| 반복 기호 순열·15부위·11간격 | 99.64% |

**프레이밍:** 단순 mismatch 기반 표적 선정은 통계적 특이성이 부족함을 보여준다. 이는 원문 난제의 커스텀 순위 검정을 반증한 결과까지는 아니다.

**④ 예정 후속 대조 — 대기, 아직 미실행 (2026-12-28 기준).** 독립 감사가 설계한 후속 AF3 작업 2건이며 **실행하지 않았고** 이 20모델 패키지에 포함되지 않는다. 입력 JSON은 패키지 밖 `research/conjecture-142/inputs/`에만 있다.

| 대조 | 배경 RNA | 치환 | 결과 RNA | 조성 | seed | 준비된 입력 JSON(미제출) |
| --- | --- | :-: | --- | :-: | ---: | --- |
| **Edit_C3A** | cob378edit `AUCUUUAUUAUA` | C3→A | `AUAUUUAUUAUA` | A5/U7/C0 | 142001 | `research/conjecture-142/inputs/af3_142_G13975_Edit_C3A_ZN.json` |
| **Uned_A3C** | cob382unedA `UUAUUAUAUUAA` | A3→C | `UUCUUAUAUUAA` | A4/U7/C1 | 142003 | `research/conjecture-142/inputs/af3_142_G13975_Uned_A3C_ZN.json` |

**사전 지정 해석(실행 후):** Edit_C3A 하락·Uned_A3C 상승 → 두 배경에서 공통된 치환 효과 지지; 둘 다 변화 없음 → 기존 서열 문맥·seed 영향; 한쪽만 변화 → 문맥×seed 상호작용 가능성. C 증가와 A 감소가 여전히 결합되어 있어 C 자체의 독립 인과효과까지는 확정할 수 없다. **→ v1.3.0에서 실행 완료(§2.7).**

### 2.7 v1.3.0 보충 — AF3 교차 치환 대조 Edit_C3A · Uned_A3C (2조건 × 5모델 = 10모델, template-free)

v1.2.0에서 «예정 — 미실행»으로 적어 둔 두 후속 대조를 2026-12-29에 실행해 v1.3.0 보충으로 추가했다(본편 v1.2.0 20모델 수치는 무변경; 패키지 총 30모델). 두 작업 모두 `useStructureTemplate: false`, 출력 폴더 `templates/` 없음, 10/10 mmCIF `_ma_template` 0행, 체인은 모델마다 A=576-aa 단백질 · B=ZN 1원자 · C=12-nt RNA로 검증(토큰 589, 원자 A 4420 · B 1 · C 251(Edit_C3A)/249(Uned_A3C)), `has_clash = 0.0` 10/10.

| 대조(2×2) | 배경 창 | 위치 3 염기 | RNA | 조성 | seed | 작업 이름 |
| --- | --- | :-: | --- | :-: | ---: | --- |
| **E** cob378edit (v1.2.0) | cob 367–378 (cob378=nt12) | C3 (cob369) | `AUCUUUAUUAUA` | A4/U7/C1 | 142001 | `AF3_142_G13975_cob378edit_ZN` |
| **Edit_C3A** (v1.3.0) | cob 367–378 | A3 (cob369 C→A) | `AUAUUUAUUAUA` | A5/U7/C0 | 142001 | `AF3_142_G13975_Edit_C3A_ZN` |
| **Uned_A3C** (v1.3.0) | cob 371–382 (cob378=nt8) | C3 (cob373 A→C) | `UUCUUAUAUUAA` | A4/U7/C1 | 142003 | `AF3_142_G13975_Uned_A3C_ZN` |
| **U** cob382unedA (v1.2.0) | cob 371–382 | A3 (cob373) | `UUAUUAUAUUAA` | A5/U7/C0 | 142003 | `AF3_142_G13975_cob382unedA_ZN` |

**설계·한계(먼저 명시).** 두 12-nt 창은 cob 371–378 **8 nt가 겹치고**(원본·Edit_C3A `UUAUUAUA`; Uned_A3C는 cob373 치환으로 `UUCUUAUA`), 배경마다 짝 seed를 유지하므로 **배경과 seed가 교란**되어 있다. 조건당 seed 1개(5확산 표본=의사반복)이며 **추론적 p-값은 일절 쓰지 않는다**(정확 순열확률·완전 분리 p 없음; 범위·중앙값·평균의 기술 통계만). `cob` 좌표: 편집 창 cob378=**nt12**, 치환 nt3=**cob369**; 비편집 창 cob378=**nt8**, 치환 nt3=**cob373**, cob382=nt12. (입력 메타데이터·`data/phase1/mt_edits_genbank.json` cob mRNA_pos 378 및 서열로 교차확인.)

**필수 — 동일 배경 치환 전후 비교(중앙값; 괄호는 5모델 범위):**

| 비교 | RNA | Prot–RNA ipTM | ZN→RNA 최소 (Å) | 최근접 염기(5모델) | deaminase pLDDT | ZN pLDDT | RNA pLDDT | PAE_min A→RNA (Å)† |
| --- | --- | ---: | ---: | --- | ---: | ---: | ---: | ---: |
| Edit 원본 cob378edit | `AUCUUUAUUAUA` | **0.760** (0.74–0.80; 평균 0.770) | **48.35** (45.63–49.10) | nt12(A) 5/5 | 79.58 | 85.48 | 67.04 | 3.54 (3.05–3.77) |
| **Edit_C3A** (142001) | `AUAUUUAUUAUA` | **0.670** (0.56–0.74) | **48.36** (46.08–49.03) | nt12(A) 5/5 | 83.30 | 91.29 | 59.23 | 5.38 (4.20–7.02) |
| Δ (Edit_C3A − Edit 원본) | C3→A | **−0.090** | **+0.01 Å** | nt3 0/5 (71.55–76.67 Å) | +3.72 | +5.81 | −7.81 | +1.84 |
| Uned 원본 cob382unedA | `UUAUUAUAUUAA` | **0.710** (0.66–0.75; 평균 0.714) | **10.96** (5.83–13.57) | nt11(A) 3/5, nt12(A) 2/5 | 43.54 | 51.65 | 58.45 | 4.46 (3.29–5.28) |
| **Uned_A3C** (142003) | `UUCUUAUAUUAA` | **0.730** (0.72–0.75) | **21.05** (12.71–21.35) | nt11(A) 2/5, nt12(A) 3/5 | 54.90 | 62.07 | 64.96 | 3.38 (3.22–3.83) |
| Δ (Uned_A3C − Uned 원본) | A3→C | **+0.020** | **+10.09 Å (멀어짐)** | nt3 0/5 (36.21–41.48 Å) | +11.36 | +10.42 | +6.51 | −1.08 |

† PAE_min은 summary `chain_pair_pae_min` 값(제공 원자료 기준); full-data 재계산값은 ≤0.07 Å 이내 일치(예: Edit_C3A full-data [4.20, 4.20, 5.40, 6.60, 7.00] → 중앙 5.40). 본편 v1.2.0 표의 PAE는 full-data 재계산값이다.

**해석 — 반드시 지킬 선:**
- **27.31 Å 차이는 인과 오류다.** Edit_C3A(48.36 Å)와 Uned_A3C(21.05 Å)의 차이는 **서로 다른 RNA 배경과 seed 차이**이며, **A3C 치환으로 Zn이 가까워졌다는 뜻이 아니다.** 같은 Uned 배경 안에서 A3C 치환은 오히려 Zn→RNA를 **+10.09 Å 멀어지게** 했다(10.96 → 21.05 Å). Edit 배경의 C3→A는 Zn→RNA를 **+0.01 Å** 변화시켰을 뿐이다(48.35 → 48.36 Å).
- **Zn에 가까운 염기는 치환한 nt3(C)가 아니다.** Uned_A3C의 최근접 염기는 **3′ 말단 nt11–12(A)**(nt11 2/5, nt12 3/5; 12.71–21.35 Å)이며, 치환한 **nt3(C)는 0/5**(36.21–41.48 Å; 최근접 A보다 **19.52–26.82 Å 더 멀다**). cob378은 비편집 창에서 **nt8(A)**이며 Zn에서 23.90–33.95 Å 떨어져 있다. Edit_C3A는 5/5 nt12(A)가 최근접(46.08–49.03 Å)이고 치환 nt3(A)는 71.55–76.67 Å이다. 즉 A3C·C3A 어느 쪽도 치환 염기를 Zn 활성부위로 가져오지 않았다(활성부위 도달 없음).
- **deaminase/ZN 예측 신뢰도 분기는 위치 3 염기가 아니라 배경(과 짝 seed)을 따른다.** Edit 배경은 C3(79.58)든 A3(83.30)든 모두 높고, Uned 배경은 A3(43.54)든 C3(54.90)든 모두 낮거나 중간이며 apo(65.14)보다 낮다. 조성(A4/U7/C1 vs A5/U7/C0)도 2×2에서 교차되었는데 조성만으로 설명되지 않는다(같은 C1/A4 조성인 E 79.58 vs Uned_A3C 54.90; 같은 A5/U7/C0인 U 43.54 vs Edit_C3A 83.30). 따라서 «C3가 deaminase 신뢰도를 올린다»는 가설은 이 대조로 지지되지 않는다; 다만 배경과 seed가 교란되어 있어 맥락 대 seed 기여는 분리되지 않는다.
- **인터페이스 예측 신뢰도 — C 보유군 − A 보유군 방향으로 보면 두 배경 모두 같은 방향(문구 교정, v1.4.0).** C 보유군이 A 보유군보다 A–RNA ipTM 중앙값(Edit 0.760 vs 0.670, Δ +0.090; Uned 0.730 vs 0.710, Δ +0.020), PAE_min 중앙값(3.54 vs 5.38 Å, Δ −1.84; 3.38 vs 4.46 Å, Δ −1.08), RNA pLDDT 중앙값(67.04 vs 59.23; 64.96 vs 58.45) 모두 높다. 종전 v1.3.0의 «배경에 따라 반대 방향 / 일관된 치환 방향이 없다»는 표현은 각 치환 화살표(C3→A, A3→C) 기준이었고, **C 보유군 − A 보유군으로 통일하면 두 비교(및 새 Uned 142001 비교, §2.8) 모두 같은 부호(+)**다. 다만 C 증가·A 감소·국소 서열 변화가 동시에 일어나므로 독립 인과효과·통계적 유의성은 미확정이다(단일 seed, p-값 없음). deaminase/ZN pLDDT는 이 방향을 일관되게 따르지 않는다(Edit 142001 C 79.58/85.48 vs A 83.30/91.29: A가 높음; Uned 142003 C 54.90/62.07 vs A 43.54/51.65: C가 높음; Uned 142001: 75.94/80.57 vs 75.82/81.40 사실상 동일).
- **`has_clash = 0.0`은 여전히 겹침 없음 보증이 아니다.** 10/10 모델 has_clash=0.0이지만 10/10 모델에 <2.0 Å 단백질–RNA 국소 중첩이 있다(합 113쌍; <1.5 Å 29쌍; 최소 **0.17 Å** Edit_C3A m3 W120 CZ3–U5 N3; Edit_C3A 64쌍/<1.5 Å 18쌍, Uned_A3C 49쌍/11쌍). 9/10 모델 <1.5 Å.
- **Boltz-2 교차 엔진(참고; 이 패키지 아님).** 2026-12-29 독립 Boltz-2 Scientific 실행(조건당 1회, 5확산 표본; raw 비수록)에서 같은 두 RNA의 전역 ipTM 중앙값은 Edit_C3A 0.734 vs Uned_A3C 0.748로 **+0.014** 차이지만 평균은 0.744 vs 0.722로 **−0.023(방향 반전)**, pair [1][0] 중앙값은 **0.781로 동일**, pair [0][1]은 0.531 vs 0.601(+0.070), Zn [2][0]은 0.9805로 동일했다. **Zn–RNA 기하는 엔진 간 재현되지 않았다**: AF3 48.36 / 21.05 Å vs Boltz-2 39.65 / 32.00 Å(최근접 염기도 다름: Boltz-2는 nt1·nt2·nt12 등). 같은 엔진 안의 confidence·pLDDT·ipTM은 독립 증거가 아니며(confidence는 가중합), Boltz-2의 Zn confidence 0.98도 활성부위 배치 근거가 아니다.
- **추론적 p-값 금지·의사반복:** 조건당 seed 1개, 5확산 표본, 8-nt 창 겹침, 배경–seed 교란. 위 수치는 전부 기술 통계다. 습식 검증 없음. 기계판독: `results/supplement_v1_3_0.json`, CSV `results/supplement_10model_table.csv`, 그림 4 `figures/fig4_cross_substitution_controls.{png,pdf}`, 스크립트 `scripts/08_analyze_af3_supplement_v1_3_0.py`·`09_make_fig4_cross_substitution.py`.

### 2.8 v1.4.0 보충 — 두 번째 독립 seed(142001) 재현: Uned_orig · Uned_A3C (2조건 × 5모델 = 10모델, template-free)

2026-12-29 저녁 실행한 AF3 2작업(`142_Uned_orig_142001`, `142_Uned_A3C_142001`; 합계 8작업 40모델)을 v1.4.0 보충으로 추가했다(본편 v1.2.0 20모델·v1.3.0 보충 10모델 수치는 무변경). 두 작업 모두 `useStructureTemplate: false`, `templates/` 없음, 10/10 mmCIF `_ma_template` 0행, 체인은 모델마다 A=576-aa 단백질 · B=ZN 1원자 · C=12-nt RNA(토큰 589; 원자 A 4420 · B 1 · C 251(Uned_orig)·249(Uned_A3C)), `has_clash = 0.0` 10/10.

**Seed 정정(먼저 명시) — 기존 비편집 배경 두 조건은 이미 둘 다 seed 142003이었다.** `results/verified_numbers.json`의 `input_checks.cob382uneda.seed = 142003`(모델 5행 모두 142003)과 `results/supplement_v1_3_0.json`의 `input_checks.uned_a3c.seed = 142003`(모델 5행 모두 142003)을 직접 확인했다(편집 배경 cob378edit·Edit_C3A는 둘 다 142001). 따라서 새 seed 142001 쌍(`Uned_orig_142001` RNA `UUAUUAUAUUAA` = cob382unedA RNA; `Uned_A3C_142001` RNA `UUCUUAUAUUAA` = Uned_A3C RNA)은 **두 RNA 모두의 두 번째 독립 seed 재현**이다(한쪽만 새 seed로 다시 돌린 것이 아님). 기계판독: `results/supplement_v1_4_0.json → seed_correction`.

**표 2.8a — 새 seed 142001 두 조건(중앙값; 괄호는 5모델 범위; 평균은 괄호 안 두 번째).**

| 조건 | RNA / 위치3 | seed | A–RNA ipTM | PAE_min A→RNA (Å)† | RNA pLDDT | Deam pLDDT | ZN pLDDT | PPR pLDDT | ZN→RNA (Å) | 최근접 염기 |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- |
| **Uned_orig_142001** | `UUAUUAUAUUAA` / A3 (A5/U7, C=0) | 142001 | **0.740** (0.59–0.77; 0.708) | **3.63** (2.89–6.53; 4.13) | 63.54 | **75.82** | 81.40 | 89.61 | **42.24** (40.61–42.83) | nt11 2/5, nt12 3/5 |
| **Uned_A3C_142001** | `UUCUUAUAUUAA` / C3 (A4/U7, C=1) | 142001 | **0.800** (0.79–0.81; 0.800) | **2.66** (2.38–3.03; 2.66) | 69.82 | **75.94** | 80.57 | 90.61 | **40.41** (37.66–46.08) | nt12 4/5, nt11 1/5 |
| **Δ (Uned_A3C − Uned_orig)** | cob373 A3→C | 142001 | **+0.060** | **−0.97** | +6.28 | +0.12 | −0.83 | +1.00 | **−1.83** | nt3 0/5 (69.94–74.85 Å); cob378 nt8 0/5 (55.83–64.49 Å) |

† summary `chain_pair_pae_min`(full-data 재계산 중앙값 3.60 vs 2.70, ≤0.07 Å 이내 일치).

**표 2.8b — seed 재현: 같은 RNA, seed 142003(기존) vs seed 142001(신규), 중앙값(5모델 범위).**

| RNA | 지표 | seed 142003 | seed 142001 | Δ (142001 − 142003) | 범위 분리 |
| --- | --- | ---: | ---: | ---: | :-: |
| Uned_orig `UUAUUAUAUUAA` | A–RNA ipTM | 0.710 (0.66–0.75) | 0.740 (0.59–0.77) | +0.030 | no |
| | PAE_min A→RNA (Å) | 4.46 (3.29–5.28) | 3.63 (2.89–6.53) | −0.83 | no |
| | ZN→RNA 중앙값 (Å) | 10.96 (5.83–13.57) | 42.24 (40.61–42.83) | **+31.28** | yes |
| | Deaminase 모듈 pLDDT | 43.54 | **75.82** | **+32.28** | yes |
| | ZN pLDDT | 51.65 | 81.40 | +29.75 | yes |
| | RNA pLDDT | 58.45 | 63.54 | +5.09 | no |
| Uned_A3C `UUCUUAUAUUAA` | A–RNA ipTM | 0.730 (0.72–0.75) | 0.800 (0.79–0.81) | +0.070 | yes |
| | PAE_min A→RNA (Å) | 3.38 (3.22–3.83) | 2.66 (2.38–3.03) | −0.72 | yes |
| | ZN→RNA 중앙값 (Å) | 21.05 (12.71–21.35) | 40.41 (37.66–46.08) | **+19.36** | yes |
| | Deaminase 모듈 pLDDT | 54.90 | **75.94** | **+21.04** | yes |
| | ZN pLDDT | 62.07 | 80.57 | +18.50 | yes |
| | RNA pLDDT | 64.96 | 69.82 | +4.86 | yes |

**표 2.8c — C 보유군 − A 보유군 계면 예측 신뢰도, 동일 배경·동일 seed 비교 3건(기술 통계, p-값 없음).**

| 비교 (배경, seed) | C 보유군 RNA | A 보유군 RNA | ipTM 중앙 C vs A (Δ) | ipTM 교차쌍 C>A | PAE_min 중앙 C vs A (Δ) | PAE 교차쌍 C<A | RNA pLDDT 중앙 C vs A (Δ) |
| --- | --- | --- | ---: | :-: | ---: | :-: | ---: |
| Edit 142001 (cob 367–378) | cob378edit `AUCUUUAUUAUA` | Edit_C3A `AUAUUUAUUAUA` | 0.760 vs 0.670 (**+0.090**) | 24/25 | 3.54 vs 5.38 (**−1.84 Å**) | 25/25 | 67.04 vs 59.23 (+7.81) |
| Uned 142001 (cob 371–382) | Uned_A3C_142001 `UUCUUAUAUUAA` | Uned_orig_142001 `UUAUUAUAUUAA` | 0.800 vs 0.740 (**+0.060**) | 25/25 | 2.66 vs 3.63 (**−0.97 Å**) | 24/25 | 69.82 vs 63.54 (+6.28) |
| Uned 142003 (cob 371–382) | Uned_A3C `UUCUUAUAUUAA` | cob382unedA `UUAUUAUAUUAA` | 0.730 vs 0.710 (**+0.020**) | 15/25 | 3.38 vs 4.46 (**−1.08 Å**) | 20/25 | 64.96 vs 58.45 (+6.51) |

**v1.4.0 해석 — 반드시 지킬 선:**
- **C 보유군 − A 보유군 계면 예측 신뢰도(ipTM·PAE_min·RNA pLDDT)는 3/3 비교 모두 C 보유군 우세**(ipTM 중앙 Δ +0.090·+0.060·+0.020; PAE_min Δ −1.84·−0.97·−1.08 Å; RNA pLDDT Δ +7.81·+6.28·+6.51; ipTM 교차쌍 24/25·25/25·15/25; PAE 교차쌍 25/25·24/25·20/25). **단, C 증가·A 감소·국소 서열 변화가 동시에 일어나고 조건당 단일 seed의 5확산 표본이며 추론적 p-값을 쓰지 않으므로 독립 인과효과·통계적 유의성은 미확정이다.** deaminase/ZN pLDDT는 이 방향을 일관되게 따르지 않는다.
- **`Zn–RNA` 촉매 거리 기각 유지:** 동일 RNA에서 seed 간 ZN→RNA 중앙값 변동이 **31.28 Å**(Uned_orig: 42.24 vs 10.96)·**19.36 Å**(Uned_A3C: 40.41 vs 21.05)으로 치환 효과(−1.83 Å at 142001; +10.09 Å at 142003)보다 훨씬 크다. 최근접 염기는 20개 비편집 배경 모델 전부에서 3′ 말단 **nt11–12(A)**이며 치환 **nt3**과 cob378=**nt8**은 0/5(각각 69.94–74.85 Å, 55.83–64.49 Å). 촉매 배치 개선은 지지되지 않는다.
- **deaminase/ZN pLDDT branch는 seed 의존성이 크다:** 같은 A5/U7·C=0 Uned_orig RNA가 deaminase 중앙 pLDDT **43.54(seed 142003) → 75.82(seed 142001)**(+32.28), Uned_A3C **54.90 → 75.94**(+21.04); ZN pLDDT 51.65 → 81.40, 62.07 → 80.57. seed 142001에서는 편집 배경(C3 79.58, A3 83.30)까지 포함해 **네 조건 모두 높다(75.8–83.3)** → v1.2.0/v1.3.0의 「낮은 unedA branch」는 **seed 142003 특이적 단일 seed 관찰**이며 seed 142001에서 재현되지 않는다.
- **`has_clash = 0.0`은 여전히 겹침 없음 보증이 아니다:** 10/10 모델 has_clash=0.0이지만 10/10에 <2.0 Å 단백질–RNA 국소 중첩(합 121쌍; <1.5 Å 41쌍; 8/10 모델 <1.5 Å; 최소 **0.16 Å** Uned_orig_142001 m4 W120 CH2–A3 C6; 상위 잔기 W120 59쌍, I229 10, M300 8; Uned_orig_142001 68쌍/27쌍, Uned_A3C_142001 53쌍/14쌍).
- **추론적 p-값 금지·의사반복:** 조건당 seed 1개(5확산 표본), seed 비교는 기술 통계만. 습식 검증 없음. 기계판독: `results/supplement_v1_4_0.json`, CSV `results/supplement_v1_4_0_10model_table.csv`, 그림 5 `figures/fig5_v140_two_seed_c_vs_a.{png,pdf}`, 스크립트 `scripts/10_analyze_af3_supplement_v1_4_0.py`·`11_make_fig5_two_seed.py`.

---

## 3. 정직한 자기반증·한계 (핵심)

1. **촉매 배치 미재현 — 활성부위 도달 아님(1순위 기전 반증)** — edit에서도 ZN→RNA **45.6–49.1 Å**(shuffle 32.2–39.7 Å); unedA 5.8–13.6 Å는 예측 신뢰도 저하(pLDDT 41.6–45.3)에 따른 착시.
2. **관찰된 RNA 조건 연관 변화 vs 단일 seed** — +14.4/+15.8 vs −21.4는 조건당 한 seed(5 확산 표본 = 실질 n=1 의사반복)의 가설; edit·shuffle(A4/U7/C1)과 unedited(A5/U7, C=0)는 **조성·순서/문맥·seed가 동시에 달라 C 유무 인과 분리 불가**, C=0 대조는 독립 RNA **1종**뿐; edit vs shuffle A–RNA ipTM 미분리(0.74에서 겹침), deaminase/ZN pLDDT는 셔플 우세. **v1.4.0 seed 142001 재현에서 같은 A5/U7·C=0 RNA의 deaminase pLDDT가 43.54(142003) → 75.82(142001), Uned_A3C 54.90 → 75.94로 상승해 낮은 unedA branch는 seed 142003 특이적으로 드러났다(네 조건 모두 75.8–83.3).**
3. **`has_clash = 0.0` vs <2.0 Å** — RNA 15/15 모델에서 전역 충돌 임계치 이하 국소 중첩(151쌍, 40쌍 <1.5 Å, 최소 0.52 Å); v1.3.0 보충 10/10 모델 113쌍(29쌍 <1.5 Å, 최소 0.17 Å); v1.4.0 보충 10/10 모델 121쌍(41쌍 <1.5 Å, 최소 0.16 Å) 정량 보고; 플래그는 대규모 충돌 전용.
4. **저자 커스텀 점수화 미공개** — 원문 3/17·7/15·5/16 및 8부위 SRA read 수(57% vs 0.3%) 미재현.
5. **`cob 378` RNA는 가설 RNA이며, 576 aa 동일 간격 1-mismatch(4/5) 주장은 철회(v1.2.0)** — 4/5는 610 aa 형제(GEMP01010681) 판독열; 576 aa 동일 간격 `CUUUAU`(2/5), 끝점 −3 `UUUAUU`(1/5), 간격 5 `AUCUUU`(4/5); cob 378은 원문 기지 후보(독립 신규 예측 아님); 3-nt 간격·6반복은 12-nt RNA로 해상 불가.
6. **편집 부위 감사 (v1.2.0)** — A→G 15 유지(cob 378은 HE610756·HE610757 이중 확인), cox1 C→U 4 후보 유지, cob 523·588 제외 권고(289 nt 갭 정렬; 다른 단편 HE610757 31/31 일치), cox3 670 보류.
7. **선택 편향·위양성 귀무분석 (v1.2.0; 독립 감사 인용, 로컬 재계산 아님)** — 970 후보: 균등 단일 창 1.56% · 조성·말단 A 고정 3.18% · 실제 문맥·15부위 탐색 34.09% · 코돈 위상 보존 37.75% · 국소 문맥 보존 25.00% · 11간격 탐색 98.48%(관측 3 vs 기대 3.58, ≥3 p=73.71%) · 반복 기호 순열·15부위·11간격 99.64%. 단순 mismatch 기반 표적 선정은 통계적 특이성 부족 — 원문 커스텀 순위 검정을 반증하지는 않음.
8. **코드·수치 오기 교정 (v1.2.0)** — deaminase 교차쌍 0/25→2/25, 잔기 접촉 빈도 반올림(cob378shuf 96 0.6→0.8, 275 0.2→0.4; cob382unedA 166 0.0→0.2) 및 평균 최소거리 비반올림 재계산, PF14424 44 domain 중 E≤1e-3 29/44, 대표 선정 문구 정정(GEMP01026414|+2 548 aa가 더 짧음), 그림·JSON의 `stabilised`/`unfolded` 잔존 용어 제거, 06·07 스크립트 수정.
9. 그 밖에: 습식 실험 없음; 조건당 한 seed; 본편 4조건 + v1.3.0 보충 2조건 + v1.4.0 보충 2조건(합계 8작업 40모델; 서로 다른 12-nt RNA 5종 + apo_ZN; 다중 seed는 비편집 배경 두 RNA에만 142003·142001); 우선권 아님; AF3 원시 출력 미재배포; **공개 기록 v1.0.0 — GitHub Release v1.0.0 (id 500478475) · Zenodo v1.0.0 Version DOI 10.5281/zenodo.25708579 (Concept DOI 10.5281/zenodo.25708578; Zenodo record 25708579)**; v1.1.0 Major Revision(cffb921)·v1.2.0 개정(369f2f0)·v1.3.0 보충(ff37dc2)·v1.4.0 보충(b65a0bf) 모두 GitHub main에 반영(Release v1.0.0·기존 DOI 유지; v1.2.0·v1.3.0·v1.4.0 Release·Zenodo 없음).
10. **v1.3.0 보충 한계** — 2조건 × 5모델 = 10모델, 조건당 seed 1개(142001·142003)의 5확산 표본(의사반복); 두 12-nt 창이 cob 371–378 8 nt 겹침; 배경과 seed 교란; **추론적 p-값 없음**; 동일 배경 치환 전후에서 A3C는 Zn–RNA를 원본보다 +10.09 Å 멀어지게 했고(Edit_C3A는 +0.01 Å), 최근접 염기는 치환 nt3(C)가 아니라 3′ 말단 nt11–12(A)이며 cob378은 비편집 창 nt8; deaminase/ZN pLDDT는 위치 3 염기보다 배경을 따름; 10/10 모델 `has_clash=0.0`이지만 10/10에 <2.0 Å 국소 중첩(113쌍, 29쌍 <1.5 Å, 최소 0.17 Å); Boltz-2 교차 엔진은 전역 ipTM 중앙 차이 +0.014(평균 −0.023 방향 반전)·pair [1][0] 0.781 동일·Zn 기하학 미재현.
11. **v1.4.0 보충 한계·교정** — 2조건 × 5모델 = 10모델(seed 142001: Uned_orig_142001, Uned_A3C_142001); **seed 정정** — 기존 cob382unedA·Uned_A3C는 둘 다 seed 142003이었음; 조건당 seed 1개(5확산 표본=의사반복), **추론적 p-값 없음**; C 보유군 − A 보유군 계면 방향 3/3 양(ΔipTM +0.090/+0.060/+0.020; ΔPAE −1.84/−0.97/−1.08 Å; RNA pLDDT +7.81/+6.28/+6.51; ipTM 교차쌍 24/25·25/25·15/25; PAE 교차쌍 25/25·24/25·20/25)이나 C 증가·A 감소·국소 서열 변화 동시 발생 → 독립 인과효과·통계적 유의성 미확정; `Zn–RNA` 촉매 거리 기각 유지(seed 변동 31.28/19.36 Å ≫ 치환 효과 −1.83/+10.09 Å; 최근접 nt11–12(A), nt3·cob378 nt8 0/5); deaminase/ZN pLDDT는 seed 의존성 큼(Uned_orig 43.54→75.82; Uned_A3C 54.90→75.94; ZN 51.65→81.40, 62.07→80.57) → 낮은 unedA branch는 seed 142003 특이적; 10/10 `has_clash=0.0`이지만 10/10 <2.0 Å 국소 중첩(121쌍, 41쌍 <1.5 Å, 8/10 <1.5 Å, 최소 0.16 Å, W120 59쌍); v1.3.0 「반대 방향」 문구 교정.

---

## 4. 파일 목록

| 경로 | 내용 |
| --- | --- |
| `MANUSCRIPT.md` | 영문 원고 (Abstract·1–7장·부록 A–E, 표 12개 + 교정표 10A–10D + 보충표 S1–S10) |
| `MANUSCRIPT_KO.pdf` | 국문 완결 PDF (표지·문서정보표·버전 이력·헤더/푸터에 `업데이트: 2026-12-29 21:47 KST`; v1.4.0 보충 재빌드) |
| `NOTICE.md`, `CITATION.cff`, `LICENSE`, `LICENSE-DATA`, `terms_of_use.md` | 감사 고지, 인용, 라이선스, AF3 약관 |
| `results/verified_numbers.json` | 본편 v1.2.0 단일 파생 수치 파일 (20모델 행·범위·평균·비교·Δ 분기·ZN 기하·겹침·잔기 프로파일·Phase 1 스냅샷; v1.2.0 보정 기록 포함; v1.3.0·v1.4.0에서 무변경) |
| `results/supplement_v1_3_0.json` | v1.3.0 보충 기계판독 수치 (10모델 행, 동일 배경 전후·2×2·ZN 최근접 염기·겹침·Boltz-2 교차 엔진·brief 기준 검증; v1.4.0에서 무변경) |
| `results/supplement_10model_table.csv` | v1.3.0 보충 10모델 재현 CSV |
| `results/supplement_v1_4_0.json` | v1.4.0 보충 기계판독 수치 (seed 142001 10모델 행, seed 정정, C−A 비교 3건, seed 재현, ZN 촉매 검사, 겹침, brief 기준 검증) |
| `results/supplement_v1_4_0_10model_table.csv` | v1.4.0 보충 10모델 재현 CSV |
| `results/independent_audit_v1_2_0.json` | v1.2.0 교정 기계판독 기록 (판독틀 철회표·편집 부위 감사·970 후보 귀무분석 인용·대조 2건은 v1.3.0에서 실행 완료) |
| `results/af3_20model_table.csv`, `results/per_residue_plddt_min_dist.csv` | 본편 재현 CSV |
| `figures/fig1…fig5.{png,pdf}` | 300 dpi 그림 5장 (PNG + PDF; fig4 = v1.3.0 교차 치환 보충, fig5 = v1.4.0 2-seed C vs A) |
| `inputs/` | AF3 작업 요청 JSON 8종(본편 4 + v1.3.0 보충 2 + v1.4.0 보충 2), `FUSION_142_GEMP01013975_verified.fasta`, `AF3_142_sequence_metadata.json`, `README_inputs.md` |
| `docs/phase1-audit-2026-12-28.md` | Phase 1 감사 보고서 |
| `data/phase1/` | Phase 1 기계판독 스냅샷 6종 (fusion_family_summary_13, template_circularity, af3_input_validation, novelty_audit_2026-12-28, mt_edits_genbank, pf14424_hits) |
| `scripts/` | 재현 스크립트 11종(01–11) + `MANUSCRIPT_template_v1_3_0.md`·`MANUSCRIPT_template_v1_4_0.md` + `README.md` |

---

## 5. 재현 방법

```bash
cd publish/conj142-ppr-deaminase-audit
python3 scripts/01_analyze_af3_20models.py --af3-root ../../research/conjecture-142
python3 scripts/02_make_fig1_domain_ppr.py
python3 scripts/03_make_fig2_rna_interface.py
python3 scripts/04_make_fig3_zn_clash.py
CONJ142_UPDATE_TS="2026-12-29 21:47 KST" python3 scripts/08_analyze_af3_supplement_v1_3_0.py --af3-root ../../tmp/af3_today
python3 scripts/09_make_fig4_cross_substitution.py
CONJ142_UPDATE_TS="2026-12-29 21:47 KST" python3 scripts/10_analyze_af3_supplement_v1_4_0.py --af3-root ../../tmp/af3_today_pm
python3 scripts/11_make_fig5_two_seed.py
CONJ142_UPDATE_TS="2026-12-29 21:47 KST" python3 scripts/05_build_ko_pdf.py
CONJ142_UPDATE_TS="2026-12-29 21:47 KST" python3 scripts/07_write_manuscript_md.py
python3 scripts/06_verify_package.py
```

- `01_analyze_af3_20models.py`는 `research/conjecture-142/af3_*` 원시 출력 4개 폴더(`summary_confidences_*.json`, `full_data_*.json`, `model_*.cif`, `job_request.json`)를 직접 파싱·검증한다(템플릿 `_ma_template` 0 확인, 체인 서열·토큰·원자 수 assert, 요약↔PAE 재계산 교차 확인). v1.3.0·v1.4.0에서 이 스크립트와 `results/verified_numbers.json`(v1.2.0)은 **변경하지 않는다**.
- `08_analyze_af3_supplement_v1_3_0.py`는 `tmp/af3_today/142_Edit_C3A`·`142_Uned_A3C` 원시 출력 10모델을 재계산해 `results/supplement_v1_3_0.json`·`results/supplement_10model_table.csv`를 쓰고, 부모 조건은 `results/verified_numbers.json`·부모 원시 mmCIF에서 교차 확인한다(추론적 p-값 없음).
- `10_analyze_af3_supplement_v1_4_0.py`는 `tmp/af3_today_pm/142_Uned_orig_142001`·`142_Uned_A3C_142001` 원시 출력 10모델을 재계산해 `results/supplement_v1_4_0.json`·`results/supplement_v1_4_0_10model_table.csv`를 쓰고, 부모 seed 142003 행(`verified_numbers.json`의 cob382unedA, `supplement_v1_3_0.json`의 Uned_A3C)으로 seed 정정·seed 재현·C 보유군−A 보유군 3건 비교를 산출한다(추론적 p-값 없음; `verified_numbers.json`·`supplement_v1_3_0.json` SHA-256 무변경 assert).
- 스크립트·수치·문서의 `업데이트` 시각은 `CONJ142_UPDATE_TS` 환경변수(05·06·07·08·09·10 기본 `2026-12-29 21:47 KST`)로 지정한다. 01–04는 v1.2.0 본편 스크립트(기본 `2026-12-28 23:20 KST`)를 그대로 두고 재실행하지 않는다. `07_write_manuscript_md.py`는 `scripts/MANUSCRIPT_template_v1_4_0.md` 템플릿을 읽어 `MANUSCRIPT.md`(v1.4.0)를 생성한다(v1.0.0/DOI pending 회귀 없음).

---

## 6. 검증·QA

`scripts/06_verify_package.py`가 패키지 무결성을 검사한다: 필수 파일, 그림 5장(300 dpi PNG + PDF), `results/verified_numbers.json` 내부 일관성(본편 20모델·4조건·`_ma_template` 0·`templates/` 0·체인 재배치 3조건·`has_clash` 20/20·RNA 15/15 <2.0 Å·151쌍·40쌍·version 1.2.0·잔존 `stabilised`/`unfolded` 용어 0), `results/supplement_v1_3_0.json` 내부 일관성(보충 10모델·2조건·`_ma_template` 0·체인 검증 10/10·`has_clash` 10/10·<2.0 Å 10/10·113쌍·29쌍·최소 0.17 Å·Edit_C3A ipTM 0.670/Zn–RNA 48.36·Uned_A3C ipTM 0.730/Zn–RNA 21.05·최근접 nt11–12(A)·nt3 0/5·brief 기준 일치·추론적 p-값 없음), `results/supplement_v1_4_0.json` 내부 일관성(seed 142001 보충 10모델·2조건·`_ma_template` 0·체인 검증 10/10·`has_clash` 10/10·<2.0 Å 10/10·121쌍·41쌍·최소 0.16 Å·Uned_orig ipTM 0.740/PAE 3.63/Zn–RNA 42.24·Uned_A3C ipTM 0.800/PAE 2.66/Zn–RNA 40.41·seed 정정 142003·C−A 3/3 방향·seed 변동 31.28/19.36 Å·Zn 최근접 nt11–12(A)·nt3 0/5·deaminase seed 변동 43.54→75.82/54.90→75.94·brief 기준 일치·추론적 p-값 없음·부모 JSON SHA 무변경), PDF 페이지·스탬프·여백·글리프·금지 문자열, 텍스트 파일의 금지 문자열(학위 오기·과장 표현·논리 충돌 표현 0건)·시크릿 패턴 0건, git 상태(작업 트리 clean; 커밋 수 ≥1 허용).

---

## 7. 인용·참고

- **동반 방법론 프리프린트 (같은 저자):** Gilboda (@gilboda1), Ph.D. — *Independent Computational Auditing of AI-Generated Biological Conjectures: A 13-Preprint Protocol, Failure-Mode Taxonomy, and Corpus*, v1.0.0, 2026-12-28, DOI [10.5281/zenodo.25705162](https://doi.org/10.5281/zenodo.25705162).
- Claude Conjecture #142: <https://conjectures.claude.com/genome-gazing/142> (Version 1, 2026-12-17T16:20:24Z).
- Phase 1 감사 보고서: `docs/phase1-audit-2026-12-28.md`.

---

**업데이트: 2026-12-29 21:47 KST** · v1.4.0 보충(GitHub main 반영; Release v1.0.0·기존 DOI 유지; 공개 기록 v1.0.0: Version DOI 10.5281/zenodo.25708579; Concept DOI 10.5281/zenodo.25708578) · Gilboda (@gilboda1), Ph.D. · ORCID 0009-0007-7658-6561
