# #142 Hematodinium PPR–deaminase 융합 GEMP01013975 — 제출한 AlphaFold Server v3 입력 4종

> **업데이트: 2026-12-28 23:20 KST**
> 작성: Gilboda (@gilboda1), Ph.D. · 로컬 preprint 패키지(`publish/conj142-ppr-deaminase-audit/`) · **AlphaFold Server 제출 완료 4종(각 5모델, 20모델)**

## 무엇이 들어 있나

이 폴더의 JSON 4종은 AlphaFold Server v3에 실제로 제출한 작업 요청(`job_request.json`)과 파싱 동등성이 4/4 확인된 입력이다(`results/verified_numbers.json → input_checks`). 전부 `useStructureTemplate: false`, dialect `alphafoldserver`, version 3, 모델 seed 1개씩 고유하다.

| # | 파일 | seed | 작업 이름(`name`) | 체인 → 토큰 | 역할 |
| :-: | --- | ---: | --- | --- | --- |
| 1 | `af3_142_G13975_cob378edit_ZN.json` | 142001 | `AF3_142_G13975_cob378edit_ZN` | 단백질 576 + RNA 12 + ZN 1 → **589** | **본실험**: cob 367–378 편집-A RNA `AUCUUUAUUAUA`(C=1) — 가설 RNA (576 aa 동일 간격 1-mismatch(4/5) 주장은 v1.2.0에서 철회) |
| 2 | `af3_142_G13975_cob378shuf_ZN.json` | 142002 | `AF3_142_G13975_cob378shuf_ZN` | 576 + 12 + 1 → **589** | **음성 대조**: 조성 동일 셔플 `UUUUAUUAUCAA`(A4/U7/C1) |
| 3 | `af3_142_G13975_cob382unedA_ZN.json` | 142003 | `AF3_142_G13975_cob382unedA_ZN` | 576 + 12 + 1 → **589** | **선택성 대조**: 비편집-A RNA `UUAUUAUAUUAA`(cob 371–382, A382 비편집, C=0) |
| 4 | `af3_142_G13975_apo_ZN.json` | 142004 | `AF3_142_G13975_apo_ZN` | 576 + 1 → **577** | **apo 기저**: 단백질 + ZN만 (RNA 없음) |

- 형식: top-level 1-element list · `dialect: "alphafoldserver"` · `version: 3` · `name`은 `[A-Za-z0-9_]+` · `modelSeeds` 문자열 1개 · 전부 `useStructureTemplate: false`.
- **출력 체인 재배치 주의:** RNA 작업 3건(142001–142003)은 제출 순서(단백질, RNA, ZN)와 달리 AF3 출력 mmCIF가 **A = 단백질(576 aa), B = ZN(1원자), C = RNA(12 nt)**이다. apo 작업은 제출 순서대로 A = 단백질, B = ZN이다. 모든 지표는 출력 mmCIF로 검증한 역할 지도로 계산했다.

## 핵심 서열

- 단백질 576 aa (`GEMP01013975|+2`, GEMP01 TSA; EukProt v3 EP00397; ORF 서열 SHA-256 `ba4321834674d9c27d9dc54db2119ad40b88eabed59cc0e00b5b8dd19081069e`): 전체 서열은 `FUSION_142_GEMP01013975_verified.fasta`.
  - PF13041 6반복 (state-7 앵커 52/88/123/159/196/232; repeat array 50–265, 216 aa)
  - PF14424 deaminase hit 534–569 (12.3 bits)
  - Zn 모티프 **HAE524 (524–526) … CISC549 (549–552)**; H546 (HRPC)은 비배위
- RNA (각 12 nt):
  - `cob378edit` `5′-AUCUUUAUUAUA-3′`: cob mRNA(HE610722.1) 367–374 8-mer `ATCTTTAT` + 3-nt 간격 375–377(`TAT`) + 편집 A 378(mRNA G, DNA HE610756·HE610757 모두 A)
  - `cob378shuf` `5′-UUUUAUUAUCAA-3′`: ①과 조성 완전 동일(A4·U7·C1), 순서만 셔플
  - `cob382unedA` `5′-UUAUUAUAUUAA-3′`: cob 371–378(DNA형 A로 환원) + 379–381(`TTA`) + 비편집 A 382
- ⚠️ **v1.2.0 판독틀 철회:** 보수적 코드 판독 `AUCU?C??`의 4/5 일치(`AUCUUUAU`, 1 mismatch, 372 C↔U)는 **610 aa 형제** GEMP01010681의 판독열이다. 576 aa AF3 입력 단백질의 판독열은 `AUCU?C`이며, 610 aa 판독틀을 576 aa에 적용하면 RNA 창이 2 nt 밀린다: 576 aa 동일 간격 `CUUUAU` **2/5** · 끝점 −3 `UUUAUU` 1/5 · 간격 5 `AUCUUU` 4/5. 따라서 이 RNA는 "원문 배치 + cob 378을 따랐지만 576 aa 판독 일치가 확인되지 않은 **가설 RNA**"이며, AF3 결과는 코드 가설의 증명이 아니라 **양립 여부** 검정이다. cob 378은 원문 난제에서 이미 *H. perezi* 융합 1위·*Hematodinium* sp. 상동체 2위 후보였다.

## ZN을 넣은 이유

원문 §4: 정렬한 16개 융합 전부가 **H-x-E·C-x-x-C** 징크 자리 모티프를 보존. 대표 융합도 **HAE524…CISC549** 보존 → deaminase 활성부위 Zn²⁺ 1개를 ion으로 포함. (AF3는 ZN을 ion으로 받음: `{"ion": {"ion": "ZN", "count": 1}}`.)

## 검증 결과 (JSON 문법·이름·서열 일치)

`data/phase1/af3_input_validation.json` (2026-12-28 14:29 KST) 및 `results/verified_numbers.json → input_checks`:
- 4개 JSON 모두 파싱 성공, `version: 3`, `dialect: alphafoldserver`, `name` 정규식 `[A-Za-z0-9_]+` 통과.
- 단백질 서열 = ORF 576 aa **100% 일치**, 전부 `useStructureTemplate: false`.
- 토큰: ① 589, ② 589, ③ 589, ④ 577 (단백질 576 + RNA 12 + Zn 1 / ④는 576+1).
- 출력 4작업 모두 `templates/` 없음, 20/20 mmCIF `_ma_template` 0행.

## 검증·계보

| 단계 | 값 |
| --- | --- |
| ORF 576 aa sha256 | `ba4321834674d9c27d9dc54db2119ad40b88eabed59cc0e00b5b8dd19081069e` |
| RNA① sha256 | `8c8312619fad6acc19de8cc5809fef1ecd580e13b651315c0e65eccdd69d8c93` |
| RNA② sha256 | `cf8783e02f1338c75578c4478dc07007c8b2545a6b7a7717202c20f26ef3bdfd` |
| RNA③ sha256 | `1630406e2e23774e6b8ab9d915b4db3f9d9a090d7de4cbbd471316290fa4dc1d` |
| 원자료 | `research/conjecture-142/data/GEMP01.1.fsa_nt.gz` (ENA), `HE610721-HE610773.gb` (NCBI) |
