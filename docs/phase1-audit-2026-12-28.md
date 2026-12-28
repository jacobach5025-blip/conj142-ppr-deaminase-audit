# 🧬 Claude Conjecture #142 — Hematodinium PPR–deaminase 융합 · 1단계 정밀 해부 · AF3 입력 준비

> **v1.2.0 교정 주기 (2026-12-28 23:20 KST):** 이 Phase 1 보고서(원본 14:30 KST)는 v1.2.0 패키지에 실을 때 독립 감사(2026-12-28 21:59 KST)에서 지적된 ① 610 aa 형제 판독열을 576 aa에 적용한 2 nt 밀림 및 1-mismatch 주장 철회, ② 편집 부위 감사(A→G 15 유지·cox1 C→U 4 후보·cob 523/588 제외 권고·cox3 670 보류·cob 378 HE610756·HE610757 이중 확인), ③ PF14424 44 domain 중 E≤1e-3 29/44, ④ 대표 선정 문구(최단 576 aa 아님 — 548 aa GEMP01026414|+2 존재)를 아래 본문에 반영했다. 원본 타임스탬프(14:30 KST)는 최초 작성 기록으로 보존한다.
>
> **업데이트: 2026-12-28 23:20 KST** (원본 2026-12-28 14:30 KST)
> 작성: 길보다 1인 연구실 배경 조사 (Phase 1 — 로컬 전용. 브라우저·외부 push·DOI 발행·메일·AF3 제출 없음; 공개 API/데이터 읽기만)
> 원문: https://conjectures.claude.com/genome-gazing/142 — *"A parasitic dinoflagellate may use the plant PPR code to select adenosines for mitochondrial RNA editing"* (Version 1, released **2026-12-17T16:20:24Z**, **status = conjecture / Open**, section `gene-editors`, `content_sha256 97dfaa3d…0989a`)
> 태그: `[원문확인]` 원문·페이지 JSON 직접 확인 · `[API실측]` 공개 API 직접 호출 · `[계산]` 이 보고서 스크립트 재현 · `[미확인]` 확인 못 함

---

## 0. 한 줄 결론

**서열 확보 성공. EukProt v3 EP00397(= GEMP01 TSA, 222,656 전사체) 6-frame 전수 스캔에서 PF14424 deaminase + PPR 배열(PF13041 ≥4) + H-x-E·C-x-x-C 징크 모티프를 함께 가진 융합 family **13개**를 직접 회수했다. 대표는 `GEMP01013975|+2` (576 aa, PF13041 6 repeat, PF14424 12.3 bits, HAE524…CISC549). 원문 수치(편집 수, 3-nt spacing, AFDB pLDDT 74·TM 0.81/0.55, cox1 592·1048 A→G)는 GenBank DNA 단편으로 재확인했다. 다만 원문의 '3/17 fusion match' 같은 개별 표적 순위는 저자 커스텀 프로그램이 비공개여서 완전 재현하지 못했고, 우리 HMM 열 기반 판독은 후보 가족 다수가 비정규 코드쌍을 내는 한계가 있다. AF3 예상 결정력 **3.5/5** — 원문이 ESMFold2로 같은 fused+Zn+RNA 모델링을 했다고 방법에만 적고 수치를 전혀 보고하지 않아 독립 확인 가치는 있으나, 표적 RNA가 576 aa 판독 일치가 확인되지 않은 가설 RNA(610 aa 형제 판독열을 576 aa에 적용한 2 nt 밀림; v1.2.0에서 1-mismatch 주장 철회)라는 점이 결정력을 깎는다. AF3 입력 v3 JSON 4종(589/589/589/577 토큰, seed 142001–142004)을 `inputs/`에 검증해 준비했다(미제출).**

