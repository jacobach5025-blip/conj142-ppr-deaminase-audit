# #142 *Hematodinium* PPR–deaminase 융합 GEMP01013975 — 독립 컴퓨테이션 프리프린트 패키지: 편집-A · 조성 동일 셔플 · 비편집-A 12-nt RNA vs apo_ZN, AF3 4조건 20모델 (template-free) (v1.0.0 공개 프리프린트; Zenodo Version DOI 10.5281/zenodo.25708579; Concept DOI 10.5281/zenodo.25708578) · v1.1.0 Major Revision GitHub main 반영 (2026-12-28 20:45 KST; Release v1.0.0·기존 DOI 유지)

[![DOI](https://img.shields.io/badge/DOI-10.5281%2Fzenodo.25708579-brightgreen.svg)](https://doi.org/10.5281/zenodo.25708579)
[![Concept DOI](https://img.shields.io/badge/Concept%20DOI-10.5281%2Fzenodo.25708578-blue.svg)](https://doi.org/10.5281/zenodo.25708578)
[![ORCID](https://img.shields.io/badge/ORCID-0009--0007--7658--6561-A6CE39.svg)](https://orcid.org/0009-0007-7658-6561)

**업데이트: 2026-12-28 20:45 KST** · **Version 1.1.0 — Major Revision GitHub main 반영 (Release v1.0.0·기존 DOI 유지; v1.1.0 Release·Zenodo 없음)** · **공개 기록: v1.0.0** · **Resource type: Preprint (computational; not peer reviewed; no wet-lab data)** · **v1.0.0 Version DOI: [10.5281/zenodo.25708579](https://doi.org/10.5281/zenodo.25708579)** · **Concept DOI: [10.5281/zenodo.25708578](https://doi.org/10.5281/zenodo.25708578)** (all versions)
**Author:** Gilboda (@gilboda1), Ph.D. · ORCID [0009-0007-7658-6561](https://orcid.org/0009-0007-7658-6561)
**Status:** 공개 기록 v1.0.0 — GitHub [jacobach5025-blip/conj142-ppr-deaminase-audit](https://github.com/jacobach5025-blip/conj142-ppr-deaminase-audit) · Release [`v1.0.0`](https://github.com/jacobach5025-blip/conj142-ppr-deaminase-audit/releases/tag/v1.0.0) (id 500478475) · Zenodo record [25708579](https://zenodo.org/records/25708579) (v1.0.0, Preprint) · **동반 방법론 프리프린트: [10.5281/zenodo.25705162](https://doi.org/10.5281/zenodo.25705162)**. **v1.1.0 Major Revision (2026-12-28 20:45 KST; GitHub main 반영 — Release v1.0.0·기존 DOI 10.5281/zenodo.25708579 무변경, v1.1.0 Release·Zenodo 없음):** 용어 교정(pLDDT 변화 → 예측 신뢰도 상승/하락, RNA 조건 차이 → 관찰된 RNA 조건 연관 변화, 교란 명시), `has_clash = 0.0` → 전역 충돌 임계치 이하 국소 중첩, 단일 seed(실질 n=1) 한계 최상단 명시, 촉매 Zn→RNA 거리 45.6–49.1 Å를 pLDDT 변화보다 앞선 핵심 기전 반증 포인트로 격상, C=0 대조 단일 RNA 한계 추가. 과학 수치 무변경; `MANUSCRIPT_KO.pdf` 국문 PDF는 v1.1.0 용어·본문으로 재빌드(전 페이지 `업데이트: 2026-12-28 20:45 KST`).
**Licence:** 문서·스크립트·그림·파생 데이터·입력 JSON CC BY 4.0 (`LICENSE`, `LICENSE-DATA`) · AF3 파생 지표는 AlphaFold Server Output Terms of Use (`terms_of_use.md`) — AF3 원시 출력(mmCIF·full-data·PAE 행렬·MSA)은 재배포하지 않음
**English manuscript:** [`MANUSCRIPT.md`](MANUSCRIPT.md) · **Korean PDF:** [`MANUSCRIPT_KO.pdf`](MANUSCRIPT_KO.pdf) (15쪽) · **Audit notice:** [`NOTICE.md`](NOTICE.md) · **기계판독 수치:** [`results/verified_numbers.json`](results/verified_numbers.json)

> **AlphaFold Server Output Terms of Use** apply to all AF3-derived numbers and figures (<https://alphafoldserver.com/output-terms>). No AF3 output coordinates (mmCIF), full-data JSON, PAE matrices or MSAs are redistributed.

---

## 1. 이 패키지는 무엇이고 무엇이 아닌가

**단일 seed 한계(우선 명시):** AF3 조건당 seed 1개(142001–142004), 5모델은 그 한 seed의 확산 표본 5개 — **실질 n=1/조건**이다. 조건 효과와 seed 효과는 분리되지 않으며, 이 문서의 5/5·25/25는 독립 검증 횟수가 아닌 **탐색적 기술 분리(exploratory descriptive separation)**다. 모든 pLDDT·PAE 값은 AF3 예측 신뢰도 지표이며 결합·촉매 측정값이 아니다.

**Claude Conjecture #142** (*A parasitic dinoflagellate may use the plant PPR code to select adenosines for mitochondrial RNA editing*, Version 1, 2026-12-17T16:20:24Z, <https://conjectures.claude.com/genome-gazing/142>, status conjecture/Open, section gene-editors, `content_sha256 97dfaa3d…0989a`)에 대한 **독립 컴퓨테이션 감사**다.

1. **Phase 1 — 공개 기록 재검증** (`docs/phase1-audit-2026-12-28.md`, 기계판독 스냅샷 `data/phase1/`): GEMP01 전사체(222,656 전사체; EukProt v3 EP00397) 6-frame 스캔에서 **융합 family 13개**(PF13041 ≥4 반복 + PF14424 ≥10 bits + H-x-E…C-x-x-C)를 회수. 대표 **GEMP01013975|+2는 576 aa**(내부 stop 0; PF13041 6반복, state-7 앵커 52/88/123/159/196/232; **PF14424 12.3 bits**, 534–569; Zn 모티프 **HAE524…CISC549**; 보수적 코드 판독 `5′-AUCU?C-3′`). GenBank DNA/mRNA 정렬(HE610721–HE610773)로 **A→G 15부위 + C→U 7부위** 독립 확인(cob 378, cox1 592, cox1 1048 포함; cox1 427은 DNA 커버 없음). AFDB 템플릿 순환성은 음성(A0A813FCG5 템플릿은 5A79·1ZU1뿐; TM-align **0.816/0.551**). 2026-12-28 공개 인덱스 검색에서 #142 선행 독립 감사 **0팀**(범위 한정; 우선권 주장 아님).
2. **Phase 2 — AF3 4조건 × 5모델 = 20모델, 전부 `useStructureTemplate: false`**:

| 키 | 조건 | seed | 입력 체인 → 출력 체인 (mmCIF 검증) | 토큰 |
| :-: | --- | ---: | --- | ---: |
| **E** | cob 367–378 편집-A RNA `AUCUUUAUUAUA` (C=1) + ZN | 142001 | 단백질 + RNA + ZN → **A=단백질(576 aa) · B=ZN(1원자) · C=RNA(12 nt)** (재배치) | 589 |
| **S** | 조성 동일 셔플 `UUUUAUUAUCAA` (A4/U7/C1) + ZN | 142002 | 단백질 + RNA + ZN → **A · B=ZN · C=RNA** (재배치) | 589 |
| **U** | cob 371–382 비편집-A RNA `UUAUUAUAUUAA` (A5/U7, C=0) + ZN | 142003 | 단백질 + RNA + ZN → **A · B=ZN · C=RNA** (재배치) | 589 |
| **A** | apo_ZN (RNA 없음) | 142004 | 단백질 + ZN → **A=단백질 · B=ZN** | 577 |

- **템플릿-프리 검증:** `useStructureTemplate: false` 4/4; 출력 폴더 4개 모두 `templates/` 없음; **20/20 mmCIF에서 `_ma_template` 행 0**.
- **체인 검증(모델별 assert):** A = 576-aa GEMP01013975(CA 서열 일치); B = ZN 원자 1개; C = 제출한 12-nt RNA(P 서열). **AF3 체인 재배치**(제출 순서 protein, RNA, ZN → 출력 A, B=ZN, C=RNA)를 RNA 모델 15/15에서 적발.
- **모든 지표는 원시 출력에서 코드로 재계산** → `results/verified_numbers.json` (20모델 행, 조건별 범위·평균, 6쌍 비교, apo 대비 Δ 분기, ZN 기하, 겹침 분석, 잔기 프로파일, 체인 검증, 입력 검사, Phase 1 스냅샷) + CSV 2종.

**주장하지 않는 것:** 염기 특이적 RNA 인식; **촉매 배치(활성부위 도달·촉매 미재현 — edit에서도 ZN→RNA 45.6–49.1 Å)**; PPR 코드의 독립 확증(cob 378 RNA는 1-mismatch 가설 표적); 원문 커스텀 통계(3/17·7/15·5/16)의 재현; `has_clash = 0.0`을 근거로 한 "겹침 없음"; 결합 강도·친화도; 습식 결합·탈아미노화·편집; 우선권. → `MANUSCRIPT.md` §4–5, `NOTICE.md` §4.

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
- **정직한 독해:** edit와 shuffle은 A4/U7/C1 조성을 공유하고 **셔플의 deaminase/ZN pLDDT가 오히려 더 높다**(edit 우세 교차쌍 0/25, 2/25). 조건당 한 seed(5 확산 표본 = 실질 n=1)이므로 **가설**이며 염기 특이적 효과와 분리되지 않는다.

### 2.3 RNA 계면 — PAE·RNA pLDDT는 edit 우세(탐색적 기술), 그러나 A–RNA ipTM은 미분리

| 지표 (5모델 범위) | **E** cob378edit | **S** cob378shuf | **U** cob382unedA |
| --- | ---: | ---: | ---: |
| chain-pair ipTM A–RNA | **0.74–0.80** (0.77) | 0.73–0.74 (0.73) | 0.66–0.75 (0.71) |
| PAE 최소 A→RNA (Å) | **3.0–3.8** | 4.3–4.6 | 3.3–5.3 |
| PAE 중앙값 A→RNA (Å) | **10.6–12.1** | 13.3–14.1 | 11.6–13.6 |
| PAE 최소 RNA→A (Å) | 3.0–4.3 | 3.4–4.6 | 2.9–5.1 |
| RNA pLDDT (all atoms) | **63.1–72.4** | 57.9–60.2 | 55.2–64.1 |
| 접촉 <4 Å / <2 Å / <1.5 Å | 283–398 / 4–18 / 0–6 | 277–443 / 3–12 / 0–4 | 406–569 / 3–23 / 0–8 |
| 접촉 잔기 <4 Å | 37–43 | 37–44 | 43–54 |
| 최소 단백질–RNA 거리 (Å) | 0.52–1.78 | 0.71–1.58 | 0.75–1.57 |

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
- **그림 3** `figures/fig3_zn_distance_and_clash_audit.png` — ZN→RNA 최인접 거리(착시 경고 포함) + `has_clash=0.0` vs 재계산 최소 중원자 거리(2.0 Å 기준선) + 겹침 쌍 수 + pLDDT–거리 산점도.

---

## 3. 정직한 자기반증·한계 (핵심)

1. **촉매 배치 미재현 — 활성부위 도달 아님(1순위 기전 반증)** — edit에서도 ZN→RNA **45.6–49.1 Å**(shuffle 32.2–39.7 Å); unedA 5.8–13.6 Å는 예측 신뢰도 저하(pLDDT 41.6–45.3)에 따른 착시.
2. **관찰된 RNA 조건 연관 변화 vs 단일 seed** — +14.4/+15.8 vs −21.4는 조건당 한 seed(5 확산 표본 = 실질 n=1 의사반복)의 가설; edit·shuffle(A4/U7/C1)과 unedited(A5/U7, C=0)는 **조성·순서/문맥·seed가 동시에 달라 C 유무 인과 분리 불가**, C=0 대조는 독립 RNA **1종**뿐; edit vs shuffle A–RNA ipTM 미분리(0.74에서 겹침), deaminase/ZN pLDDT는 셔플 우세.
3. **`has_clash = 0.0` vs <2.0 Å** — RNA 15/15 모델에서 전역 충돌 임계치 이하 국소 중첩(151쌍, 40쌍 <1.5 Å, 최소 0.52 Å) 정량 보고; 플래그는 대규모 충돌 전용.
4. **저자 커스텀 점수화 미공개** — 원문 3/17·7/15·5/16 및 8부위 SRA read 수(57% vs 0.3%) 미재현.
5. **`cob 378` RNA는 1-mismatch 가설 표적** — 보수적 코드 판독과 판독 가능 5위치 중 4일치(372 C↔U); 3-nt 간격·6반복은 12-nt RNA로 해상 불가.
6. 그 밖에: 습식 실험 없음; 조건당 한 seed; 4조건만; 우선권 아님; AF3 원시 출력 미재배포; **공개 기록 v1.0.0 — GitHub Release v1.0.0 (id 500478475) · Zenodo v1.0.0 Version DOI 10.5281/zenodo.25708579 (Concept DOI 10.5281/zenodo.25708578; Zenodo record 25708579)**; v1.1.0 Major Revision은 GitHub main에 반영(Release v1.0.0·기존 DOI 유지; v1.1.0 Release·Zenodo 없음).

---

## 4. 파일 목록

| 경로 | 내용 |
| --- | --- |
| `MANUSCRIPT.md` | 영문 원고 (Abstract·1–7장·부록 A–C, 표 12개) |
| `MANUSCRIPT_KO.pdf` | 국문 완결 PDF (15쪽; 표지·문서정보표·버전 이력·헤더/푸터에 `업데이트: 2026-12-28 20:45 KST`; v1.1.0 재빌드) |
| `NOTICE.md`, `CITATION.cff`, `LICENSE`, `LICENSE-DATA`, `terms_of_use.md` | 감사 고지, 인용, 라이선스, AF3 약관 |
| `results/verified_numbers.json` | 단일 파생 수치 파일 (20모델 행·범위·평균·비교·Δ 분기·ZN 기하·겹침·잔기 프로파일·Phase 1 스냅샷) |
| `results/af3_20model_table.csv`, `results/per_residue_plddt_min_dist.csv` | 재현 CSV |
| `figures/fig1…fig3.{png,pdf}` | 300 dpi 그림 3장 (PNG + PDF) |
| `inputs/` | AF3 작업 요청 JSON 4종, `FUSION_142_GEMP01013975_verified.fasta`, `AF3_142_sequence_metadata.json`, `README_inputs.md` |
| `docs/phase1-audit-2026-12-28.md` | Phase 1 감사 보고서 |
| `data/phase1/` | Phase 1 기계판독 스냅샷 6종 (fusion_family_summary_13, template_circularity, af3_input_validation, novelty_audit_2026-12-28, mt_edits_genbank, pf14424_hits) |
| `scripts/` | 재현 스크립트 7종 + `README.md` |

---

## 5. 재현 방법

```bash
cd publish/conj142-ppr-deaminase-audit
python3 scripts/01_analyze_af3_20models.py --af3-root ../../research/conjecture-142
python3 scripts/02_make_fig1_domain_ppr.py
python3 scripts/03_make_fig2_rna_interface.py
python3 scripts/04_make_fig3_zn_clash.py
CONJ142_UPDATE_TS="2026-12-28 20:45 KST" python3 scripts/05_build_ko_pdf.py
CONJ142_UPDATE_TS="2026-12-28 20:45 KST" python3 scripts/07_write_manuscript_md.py
python3 scripts/06_verify_package.py
```

- `01_analyze_af3_20models.py`는 `research/conjecture-142/af3_*` 원시 출력 4개 폴더(`summary_confidences_*.json`, `full_data_*.json`, `model_*.cif`, `job_request.json`)를 직접 파싱·검증한다(템플릿 `_ma_template` 0 확인, 체인 서열·토큰·원자 수 assert, 요약↔PAE 재계산 교차 확인).
- 스크립트·수치·문서의 `업데이트` 시각은 `CONJ142_UPDATE_TS` 환경변수(기본 `2026-12-28 20:45 KST`)로 일괄 지정한다.

---

## 6. 검증·QA

`scripts/06_verify_package.py`가 패키지 무결성을 검사한다: 필수 파일, 그림 3장(300 dpi PNG + PDF), `results/verified_numbers.json` 내부 일관성(20모델·4조건·`_ma_template` 0·`templates/` 0·체인 재배치 3조건·`has_clash` 20/20·RNA 15/15 <2.0 Å·151쌍·40쌍), PDF 페이지·스탬프·여백·글리프·금지 문자열, 텍스트 파일의 금지 문자열(학위 오기·과장 표현 0건)·시크릿 패턴 0건, git 상태(단일 커밋, 작업 트리 clean).

---

## 7. 인용·참고

- **동반 방법론 프리프린트 (같은 저자):** Gilboda (@gilboda1), Ph.D. — *Independent Computational Auditing of AI-Generated Biological Conjectures: A 13-Preprint Protocol, Failure-Mode Taxonomy, and Corpus*, v1.0.0, 2026-12-28, DOI [10.5281/zenodo.25705162](https://doi.org/10.5281/zenodo.25705162).
- Claude Conjecture #142: <https://conjectures.claude.com/genome-gazing/142> (Version 1, 2026-12-17T16:20:24Z).
- Phase 1 감사 보고서: `docs/phase1-audit-2026-12-28.md`.

---

**업데이트: 2026-12-28 20:45 KST** · v1.1.0 GitHub main 반영(Release v1.0.0·기존 DOI 유지; 공개 기록 v1.0.0: Version DOI 10.5281/zenodo.25708579; Concept DOI 10.5281/zenodo.25708578) · Gilboda (@gilboda1), Ph.D. · ORCID 0009-0007-7658-6561
