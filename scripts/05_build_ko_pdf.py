#!/usr/bin/env python3
# 업데이트: 2026-12-29 21:00 KST
"""05_build_ko_pdf.py — Claude Conjecture #142 (Hematodinium PPR–deaminase fusion) 독립 감사논문
국문 PDF 빌더 (ReportLab). 결과는 publish/conj142-ppr-deaminase-audit/MANUSCRIPT_KO.pdf.

입력: results/verified_numbers.json (수치는 전부 이 JSON에서 포맷), figures/fig1–fig3 (*.png).
폰트: reports/assets/fonts/Noto*KR*.ttf.
"""
import os
import json

from reportlab.lib.pagesizes import A4
from reportlab.lib.colors import HexColor, white
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.enums import TA_LEFT, TA_JUSTIFY, TA_RIGHT
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.fonts import addMapping
from reportlab.platypus import (BaseDocTemplate, PageTemplate, Frame, Paragraph, Spacer, PageBreak,
                                CondPageBreak, Table, TableStyle, Image, KeepTogether, Flowable,
                                NextPageTemplate)

UPDATE_TS = os.environ.get("CONJ142_UPDATE_TS") or "2026-12-29 21:00 KST"
VERSION = "v1.4.0"
DATADATE = "2026-12-29"

HERE = os.path.dirname(os.path.abspath(__file__))
PKG = os.path.dirname(HERE)
ROOT = os.path.dirname(os.path.dirname(PKG))
FONT_DIR = os.path.join(ROOT, "reports", "assets", "fonts")
CHART_DIR = os.path.join(PKG, "figures")
DATA_PATH = os.path.join(PKG, "results", "verified_numbers.json")
OUT_PDF = os.path.join(PKG, "MANUSCRIPT_KO.pdf")

for name, fn in [
    ("NotoSansKR", "NotoSansKR-Regular.ttf"),
    ("NotoSansKR-Medium", "NotoSansKR-Medium.ttf"),
    ("NotoSansKR-Bold", "NotoSansKR-Bold.ttf"),
    ("NotoSerifKR-Regular", "NotoSerifKR-Regular.ttf"),
    ("NotoSerifKR-SemiBold", "NotoSerifKR-SemiBold.ttf"),
    ("NotoSerifKR-Bold", "NotoSerifKR-Bold.ttf"),
    ("NotoSerifKR-Black", "NotoSerifKR-Black.ttf"),
]:
    pdfmetrics.registerFont(TTFont(name, os.path.join(FONT_DIR, fn)))
addMapping("NotoSansKR", 0, 0, "NotoSansKR")
addMapping("NotoSansKR", 1, 0, "NotoSansKR-Bold")
addMapping("NotoSansKR", 0, 1, "NotoSansKR")
addMapping("NotoSansKR", 1, 1, "NotoSansKR-Bold")
addMapping("NotoSerifKR", 0, 0, "NotoSerifKR-Regular")
addMapping("NotoSerifKR", 1, 0, "NotoSerifKR-Bold")

NAVY = HexColor("#1B2A41")
NAVY_SOFT = HexColor("#2C4360")
SLATE = HexColor("#54657A")
INK = HexColor("#1F2937")
MUTED = HexColor("#6B7A8C")
LIGHT = HexColor("#8A97A8")
RULE = HexColor("#CBD3DD")
RULE_LIGHT = HexColor("#E1E6EC")
PANEL = HexColor("#F4F7FA")
GOLD = HexColor("#C8A45C")
GOLD_DARK = HexColor("#8A6A2C")
GREEN = HexColor("#2B6654")
RED_DARK = HexColor("#8E4139")
TERRA = HexColor("#B05A3C")
TERRA_DARK = HexColor("#8D452C")
TEAL = HexColor("#1F6F8B")

W, H = A4
LM = 46
RM = 46
CONTENT_W = W - LM - RM

# ------------------------------------------------------------------ data
D = json.load(open(DATA_PATH))
RGM = D["ranges_means"]
CMP = D["comparisons"]
CL = D["clash_analysis"]
MODELS = D["models"]
DV = D["delta_vs_apo"]
ZNG = D["zn_geometry"]

SUPP_PATH = os.path.join(PKG, "results", "supplement_v1_3_0.json")
SUPP = json.load(open(SUPP_PATH)) if os.path.isfile(SUPP_PATH) else None
SP_MODELS = SUPP["models"] if SUPP else []

SUPP4_PATH = os.path.join(PKG, "results", "supplement_v1_4_0.json")
SUPP4 = json.load(open(SUPP4_PATH)) if os.path.isfile(SUPP4_PATH) else None
SP4_MODELS = SUPP4["models"] if SUPP4 else []
SP4_MED = SUPP4["medians"] if SUPP4 else {}
SP4_CVA = SUPP4["c_vs_a_comparison"] if SUPP4 else {}
SP4_SR = SUPP4["seed_replication"] if SUPP4 else {}
SP4_CL = SUPP4["clash_analysis"] if SUPP4 else {}
SP4_ZC = SUPP4["zn_catalyst_check"] if SUPP4 else {}
SP4_SC = SUPP4["seed_correction"] if SUPP4 else {}


def R(cond, key, fmt="{:.2f}"):
    r = RGM[cond]["ranges"].get(key)
    if r is None:
        return "—"
    return f"{fmt.format(r[0])}–{fmt.format(r[1])}"


def M(cond, key, fmt="{:.2f}"):
    v = RGM[cond]["means"].get(key)
    if v is None:
        return "—"
    return fmt.format(v)


def esc(s):
    return str(s).replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


# ------------------------------------------------------------------ styles
S = {}
S["body"] = ParagraphStyle("body", fontName="NotoSansKR", fontSize=8.35, leading=13.05,
                           textColor=INK, alignment=TA_JUSTIFY, wordWrap="CJK", spaceAfter=3.4)
S["abstract"] = ParagraphStyle("abstract", fontName="NotoSansKR", fontSize=8.15, leading=12.7,
                               textColor=INK, alignment=TA_JUSTIFY, wordWrap="CJK", spaceAfter=3.4)
S["kw"] = ParagraphStyle("kw", fontName="NotoSansKR", fontSize=7.55, leading=11.3,
                         textColor=NAVY_SOFT, alignment=TA_LEFT, wordWrap="CJK")
S["ref"] = ParagraphStyle("ref", fontName="NotoSansKR", fontSize=6.2, leading=8.4,
                          textColor=INK, alignment=TA_LEFT, wordWrap="CJK", leftIndent=15,
                          firstLineIndent=-15, spaceAfter=1.3)
S["caption"] = ParagraphStyle("caption", fontName="NotoSansKR", fontSize=7.2, leading=10.0,
                              textColor=INK, wordWrap="CJK", alignment=TA_LEFT, spaceAfter=4)
S["note"] = ParagraphStyle("note", fontName="NotoSansKR", fontSize=6.4, leading=8.9,
                           textColor=MUTED, wordWrap="CJK", alignment=TA_LEFT, spaceAfter=6, spaceBefore=2.5)
S["figcap"] = ParagraphStyle("figcap", fontName="NotoSansKR", fontSize=7.15, leading=10.0,
                             textColor=INK, wordWrap="CJK", alignment=TA_LEFT, spaceBefore=2.5, spaceAfter=5)
S["h1"] = ParagraphStyle("H1", fontName="NotoSerifKR-Bold", fontSize=16.0, leading=21.0,
                         textColor=NAVY, wordWrap="CJK", spaceBefore=0, spaceAfter=2, alignment=TA_LEFT)
S["h1plain"] = ParagraphStyle("H1plain", fontName="NotoSerifKR-Bold", fontSize=16.0, leading=21.0,
                              textColor=NAVY, wordWrap="CJK", spaceBefore=0, spaceAfter=2, alignment=TA_LEFT)
S["h2"] = ParagraphStyle("H2", fontName="NotoSerifKR-Bold", fontSize=11.6, leading=15.8,
                         textColor=NAVY, wordWrap="CJK", spaceBefore=5.5, spaceAfter=2.1, alignment=TA_LEFT,
                         keepWithNext=1)
S["cell"] = ParagraphStyle("cell", fontName="NotoSansKR", fontSize=6.9, leading=9.55,
                           textColor=INK, wordWrap="CJK", alignment=TA_LEFT)
S["cellr"] = ParagraphStyle("cellr", parent=S["cell"], alignment=TA_RIGHT)
S["cellh"] = ParagraphStyle("cellh", fontName="NotoSansKR-Bold", fontSize=6.9, leading=9.55,
                            textColor=white, wordWrap="CJK", alignment=TA_LEFT)
S["cellf"] = ParagraphStyle("cellf", fontName="NotoSansKR-Bold", fontSize=6.9, leading=9.55,
                            textColor=NAVY, wordWrap="CJK", alignment=TA_LEFT)


class Rule(Flowable):
    def __init__(self, width, thickness=1.0, color=GOLD, space_before=4, space_after=6, align="left"):
        Flowable.__init__(self)
        self.width = width
        self.thickness = thickness
        self.color = color
        self.sb = space_before
        self.sa = space_after
        self.align = align
        self.height = thickness + space_before + space_after

    def draw(self):
        c = self.canv
        c.saveState()
        c.setFillColor(self.color)
        y = self.sa
        if self.align == "left":
            x = 0
        elif self.align == "center":
            x = (CONTENT_W - self.width) / 2.0
        else:
            x = CONTENT_W - self.width
        c.rect(x, y, self.width, self.thickness, fill=1, stroke=0)
        c.restoreState()


def P(text, style="body"):
    return Paragraph(text, S[style])


def h1(num, title, need=330):
    return [CondPageBreak(need),
            Paragraph(f'<font name="NotoSansKR-Bold" size="8" color="#C8A45C">{num}</font>',
                      ParagraphStyle("h1num", fontName="NotoSansKR-Bold", fontSize=8.5, leading=11,
                                     textColor=GOLD, spaceAfter=1)),
            Paragraph(title, S["h1"]),
            Rule(64, 2.2, NAVY, 2, 10, "left")]


def h2(text):
    return [CondPageBreak(260), Paragraph(f'<font color="#C8A45C">▍</font> {text}', S["h2"])]


def make_table(data, widths, header=True, first_bold=True, font_size=7.4, leading=10.5,
               aligns=None, zebra=True, header_bg=NAVY, top_pad=1.8, bottom_pad=1.8, pad_lr=3.6):
    rows = []
    for i, row in enumerate(data):
        rr = []
        for j, val in enumerate(row):
            if isinstance(val, Paragraph):
                rr.append(val)
                continue
            if header and i == 0:
                st = S["cellh"]
            elif j == 0 and first_bold:
                st = S["cellf"]
            elif aligns and j < len(aligns) and aligns[j] == "r":
                st = S["cellr"]
            else:
                st = S["cell"]
            st = ParagraphStyle(st.name + "_x", parent=st, fontSize=font_size, leading=leading)
            rr.append(Paragraph(str(val), st))
        rows.append(rr)
    t = Table(rows, colWidths=widths, repeatRows=1 if header else 0, hAlign="LEFT")
    cmds = [
        ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
        ("LEFTPADDING", (0, 0), (-1, -1), pad_lr),
        ("RIGHTPADDING", (0, 0), (-1, -1), pad_lr),
        ("TOPPADDING", (0, 0), (-1, -1), top_pad),
        ("BOTTOMPADDING", (0, 0), (-1, -1), bottom_pad),
        ("LINEBELOW", (0, 0), (-1, -1), 0.4, HexColor("#DCE2E9")),
        ("LINEABOVE", (0, 0), (-1, 0), 0.9, NAVY),
        ("LINEBELOW", (0, -1), (-1, -1), 0.9, NAVY),
        ("BACKGROUND", (0, 0), (-1, 0), header_bg),
        ("TEXTCOLOR", (0, 0), (-1, 0), white),
    ]
    if zebra and len(rows) > 2:
        for r in range(1, len(rows)):
            if r % 2 == 0:
                cmds.append(("BACKGROUND", (0, r), (-1, r), HexColor("#F5F7FA")))
    if header:
        cmds.append(("LINEBELOW", (0, 0), (-1, 0), 0.9, NAVY))
    t.setStyle(TableStyle(cmds))
    return t


def table_block(num, title, table, note=None):
    items = [Spacer(1, 2),
             Paragraph(f'<font color="#1B2A41"><b>표 {num}.</b></font>  {title}', S["caption"]),
             table]
    items.append(Paragraph(note, S["note"]) if note else Spacer(1, 8))
    return KeepTogether(items)


def table_split(num, title, table, note=None):
    items = [Spacer(1, 2),
             Paragraph(f'<font color="#1B2A41"><b>표 {num}.</b></font>  {title}', S["caption"]),
             table]
    items.append(Paragraph(note, S["note"]) if note else Spacer(1, 6))
    return items


def figure_block(num, fname, caption, width=None):
    width = width or CONTENT_W
    path = os.path.join(CHART_DIR, fname)
    img = Image(path)
    ratio = img.imageHeight / img.imageWidth
    img.drawWidth = width
    img.drawHeight = width * ratio
    img.hAlign = "CENTER"
    return KeepTogether([
        Spacer(1, 4), img,
        Paragraph(f'<font color="#1B2A41"><b>그림 {num}.</b></font>  {caption} · 파일: <code>figures/{fname}</code>', S["figcap"]),
    ])


TITLE_KO = "Claude Conjecture #142 독립 컴퓨테이션 감사 — Hematodinium PPR–deaminase 융합의 AF3 20 + v1.3.0 보충 10 + v1.4.0 보충 10모델"


def draw_cover(c, doc):
    c.saveState()
    c.setFillColor(HexColor("#FBFAF7"))
    c.rect(0, 0, W, H, fill=1, stroke=0)
    c.setFillColor(NAVY)
    c.rect(0, H - 10, W, 12, fill=1, stroke=0)
    c.rect(0, 0, 7, H, fill=1, stroke=0)

    c.setFillColor(NAVY)
    c.setFont("NotoSansKR-Bold", 8.4)
    c.drawString(LM + 4, H - 70, "RESEARCH PAPER · PREPRINT", charSpace=2.0)
    c.setFillColor(SLATE)
    c.setFont("NotoSansKR", 7.2)
    c.drawRightString(W - LM, H - 70, f"데이터 기준일 {DATADATE} (KST) · {VERSION} · 로컬 보충 (미배포; Release v1.0.0 · 기존 DOI 유지)")
    c.setStrokeColor(RULE)
    c.setLineWidth(0.7)
    c.line(LM + 4, H - 84, W - LM, H - 84)

    c.setFillColor(NAVY)
    c.roundRect(LM + 4, H - 126, 500, 22, 2, fill=1, stroke=0)
    c.setFillColor(white)
    c.setFont("NotoSansKR-Bold", 5.4)
    c.drawCentredString(LM + 4 + 250, H - 119.5,
                        "CONJECTURE #142 · HEMATODINIUM PPR–DEAMINASE FUSION GEMP01013975 · AF3 20 + 10 + 10 MODELS (v1.4.0) · TEMPLATE-FREE")

    c.setFillColor(NAVY)
    c.setFont("NotoSerifKR-Black", 22.4)
    c.drawString(LM + 2, H - 188, "Claude Conjecture #142")
    c.setFont("NotoSerifKR-Black", 18.2)
    c.drawString(LM + 2, H - 224, "독립 컴퓨테이션 감사 — Hematodinium")
    c.drawString(LM + 2, H - 256, "PPR–deaminase 융합 단백질의 AF3 20 + 보충 10 + 10모델")
    c.setFillColor(SLATE)
    c.setFont("NotoSansKR-Medium", 5.6)
    c.drawString(LM + 4, H - 280,
                 "GEMP01013975|+2 (576 aa; PF13041 6반복 · PF14424 12.3 bits · HAE524…CISC549) × 12-nt RNA 3종 + apo_ZN + v1.3.0 대조 2종 + v1.4.0 seed 재현 2종 (40모델)")
    c.setFillColor(TERRA_DARK)
    c.setFont("NotoSansKR-Medium", 6.3)
    c.drawString(LM + 4, H - 297,
                 "— “촉매 배치 미재현: Zn→RNA 45.6–49.1 Å · 예측 신뢰도 상승 +14~16 / 하락 −21(A4/U7/C1 vs A5/U7·C=0) · has_clash = 0.0은 전역 임계치 이하 국소 중첩”")
    c.setFillColor(MUTED)
    c.setFont("NotoSansKR", 6.4)
    c.drawString(LM + 4, H - 314,
                 "체인 검증(20/20): A = 단백질 (576 aa) · B = ZN (1원자) · C = 12 nt RNA (RNA 3작업) — 입력 순서(protein, RNA, ZN)와 다른 AF3 체인 재배치 적발")
    c.setFillColor(GOLD)
    c.rect(LM + 4, H - 332, 54, 2.4, fill=1, stroke=0)

    c.setFillColor(NAVY)
    c.setFont("NotoSansKR-Bold", 8.0)
    c.drawString(LM + 4, H - 352, "핵심 수치 — AF3 4조건 × 5모델 = 20모델 (전수 재계산)", charSpace=0.6)

    px, py, pw, ph = LM + 4, H - 508, W - 2 * LM - 8, 124
    c.setFillColor(white)
    c.setStrokeColor(RULE_LIGHT)
    c.setLineWidth(0.7)
    c.roundRect(px, py, pw, ph, 3, fill=1, stroke=1)
    stats = [
        ("deaminase 모듈 예측 신뢰도", "78.6–80.4 | 80.3–81.8",
         "cob382unedA 41.6–45.3 · apo 64.7–65.6\napo 대비 +14.4 / +15.8 vs −21.4", TEAL),
        ("ZN 이온 pLDDT (chain B)", "84.4–86.2 | 85.8–88.3",
         "cob382unedA 49.9–52.2 · apo 73.1–73.8\n같은 양방향 분기 (+11.7 / +13.4 / −22.4)", GREEN),
        ("촉매 배치 ZN→RNA 거리", "45.6–49.1 Å | 32.2–39.7 Å",
         "edit | shuffle · unedA 5.8–13.6 Å는 저신뢰 deaminase 착시\n촉매 Zn 자리는 RNA에 닿지 않음", TERRA),
        ("has_clash=0.0 vs <2.0 Å", "15/15 <2.0 Å 국소 중첩",
         "151쌍 · 11/15 <1.5 Å · 최소 0.52 Å\nW120 59쌍 · I49 14쌍 · R521 7쌍", TERRA),
    ]
    colw = pw / 4.0
    for i, (nm, val, sub, col) in enumerate(stats):
        cx = px + colw * i
        if i > 0:
            c.setStrokeColor(RULE_LIGHT)
            c.line(cx, py + 12, cx, py + ph - 12)
        c.setFillColor(col)
        c.setFont("NotoSansKR-Bold", 5.9)
        c.drawString(cx + 7, py + ph - 20, nm)
        c.setFillColor(NAVY)
        c.setFont("NotoSerifKR-Bold", 9.4 if len(val) > 17 else 11.2)
        c.drawString(cx + 6, py + ph - 49, val)
        c.setFillColor(MUTED)
        c.setFont("NotoSansKR", 4.5)
        for k, line in enumerate(sub.split("\n")):
            c.drawString(cx + 7, py + ph - 66 - k * 8.5, line)
        c.setFillColor(col)
        c.rect(cx + 7, py + 14, 28, 1.8, fill=1, stroke=0)

    c.setFillColor(GOLD)
    c.rect(LM + 4, H - 588, 2.2, 44, fill=1, stroke=0)
    c.setFillColor(HexColor("#33465C"))
    c.setFont("NotoSerifKR-Regular", 7.0)
    c.drawString(LM + 18, H - 548,
                 "“정확한 주장은 ‘A4/U7/C1 12-nt RNA가 Zn 자리가 온전한 PPR–deaminase 모듈의 높은 예측 신뢰도와 상관된다 — 그러나 Zn 자리는 RNA에서 45.6–49.1 Å”")
    c.drawString(LM + 18, H - 561,
                 "떨어져 있고(촉매 배치 미재현), edit vs shuffle의 A–RNA ipTM은 겹치며(0.74–0.80 vs 0.73–0.74), shuffle의 deaminase/ZN pLDDT가 더 높다.")
    c.drawString(LM + 18, H - 574,
                 "이 변화는 RNA 조건 연관 관찰이고(C 조성·순서·seed 교란; C=0 RNA 1종뿐), 염기 특이적 인식·활성부위 배치·촉매를 입증하지 않는다.”  — Ⅳ장")
    c.setFillColor(SLATE)
    c.setFont("NotoSansKR", 6.4)
    c.drawString(LM + 18, H - 588, "본 논문 Ⅳ장 논의 요지")

    c.setFillColor(NAVY)
    c.setFont("NotoSansKR-Bold", 8.0)
    c.drawString(LM + 4, H - 604, "가설 판정 한눈에", charSpace=0.6)
    vx, vy, vw, vh = LM + 4, H - 670, W - 2 * LM - 8, 56
    c.setFillColor(PANEL)
    c.setStrokeColor(RULE_LIGHT)
    c.roundRect(vx, vy, vw, vh, 2, fill=1, stroke=1)
    verdicts = [
        ("RNA 조건 ↔ deam 모듈 예측신뢰도", "상승 +14~16 / 하락 −21", "edit 78.6–80.4 · shuf 80.3–81.8\napo 64.7–65.6 · unedA 41.6–45.3", GREEN),
        ("표적 특이성 (edit vs shuf)", "부분 · 기저 특이성 아님", "PAE·RNA·PPR pLDDT 25/25\nA–RNA ipTM 0.74–0.80 vs 0.73–0.74", TEAL),
        ("촉매 배치 (ZN→RNA)", "미재현 · 저신뢰 착시 경고", "edit 45.6–49.1 Å · shuf 32.2–39.7 Å\nunedA 5.8–13.6 Å = 저신뢰 deaminase 착시", TERRA),
        ("has_clash = 0.0", "전역 임계치 플래그", "15/15 <2.0 Å 국소 중첩 · 151쌍\n최소 0.52 Å (I49–U2)", RED_DARK),
    ]
    vw4 = vw / 4.0
    for i, (h, deg, verdict, col) in enumerate(verdicts):
        cx = vx + vw4 * i
        if i > 0:
            c.setStrokeColor(RULE_LIGHT)
            c.line(cx, vy + 8, cx, vy + vh - 8)
        c.setFillColor(col)
        c.setFont("NotoSansKR-Bold", 6.4)
        c.drawString(cx + 8, vy + vh - 14, h)
        c.setFillColor(NAVY)
        c.setFont("NotoSansKR-Medium", 6.2)
        c.drawString(cx + 8, vy + vh - 27, deg)
        c.setFillColor(col)
        c.setFont("NotoSansKR-Bold", 5.0)
        for k, line in enumerate(verdict.split("\n")):
            c.drawString(cx + 8, vy + 17 - k * 7.2, line)

    c.setStrokeColor(RULE)
    c.setLineWidth(0.7)
    c.line(LM + 4, 172, W - LM, 172)
    meta = [
        ("데이터 기준일", "2026-12-29 (KST)", LM + 4),
        ("작성일", "2026-12-29", LM + 104),
        ("업데이트", UPDATE_TS, LM + 176),
        ("버전", VERSION, LM + 340),
        ("작성", "Gilboda (@gilboda1), Ph.D.", LM + 394),
    ]
    for lab, val, x in meta:
        c.setFillColor(MUTED)
        c.setFont("NotoSansKR-Bold", 6.2)
        c.drawString(x, 152, lab)
        c.setFillColor(GOLD_DARK if lab == "업데이트" else NAVY)
        c.setFont("NotoSansKR-Bold" if lab == "업데이트" else "NotoSansKR-Medium", 6.8 if lab != "작성" else 6.0)
        c.drawString(x, 135, val)
    c.setFillColor(MUTED)
    c.setFont("NotoSansKR-Bold", 6.6)
    c.drawString(LM + 4, 106, "문서 성격 · 자원 유형")
    c.setFillColor(NAVY)
    c.setFont("NotoSansKR-Medium", 6.7)
    c.drawString(LM + 4, 89, f"프리프린트 패키지(Preprint) — 컴퓨테이션 · 동료심사 전 · 습식 실험 없음 · {VERSION} 로컬 보충(미배포; main v1.1.0; 본편 v1.2.0; v1.3.0 보충) · Gilboda (@gilboda1), Ph.D.")
    c.setFillColor(GOLD_DARK)
    c.setFont("NotoSansKR-Bold", 5.9)
    c.drawString(LM + 4, 72,
                 f"업데이트: {UPDATE_TS}  ·  버전 {VERSION}  ·  ORCID 0009-0007-7658-6561  ·  선행 감사 0팀  ·  로컬 개정 미배포 (Release v1.0.0·기존 DOI 유지)")
    c.setStrokeColor(RULE_LIGHT)
    c.line(LM + 4, 56, W - LM, 56)
    c.setFillColor(LIGHT)
    c.setFont("NotoSansKR", 5.9)
    c.drawString(LM + 4, 40,
                 "모든 수치는 scripts/01·08·10으로 원시 AF3 출력에서 재계산 · AF3 출력은 Output Terms 적용 (좌표 재배포 없음)")
    c.drawRightString(W - LM, 40, "2026 © Gilboda")
    c.restoreState()