- ① **원문 v1 재확인**: `page.json` 직접 다운로드 → `version 1`, `status conjecture`, `released_at 2026-12-17T16:20:24Z`, `content_sha256 97dfaa3d…0989a`. `site-index.json`의 142 항목도 `current_version 1 · first_released_at 2026-12-17T16:20:24Z · section gene-editors · status conjecture`. 관련 난제 `related: [174, 93, 84, 148]`. `[원문확인]`
- ② **선행 감사 0팀 재확인 (2026-12-28 14:26 KST)**: Zenodo·DataCite·GitHub(repo/issues)·Europe PMC·Crossref 라이브 검색에서 #142 전담 감사 0. Zenodo의 유일한 "Claude Conjectures" 계열 감사 기록(25456726, 12-20)은 genetic-codes 모음 46건(번역·DNA 수식)만 다루며 genome-gazing #142는 없음. OpenAlex는 오늘 무료 예산 소진(HTTP 429)으로 재질의 불가(12-27 스카우트 0). `[API실측]`
- ③ **융합 family 회수(직접 계산)**: GEMP01 6-frame 번역(≥600 nt, 121,534 전사체, 4.23억 잔기)에서 PF14424 히트 44 domain → PPR HMM 4종(PF01535/13041/12854/13812) 스캔 351 frame → ORF 복원 + HxE…CxxC 쌍 → 융합형 54 frame → 90% 동일성 군집 **28 family** 중 **PPR 배열 + PF14424 + 징크 모티프 = 13 family** (원문 "12–17 fusion families"와 같은 범위). 대표 family 표 §3.2. `[계산]`
- ④ **대표 융합**: `GEMP01013975|+2` 576 aa(내부 stop 없음) · PF13041 6 domain · PF14424 12.3 · **HAE524…CISC549** · 코드 판독 SN·ND·NT·ND·(~)·NT → **5′-AUCU?C-3′**. 형제 `GEMP01010681|+2`(610 aa, 258번 내부 stop)와 576/610 동일(34 aa 결손판). ⚠️ v1.2.0: 8열 판독열 `AUCU?C??`는 **610 aa 형제**의 state-37 판독이며, 576 aa에 적용하면 RNA 창이 2 nt 밀린다(576 aa 판독열 `AUCU?C`; 동일 간격 `CUUUAU` 2/5 — 1-mismatch 주장 철회). §3.3. `[계산]`
- ⑤ **mt 편집 재확인 (v1.2.0 감사 갱신)**: HE610721(cox1 1,440 nt)·HE610722(cob 1,073)·HE610723(cox3 770) cDNA vs HE610740–765 DNA 단편 국소정렬 → **A→G 15부위 유지**(cox1 574·592·754·805·1048·1227·1303; cob 283·301·378·442·565·715·832·957). **cob 378은 HE610756·HE610757 두 단편에서 DNA A가 독립 확인**되어 근거 강화(HE610757 pos 261; HE610756 pos 280); cox1 592 = HE610742, cox1 1048 = HE610744/HE610757. **cox1 C→U 4부위 후보 유지**(476·720·1229·1304; Jackson et al. 2012는 C→U 총 4개로 집계하지만 전체 좌표가 공개되지 않아 동일성은 단정 불가). **cob 523·588은 제외 권고**(HE610744·HE610763의 289 nt 갭 정렬 산물; 다른 단편 HE610757은 두 위치 무갭 31/31 일치), **cox3 670은 판정 보류**(HE610746 짧은 정렬 score 591). **cox1 427은 mRNA G이나 HE610740–765 DNA 단편 중 이 창을 덮는 조각이 없어 GenBank만으로는 미확인**(원문은 SRA reads 기반). §5. `[계산]`
- ⑥ **템플릿 순환성**: AFDB `A0A813FCG5`(Polarella, 593 aa) 62–262 평균 pLDDT **73.73**(원문 74), AFDB 템플릿은 **5A79(Barley stripe mosaic virus cryo-EM)·1ZU1(Xenopus zinc finger)** 뿐 → deaminase fold는 템플릿 유래 아님. `A0A1Q4R5D6`(131 aa, pLDDT 90.62, 원문 91)는 APOBEC3G 구조(3V4K·6P40·6K3K·6P3X) 템플릿. TM-align(62–262 vs A0A1Q4R5D6): **TM 0.816(참조 정규화)/0.551(domain 정규화), 125 정렬, RMSD 2.61 Å** — 원문 Fig 5 "0.81 / 0.55, 124 aligned"와 일치. §6. `[계산]`
- ⑦ **AF3 입력 4종 준비(미제출)**: `inputs/af3_142_G13975_cob378edit_ZN.json`(① 융합+편집A 표적 RNA 12 nt+ZN, 589 tok, seed 142001) · `…_cob378shuf_ZN.json`(② 조성 동일 셔플, 589, 142002) · `…_cob382unedA_ZN.json`(③ unedited A 대조, 589, 142003) · `…_apo_ZN.json`(④ apo, 577, 142004). 이름·버전·`useStructureTemplate:false`·서열 일치·토큰 검증 완료. §7. `[계산]`

---

## 1. 원문 핵심 주장 분해 및 수치 재확인

### 1.1 원문 구성 `[원문확인]`

- 블록: sig / sum / fig / **ev-code** / **ev-map** / **ev-relatives** / **ev-fold** / questions(2개) / refs(18편) / data 7블록.
- 그림 파일 6개(`figure.svg`, `figures/ev-code-chart.svg`·`ev-map-chart.svg`·`ev-relatives-chart.svg`·`ev-fold-structure.svg`, `share.png`) 직접 내려받아 라벨 확인 — **개별 fusion의 디코딩 서열이나 부위 목록은 그림에 없다**(집계 수치만).
- 데이터 링크: EukProt v3 **EP00397**(Hematodinium sp. SG-2012; GEMP01), SRA RNA/DNA reads(문화주 SRR3405005–7, 감염 Tanner crab SRR11548647 등), H. perezi reads, 갑각류 기생충 reads, **GenBank HE610721–HE610773**, **AFDB A0A813FCG5**(Polarella), **AF-A0A1Q4R5D6**.

### 1.2 주장 → 근거 → 이번 실측

| # | 원문 주장 (v1) | 이번 실측 (2026-12-28) | 판정 |
| --- | --- | --- | --- |
| 1 | EukProt v3 **EP00397**(GEMP01)에서 방법별 **fusion 12–17 family**, unfused PPR 45–65 family; Pfam 37 프로파일 PF01535/13041/12854/13812 | EP00397 원자료 = GEMP01 TSA(222,656 seq, 246.5 Mb) 확보. 6-frame 전수 스캔 → PPR+PF14424+징크 모티프 **13 family**(3.2). 45–65 unfused family 수는 미검증 | 부분확인 `[계산]` |
| 2 | cox1·cob·cox3의 ~1,100 아데노신 중 편집 **A→G 23 + C→U 2 (≥25)** | GenBank DNA 단편으로 **A→G 15부위 + cox1 C→U 4부위 후보**를 독립 확인(v1.2.0 감사: cob 523·588 제외 권고, cox3 670 보류; 조각이 부분적; 427 등 DNA 미커버 부위 있음). 원문은 SRA reads 기반 | 부분확인 `[계산]` |
| 3 | 식물 PPR 코드 표적은 편집 A의 **3 nt 앞에서 끝남**; 23 edited A가 spacing 3에서 최적(P~0.001) | 편집 A 바로 3 nt 앞 12-mer는 §5.3 표와 같음. 우리 코드 판독으로는 그룹 수준 spacing-3 우세를 재현하지 못함(§4.3) | 원문 확인 / 우리 재현 실패 `[계산]` |
| 4 | 세 프로그램 match: **3/17** (기대 0.56), **7/15** (기대 1.0–1.5, 문맥보존 대조 5.0), **5/16** (기대 0.37); **cox1 427·592·1048** 반복 | 커스텀 프로그램 비공개 → 수치 자체 재현 불가. cox1 592·1048은 편집(A→G) 직접 확인, 427은 mRNA G(편집)이나 DNA 커버 없음. 592·1048의 3-nt 앞 창과 우리 디코딩 표적의 일치는 뚜렷하지 않음(§4.3) | `[미확인]` |
| 5 | 8 fusion-matched 부위: RNA reads G **57%**(81,489/142,118), DNA 0.3%(10 vs 3,202); Hematodinium sp. 단독 56%(70,352/124,899), DNA 9/1,259(0.7%); 대조 32 A ≤0.4%; H. perezi cox3 125 G 0/180 | **미재현**(SRA reads 다운로드·정렬 미수행, 범위 밖). 원문 수치 그대로 기록만 | `[미확인]` |
| 6 | 정렬한 fusion **16개 전부**가 deaminase 징크 모티프 **H-x-E · C-x-x-C** 보존 | 우리 13 family 전부 H?E…C??C 쌍 존재(HAE…CISC 8 · HSE…CISC 1 · HAE…CVSC 2 · HSE…CVSC 1 · HAE…CVGC 1, §3.2). 대표 GEMP01013975 = **HAE524…CISC549** | ✅ 확인(부분집합) `[계산]` |
| 7 | Polarella **A0A813FCG5** 62–262 평균 pLDDT **74**; bacterial **A0A1Q4R5D6** pLDDT 91; 124잔기 정렬; TM **0.81**(참조 길이 정규화)·**0.55**(201-잔기 domain 정규화) | pLDDT **73.73**(201 잔기) / 90.62; TM-align **0.816 / 0.551**, 정렬 125잔기(동일 114), RMSD 2.61 Å — 일치 | ✅ 확인 `[계산]` |
| 8 | 16 fusion 서열을 PF14424 profile로 탐색; Pfam DYW profile은 1,593 서열 중 0; 한 family(Polarella) AF 모델이 세균 toxin-type deaminase와 유사 | PF14424 HMM(InterPro/Pfam, PF14424.14, GA 29.6)로 GEMP01 6-frame에서 44 domain(GA 초과 9) 확인. DYW(PF14436/PF14565) 미시험. AFDB 모델로 세균 상동성 재현(⑥) | ✅ 부분 확인 `[계산]` |
| 9 | 한계(원문 자체): fusion이 unfused PPR보다 잘 맞지 않음; 예측 8부위 중 7부위가 unedited; 코드 표적이 codon context와 중첩; A→G가 by construction; 효소활성·결합 미검증; partner ADAR-like 가능 | 원문 한계 그대로 인용 | 원문 한계 |

---

## 2. 선행 감사(Novelty ledger) — **0팀 재확인** (2026-12-28 14:26 KST)

| 소스 | 검색 | #142 관련 | 판정 |
| --- | --- | --- | --- |
| **Zenodo** | API `q=Claude Conjectures`(상위 25), `Hematodinium PPR deaminase`(947), `Hematodinium RNA editing`(36,695), `genome-gazing 142`(73,662), `hematodinium pentatricopeptide`(33) — 총계는 OR 검색 | 상위 히트 중 유일한 감사류는 **10.5281/zenodo.25456726** *"Independent Primary-Data Audit of 46 'Claude Conjectures'"*(12-20) — **genetic-codes 44건 + C26·C25만**, genome-gazing #142 없음. Hematodinium 검색 상위는 전부 갑각류 유병률·ADA·RIRS 등 무관 | **0** `[API실측]` |
| **DataCite** | `Hematodinium PPR deaminase` 0 · `Hematodinium RNA editing` 0 · `genome-gazing conjecture 142` 0 · `Hematodinium pentatricopeptide` 0 · `Claude Conjectures 142` 8(무관: GAA/AAA codon audit·Davenport Lean4 등) | #142 감사 0 | **0** `[API실측]` |
| **GitHub** | repo: `claude conjecture 142` 0 · `conjecture-142 hematodinium` 0 · `hematodinium PPR deaminase` 0 · `hematodinium RNA editing PPR` 0 · `claude-conjectures hematodinium` 0 · `genome-gazing 142` 0. issues: `hematodinium PPR deaminase` 0 (단 `claude conjecture 142`는 80만+ 노이즈 PR/issue 번호 142) | 관련 repo·issue 0 | **0** `[API실측]` |
| **Europe PMC** | `"Claude Conjectures"` 1건 = 리뷰 *From 270 Claude Conjectures to Eight Questions for Cancer Genetics*(2026, preprint, 감사 아님) · `"Claude Conjecture"` 0 · `"Hematodinium" AND PPR AND deaminase` 3(일반 리뷰: RNA-Binding Proteins in Dinoflagellates 2026 등) · `Hematodinium pentatricopeptide` 5(전부 일반 리뷰/유전체) | #142 전담 감사 0 | **0** `[API실측]` |
| **Crossref** | `Hematodinium PPR deaminase fusion` 상위 전부 CABI 종 프로필 등 무관 · `Hematodinium RNA editing PPR code` 상위 식물 PPR 리뷰 · `Claude Conjectures 142` 상위는 cancer-genetics 리뷰 프리프린트 | #142 감사 0 | **0** `[API실측]` |
| **OpenAlex** | 3쿼리 모두 **HTTP 429** ("free daily budget shared by IP used up; resets 12:13 UTC") | 오늘 질의 불가. 12-27 스카우트 스냅샷 0 | `[미확인]`(429) |
| **허브 캐시** | 12-27 스카우트(wave4)에서 DataCite 30쿼리·GitHub 123 repo·Europe PMC·Crossref·OpenAlex·허브 15 README 0 | 0 | 0 (스카우트) `[로그확인]` |