def _header_footer(c, doc):
    if doc.page == 1:
        return
    c.saveState()
    c.setFillColor(MUTED)
    c.setFont("NotoSansKR", 6.2)
    c.drawString(LM, H - 46, "Claude Conjecture #142 독립 감사 · Hematodinium PPR–deaminase 융합 · AF3 40모델(본편 20+v1.3.0 10+v1.4.0 10)")
    c.drawRightString(W - RM, H - 46, f"PREPRINT · 업데이트 {UPDATE_TS}")
    c.setStrokeColor(RULE_LIGHT)
    c.setLineWidth(0.6)
    c.line(LM, H - 54, W - RM, H - 54)
    c.line(LM, 46, W - RM, 46)
    c.setFillColor(LIGHT)
    c.setFont("NotoSansKR", 5.9)
    c.drawString(LM, 33,
                 f"업데이트: {UPDATE_TS}  ·  {VERSION}  ·  ORCID 0009-0007-7658-6561  ·  {VERSION} 로컬 보충 (미배포; 본편 v1.2.0; v1.3.0 보충) · Release v1.0.0 (기존 DOI 유지)  ·  AF3 Terms 적용  ·  의료 조언 아님")
    c.setFillColor(SLATE)
    c.setFont("NotoSansKR-Bold", 7.7)
    c.drawRightString(W - RM, 32.5, f"{doc.page:02d}")
    c.restoreState()


class PaperDoc(BaseDocTemplate):
    def __init__(self, filename, **kw):
        BaseDocTemplate.__init__(self, filename, pagesize=A4,
                                 leftMargin=LM, rightMargin=RM, topMargin=68, bottomMargin=62,
                                 title=TITLE_KO,
                                 author="Gilboda (@gilboda1), Ph.D.",
                                 subject="Claude Conjecture #142 독립 감사 — Hematodinium PPR–deaminase fusion GEMP01013975, AF3 main 4 conditions x 5 models = 20 models + v1.3.0 supplement 2 conditions x 5 models = 10 models + v1.4.0 supplement 2 conditions x 5 models = 10 models (seed 142001 replication)",
                                 keywords="Claude Conjecture 142; Hematodinium; PPR; deaminase; PF13041; PF14424; GEMP01013975; AlphaFold 3; template-free; shuffle control; apo; v1.3.0 cross-substitution; Edit_C3A; Uned_A3C; v1.4.0 second seed; seed 142001; Uned_orig_142001; Uned_A3C_142001",
                                 creator="Gilboda (@gilboda1), Ph.D.")
        frame_cover = Frame(LM, 56, CONTENT_W, H - 112, id="cover", leftPadding=0, rightPadding=0,
                            topPadding=0, bottomPadding=0)
        frame_body = Frame(LM, 56, CONTENT_W, H - 56 - 56, id="body", leftPadding=0, rightPadding=0,
                           topPadding=0, bottomPadding=0)
        self.addPageTemplates([
            PageTemplate(id="cover", frames=[frame_cover], onPage=draw_cover),
            PageTemplate(id="body", frames=[frame_body], onPage=_header_footer),
        ])