**결론: 공개 인덱스 기준 #142 선행 감사 0팀 유지.** (원자료: `results/novelty_audit_2026-12-28.json`, `data/zenodo_46_conjectures.json`)

---

## 3. 공개 서열 확보 — EP00397 / GEMP01

### 3.1 원자료 확보

| 자산 | 확보 방법 (2026-12-28) | 크기·검증 |
| --- | --- | --- |
| EukProt v3 메타(`EukProt_included_data_sets.v03.txt`) | Figshare `12417881.v3` 파일 34436246 | EP00397 행: `Hematodinium_sp_SG-2012`, Data_Source `GEMP01000000`, DOI 10.1073/pnas.1423400112, Actions `translate mRNA`, type transcriptome |
| **GEMP01 TSA** | ENA `https://www.ebi.ac.uk/ena/browser/api/fasta/GEMP01000001?download=true` (79.7 MB gz) → `data/GEMP01.1.fsa_nt.gz` | **222,656 seq / 246,463,055 nt**; NCBI TSA master `GEMP00000000.1` (GEMP01000001–GEMP01222656, PRJNA317731, SRR3405005–7)와 동일 규모. EukProt 메타의 FTP `ftp://ftp.ncbi.nlm.nih.gov/sra/wgs_aux/GE/MP/GEMP01/GEMP01.1.fsa_nt.gz`는 2026-12-28 HTTP 404 |
| mt 서열 | NCBI `efetch` `HE610721`–`HE610773` (`data/HE610721-HE610773.gb`, 53 record) | cox1 mRNA 1,440 nt · cob 1,073 · cox3 770 + partial mRNA 8건 + DNA 단편 26건 + rRNA partial 16건 |
| Pfam HMM | InterPro API `…/entry/pfam/PF14424/?annotation=hmm` (+ #145 캐시 PF01535/13041/12854/13812) | PF14424.14 LENG 133 GA 29.6 |
| AFDB 모델 | API + `AF-*-F1-model_v6.cif` (UA 필요) | A0A813FCG5 593 aa / A0A1Q4R5D6 131 aa |

### 3.2 융합 family 회수 파이프라인 `[계산]`

1. **PF14424 6-frame 전수 스캔** (`scripts/01_scan_fusions.py`): 전사체 ≥600 nt **121,534**개 → 6-frame **423,143,794 aa** → PF14424 히트 **44 domain**(저장 evalue 기준 **E≤1e-3 29/44**, 최대 E 0.020), domain score 29.6 초과 9, domain score ≥17 28.
2. **PPR 전수 스캔 + ORF 복원** (`scripts/02`–`05`): PF13041/PF01535/PF12854/PF13812로 351 frame 후보; 같은 frame에서 stop 경계 ORF 복원; `H.E` … `C..C` (간격 ≤140) 쌍 검사.
3. **융합형 54 frame → 90% 동일성 군집(전역정렬) 28 family** (`scripts/06_cluster_families.py`). 이 중 **PPR 배열(PF13041 ≥4) + PF14424 ≥10 bits + 징크 모티프 = 13 family**:

| # | 대표 frame (전사체) | ORF aa | PF13041 repeat | PF14424 dom score | 징크 모티프 (위치) | 코드 판독(state7→state37) | 내부 stop |
| ---: | --- | ---: | ---: | ---: | --- | --- | --- |
| 1 | `GEMP01002386\|+2` (members 6) | 963 | 7 | 12.3 | HAE907 … CISC934 | ND·CD·GN·ND·SN·SN → `U??UAA` | – |
| 2 | `GEMP01007323\|+0` | 875 | 7 | 12.3 | HAE821 … CISC846 | TD·ND·NT·ND·SN·SD·ND → `GUCUAGU` | – |
| 3 | `GEMP01006269\|+0` (2) | 858 | 8 | 11.9 | HAE806 … CISC831 | `?C?UAUCU?C??` (12 repeat) | 506 |
| 4 | `GEMP01017444\|+0` (2) | 811 | 10 | 14.8 | HAE758 … CVSC784 | ND·TD·SN·SN·ND·ND → `UGAAUU` | – |
| 5 | `GEMP01018700\|-0` | 777 | 10 | 14.1 | HSE725 … CVSC750 | `?AAUUAG` | – |
| 6 | `GEMP01006126\|+0` (2) | 764 | 7 | 12.7 | HAE708 … CISC735 | `???UAA` | – |
| 7 | `GEMP01017577\|+0` | 763 | 9 | 14.7 | HAE709 … CISC734 | `?GUACCA` | – |
| 8 | `GEMP01020951\|+0` | 758 | 8 | 13.0 | HAE706 … CVSC731 | `?CU??UA` | – |
| 9 | `GEMP01017435\|+2` | 671 | 6 | **31.2** | HSE582 … CISC610 | U??CUC | – |
| 10 | `GEMP01019144\|+2` | 659 | 5 | 17.1 | HAE605 … CISC630 | `A?A?U` | 7 stops |
| 11 | `GEMP01029709\|+0` | 648 | 8 | **34.9** | HAE588 … CVGC618 | `???CU?A` | – |
| 12 | `GEMP01010681\|+2` (5; 576 aa 판 포함) | 610 / 576 | 6 | 12.2 | HAE558 … CISC583 | `AUCU?C??` (state37 8열, 610 판) / `AUCU?C` (576 판) | 258 (610 판만) |
| 13 | `GEMP01026414\|+2` (2) | 548 | 5 | 17.3 | HAE494 … CISC519 | `?A?A?U` | – |

> 13 family 중 10개 대표 ORF는 내부 stop 없음. 3개(GEMP01006269·GEMP01019144·GEMP01010681 610-aa 판)는 전사체 조립 오류/위유전자 가능성 — 대표에서 제외하거나 stop 없는 판(576 aa) 사용.
> PF14424 점수 상위 4개(42.0·41.6·40.6·40.5: GEMP01053620·42096·10559·09634)는 PPR 배열이 없어 **deaminase-only** 후보(징크 쌍 없음)로 분리.
> unfused PPR 후보(351 frame)는 family 군집을 하지 않아 원문 "45–65 unfused family"는 미검증.

### 3.3 대표 융합 `GEMP01013975|+2` (AF3 입력용)

| 항목 | 값 | 근거 |
| --- | --- | --- |
| 전사체 | `GEMP01013975.1` (GEMP01 TSA, + strand frame 2) | `data/GEMP01.1.fsa_nt.gz` 6-frame ORF |
| ORF | **576 aa**, 내부 stop 0, 전사체 3,040 nt의 **114–1,841 nt**(+ frame, 5′-codon AAC, stop TAA), sha256 `ba4321834674…1069e` | `inputs/FUSION_142_GEMP01013975_verified.fasta` |
| PPR 배열 | PF13041 **6 domain** (state7 위치 52·88·123·159·196·232, ≈35–37잔기 간격) | pyhmmer, PF13041 HMM |
| deaminase | PF14424 dom 12.3 bits | PF14424 HMM |
| Zn 모티프 | **HAE 524 … CISC 549** (25 aa) | 직접 판독 |
| 코드 쌍 | 52 S / 83 N → SN(A); 88 N / 118 D → ND(U); 123 N / 154 T → NT(C); 159 N / 191 D → ND(U); 196 D / (짝 불명); 232 N / 262 T → NT(C) → **5′-AUCU?C-3′** | PF13041 state7/state37 열 |
| 형제 | `GEMP01010681|+2` 610 aa와 576/610 동일(34 aa 결손판), 258 내부 stop 이 있는 610 판 대신 576 판 사용 | Bio.Align 전역 |
| cob 378 정합 | cob 367–374 8-mer `ATCTTTAT` ↔ `AUCU?C??` : A✓U✓C✓U✓, pos6 C↔U(1 mm), ?×2→**4/5 판독 위치 일치** ⚠️ v1.2.0 철회: 이 4/5는 610 aa 형제 판독열 기준; 576 aa 동일 간격은 `CUUUAU` **2/5** | `results/fusion_motif_analysis.json` 계열 계산 |

---

## 4. PPR 코드 판독 — 방법과 한계

### 4.1 사용한 좌표계

- #145 감사에서 4M59 PPR10–RNA 접촉 잔기로 보정한 **PF13041 HMM state7 ↔ 'position 5'(Yan 2019) / 'position 6'(Barkan 2012), state37 ↔ 1′('position 35')** 열을 그대로 사용.
- 아미노산 쌍 → 염기 표(Barkan 2012 / Yan 2019 검증 7조합): **ND→U, NN/NS→C, NT→C, TN/SN→A, TD/SD→G**.
- Align 좌표는 pyhmmer DomainAlignment에서 match column별 target 위치를 직접 매핑(삭제 시 target 위치 비증가). #145 단백질 A0A7G9Z1B8로 방법 재현 확인(state37 위치 289·321·…·609, 쌍 ND·NN·ND·ND·TN·SN·TN·SN·TN·ND·NN → `UCUUAAAAAUC`).

### 4.2 결과

- 13 family 대표의 판독은 표 §3.2. 정규 쌍만 염기(?) 아닌 `?` 표기.
- **비정규 쌍이 많다** (CD, GN, AD, HT, DS, RD, VD …). 이는 (i) Hematodinium PPR repeat이 식물 consensus와 상당히 발산(예: `VNTVLAGCEKAKEW…`)해서 HMM 정렬 경계가 흔들리고, (ii) Yan 2019 확장 코드(Yan 2019 Table: TS/TT/AN/CN/TG→A, AD/CD/GD→G, NG/NV→C 등)를 쓰면 일부는 염기가 배정되지만, 우리는 **검증된 7조합만** 배정하는 보수적 규칙을 택했기 때문.

### 4.3 3-nt spacing 정합 — 부분 일치, 그룹 우세 미재현

- GenBank DNA 단편으로 확인한 고신뢰 편집 A 15부위(§5.2)에 대해, 13 family 디코딩 표적을 0–10 nt spacing으로 스캔 → **spacing 3에서 유의한 그룹 우세를 재현하지 못함**(패턴에 `?`가 많아 우연 일치가 많고, 완전 일치·0 mm 사례도 spacing 3에 국한되지 않음).
- 개별 최고 일치: `GEMP01010681`(family 12, 610 aa) `AUCU?C??` ↔ **cob 378** 상류 8-mer `ATCTTTAT` (spacing 3) **4/5 일치·1 mismatch** (⚠️ v1.2.0: 610 aa 형제 판독열 기준; 576 aa AF3 입력 단백질에 적용하면 2 nt 밀려 `CUUUAU` 2/5 — 576 aa 1-mismatch 주장 철회); `GEMP01017435` `U??CUC` ↔ cob 283 (3/4); `GEMP01020951` ↔ cob 283·cox1 574; `GEMP01017444` `UGAAUU` ↔ cob 301·cox1 1303 (4/6). **원문이 이름을 든 cob 378과의 부분 일치는 610 aa 형제 기준이며, cob 378은 원문에서 이미 *H. perezi* 융합 1위·*Hematodinium* sp. 상동체 2위 후보였다.**
- 원문의 반복 3부위 cox1 427·592·1048의 3-nt 앞 창(§5.3)은 우리 디코딩 표적 어느 것과도 강한 일치를 보이지 않았다.
- **판단**: 원문의 "3/17, 7/15, 5/16 fusion match"의 재현은 저자 커스텀 프로그램(반복 경계·점수화·null 분포 규정) 없이는 불가능하다. 본 보고서는 **방법·서열·모티프까지는 재현, 순위 통계는 미재현**으로 한계를 명시한다.

---

## 5. mt 편집 부위 재확인 (HE610721–HE610773)

### 5.1 방법 `[계산]`

- `scripts/07_mt_edits_vs_genbank_dna.py`: cDNA(HE610721 cox1, HE610722 cob, HE610723 cox3) vs DNA 단편(HE610740–765, 양가닥)의 Bio.Align 국소정렬(score 3/-6, gap -10/-1) → 차이 수집.
- 신뢰 기준: alignment score ≥ 500 (≈100+ nt 연속, mismatch 0–3)만 채택; score 30–41의 짧은 정렬은 노이즈로 제외.

### 5.2 고신뢰 차이 목록

**A→G (mRNA G, DNA A) — 15부위**

| 유전자 | 위치 (mRNA 1-based) | DNA 근거 |
| --- | --- | --- |
| cox1 | **574, 592, 754, 805** | HE610742(+) |
| cox1 | **1048, 1227, 1303** | HE610744(+) / 1048은 HE610757(+)도 동일 |
| cob | **283, 715, 832, 957** | HE610744(+) |
| cob | 301 | HE610756(+) |
| cob | **378, 442, 565** | HE610757(+) — 378은 HE610756(+) pos 280에서도 DNA A 확인(이중 확인) |
| cox3 | – (고신뢰 0) | (score 591 정렬에서 C→U 670만) |

- **원문이 반복 언급한 cox1 592·1048 = 직접 확인.** cox1 427은 HE610721 mRNA에서 G이지만(편집형), HE610740–765 DNA 단편 중 이 구간(≈400–460)을 덮는 조각이 없어 **GenBank만으로는 미확인**(원문은 SRA reads로 호출).
- **cob 378** (원문이 "H. perezi fusion이 1위, Hematodinium sp. 정교체가 2위"로 지목)은 A→G 확인 — **HE610757 pos 261과 HE610756 pos 280 두 단편에서 DNA A가 독립 확인**되어 근거가 보강됐다(v1.2.0).
- **v1.2.0 편집 부위 감사 갱신:** **A→G 15부위 전부 유지**. **cox1 C→U 4부위 후보 유지**(476·720·1229·1304; Jackson et al. 2012는 C→U 총 4개를 집계하지만 전체 좌표가 공개되지 않아 동일성은 단정 불가). **cob 523·588은 제외 권고** — HE610744·HE610763 정렬이 총 289 nt 갭을 포함한 산물이며, 다른 단편 HE610757은 두 위치를 무갭으로 덮고 cDNA와 31/31 일치한다. **cox3 670은 판정 보류**(HE610746 짧은 정렬, score 591). (원문은 C→U 2부위만 보고.)

### 5.3 반복 3부위(cox1 427·592·1048)+cob 378의 3-nt 앞 창

| 부위 | 편집 A (mRNA) | 3-nt 앞 12-mer (mRNA, 5′→3′) | 3 nt spacer | DNA로 편집 확인 |
| --- | --- | --- | --- | --- |
| cox1 427 | G | `UAAGUACAUCAU` (412–423) | UUA | ✗ (DNA 커버 없음) |
| cox1 592 | G | `GGUCUAUAAAUA` (577–588) | AUU | ✓ HE610742 |
| cox1 1048 | G | `GUGCAGCAUUAU` (1033–1044) | UUU | ✓ HE610744/757 |
| cob 378 | G | `AUCUUUAU` (367–374, 8-mer) | UAU | ✓ HE610757 |

---

## 6. 템플릿 순환성 (AlphaFold DB · PDB)

| 항목 | 실측 (2026-12-28) | 원문 | 판정 |
| --- | --- | --- | --- |
| A0A813FCG5 (Polarella, 593 aa) 전체 | AFDB v6, global pLDDT 70.69 | — | — |
| 같은 62–262 (201 aa) | **평균 pLDDT 73.73**, n=201 | 74 | ✅ `[계산]` |
| A0A813FCG5 AF2 템플릿 | **PDB 5A79** (Barley stripe mosaic virus cryo-EM, 2 entity) · **1ZU1** (Xenopus laevis ZFa zinc finger solution structure) | — | **deaminase 템플릿 아님** → 62–262의 deaminase-like fold는 템플릿 순환 아님 |
| A0A1Q4R5D6 (131 aa) | global pLDDT **90.62**; 템플릿 **3V4K·6P40·6K3K·6P3X (전부 APOBEC3G 구조 — cytidine deaminase fold)** | 91 | ✅ `[계산]` |
| TM-align (A0A813FCG5 62–262 vs A0A1Q4R5D6 131 aa) | **TM 0.816 (참조 길이 정규화) · 0.551 (query 201 정규화)**, 125 잔기 정렬(동일 114), RMSD 2.61 Å | **0.81 / 0.55**, 124 aligned | ✅ `[계산]` |

- 해석: 두 모델 모두 AFDB 템플릿에 deaminase가 **아닌** 것(5A79 바이러스 cryo-EM·1ZU1 zinc finger)을 쓰고도, 62–262가 toxin-type deaminase 모델과 구조적으로 겹친다(TM 0.816). 즉 "deaminase fold 닮음"은 AF2 템플릿 순환이 아니다. 단 **모델 자체가 예측 구조**이고 효소활성·기질은 미검증(원문 한계 그대로).

---

## 7. AF3 입력 패키지 (v3 JSON 4종 — 미제출)

### 7.1 파일·토큰·seed

| 순위 | 파일 | 내용 | 토큰 | seed |
| --- | --- | --- | ---: | ---: |
| **1** | `inputs/af3_142_G13975_cob378edit_ZN.json` | ① 융합 576 aa + 표적 RNA `5′-AUCUUUAUUAUA-3′`(cob 367–378, 편집 A 포함) + ZN | **589** | **142001** |
| **2** | `inputs/af3_142_G13975_cob382unedA_ZN.json` | ③ 같은 단백질 + unedited-A RNA `5′-UUAUUAUAUUAA-3′`(cob 371–382, A382는 비편집) + ZN | **589** | **142003** |
| **3** | `inputs/af3_142_G13975_cob378shuf_ZN.json` | ② 같은 단백질 + 조성 동일 셔플 `5′-UUUUAUUAUCAA-3′`(A4·U7·C1) + ZN | **589** | **142002** |
| 4 | `inputs/af3_142_G13975_apo_ZN.json` | ④ 융합 apo (단백질 + ZN만, RNA 없음) | **577** | 142004 |

- 전 파일 `version: 3`, `dialect: alphafoldserver`, `useStructureTemplate: false`, `name` = `[A-Za-z0-9_]+`, 이름에 마침표 없음.
- 검증(`results/af3_input_validation.json`): JSON 파싱 4/4, 단백질 서열 = ORF sha256 `ba4321834674…1069e` 100% 일치, 토큰 ≤800 (all_tokens_le_800 true).
- RNA는 cob(HE610722.1) 367–378/371–382에서 유도; ③은 378을 DNA형 A로 환원.
- 메타: `inputs/AF3_142_sequence_metadata.json`, 서열: `inputs/FUSION_142_GEMP01013975_verified.fasta`, 안내: `inputs/README_inputs.md`.

### 7.2 왜 이 대표인가

- **v1.2.0 교정 — 대표 선정 규칙:** GEMP01013975|+2는 family 12의 stop 없는 576 aa 판이다(같은 family에 원문 cob 378 관련 610 aa 형제 GEMP01010681|+2 포함; 576/610 동일, 610 판에는 258 내부 stop). 원문이 cob 378을 지목했고 576 aa가 토큰 여유(RNA+ZN 포함 589, 610 aa 판은 623)가 있어 골랐다. **내부 stop 없는 가장 짧은 융합은 아니다** — GEMP01026414|+2(548 aa, PF13041 5반복, PF14424 17.3 bits)가 더 짧다.
- 대안: GEMP01029709(648 aa, PF14424 34.9 최고)는 코드 판독이 더 noisy; GEMP01017444(811 aa, 10 repeat, `UGAAUU`)는 RNA 포함 824 토큰으로 ~800 권장 초과.

### 7.3 예상 결정력

- **3.5/5**. 원문이 같은 실험(fusion + Zn + predicted target RNA, ESMFold2)을 했다고만 쓰고 수치를 전혀 보고하지 않아 → AF3가 "zinc 자리와 adenosine 방향/거리, repeat-염기 접촉, 3-nt spacing 구조적 정합"을 처음 수치로 보여 줄 수 있음. 다만 ①의 RNA가 576 aa 판독 일치가 확인되지 않은 가설 RNA(610 aa 형제 판독열 적용 시 2 nt 밀림, v1.2.0 철회)이고, 셔플·unedited 대조의 특이성이 낮게 나올 가능성이 커서 결정력을 제한.

---

## 8. 판정 요약 · 리스크

| ✅ 확인 | ◐ 부분확인 | ✗/미확인 |
| --- | --- | --- |
| 원문 v1·status·sha; 선행 0팀; GEMP01 222,656 seq 확보; PF14424+PPR+징크 융합 13 family 회수; 대표 GEMP01013975 576 aa·6 repeat·HAE524…CISC549; cox1 592·1048·cob 378 A→G (GenBank DNA; cob 378 HE610756·HE610757 이중 확인); AFDB pLDDT 73.73 / TM 0.816·0.551 / 템플릿 비순환; AF3 4종 생성·검증 | 원문 16 fusions의 HxE/CxxC와 13 family 대응; cox1 427 편집은 mRNA G만; C→U 4 cox1 후보 vs 원문 2 | 원문의 3/17·7/15·5/16 match 통계(커스텀 프로그램 비공개); 8부위 reads G% 수치; 45–65 unfused family; OpenAlex 재질의(429) |

**리스크/한계**
1. **커스텀 프로그램 재현 불가** — 반복 경계(45·35)·점수화·null 모델 규정이 비공개. 우리 HMM 열 판독은 보수적으로 7조합만 배정해 `?`가 많고, 그룹 spacing-3 우세를 재현 못 함.
2. **표적 RNA 가설 단계 (v1.2.0 철회)** — ① RNA는 "원문 배치 + cob 378를 따른 가설 RNA"; 610 aa 형제 판독열 4/5를 576 aa에 적용한 1-mismatch 주장은 철회(576 aa 동일 간격 2/5); AF3 결과는 코드 가설의 독립증거가 아니라 양립 검정.
3. **GenBank DNA 단편의 공백** — cox1 427 등 일부 편집 부위는 DNA 커버 없음; 정리된 C→U는 cox1 4부위 후보만 유지, cob 523·588은 289 nt 갭 정렬 산물로 제외 권고, cox3 670은 보류.
4. **전사체 조립 품질** — 13 family 중 3개 대표가 내부 stop(전사체 오류/위유전자). 대표는 stop 없는 판 사용.
5. **AF3 토큰** — ①–③ 589, ④ 577 (≤800). 811-aa 융합은 824 토큰.
6. **원문 자체 한계** — fusion이 unfused PPR보다 잘 맞지 않음; 예측 8부위 중 7 unedited; A→G가 by construction; 활성·결합 미검증; partner ADAR-like 가능성.

---

## 9. 산출물·스크립트

- **보고서**: `research/conjecture-142/phase1-audit-2026-12-28.md` (이 문서)
- **AF3 입력**: `research/conjecture-142/inputs/` — `af3_142_G13975_cob378edit_ZN.json`, `…_cob378shuf_ZN.json`, `…_cob382unedA_ZN.json`, `…_apo_ZN.json`, `FUSION_142_GEMP01013975_verified.fasta`, `AF3_142_sequence_metadata.json`, `README_inputs.md`
- **데이터**: `data/` — `page-142-v1.json`, `site-index.json`, `figures/*.svg`, `GEMP01.1.fsa_nt.gz`, `HE610721-HE610773.gb`, `hmms/PF*.hmm`, `PF14424.hmm`, `afdb_*.json`, `afdb_cif/AF-A0A813FCG5.cif`, `AF-A0A1Q4R5D6.cif`, `EukProt_included_data_sets.v03.txt`, `zenodo_46_conjectures.json`, `zinc_fusion_orfs.fasta`, `fusion_family_reps.fasta`, `fusion_orfs.fasta`, `fusion_candidates.fasta`
- **결과 JSON**: `results/` — `pf14424_hits.json`, `ppr_scan_all.json`, `fusion_candidates.json`, `fusion_motif_analysis.json`, `zinc_fusion_candidates.json`, `fusion_families.json`, `fusion_family_summary_13.json`, `mt_edits_genbank.json`, `template_circularity.json`, `novelty_audit_2026-12-28.json`, `af3_input_validation.json`
- **스크립트**: `scripts/01_scan_fusions.py` · `02_extract_fusion_orfs.py` · `03_scan_ppr.py` · `04_fusion_motif_analysis.py` · `05_fusion_candidates_zinc.py` · `06_cluster_families.py` · `07_mt_edits_vs_genbank_dna.py` · `08_novelty_audit.py` · `09_template_circularity.py` · `10_make_af3_inputs.py`

**재현 명령**
```
python3 scripts/01_scan_fusions.py
python3 scripts/03_scan_ppr.py
python3 scripts/05_fusion_candidates_zinc.py
python3 scripts/06_cluster_families.py
python3 scripts/07_mt_edits_vs_genbank_dna.py
python3 scripts/08_novelty_audit.py
python3 scripts/09_template_circularity.py
python3 scripts/10_make_af3_inputs.py
```