# ------------------------------------------------------------------ content
def build_story():
    st = []
    st.append(NextPageTemplate("body"))
    st.append(Spacer(1, 1))
    st.append(PageBreak())

    # ================= abstract =================
    st.append(Paragraph('<font name="NotoSansKR-Bold" size="8" color="#8C6A2C">ABSTRACT · 초록</font>',
                        ParagraphStyle("ab_label", fontName="NotoSansKR-Bold", fontSize=8.5, leading=11,
                                       textColor=GOLD_DARK, spaceAfter=2)))
    st.append(Paragraph("초록", S["h1plain"]))
    st.append(Rule(64, 2.2, NAVY, 2, 9, "left"))
    st.append(P(
        "<b>단일 seed 한계 (최상단 명시).</b> 네 조건은 각각 seed 1개(142001–142004)로 실행되었고, 조건당 5모델은 그 한 seed의 확산(diffusion) 표본 5개 — "
        "<b>실질 n = 1/조건</b>이다. 조건 효과와 seed 효과는 분리되지 않으며, 이 논문의 모든 5/5·25/25 진술은 독립 검증 횟수가 아닌 "
        "<b>탐색적 기술 분리(exploratory descriptive separation)</b>다. 모든 pLDDT·PAE 값은 AF3 예측 신뢰도 지표이며 결합·촉매 측정값이 아니다.", "abstract"))
    st.append(P(
        "<b>배경.</b> Claude Conjecture #142(버전 1, 2026-12-17T16:20:24Z; <code>conjectures.claude.com/genome-gazing/142</code>; "
        "<code>content_sha256 97dfaa3d…0989a</code>; status conjecture/Open, section gene-editors)는 «기생성 와편모충 <i>Hematodinium</i>이 식물의 PPR 코드를 써서 "
        "미토콘드리아 RNA 편집 대상 아데노신을 선택할 수 있다»고 제안한다[1]. 동일 저자의 1단계 감사[9]는 공개 기록을 재검증했다: GEMP01 전사체"
        "(222,656개, EukProt v3 EP00397) 6-frame 스캔에서 PF13041 PPR 배열 + PF14424 deaminase + H-x-E…C-x-x-C 징크 모티프를 가진 <b>융합 family 13개</b>를 회수했고, "
        "대표 <b>GEMP01013975|+2는 576 aa</b>(PF13041 6반복, PF14424 12.3 bits, <b>HAE524…CISC549</b>; 선정 규칙: family 12의 stop 없는 576 aa 판 — 원문 cob 378 관련 610 aa 형제 GEMP01010681 포함; 최단 stop-free 융합은 아니며 548 aa GEMP01026414|+2가 더 짧음)이며, GenBank mRNA/DNA(HE610721–HE610773) 정렬로 "
        "<b>A→G 15부위</b>(cob 378은 HE610756·HE610757 이중 확인; cox1 592·1048 포함) + <b>cox1 C→U 4부위 후보</b>(cob 523·588 제외 권고, cox3 670 보류; Jackson et al. 2012 C→U 총 4개 집계, 전체 좌표 미공개)를 독립 확인했다. 2026-12-28 검색한 공개 인덱스에서 #142 선행 독립 감사는 <b>0팀</b>이었다"
        "(범위 한정 인덱스 진술; 우선권 주장 아님).", "abstract"))
    st.append(P(
        "<b>방법.</b> AlphaFold Server v3 복합체 작업 <b>4조건 × 5모델 = 20모델</b>, 전부 <code>useStructureTemplate: false</code>: "
        "(E) <b>cob378edit</b> — 576 aa GEMP01013975 + 12-nt RNA <code>AUCUUUAUUAUA</code>(cob 367–378, 편집 A 378) + ZN 1개, seed <b>142001</b>; "
        "(S) <b>cob378shuf</b> — 같은 단백질 + 조성 동일 셔플 <code>UUUUAUUAUCAA</code>(A4·U7·C1) + ZN, seed <b>142002</b>; "
        "(U) <b>cob382unedA</b> — 같은 단백질 + 비편집-A RNA <code>UUAUUAUAUUAA</code>(cob 371–382, A382 비편집, C=0) + ZN, seed <b>142003</b>; "
        "(A) <b>apo_ZN</b> — 단백질 + ZN만(RNA 없음), seed <b>142004</b>. "
        "출력 폴더 4개 모두 <code>templates/</code> 디렉터리 <b>0개</b>, 20/20 mmCIF에서 <code>_ma_template</code> 행 <b>0줄</b>. "
        "체인 동일성은 모델마다 mmCIF 서열과 full-data 토큰·원자 수로 assert했다: <b>A = 576-aa 단백질, B = ZN(1원자), C = 12-nt RNA</b>(RNA 작업). "
        "RNA 작업 3건 모두에서 AF3는 제출 순서(protein, RNA, ZN)와 달리 <b>체인을 재배치</b>해 A = 단백질, B = ZN, C = RNA가 되었다. 모든 지표는 mmCIF 좌표·full-data JSON·summary confidences에서 재계산했다. "
        "cob378edit 12-nt RNA는 난제 페이지 배치(편집 A 378 + 3-nt 간격)를 따른 가설 RNA이며, 576 aa 판독 일치로 검증되지 않았다.", "abstract"))
    st.append(P(
        f"<b>결과.</b> (1) <b>촉매 배치 미재현 — Zn 자리가 RNA에 닿지 않는다.</b> ZN→RNA 최인접 중원자 거리는 "
        f"cob378edit <b>{R('cob378edit','zn_rna_min','{:.1f}')} Å</b>, cob378shuf <b>{R('cob378shuf','zn_rna_min','{:.1f}')} Å</b>(apo는 RNA 없음)이다: 촉매 Zn 자리가 제안된 표적 염기에서 멀리 떨어져 있어, "
        f"모델은 아데노신이 deaminase 활성부위에 놓인 모습을 보여주지 않는다. unedA의 짧은 거리({R('cob382uneda','zn_rna_min','{:.1f}')} Å)는 deaminase 모듈의 예측 신뢰도가 낮을 때 "
        f"(pLDDT {R('cob382uneda','plddt_deam_module','{:.1f}')}; ZN {R('cob382uneda','plddt_zn','{:.1f}')})만 나타나는 저신뢰 deaminase 착시(low-confidence-deaminase artefact)이며 촉매적 결합이 아니다. "
        f"(2) <b>apo 대비 예측 신뢰도(pLDDT) 분기.</b> C-말단 deaminase 모듈(450–576, all-atom 평균 pLDDT)은 cob378edit <b>{R('cob378edit','plddt_deam_module','{:.1f}')}</b>, "
        f"cob378shuf <b>{R('cob378shuf','plddt_deam_module','{:.1f}')}</b>(둘 다 A4/U7/C1 RNA)인데, apo_ZN은 {R('apo','plddt_deam_module','{:.1f}')}이고 "
        f"cob382unedA(A5/U7, C=0 RNA)는 <b>{R('cob382uneda','plddt_deam_module','{:.1f}')}</b>로 예측 신뢰도가 낮다 — apo 대비 <b>+{DV['deam_module_plddt']['cob378edit']:.1f} / +{DV['deam_module_plddt']['cob378shuf']:.1f} vs {DV['deam_module_plddt']['cob382uneda']:.1f}</b> pLDDT. "
        f"ZN 이온 pLDDT도 같은 분기({R('cob378edit','plddt_zn','{:.1f}')} / {R('cob378shuf','plddt_zn','{:.1f}')} / {R('cob382uneda','plddt_zn','{:.1f}')} / apo {R('apo','plddt_zn','{:.1f}')}; "
        f"+{DV['zn_plddt']['cob378edit']:.1f} / +{DV['zn_plddt']['cob378shuf']:.1f} / {DV['zn_plddt']['cob382uneda']:.1f}). PPR 배열(50–265)은 4조건 모두 접혀 있고(86.9–91.9), cob378edit에서 가장 높다({R('cob378edit','plddt_ppr_array','{:.1f}')} vs 셔플 {R('cob378shuf','plddt_ppr_array','{:.1f}')}; 완전 범위 분리, 탐색적 기술). "
        f"<b>교란 주의:</b> edit·shuffle(A4/U7/C1)과 unedited(A5/U7, C=0)는 염기 조성·순서/문맥·seed(E/S 142001·142002 vs U 142003)가 동시에 다르고 C=0 조건은 단일 RNA 종뿐이므로, 사이토신 특이 효과와 분리할 수 없다 — <b>관찰된 RNA 조건 연관 변화(observed RNA-condition-associated change)</b>다. "
        f"(3) <b>RNA 계면.</b> A–RNA chain-pair ipTM은 {R('cob378edit','pair_iptm_A_RNA')}(edit), {R('cob378shuf','pair_iptm_A_RNA')}(shuf), {R('cob382uneda','pair_iptm_A_RNA')}(unedA); "
        f"PAE A→RNA 최소 {R('cob378edit','pae_min_A_to_RNA','{:.1f}')} / {R('cob378shuf','pae_min_A_to_RNA','{:.1f}')} / {R('cob382uneda','pae_min_A_to_RNA','{:.1f}')} Å; "
        f"PAE 중앙값 {R('cob378edit','pae_median_A_to_RNA','{:.1f}')} / {R('cob378shuf','pae_median_A_to_RNA','{:.1f}')} / {R('cob382uneda','pae_median_A_to_RNA','{:.1f}')} Å; "
        f"RNA pLDDT {R('cob378edit','plddt_rna','{:.1f}')} / {R('cob378shuf','plddt_rna','{:.1f}')} / {R('cob382uneda','plddt_rna','{:.1f}')}. "
        f"<b>cob378edit은 PAE 최소·PAE 중앙값·RNA pLDDT·PPR pLDDT·단백질 전체 pLDDT에서 셔플보다 높은 계면 예측 신뢰도를 보이고(각각 완전 범위 분리, 탐색적 기술; 분리 시 정확 순열확률 1/252 = 독립 검증 아님)</b>, "
        f"<b>A–RNA ipTM은 분리되지 않으며</b>(0.74에서 겹침; 23/25 교차쌍) <b>deaminase 모듈·ZN pLDDT는 오히려 셔플이 더 높다</b>({R('cob378shuf','plddt_deam_module','{:.1f}')} vs {R('cob378edit','plddt_deam_module','{:.1f}')}). "
        f"(4) <b><code>has_clash = 0.0</code>은 전역 임계치 플래그이며 겹침 없음 보증이 아니다:</b> 20/20 모델이 <code>has_clash = 0.0</code>(AF3 공식 정의상 한 체인 원자 50% 초과 또는 체인 쌍 100개 원자 초과가 충돌할 때만 상승)인데도 "
        f"15/15 RNA 모델에 2.0 Å 미만 단백질–RNA 중원자 쌍이 있다(11/15 &lt;1.5 Å; 151쌍 &lt;2.0 Å, 40쌍 &lt;1.5 Å; "
        f"최소 0.52 Å — edit m0 I49 CD1–U2 C4). 조건별 쌍 합: edit 42, shuffle 38, unedA 71; 다발 잔기 W120(59쌍), I49(14), H267(8), M300(8), R521(7) — 전역 충돌 임계치 이하의 국소 중첩. "
        f"(5) <b>정정(v1.2.0) — 판독틀 철회.</b> 종전의 «576 aa 단백질의 동일 간격 1-mismatch(4/5) 표적» 주장은 <b>철회</b>한다: 4/5 일치 <code>AUCUUUAU</code>는 610 aa 형제의 판독틀(GEMP01010681)이며, 576 aa AF3 입력에 적용하면 RNA 창이 2 nt 밀려 동일 간격 <code>CUUUAU</code>(2/5)다. 끝점 −3은 <code>UUUAUU</code>(1/5), 간격 5는 <code>AUCUUU</code>(4/5). cob 378은 원문에서 이미 <i>H. perezi</i> 융합 1위·<i>Hematodinium</i> sp. 상동체 2위 후보였다. 970 후보 선택 편향 귀무분석은 단순 mismatch 기반 표적 선정이 통계적 특이성이 없음을 보인다(11간격 탐색 98.48%; 관측 3 vs 기대 3.58, ≥3일 확률 73.71%) — 원문 커스텀 순위 검정을 반증하지는 않는다.", "abstract"))
    st.append(P(
        "<b>보충(v1.3.0) — AF3 교차 치환 대조 2조건 10모델.</b> <b>Edit_C3A</b>(편집 배경 cob 367–378, cob369 nt3 C→A, <code>AUAUUUAUUAUA</code>, seed 142001, 5모델)와 "
        "<b>Uned_A3C</b>(비편집 배경 cob 371–382, cob373 nt3 A→C, <code>UUCUUAUAUUAA</code>, seed 142003, 5모델)를 추가 실행했다(전부 template-free, 체인 검증, has_clash=0.0). "
        "두 12-nt 창은 cob 371–378 <b>8 nt 겹침</b>, 조건당 seed 1개(5확산 표본=의사반복), 배경–seed 교란 — <b>추론적 p-값 없음</b>. "
        "<b>동일 배경 치환 전후(중앙값):</b> Edit 원본 A–RNA ipTM <b>0.760</b>(평균 0.770; README 중앙값 오기 0.77→0.76 교정) → Edit_C3A <b>0.670</b>, Zn–RNA <b>48.35→48.36 Å(+0.01 Å)</b>; "
        "Uned 원본 <b>0.710</b> → Uned_A3C <b>0.730</b>, Zn–RNA <b>10.96→21.05 Å(+10.09 Å — 오히려 멀어짐)</b>. "
        "<b>Edit_C3A(48.36 Å)와 Uned_A3C(21.05 Å)의 27.31 Å 차이는 서로 다른 RNA 배경·seed 차이이며 A3C 치환 효과가 아니다.</b> "
        "Uned_A3C에서 Zn에 가장 가까운 염기는 치환한 <b>nt3(C)가 아니라 3′ 말단 nt11–12(A)</b>(nt11 2/5, nt12 3/5; 12.71–21.35 Å)이며 nt3(C)는 0/5(<b>36.21–41.48 Å</b>; 최근접 A보다 19.52–26.82 Å 멀다); 비편집 창 cob378은 <b>nt8(A)</b>(23.90–33.95 Å)이다. "
        "Edit_C3A는 nt12(A) 5/5가 최근접(46.08–49.03 Å)이고 nt3(A)는 71.55–76.67 Å이다. deaminase/ZN pLDDT는 위치 3 염기보다 <b>배경</b>을 따른다(Edit C3 79.58 / A3 83.30; Uned A3 43.54 / C3 54.90; apo 65.14). "
        "10/10 모델 has_clash=0.0이지만 10/10에 &lt;2.0 Å 국소 중첩(113쌍, 29쌍 &lt;1.5 Å, 최소 0.17 Å Edit_C3A m3 W120 CZ3–U5 N3). "
        "Boltz-2 교차 엔진: 전역 ipTM 중앙 차이 +0.014(평균 −0.023 방향 반전), pair [1][0] 중앙값 0.781 동일, Zn 기하학 미재현(AF3 48.36/21.05 Å vs Boltz-2 39.65/32.00 Å).", "abstract"))
    st.append(P(
        "<b>보충(v1.4.0) — 두 번째 독립 seed(142001) 재현 10모델.</b> 기존 비편집 배경 두 조건(cob382unedA·Uned_A3C)이 <b>이미 둘 다 seed 142003</b>이었음을 <code>verified_numbers.json</code>·<code>supplement_v1_3_0.json</code>에서 직접 확인했고, 같은 두 RNA를 <b>seed 142001</b>로 재실행했다: "
        "<b>Uned_orig_142001</b>(<code>UUAUUAUAUUAA</code>, cob382unedA RNA; 5모델)와 <b>Uned_A3C_142001</b>(<code>UUCUUAUAUUAA</code>, Uned_A3C RNA; 5모델) — 전부 template-free, 체인 검증, has_clash=0.0 10/10. "
        "<b>C 보유군 − A 보유군 계면 예측 신뢰도는 3/3 비교 모두 C 우세</b>(Edit 142001 ΔipTM +0.090·PAE −1.84 Å; Uned 142001 +0.060·−0.97 Å; Uned 142003 +0.020·−1.08 Å; ipTM 교차쌍 24/25·25/25·15/25; PAE 교차쌍 25/25·24/25·20/25) — "
        "단, C 증가·A 감소·국소 서열 변화 동시 발생, 단일 seed, 추론적 p-값 없음 → <b>독립 인과효과·통계적 유의성 미확정</b>. "
        "<b>Zn→RNA 촉매 거리 기각 유지:</b> seed 간 변동 Uned_orig <b>31.28 Å</b>(42.24 vs 10.96)·Uned_A3C <b>19.36 Å</b>(40.41 vs 21.05)가 치환 효과(−1.83 Å at 142001; +10.09 Å at 142003)보다 훨씬 크고, 최근접 염기는 nt11–12(A)이며 치환 nt3·cob378(nt8)은 0/5. "
        "<b>deaminase/ZN pLDDT는 seed 의존성이 크다:</b> 같은 A5/U7·C=0 RNA가 deaminase 중앙 pLDDT <b>43.54(142003) → 75.82(142001)</b>, Uned_A3C <b>54.90 → 75.94</b>; seed 142001에서는 네 조건 모두 높다(75.8–83.3) → 낮은 unedA branch는 <b>seed 142003 특이적</b>. "
        "10/10 모델 has_clash=0.0이지만 10/10에 &lt;2.0 Å 국소 중첩(121쌍, 41쌍 &lt;1.5 Å, 최소 0.16 Å Uned_orig_142001 m4 W120 CH2–A3 C6).", "abstract"))
    st.append(P(
        "<b>결론.</b> AF3는 12-nt RNA를 GEMP01013975의 PPR 배열 면에 놓지만(A–RNA ipTM 0.66–0.80, PAE 최소 3.0–5.3 Å), "
        "<b>촉매 Zn 자리는 RNA에 닿지 않는다</b>(cob378edit ZN→RNA 45.6–49.1 Å; shuffle 32.2–39.7 Å): <b>촉매 배치 미재현</b>이며, unedA의 짧은 거리(5.8–13.6 Å)는 "
        "저신뢰 deaminase 착시(low-confidence-deaminase artefact)다. apo 대비 pLDDT 분기는 관찰된 RNA 조건과 연관된다 — "
        "<b>A4/U7/C1 RNA 두 조건(edit +14.4, shuffle +15.8)은 C-말단 deaminase 모듈과 Zn의 예측 신뢰도 상승</b>, "
        "<b>A5/U7·C=0 비편집-A RNA는 예측 신뢰도 하락(−21.4)</b> — 그러나 조건 간 염기 조성·순서/문맥·seed가 동시에 다르므로 이는 관찰된 RNA 조건 연관 변화이며 사이토신 특이 효과가 아니고, C=0 조건은 단일 RNA 종뿐이다. "
        "데이터는 염기 특이적 인식을 보이지 않는다: edit와 shuffle은 A–RNA ipTM 범위가 같고(0.74–0.80 vs 0.73–0.74), shuffle의 deaminase 모듈 pLDDT가 edit보다 높으며, cob378edit에서도 Zn은 RNA에서 "
        "45.6–49.1 Å 떨어져 있다. cob 378 RNA는 가설 RNA이며, 576 aa 동일 간격 1-mismatch(4/5) 주장은 <b>철회</b>됐다(4/5는 610 aa 형제 판독틀; 576 aa 동일 간격 2/5; §3.8 표 10a). 원문의 커스텀 점수화(3/17·7/15·5/16 일치)는 "
        "공개 페이지만으로 재현되지 않는다. 정확한 주장은 <b>«in silico에서 A4/U7/C1 12-nt RNA 조건이 Zn 자리가 온전한 PPR–deaminase 모듈의 높은 예측 신뢰도와 상관된다; "
        "그러나 Zn 자리는 RNA에서 45.6–49.1 Å 떨어져 있고, 이 모델은 염기 특이적 RNA 인식·활성부위 배치·촉매를 입증하지 않는다»</b>까지다. 습식 실험 없음.", "abstract"))
    st.append(Spacer(1, 2))
    st.append(P(
        "<b>키워드:</b> Claude Conjecture #142 · <i>Hematodinium</i> · PPR–deaminase 융합 · PF13041 · PF14424 · GEMP01013975 · HAE524…CISC549 · "
        "미토콘드리아 RNA 편집 · AlphaFold 3 · AlphaFold Server · 템플릿-프리 · 조성 동일 셔플 대조 · apo 기저 · 구조 감사", "kw"))
    st.append(Spacer(1, 8))

    docinfo = [
        ["항목", "값"],
        ["제목", "Claude Conjecture #142 독립 컴퓨테이션 감사 — Hematodinium PPR–deaminase 융합 GEMP01013975: 편집-A · 조성 동일 셔플 · 비편집-A 12-nt RNA vs apo_ZN, AF3 4조건 20모델 + v1.3.0 보충: 교차 치환 Edit_C3A·Uned_A3C 2조건 10모델 + v1.4.0 보충: 두 번째 독립 seed(142001) 재현 Uned_orig·Uned_A3C 2조건 10모델 (template-free)"],
        ["저자 · ORCID", "Gilboda (@gilboda1), Ph.D. · ORCID 0009-0007-7658-6561"],
        ["버전 · 자원 유형", f"{VERSION} (로컬 보충 — 미배포; GitHub main v1.1.0; 공개 기록 v1.0.0) · <b>프리프린트(Preprint)</b> — 컴퓨테이션 기반, 동료심사 전, 습식 실험 없음 · <code>publish/conj142-ppr-deaminase-audit/</code>"],
        ["상태 · DOI", "v1.4.0 로컬 보충(2026-12-29 21:00 KST; 미배포 — GitHub main은 v1.1.0 유지; <b>Release v1.0.0·기존 DOI 무변경, v1.2.0·v1.3.0·v1.4.0 Release·Zenodo 없음</b>). 본편 v1.2.0 20모델·v1.3.0 보충 10모델 수치는 무변경. 공개 기록 v1.0.0: GitHub Release v1.0.0(id 500478475) · Zenodo record 25708579(Version DOI 10.5281/zenodo.25708579; Concept DOI 10.5281/zenodo.25708578). 동반 방법론 프리프린트: DOI 10.5281/zenodo.25705162 (참조 문헌 [10])"],
        ["<b>업데이트</b>", f"<b>업데이트: {UPDATE_TS}</b>"],
        ["데이터 기준일", "2026-12-28 (KST): Phase 1 공개 스냅샷 + AF3 본편 4작업 출력 저장 · 2026-12-29 (KST): v1.3.0 보충 AF3 2작업(Edit_C3A·Uned_A3C) 및 v1.4.0 보충 AF3 2작업(Uned_orig_142001·Uned_A3C_142001, seed 142001) 출력 저장"],
        ["난제", "Claude Conjecture <b>#142</b> · 버전 1 (2026-12-17T16:20:24Z) · <b>conjecture (Open)</b> · section gene-editors · <code>content_sha256 97dfaa3d…0989a</code> · 관련 174, 93, 84, 148"],
        ["대표 단백질", "<code>GEMP01013975|+2</code> (GEMP01 TSA; EukProt v3 EP00397, Hematodinium sp. SG-2012), 576 aa · PF13041 6반복(state-7 앵커 52/88/123/159/196/232) · PF14424 534–569 (12.3 bits) · Zn 모티프 HAE524…CISC549–552 · 선정 규칙: family 12의 stop 없는 576 aa 판(원문 cob 378 관련 610 aa 형제 GEMP01010681 포함); 최단 stop-free 융합은 아님(548 aa GEMP01026414|+2가 더 짧음)"],
        ["AF3 입력", "제출 <b>8작업 JSON</b>(v3, dialect <code>alphafoldserver</code>, 전부 <code>useStructureTemplate: false</code>): 본편 4작업 — cob378edit(<b>142001</b>), cob378shuf(<b>142002</b>), cob382unedA(<b>142003</b>), apo_ZN(<b>142004</b>) 각 5모델 = <b>20모델</b>; v1.3.0 보충 2작업 — Edit_C3A(<b>142001</b>, <code>AUAUUUAUUAUA</code>), Uned_A3C(<b>142003</b>, <code>UUCUUAUAUUAA</code>) 각 5모델 = <b>10모델</b>; v1.4.0 보충 2작업 — Uned_orig_142001(<b>142001</b>, <code>UUAUUAUAUUAA</code>), Uned_A3C_142001(<b>142001</b>, <code>UUCUUAUAUUAA</code>) 각 5모델 = <b>10모델</b>; 합계 <b>40모델</b>"],
        ["템플릿", "<b>8개 출력 폴더 모두 <code>templates/</code> 없음; 40/40 mmCIF에서 <code>_ma_template</code> 행 0</b> (본편 4/4 + v1.3.0 2/2 + v1.4.0 2/2 요청 <code>useStructureTemplate: false</code>)"],
        ["체인 귀속 (모델별 검증)", "<b>A = 단백질(576 aa) · B = ZN(1원자) · C = 12-nt RNA(RNA 작업)</b> — 본편 RNA 3작업 + v1.3.0 보충 2작업 + v1.4.0 보충 2작업 모두 입력 순서(protein, RNA, ZN)와 달리 <b>체인 재배치</b>(A=단백질, B=ZN, C=RNA); 40/40 모델 검증"],
        ["라이선스", "문서·표·그림·스크립트·파생 데이터 CC BY 4.0 (<code>LICENSE</code>, <code>LICENSE-DATA</code>) · AF3 파생 지표는 AlphaFold Server Output Terms of Use(<code>terms_of_use.md</code>)"],
        ["정직성 고지", "검색된 공개 인덱스에서 #142 선행 감사 0팀(우선권 주장 아님); 습식 실험 없음; <b>cob 378 RNA는 가설 RNA — 576 aa 동일 간격 1-mismatch(4/5) 주장은 v1.2.0에서 철회(576 aa 동일 간격 CUUUAU 2/5; 4/5는 610 aa 형제 판독틀); cob 378은 원문 기지 후보</b>; 단일 seed(5 확산 표본 = 실질 n=1/조건; 5/5·25/25는 탐색적 기술 분리); edit vs shuf A–RNA ipTM 미분리·deaminase/ZN pLDDT는 셔플 우세; <b>Zn→RNA 45.6–49.1 Å(edit) — 촉매 배치 미재현</b>; unedA 5.8–13.6 Å는 저신뢰 deaminase 착시(low-confidence-deaminase artefact); edit/shuffle(A4/U7/C1) vs unedited(A5/U7, C=0)는 조성·순서/문맥·seed 동시 교란 + C=0 RNA 1종뿐 — 관찰된 RNA 조건 연관 변화(사이토신 특이 아님); <code>has_clash = 0.0</code>은 전역 임계치 플래그이며 겹침 없음 보증 아님(15/15 RNA 모델 &lt;2.0 Å 국소 중첩); 원문 3/17·7/15·5/16 미재현; 편집 부위 A→G 15 유지·cox1 C→U 4 후보·cob 523/588 제외 권고·cox3 670 보류; 970 후보 귀무분석(단순 mismatch 선정 특이성 없음 — 원문 커스텀 검정 반증 아님); <b>v1.3.0 보충</b>: 단일 seed·의사반복, 8-nt 창 겹침(cob 371–378), 배경–seed 교란, 추론적 p-값 없음; A3C는 원본 대비 Zn–RNA +10.09 Å 멀어짐(Edit_C3A +0.01 Å), 최근접 염기는 nt11–12(A)이며 치환 nt3(C) 0/5, 27.31 Å Edit_C3A–Uned_A3C 차이는 배경·seed 차이(A3C 효과 아님); 10/10 has_clash=0.0이나 10/10 &lt;2.0 Å 국소 중첩(113쌍, 최소 0.17 Å); Boltz-2 Zn 기하 미재현; <b>v1.4.0 보충</b>: 기존 cob382unedA·Uned_A3C는 둘 다 seed 142003 → seed 142001 Uned_orig_142001·Uned_A3C_142001은 두 번째 독립 seed 재현(10모델); C 보유군 − A 보유군 계면 신뢰도 3/3 양(ΔipTM +0.090/+0.060/+0.020; PAE −1.84/−0.97/−1.08 Å; 교란, 인과 아님); Zn→RNA seed 변동 31.28/19.36 Å ≫ 치환, 최근접 nt11–12(A)이며 nt3·cob378 0/5; deaminase/ZN pLDDT seed 의존(Uned_orig 43.54→75.82; Uned_A3C 54.90→75.94; 낮은 unedA branch는 seed 142003 특이적); 10/10 has_clash=0.0이나 10/10 &lt;2.0 Å 국소 중첩(121쌍, 41쌍 &lt;1.5 Å, 최소 0.16 Å); 추론적 p-값 없음"],
    ]
    st.append(table_block(1, "문서 정보", make_table(docinfo, [82, 421], font_size=6.8, leading=9.0)))

    verhist = [
        ["버전", "작성일 · 업데이트", "내용"],
        ["<b>v1.4.0</b>", f"2026-12-29<br/><b>업데이트: {UPDATE_TS}</b>",
         "<b>로컬 보충 — 미배포; GitHub main은 v1.1.0 유지; Release v1.0.0·기존 DOI 무변경; v1.4.0 Release·Zenodo 없음.</b> "
         "두 번째 독립 seed(<b>142001</b>) 재현 2조건 × 5모델 = 10모델: Uned_orig_142001(<code>UUAUUAUAUUAA</code>, = cob382unedA RNA), Uned_A3C_142001(<code>UUCUUAUAUUAA</code>, = Uned_A3C RNA) — template-free, 체인 검증. "
         "<b>Seed 정정:</b> 기존 cob382unedA(v1.2.0)·Uned_A3C(v1.3.0)는 둘 다 이미 seed 142003이었음(직접 확인). "
         "<b>C 보유군 − A 보유군 계면 신뢰도 3/3 양</b>(ΔipTM +0.090/+0.060/+0.020; ΔPAE −1.84/−0.97/−1.08 Å; RNA pLDDT +7.81/+6.28/+6.51; ipTM 교차쌍 24/25·25/25·15/25; PAE 교차쌍 25/25·24/25·20/25) — C 증가·A 감소·국소 서열 변화 동시, 인과효과·유의성 미확정. "
         "<b>Zn→RNA 기각 유지:</b> seed 변동 31.28/19.36 Å ≫ 치환 효과 −1.83/+10.09 Å; 최근접 nt11–12(A), nt3·cob378 nt8 0/5. "
         "<b>deaminase/ZN pLDDT seed 의존:</b> Uned_orig 43.54→75.82; Uned_A3C 54.90→75.94; ZN 51.65→81.40, 62.07→80.57; seed 142001 네 조건 모두 75.8–83.3 → 낮은 unedA branch는 seed 142003 특이적. "
         "10/10 has_clash=0.0이나 10/10 &lt;2.0 Å 국소 중첩(121쌍, 41쌍 &lt;1.5 Å, 최소 0.16 Å, W120 59쌍). v1.3.0 「반대 방향」 문구 교정. 본편 v1.2.0·v1.3.0 수치 무변경."],
        ["<b>v1.3.0</b>", f"2026-12-29<br/><b>업데이트: 2026-12-29 13:30 KST</b>",
         "<b>로컬 보충 — 미배포; GitHub main은 v1.1.0 유지; Release v1.0.0·기존 DOI 무변경; v1.3.0 Release·Zenodo 없음.</b> "
         "AF3 교차 치환 대조 2조건 × 5모델 = 10모델 추가: Edit_C3A(편집 배경, cob369 nt3 C→A, <code>AUAUUUAUUAUA</code>, seed 142001), Uned_A3C(비편집 배경, cob373 nt3 A→C, <code>UUCUUAUAUUAA</code>, seed 142003) — 전부 template-free, 체인 검증, has_clash=0.0. "
         "동일 배경 치환 전후: Edit ipTM <b>0.760</b>(평균 0.770)→<b>0.670</b>, Zn–RNA <b>48.35→48.36 Å(+0.01 Å)</b>; Uned ipTM <b>0.710</b>→<b>0.730</b>, Zn–RNA <b>10.96→21.05 Å(+10.09 Å — 오히려 멀어짐)</b>. "
         "최근접 염기는 3′ 말단 <b>nt11–12(A)</b>(치환 nt3(C) 0/5, 36.21–41.48 Å); Edit_C3A–Uned_A3C의 27.31 Å 차이는 배경·seed 차이이며 A3C 효과가 아님. deaminase/ZN pLDDT는 위치 3 염기보다 배경을 따름(Edit C3 79.58/A3 83.30; Uned A3 43.54/C3 54.90). "
         "추론적 p-값 없음; 10/10 <2.0 Å 국소 중첩(113쌍, 29쌍 &lt;1.5 Å, 최소 0.17 Å); Boltz-2 교차 엔진 전역 ipTM 중앙 +0.014·평균 −0.023(방향 반전), pair [1][0] 0.781 동일, Zn 기하 미재현; README ipTM 중앙값 0.77→0.76(평균 0.77) 교정. 본편 v1.2.0 20모델 수치 무변경."],
        ["<b>v1.2.0</b>", "2026-12-28<br/><b>업데이트: 2026-12-28 23:20 KST</b>",
         "<b>로컬 개정 — 미배포; GitHub main은 v1.1.0 유지; Release v1.0.0·기존 DOI 무변경; v1.2.0 Release·Zenodo 없음.</b> "
         "독립 수리·통계 감사(2026-12-28 21:59 KST, 기준 commit cffb921b) 반영: (i) 판독틀 철회 — 576 aa 동일 간격 1-mismatch(4/5) 주장 철회(610 aa AUCUUUAU 4/5; 576 aa 동일 간격 CUUUAU 2/5; 끝점 −3 UUUAUU 1/5; 간격 5 AUCUUU 4/5); cob 378은 원문 기지 후보; (ii) 편집 부위 감사 — A→G 15 유지(cob 378 HE610756·HE610757), cox1 C→U 4 후보, cob 523·588 제외 권고, cox3 670 보류; (iii) 970 후보 선택 편향 귀무분석 추가; (iv) 코드 오기 교정 — deaminase 교차쌍 0/25→2/25, 잔기 접촉 빈도 반올림 3잔기·평균 비반올림 재계산, PF14424 44 domain 중 E≤1e-3 29/44, 대표 선정 문구, 그림·JSON 잔존 용어 정리, 06·07 수정; (v) 예정 대조 Edit_C3A·Uned_A3C 미실행 표기. AF3 20모델 수치는 반올림 파생 잔기 프로파일 외 무변경."],
        ["<b>v1.1.0</b>", "2026-12-28<br/><b>업데이트: 2026-12-28 20:45 KST</b>",
         "<b>Major Revision — GitHub main 반영(Release v1.0.0·기존 DOI 무변경; v1.1.0 Release·Zenodo 없음).</b> "
         "용어 교정(pLDDT 차이 → 예측 신뢰도 상승/하락; RNA 조건 차이 → 관찰된 RNA 조건 연관 변화 + 교란 주의(조성·순서/문맥·seed; C=0 RNA 1종뿐)), "
         "<code>has_clash = 0.0</code>을 전역 충돌 임계치 이하 국소 중첩으로 재정의, 단일 seed(5 확산 표본 = 실질 n=1/조건) 한계 최상단 명시, "
         "촉매 Zn→RNA 거리 45.6–49.1 Å를 최우선 기전 반증 포인트로 격상(촉매 배치 미재현). v1.0.0 과학 수치 무변경; 국문 PDF 재빌드(전 페이지 스탬프 갱신)."],
        ["<b>v1.0.0</b>", "2026-12-28<br/><b>업데이트: 2026-12-28 16:15 KST</b>",
         "초기 빌드 — GitHub 공개·Release v1.0.0(id 500478475)·Zenodo record 25708579(Version DOI 10.5281/zenodo.25708579; Concept DOI 10.5281/zenodo.25708578). "
         "Phase 1 재검증 스냅샷(융합 family 13개; GEMP01013975|+2 576 aa, PF13041 6반복, PF14424 12.3 bits, HAE524…CISC549; GenBank 확인 A→G 15 + C→U 7; 선행 감사 0팀). "
         "<b>AF3 4조건 × 5모델 = 20모델</b>(cob378edit 142001; cob378shuf 142002; cob382unedA 142003; apo_ZN 142004) — 전부 <code>useStructureTemplate: false</code>, "
         "<code>_ma_template</code> 0행; 출력 mmCIF·토큰 수로 체인 귀속 확인(B=ZN, C=RNA 재배치 적발 포함). "
         "전 지표 원시 출력에서 재계산 → <code>results/verified_numbers.json</code> (+ CSV). 그림 1–3(300 dpi PNG+PDF), 20모델 전체 표(부록 A), 판정표(부록 B), 용어(부록 C), 국문 PDF."],
        ["—", f"<b>{UPDATE_TS}</b>",
         "문서 최종 업데이트 시각 — 표지·문서정보표(표 1)·모든 페이지 머리글/꼬리글·본 버전 이력에 동일 기재. ORCID 0009-0007-7658-6561; AF3 8작업(40모델) 실행 명시."],
    ]
    st.append(table_block(2, "버전 이력", make_table(verhist, [40, 102, 361], font_size=6.8, leading=9.0)))

    # ================= Ⅰ. 서론 =================
    st.extend(h1("Ⅰ", "서론"))
    st.extend(h2("1.1 난제 #142와 원문이 주장하는 것"))
    st.append(P(
        "Claude Conjecture #142(Anthropic, 버전 1, 2026-12-17T16:20:24Z; <code>conjectures.claude.com/genome-gazing/142</code>; status conjecture/Open; "
        "section gene-editors; <code>content_sha256 97dfaa3dcb8f992d543e3be781dfd8a21893b7d70157d0113f035a79d240989a</code>)는 "
        "«기생성 와편모충이 식물의 PPR 코드를 써서 미토콘드리아 RNA 편집을 위한 아데노신을 선택할 수 있다»고 적는다[1]. 카드 요지는 "
        "«<i>Candidate mitochondrial RNA editors — 식물에서 알려진 RNA 인식 코드 아래에서, 소수 융합 단백질의 반복이 편집된 아데노신 바로 상류 염기와 맞는다</i>»이다. "
        "원문 요약은 <i>Hematodinium</i> 미토콘드리아 mRNA의 광범위한 편집[2], PPR 단백질 역할의 미해결[3–5], 식물 PPR 반복의 편집 상류 서열 특정[8], "
        "그리고 한 <i>Hematodinium</i> 전사체의 PPR–deaminase 융합에 식물 코드를 적용해 약 1,100개 편집 대상 아데노신 중 각 융합이 고를 것을 예측했다고 말한다. "
        "세 가지 반복 탐색 프로그램으로 <b>3/17, 7/15, 5/16 융합</b>이 편집된 아데노신에 일치(기대 0.56, 1.0–1.5, 0.37)했고 <b>cox1 427·592·1048</b>이 반복 등장했다고 보고하지만, "
        "그 페이지는 융합 서열·반복 경계·점수 함수·귀무분포를 공개하지 않으며 <b>구조 예측은 전혀 보고하지 않는다</b>.", "body"))
    st.extend(h2("1.2 이 감사의 범위 — 4조건 × 5모델 = 20모델"))
    st.append(P(
        "1단계 감사[9](패키지 <code>docs/phase1-audit-2026-12-28.md</code>; 기계판독 스냅샷 <code>data/phase1/</code>)는 원자료를 확보해 공개 기록을 재확인했다. "
        "EukProt v3 EP00397은 GEMP01 TSA(222,656 전사체, 246.5 Mb)이고, 6-frame PF14424 스캔 후 PF13041/PF01535/PF12854/PF13812 스캔으로 "
        "PF13041 ≥4 반복 + PF14424 ≥10 bits + H-x-E…C-x-x-C를 가진 <b>융합 family 13개</b>를 회수했다. AF3에 쓴 대표는 <b>GEMP01013975|+2</b>(576 aa, 내부 stop 0)로, "
        "PF13041 6반복(state-7 앵커 52/88/123/159/196/232), <b>PF14424 domain 12.3 bits</b>(534–569), 징크 모티프 <b>HAE524…CISC549</b>, "
        "보수적 7쌍 코드 판독 <code>5′-AUCU?C-3′</code>을 가진다(선정 규칙: family 12의 stop 없는 576 aa 판 — 원문 cob 378 관련 610 aa 형제 GEMP01010681 포함; 최단 stop-free 융합은 아님, 548 aa GEMP01026414|+2가 더 짧음). GenBank DNA/mRNA 쌍 HE610721–HE610773은 <b>A→G 15부위</b>(cob 378은 HE610756·HE610757 이중 확인; cox1 592·1048 포함)와 <b>cox1 C→U 4부위 후보</b>(cob 523·588 제외 권고, cox3 670 보류; §3.8 표 10b)를 독립 확인했고, "
        "AFDB 템플릿 순환성 점검은 A0A813FCG5에 비-deaminase 템플릿(5A79, 1ZU1)만 있으며 toxin-type deaminase A0A1Q4R5D6와의 TM-align <b>0.816 / 0.551</b>을 재현했다. "
        "<b>원문의 커스텀 순위 통계(3/17·7/15·5/16)는 점수화 프로그램과 귀무모델이 비공개여서 재현하지 못했다.</b> "
        "이 논문은 그 구조적 부분의 2단계 계산 검정이다: AF3 4작업 × 5모델 = <b>20모델</b>(전부 template-free; 조건당 seed 1개 = 실질 n=1/조건)을 돌리고, 모든 수치를 패키지 스크립트로 출력 mmCIF·full-data·summary에서 재계산했다. "
        "설계는 12-nt RNA만 다른 세 RNA 작업(모두 ZN 1개 포함 — cob378edit 편집-A 가설 표적 A4/U7/C1, cob378shuf 조성 동일 셔플 A4/U7/C1, cob382unedA 비편집-A 대조 A5/U7·C=0)과 "
        "pLDDT 분기의 기저가 되는 <b>apo_ZN</b>(단백질+ZN, RNA 없음)이다. edit·shuffle과 unedited는 염기 조성·순서/문맥·seed(142001/142002 vs 142003)가 동시에 다르고, C=0 조건은 단일 RNA 종뿐이다. "
        "<b>v1.3.0 보충</b>은 예정 대조 Edit_C3A·Uned_A3C 2조건 × 5모델 = <b>10모델</b>을 추가해 같은 배경 안에서 위치 3 염기 치환 전후를 비교한다(본편 v1.2.0 20모델 수치 무변경; 상세 부록 D). "
        "<b>v1.4.0 보충</b>은 두 비편집 배경 RNA를 <b>두 번째 독립 seed(142001)</b>로 재실행한 Uned_orig_142001·Uned_A3C_142001 2조건 × 5모델 = <b>10모델</b>을 추가한다(본편·v1.3.0 수치 무변경; 패키지 총 <b>8작업 40모델</b>; 상세 부록 E).", "body"))

    # ================= Ⅱ. 방법 =================
    st.extend(h1("Ⅱ", "방법"))
    st.extend(h2("2.1 Phase 1 — 공개 기록 재검증 (패키지 스냅샷)"))
    st.append(P(
        "Phase 1은 ENA/NCBI TSA(GEMP01 = GEMP01000001–GEMP01222656), NCBI GenBank(<code>HE610721</code>–<code>HE610773</code>), Pfam HMM(PF14424, PF13041, PF01535, PF12854, PF13812), "
        "AlphaFold DB(<code>A0A813FCG5</code>, <code>A0A1Q4R5D6</code>), 난제 페이지 JSON(<code>page-142-v1.json</code>)을 조회하고 로컬 HMM 스캔(pyhmmer)·6-frame 번역·ORF 복원·군집·정렬을 수행했다. "
        "§3.1의 모든 Phase 1 수치는 <code>data/phase1/</code> 스냅샷과 1단계 감사 보고서에서 읽었고 손으로 옮겨 적지 않았다.", "body"))
    st.extend(h2("2.2 AlphaFold Server 작업·입력·템플릿-프리 검증·체인 동일성"))
    st.append(P(
        "AlphaFold Server(dialect <code>alphafoldserver</code>, version 3)에 복합체 작업 8건을 제출했다(본편 4건 + v1.3.0 보충 2건 + v1.4.0 보충 2건). 단백질 1체인, <code>useStructureTemplate: false</code>, 작업당 5모델. "
        "패키지 <code>inputs/</code> JSON 8종은 각 작업의 <code>job_request.json</code>과 파싱 동등(본편 4/4: <code>results/verified_numbers.json → input_checks</code>; v1.3.0 보충 2/2: <code>results/supplement_v1_3_0.json → input_checks</code>; v1.4.0 보충 2/2: <code>results/supplement_v1_4_0.json → input_checks</code>)이다.", "body"))
    t_in = [
        ["키", "작업 이름 · seed", "입력 → 출력 체인 (mmCIF 검증)", "서열 · 특징", "토큰", "모델"],
        ["<b>E</b>", "<code>AF3_142_G13975_cob378edit_ZN</code> · <b>142001</b>", "단백질 + RNA 12 nt + ZN → <b>A=단백질 · B=ZN · C=RNA</b> (재배치)", "cob 367–378 편집-A RNA <code>AUCUUUAUUAUA</code> (A4/U7/C1)", "589", "5"],
        ["<b>S</b>", "<code>AF3_142_G13975_cob378shuf_ZN</code> · <b>142002</b>", "단백질 + RNA 12 nt + ZN → <b>A=단백질 · B=ZN · C=RNA</b> (재배치)", "조성 동일 셔플 <code>UUUUAUUAUCAA</code> (A4/U7/C1)", "589", "5"],
        ["<b>U</b>", "<code>AF3_142_G13975_cob382unedA_ZN</code> · <b>142003</b>", "단백질 + RNA 12 nt + ZN → <b>A=단백질 · B=ZN · C=RNA</b> (재배치)", "cob 371–382 비편집-A RNA <code>UUAUUAUAUUAA</code> (A5/U7, C=0)", "589", "5"],
        ["<b>A</b>", "<code>AF3_142_G13975_apo_ZN</code> · <b>142004</b>", "단백질 + ZN → <b>A=단백질 · B=ZN</b>", "apo 단백질 + ZN 1개 (RNA 없음)", "577", "5"],
        ["<b>E3A</b>", "<code>AF3_142_G13975_Edit_C3A_ZN</code> · <b>142001</b>", "단백질 + RNA 12 nt + ZN → <b>A=단백질 · B=ZN · C=RNA</b> (재배치)", "v1.3.0 보충: cob 367–378 + cob369 nt3 C→A <code>AUAUUUAUUAUA</code> (A5/U7/C0)", "589", "5"],
        ["<b>U3C</b>", "<code>AF3_142_G13975_Uned_A3C_ZN</code> · <b>142003</b>", "단백질 + RNA 12 nt + ZN → <b>A=단백질 · B=ZN · C=RNA</b> (재배치)", "v1.3.0 보충: cob 371–382 + cob373 nt3 A→C <code>UUCUUAUAUUAA</code> (A4/U7/C1; cob378=nt8)", "589", "5"],
        ["<b>U1</b>", "<code>AF3_142_G13975_Uned_orig_ZN_seed142001</code> · <b>142001</b>", "단백질 + RNA 12 nt + ZN → <b>A=단백질 · B=ZN · C=RNA</b> (재배치)", "v1.4.0 보충: cob382unedA와 같은 RNA <code>UUAUUAUAUUAA</code> (A5/U7, C=0), 두 번째 seed 142001", "589", "5"],
        ["<b>U1C</b>", "<code>AF3_142_G13975_Uned_A3C_ZN_seed142001</code> · <b>142001</b>", "단백질 + RNA 12 nt + ZN → <b>A=단백질 · B=ZN · C=RNA</b> (재배치)", "v1.4.0 보충: Uned_A3C와 같은 RNA <code>UUCUUAUAUUAA</code> (A4/U7/C1; cob378=nt8), 두 번째 seed 142001", "589", "5"],
    ]
    st.append(table_block(3, "AF3 입력과 조건별 출력 체인 — 본편 4조건(20모델) + v1.3.0 보충 2조건(10모델) + v1.4.0 보충 2조건(10모델); 전부 <code>useStructureTemplate: false</code>",
                          make_table(t_in, [22, 122, 106, 152, 26, 22], font_size=5.6, leading=7.5)))
    st.append(P(
        "<b>서열.</b> 단백질(576 aa, GEMP01013975|+2; ORF 서열 SHA-256 <code>ba4321834674…1069e</code>): "
        "<font name='NotoSansKR' size='5.6'>" + D["protein"]["sequence"] + "</font><br/>"
        "RNA(각 12 nt): cob378edit <code>AUCUUUAUUAUA</code>(cob 367–378; cob 378은 HE610756·HE610757 모두 DNA A 확인), cob378shuf <code>UUUUAUUAUCAA</code>(조성 A4/U7/C1 동일), "
        "cob382unedA <code>UUAUUAUAUUAA</code>(cob 371–382, A382 비편집, A5/U7). <b>판독틀 교정(v1.2.0):</b> 편집 표적 8-mer(cob 367–374 <code>ATCTTTAT</code>)가 보수적 코드 판독 <code>AUCU?C??</code>와 "
        "4/5 일치(1 mismatch, 372 C↔U)한다는 설명은 <b>610 aa 형제</b> 판독열 기준이었다. 이를 576 aa AF3 입력 단백질에 적용하면 RNA 창이 2 nt 밀려 576 aa 동일 간격 판독열 <code>AUCU?C</code>와는 <code>CUUUAU</code>(2/5)만 일치한다(끝점 −3 <code>UUUAUU</code> 1/5; 간격 5 <code>AUCUUU</code> 4/5; §3.8 표 10a). "
        "따라서 이 RNA는 <b>가설 RNA</b>이며 576 aa 판독 일치로 검증되지 않았다.", "body"))
    st.append(P(
        "<b>템플릿-프리 검증.</b> 제출 작업 요청 8/8에서 <code>useStructureTemplate: false</code>; 출력 폴더 8개 모두 <code>templates/</code> 없음; "
        "40모델 mmCIF 전부에서 문자열 <code>_ma_template</code>이 <b>0회</b>(스크립트로 행별 확인).", "body"))
    t_ch = [
        ["역할", "출력 체인 (mmCIF)", "근거 (40/40 모델)", "토큰 · 원자", "판정"],
        ["단백질", "A", "CA 원자 서열 = GEMP01013975|+2 (576 aa) 완전 일치", "576 · 4420", "통과"],
        ["ZN 이온", "B", "모델마다 ZN 원자 정확히 1개 (원소 ZN)", "1 · 1", "통과"],
        ["RNA (E, S, U / E3A, U3C / U1, U1C)", "C", "P 원자 서열 = 입력 12-nt RNA (A/C/G/U)", "12 · 249–251", "통과"],
    ]
    st.append(table_block(4, "체인 동일성 검증 — 출력 mmCIF 서열과 full-data 토큰·원자 수로 확인(본편 20/20 + v1.3.0 10/10 + v1.4.0 10/10 = 40/40 모델)",
                          make_table(t_ch, [56, 56, 218, 80, 36], font_size=6.4, leading=8.6)))
    st.append(P(
        "<b>체인 재배치 적발.</b> RNA 작업 7건(본편 3 + v1.3.0 2 + v1.4.0 2)의 제출 순서는 단백질, RNA, ZN(3개 엔티티)이었지만 출력 mmCIF는 "
        "<b>A = 단백질, B = ZN(1원자), C = RNA(12 nt)</b>이다. apo 작업은 A = 단백질, B = ZN이다. 모든 역할 기반 지표(단백질–RNA, ZN–RNA, ZN–단백질)는 입력 순서를 가정하지 않고 "
        "검증된 역할 지도로 계산했다. "
        "<b>v1.3.0 보충 작업.</b> <code>AF3_142_G13975_Edit_C3A_ZN</code>(seed 142001; <code>AUAUUUAUUAUA</code>)과 <code>AF3_142_G13975_Uned_A3C_ZN</code>(seed 142003; <code>UUCUUAUAUUAA</code>) — 입력 JSON은 <code>inputs/</code>에 패키지, 요청과 파싱 동등 2/2, template-free, 체인 검증 10/10(토큰 589; 원자 A 4420, B 1, C 251/249). 원시 출력은 <code>tmp/af3_today/142_Edit_C3A</code>·<code>142_Uned_A3C</code>에서 <code>scripts/08_analyze_af3_supplement_v1_3_0.py</code>로 재계산했다. "
        "<b>v1.4.0 보충 작업.</b> <code>AF3_142_G13975_Uned_orig_ZN_seed142001</code>·<code>AF3_142_G13975_Uned_A3C_ZN_seed142001</code>(둘 다 seed 142001; <code>UUAUUAUAUUAA</code>·<code>UUCUUAUAUUAA</code>) — 요청과 파싱 동등 2/2, template-free, 체인 검증 10/10(토큰 589; 원자 A 4420, B 1, C 251/249). 원시 출력은 <code>tmp/af3_today_pm/142_Uned_orig_142001</code>·<code>142_Uned_A3C_142001</code>에서 <code>scripts/10_analyze_af3_supplement_v1_4_0.py</code>로 재계산했다. "
        "기존 cob382unedA(v1.2.0)·Uned_A3C(v1.3.0)가 둘 다 seed 142003이었음을 직접 확인해 seed 정정으로 기록했다.", "body"))
    st.extend(h2("2.3 지표·접촉 정의·통계"))
    st.append(P(
        "모든 지표는 <code>scripts/01_analyze_af3_20models.py</code>가 NumPy로 로컬 AF3 출력에서 재계산해 <code>results/verified_numbers.json</code>에 저장한다. "
        "<b>AF3 신뢰도:</b> summary_confidences의 ipTM, pTM, ranking_score, <code>has_clash</code>, <code>fraction_disordered</code>, chain_iptm, chain-pair ipTM, chain-pair PAE 최소. "
        "PAE 최소는 full-data PAE 행렬(tokens A × RNA, A × ZN)에서 재계산하고 summary와 교차 확인(20/20 모델에서 0.15 Å 이내 일치); <b>PAE 중앙값</b>도 A×RNA 행렬에서 보고한다. "
        "<b>pLDDT:</b> mmCIF B-factor에서. 운용 영역(구간 all-atom 평균 pLDDT): <b>PPR 배열 50–265</b>(216 aa = PF13041 6반복), <b>deaminase 모듈 450–576</b>(127 aa, PF14424 534–569와 Zn 모티프 포함), "
        "<b>PF14424 hit 534–569</b>, <b>ZN 이온</b>(chain B 단일 원자), <b>RNA</b>(chain C 12 nt 전체 원자), 단백질 전체(all-atom·Cα). "
        "<b>거리·접촉:</b> mmCIF 중원자 유클리드 거리(수소 없음). «접촉 &lt;4.0 Å» = 단백질–RNA 중원자 쌍; «겹침» = &lt;2.0 Å·&lt;1.5 Å 쌍; 모델별 최소 원자 거리 기록. "
        "<b>ZN 기하:</b> ZN 이온에서 모티프 H524·E526·C549·C552(HAE…CISC, 배위), H546(HRPC, 비배위), 최근접 단백질 원자, 최근접 RNA 원자(ZN→RNA)까지 거리. "
        "<b>통계:</b> 조건당 5모델은 한 seed를 공유하는 의사반복(5 확산 표본 = 실질 n=1/조건)이며 생물학적 반복이 아니다; 5/5·25/25는 독립 검증 횟수가 아닌 탐색적 기술 분리(exploratory descriptive separation)다. 두 조건(5 vs 5) 비교는 범위·평균·완전 분리(5모델 범위 비겹침)·방향성 교차쌍 수(/25)와 "
        "분리 시에만 교환가능성 가정의 정확 순열확률(단측 1/252 = 0.00397, 양측 2/252 = 0.00794)을 보고한다. 분리되지 않은 지표에는 p값을 붙이지 않는다. "
        "<b>Phase 1</b> 수치는 여기서 재계산하지 않고 <code>data/phase1/</code> 스냅샷에서 읽는다. "
        "<b>v1.4.0 seed 재현 통계:</b> 같은 RNA의 두 seed(142003·142001) 비교는 서술 통계만 보고하며 추론적 p-값을 쓰지 않는다(조건당 seed 1개·5확산 표본).", "body"))

    # ================= Ⅲ. 결과 =================
    st.extend(h1("Ⅲ", "결과"))
    st.extend(h2("3.1 Phase 1 — 공개 기록이 확립한 것 (요약)"))
    t_p1 = [
        ["항목", "검증값"],
        ["난제 #142", "버전 1 · 2026-12-17T16:20:24Z · status conjecture (Open) · <code>content_sha256 97dfaa3d…0989a</code> · section gene-editors · 관련 174, 93, 84, 148"],
        ["선행 독립 감사", "0팀 (2026-12-28 14:26 KST; Zenodo, DataCite, GitHub repo/issues, Europe PMC, Crossref; OpenAlex HTTP 429) — 범위 한정, 우선권 주장 아님"],
        ["원 전사체", "EukProt v3 EP00397 = GEMP01 TSA: 222,656 전사체, 246,463,055 nt; ≥600 nt 121,534개 → 6-frame 423,143,794 aa"],
        ["PF14424 스캔", "44 domain(저장 evalue 기준 <b>E ≤ 1e-3 29/44</b>, 최대 E 0.020); domain score 29.6 bits 초과 9, domain score ≥17 bits 28"],
        ["융합 family", "<b>13개</b> (PF13041 ≥4반복 + PF14424 ≥10 bits + H-x-E…C-x-x-C); 모티프 필터 전 28 군집(90% 동일성); PF14424 점수 상위 4개(42.0/41.6/40.6/40.5 bits)는 PPR 배열이 없어 deaminase-only"],
        ["대표 융합", "<b>GEMP01013975|+2</b>: 576 aa, 내부 stop 0; PF13041 6반복(state-7 앵커 52/88/123/159/196/232); PF14424 <b>12.3 bits</b>(534–569); Zn 모티프 <b>HAE524…CISC549</b>; 보수적 코드 판독 <code>5′-AUCU?C-3′</code>. 선정 규칙: family 12의 stop 없는 576 aa 판(원문 cob 378 관련 610 aa 형제 GEMP01010681 포함); 최단 stop-free 융합은 아님(548 aa GEMP01026414|+2가 더 짧음)"],
        ["형제", "GEMP01010681|+2 610 aa(258 내부 stop)와 576/610 동일 — stop 없는 576 aa 판을 대표로 사용. 4/5 <code>AUCU?C??</code> 판독열은 이 610 aa 형제의 판독틀(§3.8)"],
        ["미토콘드리아 편집 (GenBank DNA, 정렬 score ≥500)", "<b>A→G 15부위 유지</b> — cox1 574, 592, 754, 805, 1048, 1227, 1303; cob 283, 301, 378, 442, 565, 715, 832, 957. <b>C→U: cox1 4부위 후보 유지</b> — cox1 476, 720, 1229, 1304; <b>cob 523·588 제외 권고</b>(289 nt 갭 정렬; HE610757은 두 위치 무갭 31/31 일치); <b>cox3 670 보류</b> (§3.8 표 10b; <code>data/phase1/mt_edits_genbank.json</code>)"],
        ["편집 표적 앵커", "cox1 592, cox1 1048, cob 378은 A→G 확인(cob 378은 HE610756·HE610757 두 단편에서 DNA A 독립 확인); cox1 427은 mRNA G이나 이 창을 덮는 GenBank DNA 조각이 없음(원문은 SRA reads 기반)"],
        ["템플릿 순환성", "AFDB A0A813FCG5 62–262 평균 pLDDT <b>73.73</b>(원문 74), 템플릿은 5A79(BMSV cryo-EM)·1ZU1(Xenopus ZFa)뿐 → deaminase 템플릿 아님; A0A1Q4R5D6 131 aa pLDDT 90.62(원문 91), 템플릿은 APOBEC3G 구조; TM-align <b>0.816 / 0.551</b>, 125 정렬(원문 0.81/0.55, 124)"],
        ["미재현", "원문 일치 통계 <b>3/17·7/15·5/16</b>(커스텀 점수화·귀무분포 비공개); 8부위 RNA/DNA read 비율(57% vs 0.3%)은 SRA reads 미조회(범위 밖); unfused PPR family 45–65는 군집 미수행"],
    ]
    st.append(table_block(5, "Phase 1 핵심 사실(출처: <code>docs/phase1-audit-2026-12-28.md</code>, <code>data/phase1/</code> 스냅샷)",
                          make_table(t_p1, [90, 413], font_size=6.6, leading=8.8)))
    st.append(P(
        "<b>대표 선정 규칙(v1.2.0 교정).</b> GEMP01013975|+2는 family 12의 stop 없는 576 aa 판이다(같은 family에 원문 cob 378 관련 610 aa 형제 GEMP01010681|+2 포함; 576/610 동일, 610 판에는 258 내부 stop). "
        "원문이 cob 378을 지목했고 576 aa가 토큰 여유(RNA+ZN 포함 589; 610 aa 판은 623)가 있어 골랐다. <b>내부 stop 없는 가장 짧은 융합은 아니다</b> — GEMP01026414|+2(548 aa, PF13041 5반복, PF14424 17.3 bits)가 더 짧다.", "body"))

    st.extend(h2("3.2 템플릿-프리 검증과 체인 매핑"))
    st.append(P(
        "제출 작업 요청 4/4에서 <code>useStructureTemplate: false</code>; <code>templates/</code> 디렉터리 0개; 20/20 mmCIF 파일에서 <code>_ma_template</code> 행 0개. "
        "모든 모델에서 <b>A = 576-aa GEMP01013975</b>(CA 서열 동일), <b>B = ZN 원자 1개</b>, <b>C = 제출한 12-nt RNA</b>(P 원자 서열)를 assert했고, 토큰 수 A=576, B=1, C=12(apo: A=576, B=1) "
        "및 mmCIF 원자 수가 <code>full_data.atom_chain_ids</code>와 일치함을 확인했다. RNA 작업의 제출 순서(단백질, RNA, ZN)는 출력 순서 <b>(A = 단백질, B = ZN, C = RNA)</b>와 다른데, "
        "이 AF3 체인 재배치는 RNA 모델 15/15에서 확인됐다.", "body"))

    st.extend(h2("3.3 도메인 아키텍처와 apo_ZN 대비 예측 신뢰도(pLDDT) 분기 (그림 1)"))
    t6 = [
        ["지표 (5모델 범위; 괄호는 평균)", "<b>E</b> cob378edit · 142001", "<b>S</b> cob378shuf · 142002", "<b>U</b> cob382unedA · 142003", "<b>A</b> apo_ZN · 142004"],
        ["deaminase 모듈 pLDDT (450–576)", f"<b>{R('cob378edit','plddt_deam_module','{:.1f}')}</b> ({M('cob378edit','plddt_deam_module','{:.1f}')})", f"<b>{R('cob378shuf','plddt_deam_module','{:.1f}')}</b> ({M('cob378shuf','plddt_deam_module','{:.1f}')})", f"<b>{R('cob382uneda','plddt_deam_module','{:.1f}')}</b> ({M('cob382uneda','plddt_deam_module','{:.1f}')})", f"{R('apo','plddt_deam_module','{:.1f}')} ({M('apo','plddt_deam_module','{:.1f}')})"],
        ["Δ deaminase vs apo (평균)", f"<b>+{DV['deam_module_plddt']['cob378edit']:.1f}</b>", f"<b>+{DV['deam_module_plddt']['cob378shuf']:.1f}</b>", f"<b>{DV['deam_module_plddt']['cob382uneda']:.1f}</b>", "—"],
        ["ZN 이온 pLDDT (chain B)", f"<b>{R('cob378edit','plddt_zn','{:.1f}')}</b>", f"<b>{R('cob378shuf','plddt_zn','{:.1f}')}</b>", f"<b>{R('cob382uneda','plddt_zn','{:.1f}')}</b>", R('apo', 'plddt_zn', '{:.1f}')],
        ["Δ ZN vs apo (평균)", f"+{DV['zn_plddt']['cob378edit']:.1f}", f"+{DV['zn_plddt']['cob378shuf']:.1f}", f"{DV['zn_plddt']['cob382uneda']:.1f}", "—"],
        ["PPR 배열 pLDDT (50–265)", f"<b>{R('cob378edit','plddt_ppr_array','{:.1f}')}</b>", R('cob378shuf', 'plddt_ppr_array', '{:.1f}'), R('cob382uneda', 'plddt_ppr_array', '{:.1f}'), R('apo', 'plddt_ppr_array', '{:.1f}')],
        ["PF14424 hit pLDDT (534–569)", R('cob378edit', 'plddt_pf14424_hit', '{:.1f}'), R('cob378shuf', 'plddt_pf14424_hit', '{:.1f}'), R('cob382uneda', 'plddt_pf14424_hit', '{:.1f}'), R('apo', 'plddt_pf14424_hit', '{:.1f}')],
        ["단백질 pLDDT all-atom (Cα)", f"{R('cob378edit','plddt_protein_all','{:.1f}')} ({R('cob378edit','plddt_protein_CA','{:.1f}')})", f"{R('cob378shuf','plddt_protein_all','{:.1f}')} ({R('cob378shuf','plddt_protein_CA','{:.1f}')})", f"{R('cob382uneda','plddt_protein_all','{:.1f}')} ({R('cob382uneda','plddt_protein_CA','{:.1f}')})", f"{R('apo','plddt_protein_all','{:.1f}')} ({R('apo','plddt_protein_CA','{:.1f}')})"],
        ["전역 ipTM / pTM", f"{R('cob378edit','iptm')} / {R('cob378edit','ptm')}", f"{R('cob378shuf','iptm')} / {R('cob378shuf','ptm')}", f"{R('cob382uneda','iptm')} / {R('cob382uneda','ptm')}", f"{R('apo','iptm')} / {R('apo','ptm')}"],
        ["chain-pair ipTM A–ZN", f"<b>{R('cob378edit','pair_iptm_A_ZN')}</b>", f"<b>{R('cob378shuf','pair_iptm_A_ZN')}</b>", f"<b>{R('cob382uneda','pair_iptm_A_ZN')}</b>", R('apo', 'pair_iptm_A_ZN')],
        ["chain-pair ipTM A–RNA", f"<b>{R('cob378edit','pair_iptm_A_RNA')}</b>", R('cob378shuf', 'pair_iptm_A_RNA'), R('cob382uneda', 'pair_iptm_A_RNA'), "—"],
        ["PAE 최소 A→ZN (중앙값) Å", f"{R('cob378edit','pae_min_A_to_ZN','{:.1f}')} ({R('cob378edit','pae_median_A_to_ZN','{:.1f}')})", f"{R('cob378shuf','pae_min_A_to_ZN','{:.1f}')} ({R('cob378shuf','pae_median_A_to_ZN','{:.1f}')})", f"{R('cob382uneda','pae_min_A_to_ZN','{:.1f}')} ({R('cob382uneda','pae_median_A_to_ZN','{:.1f}')})", f"{R('apo','pae_min_A_to_ZN','{:.1f}')} ({R('apo','pae_median_A_to_ZN','{:.1f}')})"],
        ["PAE 최소 A→RNA (중앙값) Å", f"<b>{R('cob378edit','pae_min_A_to_RNA','{:.1f}')}</b> ({R('cob378edit','pae_median_A_to_RNA','{:.1f}')})", f"{R('cob378shuf','pae_min_A_to_RNA','{:.1f}')} ({R('cob378shuf','pae_median_A_to_RNA','{:.1f}')})", f"{R('cob382uneda','pae_min_A_to_RNA','{:.1f}')} ({R('cob382uneda','pae_median_A_to_RNA','{:.1f}')})", "—"],
        ["RNA pLDDT (all atoms)", f"<b>{R('cob378edit','plddt_rna','{:.1f}')}</b>", R('cob378shuf', 'plddt_rna', '{:.1f}'), R('cob382uneda', 'plddt_rna', '{:.1f}'), "—"],
        ["접촉 &lt;4 Å / &lt;2 Å / &lt;1.5 Å", f"{R('cob378edit','contacts_lt4','{:.0f}')} / {R('cob378edit','contacts_lt2','{:.0f}')} / {R('cob378edit','contacts_lt15','{:.0f}')}", f"{R('cob378shuf','contacts_lt4','{:.0f}')} / {R('cob378shuf','contacts_lt2','{:.0f}')} / {R('cob378shuf','contacts_lt15','{:.0f}')}", f"{R('cob382uneda','contacts_lt4','{:.0f}')} / {R('cob382uneda','contacts_lt2','{:.0f}')} / {R('cob382uneda','contacts_lt15','{:.0f}')}", "—"],
        ["최소 단백질–RNA 거리 (Å)", R('cob378edit', 'min_prot_rna_dist'), R('cob378shuf', 'min_prot_rna_dist'), R('cob382uneda', 'min_prot_rna_dist'), "—"],
        ["접촉 잔기 &lt;4 Å", R('cob378edit', 'n_contact_res', '{:.0f}'), R('cob378shuf', 'n_contact_res', '{:.0f}'), R('cob382uneda', 'n_contact_res', '{:.0f}'), "—"],
        ["ZN→RNA 최인접 거리 (Å)", f"<b>{R('cob378edit','zn_rna_min','{:.1f}')}</b>", f"<b>{R('cob378shuf','zn_rna_min','{:.1f}')}</b>", f"<b>{R('cob382uneda','zn_rna_min','{:.1f}')}</b> (착시)", "—"],
    ]
    st.append(table_block(6, "조건별 pLDDT·계면 신뢰도 요약(5모델 범위, 괄호는 평균)",
                          make_table(t6, [112, 102, 98, 100, 91], font_size=6.0, leading=8.1)))
    st.append(P(
        f"<b>deaminase 모듈은 apo 기저를 중심으로 예측 신뢰도가 두 방향으로 갈린다(그림 1B).</b> A4/U7/C1 RNA 두 조건(E·S)은 apo_ZN보다 각각 <b>+{DV['deam_module_plddt']['cob378edit']:.1f}</b>, "
        f"<b>+{DV['deam_module_plddt']['cob378shuf']:.1f}</b> pLDDT 높은 deaminase 모듈과 연관되고(예측 신뢰도 상승), A5/U7·C=0 비편집-A RNA(U)는 모듈의 예측 신뢰도가 <b>{DV['deam_module_plddt']['cob382uneda']:.1f}</b> "
        f"낮다({R('cob382uneda','plddt_deam_module','{:.1f}')} vs apo {R('apo','plddt_deam_module','{:.1f}')}). 같은 분기가 ZN 이온(+11.7 / +13.4 / −22.4)과 "
        f"단백질 전체 all-atom pLDDT(E {R('cob378edit','plddt_protein_all','{:.1f}')}, S {R('cob378shuf','plddt_protein_all','{:.1f}')}, U {R('cob382uneda','plddt_protein_all','{:.1f}')}, A {R('apo','plddt_protein_all','{:.1f}')})에서도 보인다. "
        f"<b>PPR 배열 자체(50–265)는 4조건 모두 접혀 있고</b>(E {R('cob378edit','plddt_ppr_array','{:.1f}')}; S {R('cob378shuf','plddt_ppr_array','{:.1f}')}; U {R('cob382uneda','plddt_ppr_array','{:.1f}')}; A {R('apo','plddt_ppr_array','{:.1f}')}), "
        f"따라서 예측 신뢰도 하락은 C-말단 127-aa deaminase 모듈에 국한된다 — PPR 배열은 접힌 가대로 남고, deaminase 모듈과 Zn 자리의 예측 신뢰도는 C=0 RNA 조건에서만 낮다. "
        f"<b>교란 주의:</b> E·S(A4/U7/C1)와 U(A5/U7, C=0)는 염기 조성·순서/문맥·seed(E·S 142001·142002 vs U 142003)가 동시에 다르고, C=0 조건은 단일 RNA 종(cob382unedA)뿐이다 — "
        f"사이토신 특이 효과와 분리할 수 없으므로 <b>관찰된 RNA 조건 연관 변화(observed RNA-condition-associated change)</b>로만 읽는다.", "body"))
    st.append(P(
        "<b>분기에 대한 정직한 독해.</b> 이 분기는 12-nt RNA의 C 존재(E·S: C=1, U: C=0)와 상관되지만 edit와 shuffle은 C=1을 <b>공유</b>하고, 이 지표에서 셔플이 더 약하지 않다 — "
        "셔플의 deaminase 모듈 pLDDT(80.3–81.8)와 ZN pLDDT(85.8–88.3)는 edit(78.6–80.4; 84.4–86.2)보다 <b>오히려 높다</b>(교차쌍 2/25, 2/25가 edit 우세). "
        "조건당 한 seed(5 의사반복 모델 = 실질 n=1/조건)로는 C=1 vs C=0 대비가 <b>가설</b>(관찰된 RNA 조건 연관 예측 신뢰도 변화)일 뿐 염기 특이적 효과와 분리되지 않으며, "
        "추가 seed나 습식 실험 없이는 seed 간 변동과 구분할 수 없다.", "body"))
    st.append(figure_block(1, "fig1_domain_and_ppr_scores.png",
                           "AF3 #142 — (A) GEMP01013975|+2 (576 aa) 도메인 아키텍처: PF13041 PPR 배열 50–265(6반복, state-7 앵커 52/88/123/159/196/232) · linker 266–449 · "
                           "deaminase 모듈 450–576(PF14424 534–569, 12.3 bits) · Zn 모티프 HAE524…CISC549–552. "
                           "(B) deaminase 모듈 pLDDT, (C) ZN 이온 pLDDT, (D) PPR 배열 pLDDT — 4조건 × 5모델 점플롯(점 = 모델, 굵은 선 = 평균, 하단 라벨 = apo 대비 평균 차). "
                           "기저 apo_ZN 대비 A4/U7/C1 RNA 두 조건은 +14.4 / +15.8, C=0 비편집-A RNA는 −21.4의 예측 신뢰도 분기(관찰된 RNA 조건 연관 변화; 교란 주의). 출처: results/verified_numbers.json.", width=CONTENT_W))

    st.extend(h2("3.4 RNA 계면 — ipTM·PAE·RNA pLDDT (그림 2)"))
    t7 = [
        ["지표 (5모델 범위; 평균)", "<b>E</b> cob378edit", "<b>S</b> cob378shuf", "<b>U</b> cob382unedA"],
        ["chain-pair ipTM A–RNA", f"<b>{R('cob378edit','pair_iptm_A_RNA')}</b> ({M('cob378edit','pair_iptm_A_RNA')})", f"{R('cob378shuf','pair_iptm_A_RNA')} ({M('cob378shuf','pair_iptm_A_RNA')})", f"{R('cob382uneda','pair_iptm_A_RNA')} ({M('cob382uneda','pair_iptm_A_RNA')})"],
        ["PAE 최소 A→RNA (Å)", f"<b>{R('cob378edit','pae_min_A_to_RNA','{:.1f}')}</b>", R('cob378shuf', 'pae_min_A_to_RNA', '{:.1f}'), R('cob382uneda', 'pae_min_A_to_RNA', '{:.1f}')],
        ["PAE 중앙값 A→RNA (Å)", f"<b>{R('cob378edit','pae_median_A_to_RNA','{:.1f}')}</b>", R('cob378shuf', 'pae_median_A_to_RNA', '{:.1f}'), R('cob382uneda', 'pae_median_A_to_RNA', '{:.1f}')],
        ["PAE 최소 RNA→A (Å)", R('cob378edit', 'pae_min_RNA_to_A', '{:.1f}'), R('cob378shuf', 'pae_min_RNA_to_A', '{:.1f}'), R('cob382uneda', 'pae_min_RNA_to_A', '{:.1f}')],
        ["RNA pLDDT (all atoms)", f"<b>{R('cob378edit','plddt_rna','{:.1f}')}</b>", R('cob378shuf', 'plddt_rna', '{:.1f}'), R('cob382uneda', 'plddt_rna', '{:.1f}')],
        ["RNA pLDDT (P atoms)", R('cob378edit', 'plddt_rna_P', '{:.1f}'), R('cob378shuf', 'plddt_rna_P', '{:.1f}'), R('cob382uneda', 'plddt_rna_P', '{:.1f}')],
        ["접촉 &lt;4 Å", R('cob378edit', 'contacts_lt4', '{:.0f}'), R('cob378shuf', 'contacts_lt4', '{:.0f}'), R('cob382uneda', 'contacts_lt4', '{:.0f}')],
        ["접촉 잔기 &lt;4 Å", R('cob378edit', 'n_contact_res', '{:.0f}'), R('cob378shuf', 'n_contact_res', '{:.0f}'), R('cob382uneda', 'n_contact_res', '{:.0f}')],
    ]
    st.append(table_block(7, "A–RNA 계면 지표(5모델 범위, 괄호는 평균)",
                          make_table(t7, [120, 128, 128, 127], font_size=6.3, leading=8.5)))
    st.append(P(
        "세 12-nt RNA 모두 PPR 배열 면에 접촉한다(4 Å 이내 단백질 잔기 37–54개; RNA 뉴클레오타이드 1–12가 편집 m0의 12번을 빼고 전부 접촉). "
        "계면은 세 RNA 작업 모두 중등도 신뢰도(A–RNA ipTM 0.66–0.80; PAE 최소 3.0–5.3 Å)이지만, <b>edit vs shuffle 대비는 갈린다</b>: "
        "cob378edit은 PAE 최소(3.0–3.8 vs 4.3–4.6 Å; 완전 범위 분리, 교차쌍 25/25, 정확 순열확률 p = 1/252 — 탐색적, 독립 검증 아님), PAE 중앙값(10.6–12.1 vs 13.3–14.1 Å; 완전 범위 분리), "
        "RNA pLDDT(63.1–72.4 vs 57.9–60.2; 완전 범위 분리), PPR pLDDT(91.0–91.9 vs 87.9–89.0; 완전 범위 분리), 단백질 전체 pLDDT에서 셔플보다 높은 계면 예측 신뢰도를 보이며, "
        "<b>A–RNA ipTM은 분리되지 않는다</b>(0.74–0.80 vs 0.73–0.74; 교차쌍 23/25, 0.74에서 겹침) — 그리고 셔플의 deaminase 모듈/ZN pLDDT가 더 높다. "
        "unedA는 RNA pLDDT에서 edit보다 낮지만(교차쌍 24/25; 55.2–64.1) A–RNA ipTM은 둘 다와 겹치고(0.66–0.75), "
        "<b>접촉 면적이 가장 크다</b>(&lt;4 Å 488접촉) — 폴딩이 풀린 deaminase 모듈이 RNA에 비특이적으로 감기 때문이다. 이 5-vs-5 분리들은 조건당 seed 1개의 탐색적 기술 분리다.", "body"))
    st.append(figure_block(2, "fig2_rna_interface_and_pae.png",
                           "AF3 #142 — RNA 계면과 PAE: cob378edit vs cob378shuf vs cob382unedA (3조건 × 5모델 = 15 RNA 모델). "
                           "(A) chain-pair A–RNA ipTM(겹침 — 완전 분리 아님), (B) PAE 최소 A→RNA(edit &lt; shuf 25/25, 완전 분리, p = 1/252), "
                           "(C) PAE 중앙값 A→RNA(edit &lt; shuf 25/25, 완전 분리), (D) RNA pLDDT(edit &gt; shuf 25/25, 완전 분리; unedA 55.2–64.1). "
                           "출처: results/verified_numbers.json.", width=CONTENT_W))

    st.extend(h2("3.5 ZN 배위 기하와 ZN→RNA 거리 — 촉매 배치 미재현 (그림 3A·D)"))
    t8 = [
        ["ZN 거리 (Å) · 5모델 범위", "<b>E</b> cob378edit", "<b>S</b> cob378shuf", "<b>U</b> cob382unedA", "<b>A</b> apo_ZN"],
        ["ZN–H524 (HAE)", R('cob378edit', 'zn_H524'), R('cob378shuf', 'zn_H524'), R('cob382uneda', 'zn_H524'), R('apo', 'zn_H524')],
        ["ZN–E526 (HAE)", R('cob378edit', 'zn_E526'), R('cob378shuf', 'zn_E526'), R('cob382uneda', 'zn_E526'), R('apo', 'zn_E526')],
        ["ZN–C549 (CISC)", R('cob378edit', 'zn_C549'), R('cob378shuf', 'zn_C549'), R('cob382uneda', 'zn_C549'), R('apo', 'zn_C549')],
        ["ZN–C552 (CISC)", R('cob378edit', 'zn_C552'), R('cob378shuf', 'zn_C552'), R('cob382uneda', 'zn_C552'), R('apo', 'zn_C552')],
        ["ZN–H546 (HRPC, 비배위)", R('cob378edit', 'zn_H546'), R('cob378shuf', 'zn_H546'), R('cob382uneda', 'zn_H546'), R('apo', 'zn_H546')],
        ["ZN–최근접 단백질 원자", R('cob378edit', 'zn_protein_min'), R('cob378shuf', 'zn_protein_min'), R('cob382uneda', 'zn_protein_min'), R('apo', 'zn_protein_min')],
        ["<b>ZN–최근접 RNA 원자</b>", f"<b>{R('cob378edit','zn_rna_min')}</b>", f"<b>{R('cob378shuf','zn_rna_min')}</b>", f"<b>{R('cob382uneda','zn_rna_min')}</b>", "—"],
        ["ZN pLDDT", R('cob378edit', 'plddt_zn', '{:.1f}'), R('cob378shuf', 'plddt_zn', '{:.1f}'), R('cob382uneda', 'plddt_zn', '{:.1f}'), R('apo', 'plddt_zn', '{:.1f}')],
    ]
    st.append(table_block(8, "ZN 이온 기하(5모델 범위, Å; pLDDT는 0–100)",
                          make_table(t8, [122, 100, 100, 100, 81], font_size=6.3, leading=8.5)))
    st.append(P(
        "<b>Zn 자리는 deaminase 모듈이 접혀 있는 곳에서 온전하다.</b> E·S·apo에서 ZN 이온은 HAE(H524, E526)와 CISC(C549, C552) 모티프에 배위한다"
        "(최근접 단백질 원자 1.68–2.20 Å; CxxC 1.79–2.18 Å; H546은 7.8–8.5 Å로 비배위). unedA에서는 배위가 느슨해진다(최근접 1.85–2.31 Å; H524 2.23–3.92 Å; E526 3.33–4.14 Å) — "
        "deaminase 모듈의 예측 신뢰도 하락과 함께.", "body"))
    st.append(P(
        "<b>촉매 배치 미재현 — Zn 자리는 RNA에 닿지 않는다.</b> 접힌 edit·shuffle 모델에서 ZN 이온은 최근접 RNA 원자에서 <b>45.6–49.1 Å</b>(E), <b>32.2–39.7 Å</b>(S) 떨어져 있다 — "
        "RNA는 PPR 배열에 있고 deaminase 모듈은 그와 떨어진 C-말단 모듈이다. 짧아 보이는 unedA 거리(<b>5.8–13.6 Å</b>)는 <b>저신뢰 deaminase 착시(low-confidence-deaminase artefact)</b>다: "
        "unedA의 deaminase 모듈은 pLDDT 41.6–45.3, ZN pLDDT 49.9–52.2로 예측 신뢰도가 낮아 Zn이 저신뢰 사슬 안에서 RNA 가까이 놓인 것이지 RNA에 결합한 것이 아니다"
        "(그림 3D: 짧은 ZN→RNA 거리는 deaminase 모듈 pLDDT가 ~43인 곳에서만 나타난다).", "body"))

    st.extend(h2("3.6 <code>has_clash = 0.0</code> vs 2.0 Å 미만 중원자 겹침 — 전역 충돌 임계치 이하 국소 중첩 (그림 3B·C)"))
    t9 = [
        ["조건", "has_clash = 0", "최소 거리 &lt;2.0 Å 모델", "겹침 &lt;2 Å 쌍(합)", "겹침 &lt;1.5 Å 쌍(합)", "최소 거리 범위 (Å)", "모델당 쌍 범위"],
        ["E cob378edit", "5/5", "5/5", "42", "9", R('cob378edit', 'min_prot_rna_dist'), "4–18"],
        ["S cob378shuf", "5/5", "5/5", "38", "10", R('cob378shuf', 'min_prot_rna_dist'), "3–12"],
        ["U cob382unedA", "5/5", "5/5", "71", "21", R('cob382uneda', 'min_prot_rna_dist'), "3–23"],
        ["A apo_ZN (RNA 없음)", "5/5", "—", "—", "—", "—", "—"],
        ["<b>합계 (20모델; RNA 15)</b>", f"<b>{CL['n_models_has_clash_0']}/20</b>", f"<b>{CL['n_models_min_dist_lt2']}/15</b>", f"<b>{CL['total_sub2_pairs']}</b>", f"<b>{CL['total_sub15_pairs']}</b>", "<b>0.52</b>", "3–23"],
    ]
    st.append(table_block(9, "<code>has_clash</code> 플래그와 재계산 중원자 겹침(단백질–RNA) — 20모델(RNA 15모델)",
                          make_table(t9, [76, 56, 72, 68, 68, 78, 55], font_size=6.2, leading=8.4)))
    st.append(P(
        "• AF3 <code>summary_confidences.has_clash</code>는 <b>20/20 모델 0.0</b>(<code>fraction_disordered</code> 0.00–0.02)이다.<br/>"
        "• mmCIF 중원자 좌표로 재계산하면 <b>RNA 모델 15/15에 2.0 Å 미만 단백질–RNA 원자쌍</b>(총 151쌍), <b>11/15에 1.5 Å 미만 쌍</b>(40쌍), 전체 최소 <b>0.52 Å</b>가 있다"
        "(cob378edit m0: I49 CD1–U2 C4). 조건별로 edit 42쌍(4–18/모델; 최소 0.52–1.78 Å), shuffle 38쌍(3–12; 0.71–1.58 Å), unedA 71쌍(3–23; 0.75–1.57 Å). apo 작업은 RNA가 없어 단백질–RNA 쌍이 없다.<br/>"
        "• 151쌍 전체의 다발 잔기: <b>W120(59)</b>, I49(14), H267(8), M300(8), R521(7), K240(5), I85(4), E95(4), I193(4), R486(4). "
        "전형적 예: edit m0 I49 CD1–U2 C4 0.52 Å; edit m2 K204 NZ–A10 OP1 1.17 Å; shuffle m4 I85 CG2–U3 O2 0.71 Å; unedA m1 R521 NH2–A12 N1 0.75 Å; unedA m2 W120 CZ3–A3 N1 0.77 Å.<br/>"
        "• AF3 공식 정의에서 <code>has_clash</code>는 <b>전역 대규모 충돌 플래그</b>다 — 한 체인의 원자 50% 초과 또는 체인 쌍의 100개 원자 초과가 충돌할 때만 상승한다. "
        "따라서 작은 국소 중첩은 표시하지 않으며 0.0이 겹침 없음 보증이 아니다; 아래 <2.0 Å 쌍은 <b>전역 충돌 임계치 이하의 국소 중첩(local overlaps below the global clash thresholds)</b>이다.<br/>"
        "• 따라서 <code>has_clash</code> 플래그는 이 국소 겹침을 표시하지 않는다; 정적 AF3 인터페이스를 «겹침 없음»으로 문자 그대로 읽지 않도록 명시한다.", "body"))
    st.append(figure_block(3, "fig3_zn_distance_and_clash_audit.png",
                           "AF3 #142 — (A) ZN→12-nt RNA 최인접 거리(edit 45.6–49.1 Å; shuf 32.2–39.7 Å; unedA 5.8–13.6 Å — 저신뢰 deaminase 경고), "
                           "(B) has_clash = 0.0(20/20, 전역 임계치 플래그) vs 재계산 최소 단백질–RNA 거리(점선 2.0 Å·1.5 Å; RNA 15/15 &lt;2.0 Å, 11/15 &lt;1.5 Å), "
                           "(C) 모델별 2.0 Å 미만 중원자 쌍 수(합 151쌍; 40쌍 &lt;1.5 Å; 다발 잔기 W120 59쌍), "
                           "(D) deaminase 모듈 pLDDT vs ZN→RNA 거리 산점도 — 짧은 ZN–RNA 거리는 저신뢰 deaminase(pLDDT ~43)에서만 나타난다. 출처: results/verified_numbers.json.", width=CONTENT_W))

    st.extend(h2("3.7 두 조건 비교와 정확 순열 통계"))
    t10 = [
        ["비교", "지표", "A 범위", "B 범위", "완전 분리", "A&gt;B 교차쌍 /25"],
    ]
    rows10 = [("edit_vs_shuf", "E vs S"), ("edit_vs_uneda", "E vs U"), ("shuf_vs_uneda", "S vs U"), ("edit_vs_apo", "E vs A"), ("uneda_vs_apo", "U vs A")]
    keys10 = [("pair_iptm_A_RNA", "{:.2f}"), ("pae_min_A_to_RNA", "{:.1f}"), ("pae_median_A_to_RNA", "{:.1f}"),
              ("plddt_rna", "{:.1f}"), ("plddt_ppr_array", "{:.1f}"), ("plddt_deam_module", "{:.1f}"),
              ("plddt_zn", "{:.1f}"), ("pair_iptm_A_ZN", "{:.2f}"), ("zn_rna_min", "{:.1f}")]
    for nm, lab in rows10:
        for k, fmt in keys10:
            e = CMP[nm].get(k)
            if not e:
                continue
            a = e["range_a"]
            b = e["range_b"]
            t10.append([lab, k, f"{fmt.format(a[0])}–{fmt.format(a[1])}", f"{fmt.format(b[0])}–{fmt.format(b[1])}",
                        "<b>예</b>" if e["complete_separation"] else "아니오", str(e["n_cross_pairs_a_gt_b"])])
    st.append(table_block(10, "두 조건 비교(5 vs 5모델; 완전 분리 = 범위 비겹침; 분리 시에만 정확 순열확률 단측 1/252 = 0.00397, 양측 2/252 = 0.00794)",
                          make_table(t10, [60, 108, 76, 76, 62, 121], font_size=6.0, leading=8.0)))

    st.extend(h2("3.8 v1.2.0 독립 감사 교정 — 판독틀 철회 · 편집 부위 감사 · 선택 편향 귀무분석"))
    st.append(P(
        "2026-12-28 21:59 KST 독립 수리·통계 감사(감사 기준 commit <code>cffb921b</code>)를 반영한 교정이다(기계판독: <code>results/independent_audit_v1_2_0.json</code>). "
        "판독틀 표·편집 부위 기록·PF14424 evalue·접촉 빈도 반올림은 패키지 자료에서 로컬 재검증했고, 970 후보 귀무분석 표는 독립 감사 인용이며 이 패키지에서 재계산하지 않았다.", "body"))
    st.append(P(
        "<b>3.8.1 판독틀 철회 — 576 aa 단백질의 «동일 간격 1-mismatch(4/5)» 주장 철회.</b> 보수적 8열 판독열 <code>AUCU?C??</code>는 <b>610 aa 형제</b> GEMP01010681|+2(family 12, state-37)에서 읽은 것이고, "
        "이를 576 aa AF3 입력 단백질에 적용하면 RNA 창이 <b>2 nt 밀린다</b>. 576 aa 판독열은 <code>AUCU?C</code>(6열)다. cob378edit 12-mer <code>AUCUUUAUUAUA</code>의 검증된 판독 표는 아래와 같다.", "body"))
    t10a = [
        ["판독 조건", "RNA 창", "위치", "일치", "적용"],
        ["610 aa · 기존 간격", "<code>AUCUUUAU</code>", "1–8", "<b>4/5</b>", "610 aa 형제 GEMP01010681 전용 — 576 aa AF3 입력 아님"],
        ["576 aa · 기존 간격", "<code>CUUUAU</code>", "3–8", "<b>2/5</b>", "576 aa 동일 간격 판독 — 1-mismatch 아님"],
        ["576 aa · 끝점 −3", "<code>UUUAUU</code>", "4–9", "1/5", "창 끝점 대안"],
        ["576 aa · 간격 5", "<code>AUCUUU</code>", "1–6", "4/5", "간격 5가 필요(RNA 제작에 쓴 3-nt 간격 아님)"],
    ]
    st.append(table_block("10a", "판독틀 검증 (cob378edit 12-mer <code>AUCUUUAUUAUA</code>, 위치 1–12; 판독열 610 aa <code>AUCU?C??</code> · 576 aa <code>AUCU?C</code>)",
                          make_table(t10a, [100, 72, 42, 34, 255], font_size=6.2, leading=8.4)))
    st.append(P(
        "따라서 576 aa 단백질이 동일 간격에서 1-mismatch(4/5) 표적을 가진다는 진술은 <b>철회</b>한다. 12-nt RNA는 난제 페이지 배치(편집 A 378, 3-nt 간격)를 따른 가설 RNA다. "
        "또한 <b>cob 378은 원문 난제에서 이미 기지의 후보</b>였다 — <i>H. perezi</i> 융합에서 1위, <i>Hematodinium</i> sp. 상동체에서 2위(난제 페이지 ev-map) — 따라서 이 감사의 독립 신규 예측이 아니다.", "body"))
    st.append(P(
        "<b>3.8.2 편집 부위 감사 갱신.</b> GenBank mRNA 3종과 DNA 단편 26개의 독립 재정렬(정렬 점수 156개 모두 저장 <code>data/phase1/mt_edits_genbank.json</code>과 일치) 결과:", "body"))
    t10b = [
        ["후보", "v1.1.0", "v1.2.0 판정", "근거"],
        ["A→G", "15부위", "<b>전부 유지</b>", "독립 재정렬; cob 378은 HE610756(dna_pos 280)·HE610757(dna_pos 261) 두 단편에서 DNA A 확인"],
        ["cox1 C→U", "4부위 (476, 720, 1229, 1304)", "<b>4부위 후보 유지</b>", "Jackson et al. 2012는 C→U 총 4개로 집계하지만 전체 좌표가 미공개라 동일성 단정 불가"],
        ["cob 523, 588", "종전 C→U 7부위에 포함", "<b>제외 권고</b>", "HE610744·HE610763 정렬의 289 nt 갭 산물; HE610757은 두 위치 무갭으로 cDNA와 31/31 일치"],
        ["cox3 670", "종전 C→U 7부위에 포함", "<b>판정 보류</b>", "HE610746 짧은 단일 정렬(score 591)"],
    ]
    st.append(table_block("10b", "편집 부위 감사 갱신(GenBank DNA vs mRNA; 정렬 score ≥500)",
                          make_table(t10b, [62, 88, 78, 275], font_size=6.2, leading=8.4)))
    st.append(P(
        "<b>3.8.3 선택 편향·위양성 귀무분석(970 후보; 독립 감사 인용, 로컬 재계산 아님).</b> 미토콘드리아 전사체 970 후보 위치, 유전자별 편집 부위 수를 보존한 정확확률:", "body"))
    t10c = [
        ["귀무모형", "우연 일치 확률"],
        ["균등 단일 창", "1.56%"],
        ["조성·말단 A 고정", "3.18%"],
        ["실제 문맥·15부위 탐색", "34.09%"],
        ["코돈 위상 추가 보존", "37.75%"],
        ["국소 문맥 추가 보존", "25.00%"],
        ["11개 간격 탐색", "98.48% (관측 3 vs 기대 3.58; ≥3일 확률 73.71%)"],
        ["반복 기호 순열·15부위·11간격", "99.64%"],
    ]
    st.append(table_block("10c", "단순 mismatch 기반 표적 선정의 우연 일치 확률(970 후보; 독립 감사 인용)",
                          make_table(t10c, [330, 173], font_size=6.4, leading=8.6)))
    st.append(P(
        "<b>프레이밍:</b> 단순 mismatch 기반 표적 선정은 통계적 특이성이 부족함을 보여준다. 이는 원문 난제의 커스텀 순위 검정을 반증한 결과까지는 아니다.", "body"))

    # ================= Ⅳ. 논의 =================
    st.extend(h1("Ⅳ", "논의 — AF3가 지지하는 것과 지지하지 않는 것"))
    st.append(P(
        "<b>1. 지지되는 것.</b> AF3는 잘 접힌 PPR 배열(잔기 50–265, pLDDT 86.9–91.9)을 주고 세 RNA 작업 모두에서 12-nt RNA를 그 안쪽 면에 놓는다"
        "(A–RNA ipTM 0.66–0.80; PAE 최소 3.0–5.3 Å; 단백질 잔기 37–54개·RNA 뉴클레오타이드 11–12개 접촉). C-말단 deaminase 모듈의 Zn 자리는 edit·shuffle·apo에서 구조적으로 온전하다"
        "(H524 1.7–2.1 Å, E526 2.7–3.3 Å, C549 2.3–2.5 Å, C552 1.7–2.2 Å; CxxC 1.68–2.18 Å). deaminase 모듈은 <b>A4/U7/C1 RNA 조건에서 apo보다 높은 예측 신뢰도를 보이고</b>"
        "(edit +14.4, shuffle +15.8 vs apo 65.1), <b>A5/U7·C=0 비편집-A RNA 조건에서는 예측 신뢰도가 낮다</b>(unedA 41.6–45.3, −21.4; ZN 49.9–52.2). "
        "이는 관찰된 RNA 조건 연관 변화이며, E·S(A4/U7/C1)와 U(A5/U7, C=0)는 조성·순서/문맥·seed가 동시에 다르고 C=0 조건은 단일 RNA 종뿐이라 사이토신 특이 효과가 아니다.", "body"))
    st.append(P(
        "<b>2. 지지되지 않는 것 — 염기 특이적 인식.</b> 편집 표적 RNA와 조성 동일 셔플은 염기 조성이 같고 A–RNA ipTM 범위도 같다(0.74–0.80 vs 0.73–0.74; 교차쌍 23/25, 범위 겹침). "
        "cob378edit은 PAE 최소·중앙값, RNA pLDDT, PPR pLDDT에서 shuffle보다 높은 계면 예측 신뢰도를 보이고(각각 완전 범위 분리, 탐색적 기술; p = 1/252 — 독립 검증 아님), <b>deaminase 모듈·ZN pLDDT에서는 더 낮고</b>(교차쌍 2/25, 2/25), "
        "접촉 수(321 vs 351쌍 &lt;4 Å)에서 다르지 않다. 즉 edit를 선호하는 계면 지표들은 계면 기하의 소폭 개선을 설명할 뿐 특이적 인식 신호가 아니다. "
        "576 aa 단백질의 1-mismatch(4/5) 판독 일치 주장은 철회했으며(§3.8 표 10a), 4/5는 610 aa 형제 판독틀의 값이다. "
        "비편집-A RNA(C=0)는 접촉 면적이 가장 크지만(488쌍) 저신뢰 deaminase 모듈이 RNA 위에 비특이적으로 감긴 기하이므로 더 강한 결합으로 읽으면 안 된다.", "body"))
    st.append(P(
        "<b>3. 자기반증 ① — 촉매 배치 미재현 (Zn 자리가 RNA에 닿지 않음).</b> 가장 잘 뒷받침되는 조건(cob378edit)에서도 ZN 이온은 최근접 RNA 원자에서 <b>45.6–49.1 Å</b>(shuffle 32.2–39.7 Å; apo는 RNA 없음) 떨어져 있다. "
        "따라서 촉매 Zn 자리는 RNA에 접촉하지 않으며, 이 모델은 아데노신이 deaminase 활성부위에 놓인 모습을 보여주지 않는다 — 촉매 배치가 재현되지 않는다. unedA의 짧은 ZN→RNA 거리(5.8–13.6 Å)는 "
        "예측 신뢰도가 낮은 deaminase 모듈(pLDDT 41.6–45.3)이 RNA 가까이 놓인 저신뢰 deaminase 착시이지 촉매의 증거가 아니다. 이 20모델에서 «활성부위 도달»을 주장하면 거짓이다.", "body"))
    st.append(P(
        "<b>4. 자기반증 ② — 예측 신뢰도 분기 vs 단일 seed 변동성과 교란.</b> ±14~16 vs −21 분기는 조건당 한 seed(각 5 확산 표본 = 실질 n=1/조건)에 기초한다. "
        "E/S(A4/U7/C1)와 U(A5/U7, C=0)는 염기 조성·순서/문맥·seed(142001/142002 vs 142003)가 동시에 다르고 C=0 조건은 단일 RNA 종뿐이므로, 이 분기는 C 특이 효과가 아니라 <b>관찰된 RNA 조건 연관 변화</b>다. "
        "추가 seed와 습식 RNA 결합 검정 없이는 가설로 남으며, 염기 특이적 인식과도 구분되지 않는다 — 두 C=1 RNA 모두 모듈의 예측 신뢰도를 똑같이 높인다.", "body"))
    st.append(P(
        "<b>5. 자기반증 ③ — <code>has_clash = 0.0</code>은 전역 임계치 플래그이며 겹침 없음 보증이 아니다.</b> 20모델 전부가 <code>has_clash = 0.0</code>을 보고하지만 RNA 15모델 전부에 2.0 Å 미만 단백질–RNA 중원자쌍이 있다"
        "(151쌍; 40쌍 &lt;1.5 Å; 최소 0.52 Å). AF3 공식 정의상 <code>has_clash</code>는 한 체인 원자 50% 초과 또는 체인 쌍 100개 원자 초과가 충돌할 때만 상승하는 전역 대규모 충돌 플래그이므로, 이 쌍들은 <b>전역 충돌 임계치 이하의 국소 중첩</b>이다. "
        "독립 감사들에서 반복된 실패 양식[10]과 같으며 여기서 정량적으로 보고한다; AF3 clash 플래그는 정적 인터페이스가 입체화학적으로 깨끗하다는 근거로 쓸 수 없다.", "body"))
    st.append(P(
        "<b>6. 자기반증 ④ — Phase 1 재현 한계: 원문 통계 미재현.</b> 난제 페이지는 <b>3/17, 7/15, 5/16</b> 융합 일치(기대 0.56, 1.0–1.5, 0.37)와 8부위 RNA/DNA read 비율(57% vs 0.3%)을 보고하지만, "
        "반복 탐색 프로그램·점수 함수·귀무분포가 공개되지 않아 페이지만으로는 재현할 수 없고, 8부위 SRA read 세기는 여기서 다시 조회하지 않았다. "
        "Phase 1이 재현한 것은 서열 수준 근거다: 융합 family 13개, GEMP01013975|+2(576 aa, PF13041 6반복, PF14424 12.3 bits, HAE524…CISC549), "
        "cob 378·cox1 592·cox1 1048을 포함한 GenBank 확인 A→G 15부위 + cox1 C→U 4부위 후보(§3.8 표 10b).", "body"))
    st.append(P(
        "<b>7. 판독틀 철회 — cob 378 RNA가 무엇이고 무엇이 아닌가.</b> 12-nt 편집 RNA는 cob 367–378과 편집 A 378, 3-nt 간격(식물 4-nt 규칙 −1)으로, 난제 페이지 배치를 따른 가설 RNA다. "
        "종전의 «상류 염기가 보수적 코드 판독 <code>AUCU?C??</code>와 4/5 일치(1 mismatch, 372 C↔U)»라는 진술은 <b>576 aa 단백질에 대해서는 철회</b>한다: 이 판독열은 610 aa 형제 GEMP01010681의 것이고, 610 aa 판독틀을 576 aa에 적용하면 RNA 창이 2 nt 밀린다(표 10a: 576 aa 동일 간격 <code>CUUUAU</code> 2/5; 끝점 −3 <code>UUUAUU</code> 1/5; 간격 5 <code>AUCUUU</code> 4/5). "
        "cob 378은 원문에서 이미 <i>H. perezi</i> 융합 1위·<i>Hematodinium</i> sp. 상동체 2위 후보였으므로 독립 신규 예측이 아니다. 따라서 AF3 결과는 <b>가설 RNA의 양립성 검정</b>이지 PPR 코드의 독립 확증이 아니다. "
        "12-nt RNA는 다중 반복 PPR 코드(6반복, ~6염기) 평가에 짧고, 모델은 3-nt 간격 규칙을 해상하지 못한다.", "body"))
    st.append(P(
        "<b>7b. 선택 편향·위양성 귀무분석 — 단순 mismatch 기반 선정은 특이성이 없다.</b> 970 후보 미토콘드리아 전사체 귀무분석(독립 감사 인용; 표 10c)에서 우연 일치 확률은 균등 단일 창 1.56%에서 시작해 "
        "실제 문맥·15부위 탐색 34.09%, 코돈 위상 보존 37.75%, 국소 문맥 보존 25.00%, 11간격 탐색 98.48%(관측 3 vs 기대 3.58; ≥3일 확률 73.71%), 반복 기호 순열·15부위·11간격 99.64%까지 올라간다. "
        "따라서 단순 mismatch 기반 표적 선정은 통계적 특이성이 부족하다. 이는 원문 난제의 커스텀 순위 검정(3/17·7/15·5/16)을 반증하지는 않는다 — 그 점수화 코드와 귀무모형이 비공개여서 여전히 재현되지 않는다.", "body"))
    st.append(P(
        "<b>8. 주장을 진전시킬 것.</b> (i) 조건별 추가 seed AF3 작업(C=1 vs C=0 분기 검정) — 역방향 염기-3 대조 <code>Edit_C3A</code>·<code>Uned_A3C</code>는 준비만 되고 <b>미실행</b>(§4.9 표 10d); "
        "(ii) 576 aa 판독틀로 디코딩한 반복 배열에서 얻은 0-mismatch 표적; "
        "(iii) 소재 전체 길이·생리적 간격 RNA 기질(배열 발자국 이상)과 반복 변이 대조; (iv) <b>습식 RNA 결합(EMSA)·Zn 의존 deaminase 활성·편집 검정</b> — AF3는 ΔG도 촉매도 주지 않는다; "
        "(v) 저자의 반복 탐색·점수화 코드 공개(3/17·7/15·5/16 재계산).", "body"))

    st.extend(h2("4.9 후속 대조 — v1.3.0 보충에서 실행 완료 (상세: 부록 D)"))
    st.append(P(
        "독립 감사(2026-12-28 21:59 KST)가 설계한 후속 AlphaFold Server 작업 2건(<b>Edit_C3A</b>·<b>Uned_A3C</b>)은 v1.2.0에서 «예정 — 미실행»으로 기록되었으나, "
        "<b>2026-12-29 실행 완료</b>되어 v1.3.0 보충(2조건 × 5모델 = 10모델; <code>inputs/af3_142_G13975_Edit_C3A_ZN.json</code>·<code>af3_142_G13975_Uned_A3C_ZN.json</code> 패키지)으로 수록했다. "
        "상세 결과·표 S1–S6·그림 4는 <b>부록 D</b>에 있다. 두 대조는 같은 3번 염기(양옆 U)를 배경 사이에서 상호 치환하고 나머지 11염기와 각 배경의 짝 seed를 유지한다.", "body"))
    t10d = [
        ["대조", "배경 RNA", "치환", "결과 RNA", "조성", "seed", "실행 상태(입력 JSON 패키지)"],
        ["<b>Edit_C3A</b>", "cob378edit <code>AUCUUUAUUAUA</code>", "cob369 C3→A", "<code>AUAUUUAUUAUA</code>", "A5/U7/C0", "142001", "<b>실행 완료</b> · <code>inputs/af3_142_G13975_Edit_C3A_ZN.json</code>"],
        ["<b>Uned_A3C</b>", "cob382unedA <code>UUAUUAUAUUAA</code>", "cob373 A3→C", "<code>UUCUUAUAUUAA</code>", "A4/U7/C1", "142003", "<b>실행 완료</b> · <code>inputs/af3_142_G13975_Uned_A3C_ZN.json</code> (cob378=nt8)"],
    ]
    st.append(table_block("10d", "후속 대조 — <b>2026-12-29 실행 완료</b> (v1.3.0 보충; 2조건 × 5모델 = 10모델, template-free, has_clash=0.0)",
                          make_table(t10d, [46, 92, 44, 86, 38, 28, 169], font_size=5.6, leading=7.5)))
    st.append(P(
        "<b>사전 지정 해석 대비 결과(요약):</b> 「Edit_C3A 하락·Uned_A3C 상승 → 공통 치환 효과 지지」가 아니라, deaminase/ZN pLDDT는 <b>위치 3 염기가 아니라 배경</b>을 따랐다 "
        "(Edit 배경 C3 79.58 / A3 83.30 둘 다 높음; Uned 배경 A3 43.54 / C3 54.90 둘 다 낮음·중간). 동일 배경 치환 전후: Edit ipTM <b>0.760→0.670</b>, Zn–RNA <b>48.35→48.36 Å(+0.01 Å)</b>; "
        "Uned ipTM <b>0.710→0.730</b>, Zn–RNA <b>10.96→21.05 Å(+10.09 Å — 오히려 멀어짐)</b>. 최근접 염기는 nt11–12(A), 치환 nt3(C) 0/5. 추론적 p-값 없음(단일 seed·8-nt 겹침·의사반복).", "body"))

    st.extend(h2("4.10 v1.4.0 보충 — 두 번째 독립 seed(142001) 재현이 바꾼 것 (상세: 부록 E)"))
    st.append(P(
        "2026-12-29 저녁, 두 비편집 배경 RNA를 <b>seed 142001</b>로 다시 실행한 10모델(Uned_orig_142001·Uned_A3C_142001)을 추가했다. 기존 cob382unedA(v1.2.0)·Uned_A3C(v1.3.0)는 <b>둘 다 이미 seed 142003</b>이었음이 직접 확인되어, 새 쌍은 두 RNA 모두의 <b>두 번째 독립 seed 재현</b>이다. "
        "(i) <b>Zn→RNA 촉매 거리 기각은 유지:</b> seed 간 변동 Uned_orig 31.28 Å(42.24 vs 10.96)·Uned_A3C 19.36 Å(40.41 vs 21.05)가 치환 효과(−1.83 Å at 142001; +10.09 Å at 142003)보다 훨씬 크고, 최근접 염기는 nt11–12(A)이며 nt3·cob378(nt8)은 0/5. "
        "(ii) <b>C 보유군 − A 보유군 계면 예측 신뢰도는 3/3 비교 모두 C 우세</b>(ΔipTM +0.090/+0.060/+0.020; ΔPAE −1.84/−0.97/−1.08 Å; RNA pLDDT +7.81/+6.28/+6.51) — 단, C 증가·A 감소·국소 서열 변화 동시 발생, 단일 seed, 추론적 p-값 없음 → <b>독립 인과효과·통계적 유의성 미확정</b>. "
        "(iii) <b>단일 seed pLDDT branch는 안정적이지 않다:</b> 같은 A5/U7·C=0 RNA의 deaminase pLDDT가 43.54(142003) → 75.82(142001), Uned_A3C 54.90 → 75.94, ZN 51.65 → 81.40·62.07 → 80.57; seed 142001에서는 편집 배경(C3 79.58, A3 83.30)까지 포함해 네 조건 모두 높다(75.8–83.3). 낮은 unedA branch는 <b>seed 142003 특이적</b>이었다. "
        "(iv) 10/10 `has_clash=0.0`이지만 10/10에 <2.0 Å 국소 중첩(121쌍, 41쌍 <1.5 Å, 최소 0.16 Å Uned_orig_142001 m4 W120 CH2–A3 C6).", "body"))

    # ================= Ⅴ. 한계 =================
    st.extend(h1("Ⅴ", "한계와 정직한 범위"))
    st.append(P(
        "1. <b>습식 실험·화학 없음.</b> AF3 점수(ipTM/pTM/PAE/pLDDT)는 신뢰도 추정이지 친화도가 아니다; 결합·Zn 의존 탈아미노화·RNA 편집 검정은 하지 않았다.<br/>"
        "2. <b>조건당 한 seed</b>(본편 142001–142004; v1.3.0 보충 142001·142003; v1.4.0 보충 142001쌍)이며 5모델은 한 seed의 확산 표본 5개(실질 n=1/조건)인 의사반복으로 독립 생물학적 반복이 아니다. 본편의 5 vs 5 범위 분리 정확 순열확률 1/252(단측)은 교환가능성 가정에서만 성립하며, 5/5·25/25는 탐색적 기술 분리다. 보충·seed 재현에는 추론적 p-값을 쓰지 않는다. <b>v1.4.0 seed 재현이 보여주듯 같은 RNA에서도 deaminase pLDDT가 +32.28/+21.04, ZN→RNA가 31.28/19.36 Å 변한다.</b><br/>"
        "3. <b>본편 20모델은 4조건만 시험</b>했다(12-nt RNA 3종 + apo_ZN); v1.3.0 보충이 교차 치환 2조건 × 5모델 = 10모델, v1.4.0 보충이 비편집 배경 두 RNA의 두 번째 seed(142001) 2조건 × 5모델 = 10모델을 추가해 합계 <b>8작업 40모델</b>(서로 다른 12-nt RNA 5종 + apo_ZN)이다. 다중 seed는 비편집 배경 두 RNA에만 있고(142003·142001), 편집 배경·셔플은 여전히 단일 seed다. 반복 변이 대조, 다른 융합 family(예: GEMP01029709, PF14424 34.9 bits), 더 긴 RNA 기질은 아직 없다.<br/>"
        "4. <b>cob 378 RNA는 가설 RNA이며, 576 aa 동일 간격 1-mismatch(4/5) 주장은 철회</b>(§3.8 표 10a: 576 aa 동일 간격 <code>CUUUAU</code> 2/5; 4/5는 610 aa 형제 판독틀); 12-nt RNA로는 3-nt 간격 규칙과 6반복 판독을 구조적으로 해상할 수 없다.<br/>"
        "5. <b>원문 일치 통계(3/17·7/15·5/16)와 8부위 SRA read 수는 재현하지 못했다</b> — 커스텀 프로그램 비공개, SRA reads는 범위 밖.<br/>"
        "6. <b>예측 신뢰도 분기는 가설이다.</b> E/S(A4/U7/C1)와 U(A5/U7, C=0)는 조성·순서/문맥·seed가 동시에 다르고 C=0 조건은 단일 RNA 종뿐이므로 관찰된 RNA 조건 연관 변화로만 읽는다; 단일 seed 변동을 배제할 수 없다. v1.3.0 교차 치환 대조는 이 분기가 위치 3 염기가 아니라 배경을 따른다는 점을 보였다. <b>v1.4.0 seed 142001 재현에서 같은 A5/U7·C=0 RNA의 deaminase pLDDT가 43.54→75.82, Uned_A3C 54.90→75.94로 상승해 낮은 unedA branch는 seed 142003 특이적으로 드러났다(네 조건 모두 75.8–83.3).</b><br/>"
        "7. <b>촉매 배치 미재현:</b> ZN→RNA 45.6–49.1 Å(edit), 32.2–39.7 Å(shuffle); unedA 5.8–13.6 Å는 저신뢰 deaminase 착시(deaminase pLDDT 41.6–45.3, seed 142003). 보충: Edit_C3A 48.36 Å(원본 48.35 Å, +0.01 Å); Uned_A3C 21.05 Å(원본 10.96 Å에서 <b>+10.09 Å 멀어짐</b>); 최근접 염기는 nt11–12(A)이며 치환 nt3(C) 0/5(36.21–41.48 Å). v1.4.0 seed 142001: Uned_orig 42.24 Å·Uned_A3C 40.41 Å, 최근접 nt11–12(A), nt3·cob378 nt8 0/5; seed 변동 31.28/19.36 Å ≫ 치환 효과 −1.83 Å.<br/>"
        "8. <b><code>has_clash = 0.0</code>은 전역 임계치 플래그이며 겹침 없음 보증이 아니다:</b> RNA 15/15 모델에 &lt;2.0 Å 단백질–RNA 국소 중첩 쌍(151쌍; 최소 0.52 Å); v1.3.0 보충 10/10 모델에도 &lt;2.0 Å 국소 중첩(113쌍, 29쌍 &lt;1.5 Å, 최소 0.17 Å Edit_C3A m3 W120 CZ3–U5 N3); v1.4.0 보충 10/10 모델 121쌍, 41쌍 &lt;1.5 Å, 최소 0.16 Å(Uned_orig_142001 m4 W120 CH2–A3 C6).<br/>"
        "9. <b>AF3 체인 재배치</b>(B = ZN, C = RNA)는 출력 mmCIF와 토큰 수로 적발했고 모든 수치가 검증된 역할 지도를 사용한다. 템플릿은 사용되지 않았다(<code>_ma_template</code> 0행; <code>templates/</code> 없음; 40/40 모델).<br/>"
        "10. <b>우선권 주장 아님.</b> «선행 감사 0팀»은 2026-12-28에 검색한 공개 인덱스(Zenodo, DataCite, GitHub repo/issues, Europe PMC, Crossref; OpenAlex HTTP 429)에 한정된다.<br/>"
        "11. <b>로컬 AF3 원시 출력은 재배포하지 않는다</b>(AlphaFold Server Output Terms of Use); 파생 수치는 <code>results/verified_numbers.json</code>(본편 v1.2.0, 무변경)·<code>results/supplement_v1_3_0.json</code>(v1.3.0 보충, 무변경)·<code>results/supplement_v1_4_0.json</code>(v1.4.0 보충)에 있다(좌표·PAE 행렬·MSA 없음). "
        "이 패키지는 <b>v1.4.0 로컬 보충</b>(미배포; GitHub main은 v1.1.0 유지; 공개 기록 v1.0.0 Release·Zenodo record 25708579 — Version DOI 10.5281/zenodo.25708579·Concept DOI 10.5281/zenodo.25708578 무변경; v1.2.0·v1.3.0·v1.4.0 Release·Zenodo 예치 없음).<br/>"
        "12. <b>v1.2.0 교정:</b> 판독틀 철회(§3.8 표 10a), 편집 부위 감사(표 10b), 970 후보 선택 편향 귀무분석(표 10c, 인용), 잔기 접촉 빈도 반올림 교정; 예정 대조 Edit_C3A·Uned_A3C는 v1.3.0에서 실행 완료(부록 D).<br/>"
        "13. <b>v1.3.0 보충 한계:</b> 2조건 × 5모델 = 10모델, 조건당 seed 1개(142001·142003)의 5확산 표본(의사반복); 두 12-nt 창 cob 371–378 8 nt 겹침; 배경–seed 교란; <b>추론적 p-값 없음</b>; Edit_C3A–Uned_A3C 27.31 Å 차이는 배경·seed 차이이며 A3C 효과 아님; deaminase/ZN pLDDT는 위치 3 염기보다 배경을 따름; cob 378은 편집 창 nt12·비편집 창 nt8(치환 nt3 = cob369·cob373); Boltz-2 교차 엔진은 전역 ipTM 중앙 +0.014·평균 −0.023(방향 반전), pair [1][0] 0.781 동일, Zn 기하 미재현.<br/>"
        "14. <b>v1.4.0 보충 한계·교정:</b> 2조건 × 5모델 = 10모델(seed 142001: Uned_orig_142001, Uned_A3C_142001); 기존 cob382unedA·Uned_A3C는 둘 다 seed 142003이었음; 조건당 seed 1개(5확산 표본=의사반복), 추론적 p-값 없음; C 보유군 − A 보유군 계면 신뢰도 3/3 양(ΔipTM +0.090/+0.060/+0.020; ΔPAE −1.84/−0.97/−1.08 Å; RNA pLDDT +7.81/+6.28/+6.51; ipTM 교차쌍 24/25·25/25·15/25; PAE 교차쌍 25/25·24/25·20/25)이나 C 증가·A 감소·국소 서열 변화 동시 → 인과효과·유의성 미확정; Zn→RNA 촉매 거리 기각 유지(seed 변동 31.28/19.36 Å ≫ 치환, 최근접 nt11–12(A), nt3·cob378 0/5); deaminase/ZN pLDDT는 seed 의존(Uned_orig 43.54→75.82; Uned_A3C 54.90→75.94; ZN 51.65→81.40·62.07→80.57) → 낮은 unedA branch는 seed 142003 특이적; 10/10 has_clash=0.0이나 10/10 &lt;2.0 Å 국소 중첩(121쌍, 41쌍 &lt;1.5 Å, 최소 0.16 Å); v1.3.0 「반대 방향」 문구 교정.", "body"))

    # ================= Ⅵ. 데이터 =================
    st.extend(h1("Ⅵ", "데이터·코드 가용성"))
    st.append(P(
        "• <b>본편 파생 수치 파일(v1.2.0, 무변경):</b> <code>results/verified_numbers.json</code> — 모델별 20행, 조건별 범위·평균, 6개 쌍별 비교, apo 대비 Δ 분기, ZN 기하, "
        "<code>has_clash</code> vs 겹침 분석, 잔기 프로파일, 체인 검증·재배치 기록, 입력 검사, Phase 1 스냅샷(<code>data/phase1/</code>).<br/>"
        "• <b>v1.3.0 보충 수치 파일:</b> <code>results/supplement_v1_3_0.json</code> — 보충 10모델 행, 동일 배경 전후·2×2 설계, 범위·중앙값·평균, ZN 최근접 염기, 겹침, Boltz-2 교차 엔진, brief 기준 검증. "
        "CSV: <code>results/supplement_10model_table.csv</code>.<br/>"
        "• <b>v1.4.0 보충 수치 파일:</b> <code>results/supplement_v1_4_0.json</code> — seed 142001 10모델 행, seed 정정, C 보유군−A 보유군 3건 비교, seed 재현, ZN 촉매 검사, 겹침, brief 기준 검증. "
        "CSV: <code>results/supplement_v1_4_0_10model_table.csv</code>.<br/>"
        "• <b>본편 CSV·기록:</b> <code>results/af3_20model_table.csv</code>, <code>results/per_residue_plddt_min_dist.csv</code>, <code>results/independent_audit_v1_2_0.json</code> — 판독틀 표, 편집 부위 감사, 970 후보 귀무분석(인용), 대조 2건은 v1.3.0에서 실행 완료.<br/>"
        "• <b>스크립트:</b> <code>scripts/01_analyze_af3_20models.py</code>(본편 재계산; <code>--af3-root</code>), "
        "<code>scripts/02_make_fig1_domain_ppr.py</code>, <code>scripts/03_make_fig2_rna_interface.py</code>, <code>scripts/04_make_fig3_zn_clash.py</code>(그림 1–3), "
        "<code>scripts/08_analyze_af3_supplement_v1_3_0.py</code>(v1.3.0 보충 재계산), <code>scripts/09_make_fig4_cross_substitution.py</code>(그림 4), "
        "<code>scripts/10_analyze_af3_supplement_v1_4_0.py</code>(v1.4.0 보충 재계산), <code>scripts/11_make_fig5_two_seed.py</code>(그림 5), "
        "<code>scripts/05_build_ko_pdf.py</code>(국문 PDF), <code>scripts/06_verify_package.py</code>(패키지 검증), <code>scripts/07_write_manuscript_md.py</code>(영문 원고).<br/>"
        "• <b>입력:</b> <code>inputs/</code> — 제출한 AF3 작업 요청 JSON <b>8종</b>(본편 4 + v1.3.0 2 + v1.4.0 2; 각 <code>job_request.json</code>과 파싱 동등), <code>FUSION_142_GEMP01013975_verified.fasta</code>, "
        "<code>AF3_142_sequence_metadata.json</code>, <code>README_inputs.md</code>.<br/>"
        "• <b>그림:</b> <code>figures/fig1_domain_and_ppr_scores.{png,pdf}</code>, <code>fig2_rna_interface_and_pae.{png,pdf}</code>, <code>fig3_zn_distance_and_clash_audit.{png,pdf}</code>, "
        "<code>fig4_cross_substitution_controls.{png,pdf}</code>, <code>fig5_v140_two_seed_c_vs_a.{png,pdf}</code>.<br/>"
        "• <b>Phase 1 보고서:</b> <code>docs/phase1-audit-2026-12-28.md</code>; 기계판독: <code>data/phase1/</code> (fusion_family_summary_13.json, template_circularity.json, "
        "af3_input_validation.json, novelty_audit_2026-12-28.json, mt_edits_genbank.json, pf14424_hits.json).<br/>"
        "• <b>약관:</b> <code>terms_of_use.md</code>(AlphaFold Server Output Terms of Use).", "body"))

    # ================= Ⅶ. 참고문헌 =================
    st.extend(h1("Ⅶ", "참고문헌"))
    refs = [
        "[1] Anthropic — <i>Claude Conjectures — Conjecture #142: A parasitic dinoflagellate may use the plant PPR code to select adenosines for mitochondrial RNA editing</i>, Version 1, 17 Dec 2026, <code>conjectures.claude.com/genome-gazing/142</code> (status conjecture/Open; section gene-editors; content_sha256 <code>97dfaa3dcb8f992d543e3be781dfd8a21893b7d70157d0113f035a79d240989a</code>).",
        "[2] Jackson, C.J. et al. — <i>The Mitochondrial Genome and Transcriptome of the Basal Dinoflagellate Hematodinium sp.</i>, Genome Biol. Evol. 2012, doi:10.1093/gbe/evr122.",
        "[3] Mungpakdee, S. et al. — <i>Massive Gene Transfer and Extensive RNA Editing of a Symbiotic Dinoflagellate Plastid Genome</i>, Genome Biol. Evol. 2014, doi:10.1093/gbe/evu109.",
        "[4] Liew, Y.J. et al. — <i>Condition-specific RNA editing in the coral symbiont Symbiodinium microadriaticum</i>, PLoS Genet. 2017, doi:10.1371/journal.pgen.1006619.",
        "[5] Berdieva, M. et al. — <i>RNA-Binding Proteins in Dinoflagellates</i>, Int. J. Mol. Sci. 2026, <code>pmc.ncbi.nlm.nih.gov/articles/PMC12787238</code>.",
        "[6] Abramson, J. et al. — <i>Accurate structure prediction of biomolecular interactions with AlphaFold 3</i>, Nature 630, 493–500 (2024), doi:10.1038/s41586-024-07487-w.",
        "[7] Valach, M. et al. — <i>A microeukaryotic PPR-DYW protein supports multisite C- and A-deamination RNA editing</i>, bioRxiv 2026, doi:10.64898/2026.09.04.749523.",
        "[8] Barkan, A. et al. — <i>A combinatorial amino acid code for RNA recognition by pentatricopeptide repeat proteins</i>, PLoS Genet. 2012, doi:10.1371/journal.pgen.1002910; Yan, J. et al. — <i>Delineation of pentatricopeptide repeat codes for target RNA prediction</i>, Nucleic Acids Res. 2019, doi:10.1093/nar/gkz075.",
        "[9] Gilboda (@gilboda1) — <i>Claude Conjecture #142 — Hematodinium PPR–deaminase 융합 · 1단계 정밀 해부 · AF3 입력 준비</i>, Phase 1 감사 보고서, 2026-12-28 14:30 KST (패키지 <code>docs/phase1-audit-2026-12-28.md</code>; 기계판독 <code>data/phase1/</code>).",
        "[10] Gilboda (@gilboda1), Ph.D. — <i>Independent Computational Auditing of AI-Generated Biological Conjectures: A 13-Preprint Protocol, Failure-Mode Taxonomy, and Corpus</i>, v1.0.0, 2026-12-28, DOI <code>10.5281/zenodo.25705162</code> (<code>doi.org/10.5281/zenodo.25705162</code>).",
        "[11] EukProt v3 EP00397 (Hematodinium sp. SG-2012; GEMP01 TSA, NCBI TSA master <code>GEMP00000000.1</code>, PRJNA317731, 222,656 전사체), NCBI/ENA; GenBank <code>HE610721</code>–<code>HE610773</code>; Pfam <code>PF14424</code>, <code>PF13041</code>, <code>PF01535</code>, <code>PF12854</code>, <code>PF13812</code>; AlphaFold DB <code>A0A813FCG5</code>, <code>A0A1Q4R5D6</code> — 2026-12-28 조회.",
        "[12] Google DeepMind — <i>AlphaFold Server Output Terms of Use</i>, <code>alphafoldserver.com/output-terms</code> (패키지 <code>terms_of_use.md</code>).",
    ]
    for r in refs:
        st.append(P(r, "ref"))
    st.append(Spacer(1, 6))

    # ================= 부록 A =================
    st.extend(h1("부록 A", "20모델 전체 표 (모든 값: results/verified_numbers.json → models)"))
    cond_short = {"cob378edit": "E", "cob378shuf": "S", "cob382uneda": "U", "apo": "A"}
    rows = [["조건", "모델", "seed", "ipTM", "A–RNA<br/>ipTM", "A–ZN<br/>ipTM", "PAE<br/>A→RNA", "PAE 중앙<br/>A→RNA", "deam<br/>pLDDT", "PPR<br/>pLDDT", "RNA<br/>pLDDT", "ZN<br/>pLDDT", "&lt;4 Å", "&lt;2 Å", "min<br/>Å", "ZN→RNA<br/>Å", "clash"]]
    for r in MODELS:
        rows.append([
            f"<b>{cond_short[r['condition']]}</b>", f"m{r['model']}", r["seed"],
            f"{r['iptm']:.2f}",
            f"{r['pair_iptm_A_RNA']:.2f}" if r["pair_iptm_A_RNA"] is not None else "—",
            f"{r['pair_iptm_A_ZN']:.2f}",
            f"{r['pae_min_A_to_RNA']:.1f}" if r["pae_min_A_to_RNA"] is not None else "—",
            f"{r['pae_median_A_to_RNA']:.1f}" if r["pae_median_A_to_RNA"] is not None else "—",
            f"{r['plddt_deam_module']:.1f}", f"{r['plddt_ppr_array']:.1f}",
            f"{r['plddt_rna']:.1f}" if r["plddt_rna"] is not None else "—",
            f"{r['plddt_zn']:.1f}",
            f"{int(r['contacts_lt4'])}" if r["contacts_lt4"] is not None else "—",
            f"{int(r['contacts_lt2'])}" if r["contacts_lt2"] is not None else "—",
            f"{r['min_prot_rna_dist']:.2f}" if r["min_prot_rna_dist"] is not None else "—",
            f"{r['zn']['zn_rna_min']:.1f}" if r["zn"]["zn_rna_min"] is not None else "—",
            f"{r['has_clash']:.1f}"])
    st.extend(table_split(11, "AF3 20모델 전체 — 조건: E = cob378edit, S = cob378shuf, U = cob382unedA, A = apo_ZN. "
                              "A–RNA/A–ZN ipTM = chain-pair ipTM; PAE 단위 Å; deam = deaminase 모듈 pLDDT(450–576); PPR = PPR 배열 pLDDT(50–265); "
                              "RNA = chain C pLDDT; ZN = ZN 이온 pLDDT; &lt;2 Å = 2.0 Å 미만 단백질–RNA 중원자 쌍 수. <b>20모델 모두 has_clash = 0.0</b>.",
                          make_table(rows, [20, 18, 26, 22, 24, 24, 27, 28, 27, 27, 27, 28, 18, 18, 20, 31, 22], font_size=5.5, leading=7.2)))
    st.append(Spacer(1, 4))

    # ================= 부록 B =================
    st.extend(h1("부록 B", "주장별 판정표"))
    t_verdict = [
        ["#", "주장", "이 패키지의 시험", "결과", "판정"],
        ["B1", "GEMP01이 PPR–deaminase 융합(PF13041 ≥4 + PF14424 + H-x-E…C-x-x-C)을 인코딩", "Phase 1 HMM 스캔[9]", "융합 family 13개; 대표 GEMP01013975|+2 576 aa, 6반복, PF14424 12.3 bits, HAE524…CISC549", "<b>지지</b>(Phase 1)"],
        ["B2", "<i>Hematodinium</i> 미토콘드리아 mRNA가 지목 부위에서 A→G 편집", "Phase 1 GenBank DNA/mRNA 정렬", "A→G 15 유지(cob 378은 HE610756·HE610757 이중 확인; cox1 592·1048); cox1 C→U 4 후보; cob 523·588 제외 권고(289 nt 갭); cox3 670 보류; cox1 427은 GenBank DNA 커버 없음", "<b>지지</b>(A→G 15; cox1 C→U 4 후보; cox1 427 미확인)"],
        ["B3", "원문 융합 일치 통계 3/17·7/15·5/16", "—", "커스텀 프로그램 비공개; 페이지만으로 재현 불가", "<b>미재현</b>"],
        ["B4", "12-nt RNA가 PPR 배열 면에 결합", "AF3 E/S/U, 15모델", "A–RNA ipTM 0.74–0.80 / 0.73–0.74 / 0.66–0.75; PAE 최소 3.0–3.8 / 4.3–4.6 / 3.3–5.3 Å; 접촉 잔기 37–54", "<b>지지</b>(계면 신뢰도; 특이성 아님)"],
        ["B5", "편집-A RNA가 조성 동일 셔플보다 높은 계면 예측 신뢰도를 보임", "AF3 E vs S, 5+5모델", "PAE 최소·중앙값, RNA pLDDT, PPR pLDDT: edit 25/25, 완전 범위 분리(p = 1/252; 탐색적); <b>A–RNA ipTM 미분리</b>(0.74–0.80 vs 0.73–0.74); deaminase/ZN pLDDT는 셔플 우세", "<b>부분 — 기저 특이성 아님</b>"],
        ["B6", "관찰된 RNA 조건 연관 변화: A4/U7/C1 RNA는 deaminase 모듈 예측 신뢰도 상승, A5/U7·C=0 비편집-A는 하락", "AF3 E/S/U vs apo, 20모델", "deaminase 모듈 78.6–80.4 / 80.3–81.8 vs apo 64.7–65.6 vs unedA 41.6–45.3 (+14.4/+15.8/−21.4); ZN pLDDT 같은 분기; 조성·순서/문맥·seed 교란 + C=0 RNA 1종뿐", "<b>관찰된 조건 연관 변화</b>(단일 seed; 인과 아님)"],
        ["B7", "Zn 자리가 RNA에 닿아 촉매를 함의", "ZN→RNA 거리", "edit 45.6–49.1 Å, shuffle 32.2–39.7 Å; unedA 5.8–13.6 Å는 저신뢰 deaminase 착시(deam pLDDT 41.6–45.3)", "<b>미지지 — 촉매 배치 미재현</b>"],
        ["B8", "AF3 모델은 겹침 없음(<code>has_clash = 0.0</code>)", "20모델 중원자 거리 재계산", "RNA 15/15 &lt;2.0 Å; 11/15 &lt;1.5 Å; 151쌍; 최소 0.52 Å", "<b>전역 임계치 이하 국소 중첩 (플래그 한계)</b>"],
        ["B9", "생체 내 PPR 코드 방향 A→G 편집", "—", "습식 데이터 없음; 12-nt RNA는 가설 RNA(576 aa 1-mismatch 주장 철회)", "<b>미결</b>"],
        ["B10", "576 aa 단백질이 동일 간격 1-mismatch(4/5) cob 378 표적을 가짐", "576 aa 판독열 <code>AUCU?C</code>로 12-nt RNA 재판독", "610 aa AUCUUUAU 4/5; 576 aa 동일 간격 CUUUAU 2/5; 끝점 −3 UUUAUU 1/5; 간격 5 AUCUUU 4/5; cob 378은 원문 기지 후보", "<b>철회(v1.2.0)</b>"],
        ["B11", "단순 mismatch 기반 표적 선정이 통계적 특이성을 가짐", "970 후보 귀무분석(표 10c, 인용)", "균등 1.56% → 문맥·15부위 34.09% → 11간격 98.48%(관측 3 vs 기대 3.58; ≥3 73.71%) → 반복 순열 99.64%", "<b>미지지 — 원문 커스텀 순위 검정 반증은 아님</b>"],
        ["B12", "cob 378이 이 감사의 독립 신규 예측", "원문 난제 페이지(ev-map)", "<i>H. perezi</i> 융합 1위·<i>Hematodinium</i> sp. 상동체 2위", "<b>독립 아님(기지 후보)</b>"],
        ["B13", "위치 3의 C가 deaminase/ZN 예측 신뢰도 분기를 만든다(A4/U7/C1 vs A5/U7·C=0)", "AF3 교차 치환 2×2 (Edit_C3A·Uned_A3C, 10모델; 부록 D) + seed 재현(부록 E)", "Edit 배경 C3 79.58 / A3 83.30; Uned 배경 seed 142003 A3 43.54 / C3 54.90; seed 142001 A3 75.82 / C3 75.94(동등); 일관된 위치-3 효과 없음; seed 효과가 지배(B16)", "<b>위치-3 특이 효과로 미지지</b>(v1.3.0/v1.4.0; 기술 통계, p-값 없음)"],
        ["B14", "A3C 치환이 치환한 nt3(C)를 Zn 활성부위로 가까이 데려온다", "ZN–염기별 거리(부록 D 표 S4; 부록 E)", "ZN→RNA 10.96→21.05 Å(seed 142003, +10.09 Å 멀어짐); seed 142001 42.24→40.41 Å(−1.83 Å); 최근접 nt11–12(A), nt3(C) 0/5(36.21–41.48 Å at 142003; 69.94–74.85 Å at 142001); cob378=nt8(A) 0/5", "<b>미지지 — 활성부위 도달 없음, 최근접은 3′ 말단 A11–12</b>"],
        ["B15", "C 보유군이 A 보유군보다 높은 계면 예측 신뢰도를 가진다", "C 보유군 − A 보유군, 동일 배경 비교 3건(v1.3.0 §+v1.4.0 부록 E 표 S9)", "3/3 ipTM 중앙 높음(+0.090/+0.060/+0.020), PAE 최소 낮음(−1.84/−0.97/−1.08 Å), RNA pLDDT 높음(+7.81/+6.28/+6.51); ipTM 교차쌍 24/25·25/25·15/25; PAE 교차쌍 25/25·24/25·20/25; C 증가·A 감소·국소 서열 변화 동시; 단일 seed", "<b>방향 3/3 양(기술 통계); 독립 인과효과·유의성 미확정</b>"],
        ["B16", "낮은 unedA pLDDT branch(A5/U7·C=0)는 안정적인 RNA 조건 효과다", "Seed 재현 142003 vs 142001(부록 E 표 S8)", "같은 A5/U7·C=0 RNA: deaminase pLDDT 43.54(142003) → 75.82(142001); Uned_A3C 54.90 → 75.94; ZN 51.65 → 81.40, 62.07 → 80.57; seed 142001 네 조건 모두 높음(75.8–83.3)", "<b>재현되지 않음 — seed 142003 특이적 단일 seed branch</b>"],
        ["B17", "Seed 변동이 A3C 치환 효과보다 작다(Zn→RNA)", "Seed 재현 + ZN 기하(부록 E)", "Seed 변동 31.28 Å(Uned_orig)·19.36 Å(Uned_A3C); 치환 효과 −1.83 Å(seed 142001) vs +10.09 Å(seed 142003); 최근접 염기는 nt3·cob378 nt8이 아님(0/5)", "<b>미지지 — seed 변동이 지배; 촉매 거리 기각 유지(v1.4.0)</b>"],
    ]
    st.extend(table_split(12, "주장별 판정표 — 지지/미지지/미결을 분리",
                          make_table(t_verdict, [18, 108, 66, 196, 91], font_size=6.0, leading=8.1)))
    st.append(Spacer(1, 6))

    # ================= 부록 C =================
    st.extend(h1("부록 C", "용어"))
    st.append(P(
        "• <b>ipTM / pTM / PAE / pLDDT</b> — AlphaFold 3 인터페이스 예측 TM-점수, 예측 TM-점수, 예측 정렬 오차(Å; 최소·중앙값 병기), 잔기별 신뢰도(0–100). 이들은 <b>예측 신뢰도(prediction confidence)</b> 지표이며 결합·친화도·촉매 측정값이 아니다.<br/>"
        "• <b>E / S / U / A</b> — cob378edit(편집-A RNA, A4/U7/C1), cob378shuf(조성 동일 셔플, A4/U7/C1), cob382unedA(비편집-A RNA, A5/U7·C=0), apo_ZN(RNA 없음).<br/>"
        "• <b>deaminase 모듈</b> — GEMP01013975|+2의 잔기 450–576(127 aa; PF14424 hit 534–569와 Zn 모티프 HAE524…CISC549–552 포함); pLDDT는 구간 all-atom 평균.<br/>"
        "• <b>PPR 배열</b> — 잔기 50–265(216 aa = PF13041 6반복; state-7 앵커 52/88/123/159/196/232); pLDDT는 구간 all-atom 평균.<br/>"
        "• <b>ZN 기하</b> — ZN 이온(chain B)에서 H524·E526·C549·C552(배위), H546(비배위), 최근접 단백질 원자, 최근접 RNA 원자(ZN→RNA)까지 거리.<br/>"
        "• <b>완전 분리 / 탐색적 기술 분리</b> — 두 조건의 5모델 범위가 겹치지 않음; 교환가능성 가정에서 정확 순열확률 단측 1/252. 조건당 seed 1개(5 확산 표본 = 실질 n=1/조건)이므로 5/5·25/25는 독립 검증이 아닌 탐색적 기술 분리(exploratory descriptive separation)다.<br/>"
        "• <b>has_clash</b> — AF3 전역 대규모 충돌 플래그(한 체인 원자 50% 초과 또는 체인 쌍 100개 초과 원자 충돌 시에만 상승); 0.0이 충돌 없음 보증은 아니다.<br/>"
        "• <b>저신뢰 deaminase 착시(low-confidence-deaminase artefact)</b> — deaminase 모듈의 예측 신뢰도가 낮아(pLDDT 낮음) RNA 가까이 놓이면서 생기는 짧은 ZN→RNA 거리; 활성부위 결합이 아님(v1.2.0 용어 정리). <b>v1.4.0:</b> 이 저신뢰 unedA 상태는 seed 142003에서 관찰된 것이며, 같은 RNA도 seed 142001에서는 deaminase pLDDT 75.82·ZN→RNA 42.24 Å로 높다(seed 142003 특이적).<br/>"
        "• <b>판독틀 철회(v1.2.0)</b> — 4/5(1-mismatch) 판독 일치는 610 aa 형제 판독틀에만 해당; 576 aa 단백질 동일 간격 창은 <code>CUUUAU</code>(2/5).<br/>"
        "• <b>970 후보 선택 편향 귀무분석</b> — 단순 mismatch 기반 표적 선정이 통계적 특이성이 없음을 보이는 정확확률 귀무분석(독립 감사 인용; 원문 커스텀 순위 검정 반증은 아님).<br/>"
        "• <b>v1.3.0 교차 치환 보충</b> — Edit_C3A(편집 배경, cob369 nt3 C→A, seed 142001)·Uned_A3C(비편집 배경, cob373 nt3 A→C, seed 142003), 10모델, template-free; 8-nt 창 겹침(cob 371–378); 추론적 p-값 없음.<br/>"
        "• <b>nt3 / cob 좌표(v1.3.0)</b> — 편집 창(cob 367–378)에서 nt3=cob369, cob378=nt12; 비편집 창(cob 371–382)에서 nt3=cob373, cob378=nt8, cob382=nt12; 두 창은 cob 371–378(8 nt, E·Edit_C3A·U에서 <code>UUAUUAUA</code>)가 겹친다.<br/>"
        "• <b>nt11–12(A)(v1.3.0)</b> — 3′ 말단 아데노신; Uned_A3C에서 Zn 이온에 가장 가까운 염기(nt11 2/5, nt12 3/5)이며, 치환 nt3(C)(0/5)가 아니다. 두 seed에 걸친 20개 비편집 배경 모델 전부에서 최근접 염기는 nt11–12(A)이고 nt3·cob378=nt8은 결코 최근접이 아니다(0/5).<br/>"
        "• <b>v1.4.0 두 번째 독립 seed 보충</b> — 비편집 배경 두 RNA의 seed 142001 재현: Uned_orig_142001(<code>UUAUUAUAUUAA</code> = cob382unedA RNA)과 Uned_A3C_142001(<code>UUCUUAUAUUAA</code> = Uned_A3C RNA), 10모델, template-free; 기존 cob382unedA(v1.2.0)·Uned_A3C(v1.3.0)는 둘 다 seed 142003이었음. 추론적 p-값 없음.<br/>"
        "• <b>C 보유군 − A 보유군</b> — v1.4.0에서 세 동일 배경·동일 seed 비교(Edit 142001: cob378edit vs Edit_C3A; Uned 142001: Uned_A3C_142001 vs Uned_orig_142001; Uned 142003: Uned_A3C vs cob382unedA)에 쓰는 방향. A–RNA ipTM·PAE 최소·RNA pLDDT 모두 3/3 양이나 교란(C 증가·A 감소·국소 서열 변화 동시)으로 인과 아님.<br/>"
        "• <b>seed 재현(seed replication)</b> — 같은 RNA를 다른 seed(142003·142001)로 실행한 비교. seed당 5확산 표본, 기술 통계만. seed 변동이 조건 간 차이보다 클 수 있다(예: ZN→RNA 31.28/19.36 Å; deaminase pLDDT +32.28/+21.04).<br/>"
        "• <b>[미재현]</b> — 이 패키지에서 재현하지 못한 값(원문 통계·비공개 데이터).", "body"))

    # ================= 부록 D — v1.3.0 보충 =================
    st.extend(h1("부록 D", "v1.3.0 보충 — AF3 교차 치환 대조 Edit_C3A · Uned_A3C (10모델)"))
    st.append(P(
        "2026-12-29 실행한 후속 AlphaFold Server 작업 2건(<b>Edit_C3A</b>, <b>Uned_A3C</b>; 2조건 × 5모델 = <b>10모델</b>)을 v1.3.0 로컬 보충으로 수록한다. "
        "본편 v1.2.0 20모델 수치는 무변경이며 패키지 총 <b>30모델</b>이다. 두 작업 모두 <code>useStructureTemplate: false</code>, <code>templates/</code> 없음, 10/10 mmCIF <code>_ma_template</code> 0행, "
        "체인은 모델마다 A=576-aa 단백질 · B=ZN 1원자 · C=12-nt RNA로 검증(토큰 589; 원자 A 4420 · B 1 · C 251(Edit_C3A)/249(Uned_A3C)), <code>has_clash = 0.0</code> 10/10이다. "
        "기계판독 수치: <code>results/supplement_v1_3_0.json</code>, <code>results/supplement_10model_table.csv</code>, 그림 4 <code>figures/fig4_cross_substitution_controls.png</code>.", "body"))
    st.append(P(
        "<b>설계와 한계(수치보다 먼저).</b> 두 12-nt 창은 cob 371–378 <b>8 nt가 겹치고</b>(원본·Edit_C3A <code>UUAUUAUA</code>; Uned_A3C는 cob373 치환으로 <code>UUCUUAUA</code>), 배경마다 짝 seed를 유지하므로 <b>배경과 seed가 교란</b>되어 있다. "
        "조건당 seed 1개(5확산 표본=의사반복)이며 <b>추론적 p-값은 일절 쓰지 않는다</b>(정확 순열확률·완전 분리 p 없음; 범위·중앙값·평균의 기술 통계만). "
        "cob 좌표: 편집 창(cob 367–378) cob378=<b>nt12</b>, 치환 nt3=<b>cob369</b>; 비편집 창(cob 371–382) cob378=<b>nt8</b>, 치환 nt3=<b>cob373</b>, cob382=nt12 "
        "(<code>inputs/AF3_142_sequence_metadata.json</code>·<code>data/phase1/mt_edits_genbank.json</code> cob mRNA_pos 378과 교차확인).", "body"))
    t_s1 = [
        ["배경 창 (seed)", "위치 3 = C", "위치 3 = A"],
        ["<b>편집 배경</b>: cob 367–378 (seed 142001; cob378=nt12; 치환 nt3=cob369)", "<b>E</b> cob378edit <code>AUCUUUAUUAUA</code> (A4/U7/C1) [v1.2.0]", "<b>Edit_C3A</b> <code>AUAUUUAUUAUA</code> (A5/U7/C0) [v1.3.0]"],
        ["<b>비편집 배경</b>: cob 371–382 (seed 142003; cob378=nt8; 치환 nt3=cob373)", "<b>Uned_A3C</b> <code>UUCUUAUAUUAA</code> (A4/U7/C1) [v1.3.0]", "<b>U</b> cob382unedA <code>UUAUUAUAUUAA</code> (A5/U7/C0) [v1.2.0]"],
    ]
    st.append(table_block("S1", "2×2 교차 치환 설계 — 배경(창) × 위치 3 염기. 두 창은 cob 371–378 8 nt 겹침; 배경–seed 교란",
                          make_table(t_s1, [165, 169, 169], font_size=6.0, leading=8.2)))

    t_s2 = [
        ["비교 (동일 배경)", "RNA", "A–RNA ipTM 중앙값 (범위; 평균)", "ZN→RNA 최소 중앙값 Å (범위)", "최근접 염기 (5모델)", "deam pLDDT", "ZN pLDDT", "RNA pLDDT", "PAE_min Å†"],
        ["cob378edit (Edit 원본, 142001)", "<code>AUCUUUAUUAUA</code>", "<b>0.760</b> (0.74–0.80; 0.770)", "<b>48.35</b> (45.63–49.10)", "nt12(A) 5/5", "79.58", "85.48", "67.04", "3.54 (3.05–3.77)"],
        ["<b>Edit_C3A</b> (142001)", "<code>AUAUUUAUUAUA</code>", "<b>0.670</b> (0.56–0.74; 0.656)", "<b>48.36</b> (46.08–49.03)", "nt12(A) 5/5", "83.30", "91.29", "59.23", "5.38 (4.20–7.02)"],
        ["<b>Δ Edit_C3A − Edit 원본</b>", "cob369 C3→A", "<b>−0.090</b>", "<b>+0.01 Å</b>", "nt3 0/5 (71.55–76.67 Å)", "+3.72", "+5.81", "−7.81", "+1.84"],
        ["cob382unedA (Uned 원본, 142003)", "<code>UUAUUAUAUUAA</code>", "<b>0.710</b> (0.66–0.75; 0.714)", "<b>10.96</b> (5.83–13.57)", "nt11(A) 3/5, nt12(A) 2/5", "43.54", "51.65", "58.45", "4.46 (3.29–5.28)"],
        ["<b>Uned_A3C</b> (142003)", "<code>UUCUUAUAUUAA</code>", "<b>0.730</b> (0.72–0.75; 0.736)", "<b>21.05</b> (12.71–21.35)", "nt11(A) 2/5, nt12(A) 3/5", "54.90", "62.07", "64.96", "3.38 (3.22–3.83)"],
        ["<b>Δ Uned_A3C − Uned 원본</b>", "cob373 A3→C", "<b>+0.020</b>", "<b>+10.09 Å (멀어짐)</b>", "nt3 0/5 (36.21–41.48 Å)", "+11.36", "+10.42", "+6.51", "−1.08"],
    ]
    st.append(table_block("S2", "<b>필수 — 동일 배경 치환 전후 비교</b>(중앙값; 괄호는 5모델 범위·평균). † PAE_min은 summary <code>chain_pair_pae_min</code>(제공 원자료 기준; full-data 재계산과 ≤0.07 Å 일치, 예: Edit_C3A full-data 4.20/4.20/5.40/6.60/7.00 → 중앙 5.40)",
                          make_table(t_s2, [64, 70, 62, 56, 66, 30, 28, 28, 45], font_size=5.4, leading=7.2,
                                     aligns=["l", "l", "r", "r", "l", "r", "r", "r", "r"])))

    t_s3 = [
        ["조건", "배경 / 위치 3", "A–RNA ipTM", "PAE min Å†", "RNA pLDDT", "deam pLDDT", "ZN pLDDT", "PPR pLDDT", "ZN→RNA Å", "최근접 염기"],
        ["cob378edit (E)", "편집 / C3", "0.760", "3.54", "67.04", "79.58", "85.48", "91.61", "48.35", "nt12(A) 5/5"],
        ["<b>Edit_C3A</b> *", "편집 / A3", "0.670", "5.38", "59.23", "83.30", "91.29", "91.22", "48.36", "nt12(A) 5/5"],
        ["cob378shuf (S)", "셔플", "0.730", "4.46", "58.91", "80.70", "86.75", "88.78", "38.73", "nt12(A) 5/5"],
        ["cob382unedA (U)", "비편집 / A3", "0.710", "4.46", "58.45", "43.54", "51.65", "88.32", "10.96", "nt11 3/5, nt12 2/5"],
        ["<b>Uned_A3C</b> *", "비편집 / C3", "0.730", "3.38", "64.96", "54.90", "62.07", "87.79", "21.05", "nt11 2/5, nt12 3/5"],
    ]
    st.append(table_block("S3", "RNA 5조건 중앙값(* = v1.3.0 보충). deaminase/ZN pLDDT는 위치 3 염기가 아니라 배경을 따른다 — Edit 배경 C3 79.58 / A3 83.30; Uned 배경 A3 43.54 / C3 54.90; apo 65.14",
                          make_table(t_s3, [66, 58, 48, 42, 44, 40, 38, 40, 46, 81], font_size=5.6, leading=7.5,
                                     aligns=["l", "l", "r", "r", "r", "r", "r", "r", "r", "l"])))

    t_s4 = [
        ["모델", "Edit_C3A 최근접 nt (Å)", "Edit_C3A nt3(A) (Å)", "Uned_A3C 최근접 nt (Å)", "Uned_A3C nt3(C) (Å)", "Uned_A3C nt8 = cob378 (Å)", "Uned_A3C nt3 − 최근접 (Å)"],
        ["m0", "nt12(A) 48.36", "76.67", "nt11(A) 21.35", "40.87", "32.11", "+19.52"],
        ["m1", "nt12(A) 48.95", "76.35", "nt12(A) 21.06", "41.48", "32.14", "+20.42"],
        ["m2", "nt12(A) 49.03", "75.01", "nt11(A) 14.07", "40.89", "26.22", "+26.82"],
        ["m3", "nt12(A) 46.72", "73.50", "nt12(A) 21.05", "40.97", "33.95", "+19.92"],
        ["m4", "nt12(A) 46.08", "71.55", "nt12(A) 12.71", "36.21", "23.90", "+23.50"],
    ]
    st.append(table_block("S4", "ZN 염기별 거리 — Uned_A3C에서 Zn에 가장 가까운 염기는 치환한 <b>nt3(C)가 아니라 3′ 말단 nt11–12(A)</b>(nt11 2/5, nt12 3/5; 12.71–21.35 Å). nt3(C)는 0/5, 36.21–41.48 Å(최근접 A보다 19.52–26.82 Å 더 멂). 비편집 창 cob378=nt8(A), 23.90–33.95 Å. Edit_C3A는 nt12(A) 5/5, nt3(A) 71.55–76.67 Å",
                          make_table(t_s4, [26, 68, 58, 68, 58, 62, 60], font_size=5.8, leading=7.7,
                                     aligns=["l", "l", "r", "l", "r", "r", "r"])))

    st.append(figure_block(4, "fig4_cross_substitution_controls.png",
                           "(A) A–RNA ipTM, (B) deaminase 모듈·ZN pLDDT(배경을 따름), (C) ZN 기하(최근접·치환 nt3·cob378), (D) PAE 최소 — v1.4.0에서 패널 D 라벨을 「C 보유군이 A 보유군보다 낮음」으로 교정. 10 new + 20 main models; 조건당 seed 1개·8-nt 겹침·추론적 p-값 없음. 출처: results/supplement_v1_3_0.json + results/verified_numbers.json",
                           width=CONTENT_W))

    st.append(P(
        "<b>해석 — 반드시 지킬 선.</b> "
        "(1) <b>27.31 Å 차이는 인과 오류다.</b> Edit_C3A(48.36 Å)와 Uned_A3C(21.05 Å)의 차이는 <b>서로 다른 RNA 배경과 seed 차이</b>이며, <b>A3C 치환으로 Zn이 가까워졌다는 뜻이 아니다.</b> "
        "같은 Uned 배경 안에서 A3C 치환은 Zn→RNA를 <b>+10.09 Å 멀어지게</b> 했다(10.96→21.05 Å). Edit 배경 C3→A는 <b>+0.01 Å</b> 변화시켰을 뿐이다(48.35→48.36 Å). "
        "(2) <b>Zn에 가까운 염기는 치환한 nt3(C)가 아니다.</b> Uned_A3C의 최근접 염기는 <b>3′ 말단 nt11–12(A)</b>(nt11 2/5, nt12 3/5; 12.71–21.35 Å)이며 치환 nt3(C)는 0/5(36.21–41.48 Å; 최근접 A보다 19.52–26.82 Å 더 멂)다. "
        "cob378은 비편집 창에서 <b>nt8(A)</b>(23.90–33.95 Å)다. Edit_C3A는 nt12(A) 5/5(46.08–49.03 Å)가 최근접이고 치환 nt3(A)는 71.55–76.67 Å이다. 어느 치환도 치환 염기를 Zn 활성부위로 데려오지 않았다(활성부위 도달 없음). "
        "(3) <b>deaminase/ZN 예측 신뢰도 분기는 위치 3 염기가 아니라 배경(과 짝 seed)을 따른다.</b> Edit 배경은 C3 79.58·A3 83.30 모두 높고, Uned 배경은 A3 43.54·C3 54.90 모두 낮거나 중간이며 apo(65.14)보다 낮다. "
        "조성(A4/U7/C1 vs A5/U7/C0)도 2×2에서 교차되었는데 조성만으로 설명되지 않는다(같은 C1/A4: E 79.58 vs Uned_A3C 54.90; 같은 C0/A5: U 43.54 vs Edit_C3A 83.30). «C3가 deaminase 신뢰도를 올린다»는 가설은 지지되지 않는다; 배경–seed 교란으로 맥락 대 seed 기여는 분리되지 않는다. "
        "(4) <b>인터페이스 예측 신뢰도 — C 보유군 − A 보유군 방향으로 보면 두 배경 모두 같은 방향(문구 교정, v1.4.0).</b> C 보유군이 A 보유군보다 A–RNA ipTM 중앙값(Edit 0.760 vs 0.670, Δ +0.090; Uned 0.730 vs 0.710, Δ +0.020), PAE_min 중앙값(3.54 vs 5.38 Å, Δ −1.84; 3.38 vs 4.46 Å, Δ −1.08), RNA pLDDT 중앙값(67.04 vs 59.23; 64.96 vs 58.45) 모두 높다. 종전 v1.3.0의 «배경에 따라 반대 방향 / 일관된 치환 방향이 없다»는 표현은 각 치환 화살표(C3→A, A3→C) 기준이었고, C 보유군 − A 보유군으로 통일하면 두 비교(및 새 Uned 142001 비교, 부록 E) 모두 같은 부호(+)다. 단, C 증가·A 감소·국소 서열 변화가 동시에 일어나므로 독립 인과효과·통계적 유의성은 미확정이다. "
        "(5) <b><code>has_clash = 0.0</code>은 여전히 겹침 없음 보증이 아니다.</b> 10/10 모델 has_clash=0.0이지만 10/10에 &lt;2.0 Å 단백질–RNA 국소 중첩이 있다(합 113쌍; &lt;1.5 Å 29쌍; 최소 <b>0.17 Å</b> Edit_C3A m3 W120 CZ3–U5 N3; Edit_C3A 64쌍/18쌍, Uned_A3C 49쌍/11쌍; 9/10 모델 &lt;1.5 Å).", "body"))

    t_s5 = [
        ["지표 (Boltz-2 독립 실행)", "Edit_C3A", "Uned_A3C", "비교"],
        ["전역 ipTM 중앙값", "0.734", "0.748", "+0.014"],
        ["전역 ipTM 평균", "0.744", "0.722", "−0.023 (부호 반전)"],
        ["pair [1][0] 중앙값", "0.781", "0.781", "동일"],
        ["pair [0][1] 중앙값", "0.531", "0.601", "+0.070"],
        ["Zn [2][0] 중앙값", "0.9805", "0.9805", "동일"],
        ["ZN–RNA 최소 중앙값 (범위) Å", "39.65 (36.30–49.40)", "32.00 (24.33–37.00)", "AF3 48.36 vs 21.05 → <b>미재현</b>"],
        ["최근접 염기 (5모델)", "nt2, nt12, nt12, nt1, nt12", "nt1, nt2, nt12, nt2, nt12", "<b>미재현</b>"],
    ]
    st.append(table_block("S5", "Boltz-2 교차 엔진 비교(2026-12-29 독립 실행; 조건당 1회·5확산 표본; 원시 출력 비수록·로컬 검산). 같은 엔진 안의 confidence·pLDDT·ipTM은 독립 증거가 아니며(가중합), Zn confidence 0.98은 활성부위 배치 근거가 아니다. <b>Zn 기하학은 엔진 간 재현되지 않았다</b>",
                          make_table(t_s5, [138, 96, 96, 173], font_size=6.0, leading=8.2)))

    # full 10-model table (S6)
    cshort = {"edit_c3a": "E3A", "uned_a3c": "U3C"}
    rows_s = [["조건", "모델", "seed", "ipTM", "PAE min<br/>A→RNA", "deam<br/>pLDDT", "PPR<br/>pLDDT", "RNA<br/>pLDDT", "ZN<br/>pLDDT", "&lt;4 Å", "&lt;2 Å", "min<br/>Å", "ZN→RNA<br/>Å", "최근접", "nt3<br/>Å", "clash"]]
    for r in SP_MODELS:
        rows_s.append([f"<b>{cshort.get(r['condition'], r['condition'])}</b>", f"m{r['model']}", r["seed"],
                       f"{r['pair_iptm_A_RNA']:.2f}", f"{r['pae_min_A_to_RNA']:.2f}", f"{r['plddt_deam_module']:.1f}",
                       f"{r['plddt_ppr_array']:.1f}", f"{r['plddt_rna']:.1f}", f"{r['plddt_zn']:.1f}",
                       str(r["contacts_lt4"]), str(r["contacts_lt2"]), f"{r['min_prot_rna_dist']:.2f}",
                       f"{r['zn']['zn_rna_min']:.2f}", f"nt{r['zn']['nearest_nt']}({r['zn']['nearest_nt_comp']})",
                       f"{r['zn']['zn_nt3']:.2f}", f"{r['has_clash']:.1f}"])
    st.append(table_block("S6", "v1.3.0 보충 10모델 전체 — E3A = Edit_C3A (seed 142001, <code>AUAUUUAUUAUA</code>), U3C = Uned_A3C (seed 142003, <code>UUCUUAUAUUAA</code>). "
                               "ipTM = chain-pair A–RNA ipTM; PAE min = summary chain_pair_pae_min; deam pLDDT = 450–576; PPR = 50–265; &lt;4 Å/&lt;2 Å = 단백질–RNA 중원자 쌍; nt3 = ZN–치환 위치 3 염기 거리. <b>10모델 모두 has_clash = 0.0</b>.",
                          make_table(rows_s, [24, 20, 30, 26, 34, 28, 28, 28, 28, 18, 18, 24, 40, 42, 32, 24], font_size=5.4, leading=7.1)))
    st.append(Spacer(1, 4))

    # ================= 부록 E — v1.4.0 보충 =================
    st.extend(h1("부록 E", "v1.4.0 보충 — 두 번째 독립 seed(142001) 재현: Uned_orig · Uned_A3C (10모델)"))
    st.append(P(
        "2026-12-29 저녁 실행한 AF3 2작업(<b>Uned_orig_142001</b> <code>UUAUUAUAUUAA</code>·<b>Uned_A3C_142001</b> <code>UUCUUAUAUUAA</code>; 둘 다 seed <b>142001</b>; 2조건 × 5모델 = <b>10모델</b>)을 v1.4.0 로컬 보충으로 수록한다. "
        "모두 <code>useStructureTemplate: false</code>, <code>templates/</code> 없음, 10/10 mmCIF <code>_ma_template</code> 0행, 체인은 모델마다 A=576-aa 단백질 · B=ZN 1원자 · C=12-nt RNA로 검증(토큰 589; 원자 A 4420 · B 1 · C 251(Uned_orig)/249(Uned_A3C)), <code>has_clash = 0.0</code> 10/10이다. "
        "<b>Seed 정정:</b> 기존 <code>cob382unedA</code>(v1.2.0)·<code>Uned_A3C</code>(v1.3.0)는 <b>둘 다 이미 seed 142003</b>이었음이 <code>verified_numbers.json</code>·<code>supplement_v1_3_0.json</code>에서 직접 확인되므로, 새 seed 142001 쌍은 두 RNA 모두의 <b>두 번째 독립 seed 재현</b>이다. "
        "기계판독: <code>results/supplement_v1_4_0.json</code>, <code>results/supplement_v1_4_0_10model_table.csv</code>, 그림 5 <code>figures/fig5_v140_two_seed_c_vs_a.png</code>. 본편 v1.2.0·v1.3.0 수치는 무변경이다.", "body"))

    t_s7 = [
        ["조건", "RNA / 위치 3", "seed", "A–RNA ipTM", "PAE min Å†", "RNA pLDDT", "deam pLDDT", "ZN pLDDT", "PPR pLDDT", "ZN→RNA Å", "최근접 염기"],
        ["<b>Uned_orig_142001</b>", "<code>UUAUUAUAUUAA</code> / A3 (A5/U7, C=0)", "142001", "<b>0.740</b> (0.59–0.77; 0.708)", "<b>3.63</b> (2.89–6.53; 4.13)", "63.54", "<b>75.82</b>", "81.40", "89.61", "<b>42.24</b> (40.61–42.83)", "nt11 2/5, nt12 3/5"],
        ["<b>Uned_A3C_142001</b>", "<code>UUCUUAUAUUAA</code> / C3 (A4/U7, C=1)", "142001", "<b>0.800</b> (0.79–0.81; 0.800)", "<b>2.66</b> (2.38–3.03; 2.66)", "69.82", "<b>75.94</b>", "80.57", "90.61", "<b>40.41</b> (37.66–46.08)", "nt12 4/5, nt11 1/5"],
        ["<b>Δ Uned_A3C − Uned_orig</b>", "cob373 A3→C", "142001", "<b>+0.060</b>", "<b>−0.97</b>", "+6.28", "+0.12", "−0.83", "+1.00", "<b>−1.83</b>", "nt3 0/5; nt8 0/5"],
    ]
    st.append(table_block("S7", "v1.4.0 보충 새 seed 142001 두 조건 중앙값(괄호는 5모델 범위·평균). † summary <code>chain_pair_pae_min</code>(full-data 재계산 중앙값 3.60 vs 2.70, ≤0.07 Å 일치). Δ행 최근접: nt3 0/5(69.94–74.85 Å), cob378 nt8 0/5(55.83–64.49 Å)",
                          make_table(t_s7, [64, 70, 30, 52, 50, 30, 32, 28, 28, 50, 56], font_size=5.1, leading=6.8,
                                     aligns=["l", "l", "c", "r", "r", "r", "r", "r", "r", "r", "l"])))

    t_s8 = [
        ["RNA", "지표", "seed 142003", "seed 142001", "Δ (142001 − 142003)", "범위 분리"],
        ["Uned_orig <code>UUAUUAUAUUAA</code>", "A–RNA ipTM", "0.710 (0.66–0.75)", "0.740 (0.59–0.77)", "+0.030", "no"],
        ["", "PAE min A→RNA (Å)", "4.46 (3.29–5.28)", "3.63 (2.89–6.53)", "−0.83", "no"],
        ["", "ZN→RNA 중앙값 (Å)", "10.96 (5.83–13.57)", "42.24 (40.61–42.83)", "<b>+31.28</b>", "yes"],
        ["", "Deaminase pLDDT", "43.54", "<b>75.82</b>", "<b>+32.28</b>", "yes"],
        ["", "ZN pLDDT", "51.65", "81.40", "+29.75", "yes"],
        ["", "RNA pLDDT", "58.45", "63.54", "+5.09", "no"],
        ["Uned_A3C <code>UUCUUAUAUUAA</code>", "A–RNA ipTM", "0.730 (0.72–0.75)", "0.800 (0.79–0.81)", "+0.070", "yes"],
        ["", "PAE min A→RNA (Å)", "3.38 (3.22–3.83)", "2.66 (2.38–3.03)", "−0.72", "yes"],
        ["", "ZN→RNA 중앙값 (Å)", "21.05 (12.71–21.35)", "40.41 (37.66–46.08)", "<b>+19.36</b>", "yes"],
        ["", "Deaminase pLDDT", "54.90", "<b>75.94</b>", "<b>+21.04</b>", "yes"],
        ["", "ZN pLDDT", "62.07", "80.57", "+18.50", "yes"],
        ["", "RNA pLDDT", "64.96", "69.82", "+4.86", "yes"],
    ]
    st.append(table_block("S8", "Seed 재현 — 같은 RNA, seed 142003(기존) vs seed 142001(신규); 중앙값(5모델 범위). 조건당 seed 1개·의사반복; 추론적 p-값 없음",
                          make_table(t_s8, [104, 68, 68, 68, 66, 40], font_size=5.7, leading=7.6,
                                     aligns=["l", "l", "r", "r", "r", "c"])))

    t_s9 = [
        ["비교 (배경, seed)", "C 보유군 RNA", "A 보유군 RNA", "ipTM 중앙 C vs A (Δ)", "ipTM 교차쌍 C&gt;A", "PAE_min 중앙 C vs A (Δ)", "PAE 교차쌍 C&lt;A", "RNA pLDDT 중앙 C vs A (Δ)"],
        ["Edit 142001 (cob 367–378)", "cob378edit <code>AUCUUUAUUAUA</code>", "Edit_C3A <code>AUAUUUAUUAUA</code>", "0.760 vs 0.670 (<b>+0.090</b>)", "24/25", "3.54 vs 5.38 (<b>−1.84 Å</b>)", "25/25", "67.04 vs 59.23 (+7.81)"],
        ["Uned 142001 (cob 371–382)", "Uned_A3C_142001 <code>UUCUUAUAUUAA</code>", "Uned_orig_142001 <code>UUAUUAUAUUAA</code>", "0.800 vs 0.740 (<b>+0.060</b>)", "25/25", "2.66 vs 3.63 (<b>−0.97 Å</b>)", "24/25", "69.82 vs 63.54 (+6.28)"],
        ["Uned 142003 (cob 371–382)", "Uned_A3C <code>UUCUUAUAUUAA</code>", "cob382unedA <code>UUAUUAUAUUAA</code>", "0.730 vs 0.710 (<b>+0.020</b>)", "15/25", "3.38 vs 4.46 (<b>−1.08 Å</b>)", "20/25", "64.96 vs 58.45 (+6.51)"],
    ]
    st.append(table_block("S9", "C 보유군 − A 보유군 계면 예측 신뢰도 — 동일 배경·동일 seed 비교 3건(기술 통계, p-값 없음). <b>3/3 모두 C 보유군 우세</b>이나 C 증가·A 감소·국소 서열 변화 동시 발생 → 독립 인과효과·통계적 유의성 미확정",
                          make_table(t_s9, [72, 80, 80, 62, 32, 58, 32, 60], font_size=5.2, leading=7.0,
                                     aligns=["l", "l", "l", "r", "c", "r", "c", "r"])))

    st.append(P(
        "<b>해석 — 반드시 지킬 선(v1.4.0).</b> "
        "(1) <b>C 보유군 − A 보유군 계면 예측 신뢰도(ipTM·PAE_min·RNA pLDDT)는 3/3 비교 모두 C 보유군 우세</b>(ipTM 중앙 Δ +0.090·+0.060·+0.020; PAE_min Δ −1.84·−0.97·−1.08 Å; RNA pLDDT Δ +7.81·+6.28·+6.51; ipTM 교차쌍 24/25·25/25·15/25; PAE 교차쌍 25/25·24/25·20/25). "
        "단, C 증가·A 감소·국소 서열 변화가 동시에 일어나고 조건당 단일 seed의 5확산 표본이며 추론적 p-값을 쓰지 않으므로 <b>독립 인과효과·통계적 유의성은 미확정</b>이다. deaminase/ZN pLDDT는 이 방향을 일관되게 따르지 않는다. "
        "(2) <b>Zn→RNA 촉매 거리 기각 유지.</b> 동일 RNA에서 seed 간 ZN→RNA 중앙값 변동이 <b>31.28 Å</b>(Uned_orig: 42.24 vs 10.96)·<b>19.36 Å</b>(Uned_A3C: 40.41 vs 21.05)으로 치환 효과(−1.83 Å at 142001; +10.09 Å at 142003)보다 훨씬 크다. "
        "최근접 염기는 20개 비편집 배경 모델 전부에서 3′ 말단 <b>nt11–12(A)</b>이며 치환 <b>nt3</b>과 cob378=<b>nt8</b>은 0/5(각각 69.94–74.85 Å, 55.83–64.49 Å). 촉매 배치 개선은 지지되지 않는다. "
        "(3) <b>deaminase/ZN pLDDT branch는 seed 의존성이 크다.</b> 같은 A5/U7·C=0 Uned_orig RNA가 deaminase 중앙 pLDDT <b>43.54(seed 142003) → 75.82(seed 142001)</b>(+32.28), Uned_A3C <b>54.90 → 75.94</b>(+21.04); ZN pLDDT 51.65 → 81.40, 62.07 → 80.57. "
        "seed 142001에서는 편집 배경(C3 79.58, A3 83.30)까지 포함해 <b>네 조건 모두 높다(75.8–83.3)</b> → v1.2.0/v1.3.0의 「낮은 unedA branch」는 seed 142003 특이적 단일 seed 관찰이며 seed 142001에서 재현되지 않는다. "
        "(4) <b><code>has_clash = 0.0</code>은 여전히 겹침 없음 보증이 아니다.</b> 10/10 모델 has_clash=0.0이지만 10/10에 &lt;2.0 Å 단백질–RNA 국소 중첩이 있다(합 121쌍; &lt;1.5 Å 41쌍; 8/10 모델 &lt;1.5 Å; 최소 <b>0.16 Å</b> Uned_orig_142001 m4 W120 CH2–A3 C6; 상위 잔기 W120 59쌍, I229 10, M300 8; Uned_orig_142001 68쌍/27쌍, Uned_A3C_142001 53쌍/14쌍).", "body"))

    st.append(figure_block(5, "fig5_v140_two_seed_c_vs_a.png",
                           "(A) C 보유군 vs A 보유군 A–RNA ipTM(3 비교), (B) PAE 최소, (C) A–RNA ipTM seed 재현, (D) ZN→RNA 거리(seed 변동 vs 치환), (E) deaminase 모듈 pLDDT seed 변동, (F) 새 10모델 <2.0 Å 국소 중첩. 조건당 seed 1개·추론적 p-값 없음. 출처: results/supplement_v1_4_0.json + results/supplement_v1_3_0.json + results/verified_numbers.json",
                           width=CONTENT_W))

    cshort4 = {"uned_orig_142001": "U1", "uned_a3c_142001": "U1C"}
    rows_s4 = [["조건", "모델", "seed", "ipTM", "PAE min<br/>A→RNA", "deam<br/>pLDDT", "PPR<br/>pLDDT", "RNA<br/>pLDDT", "ZN<br/>pLDDT", "&lt;4 Å", "&lt;2 Å", "min<br/>Å", "ZN→RNA<br/>Å", "최근접", "nt3<br/>Å", "clash"]]
    for r in SP4_MODELS:
        rows_s4.append([f"<b>{cshort4.get(r['condition'], r['condition'])}</b>", f"m{r['model']}", r["seed"],
                        f"{r['pair_iptm_A_RNA']:.2f}", f"{r['pae_min_A_to_RNA']:.2f}", f"{r['plddt_deam_module']:.1f}",
                        f"{r['plddt_ppr_array']:.1f}", f"{r['plddt_rna']:.1f}", f"{r['plddt_zn']:.1f}",
                        str(r["contacts_lt4"]), str(r["contacts_lt2"]), f"{r['min_prot_rna_dist']:.2f}",
                        f"{r['zn']['zn_rna_min']:.2f}", f"nt{r['zn']['nearest_nt']}({r['zn']['nearest_nt_comp']})",
                        f"{r['zn']['zn_nt3']:.2f}", f"{r['has_clash']:.1f}"])
    st.append(table_block("S10", "v1.4.0 보충 10모델 전체 — U1 = Uned_orig_142001 (seed 142001, <code>UUAUUAUAUUAA</code>), U1C = Uned_A3C_142001 (seed 142001, <code>UUCUUAUAUUAA</code>). "
                                "ipTM = chain-pair A–RNA ipTM; PAE min = summary chain_pair_pae_min; deam pLDDT = 450–576; PPR = 50–265; &lt;4 Å/&lt;2 Å = 단백질–RNA 중원자 쌍; nt3 = ZN–치환 위치 3 염기 거리. <b>10모델 모두 has_clash = 0.0</b>.",
                           make_table(rows_s4, [24, 20, 30, 26, 34, 28, 28, 28, 28, 18, 18, 24, 40, 42, 32, 24], font_size=5.4, leading=7.1)))
    st.append(Spacer(1, 4))

    st.append(Spacer(1, 8))
    st.append(Rule(CONTENT_W, 0.8, RULE, 2, 4, "left"))
    st.append(P(
        f"<i>업데이트: {UPDATE_TS} · {VERSION} 로컬 보충(미배포; GitHub main v1.1.0; 본편 v1.2.0 · Release v1.0.0 · 기존 DOI 유지) · Gilboda (@gilboda1), Ph.D. · ORCID 0009-0007-7658-6561 · "
        "본편 AF3 지표는 <code>scripts/01_analyze_af3_20models.py</code> → <code>results/verified_numbers.json</code>, v1.3.0 보충 지표는 <code>scripts/08_analyze_af3_supplement_v1_3_0.py</code> → <code>results/supplement_v1_3_0.json</code>, v1.4.0 보충 지표는 <code>scripts/10_analyze_af3_supplement_v1_4_0.py</code> → <code>results/supplement_v1_4_0.json</code>으로 재계산.</i>", "note"))
    return st


def main():
    doc = PaperDoc(OUT_PDF)
    story = build_story()
    doc.build(story)
    print("wrote", OUT_PDF, os.path.getsize(OUT_PDF), "bytes")


if __name__ == "__main__":
    main()
