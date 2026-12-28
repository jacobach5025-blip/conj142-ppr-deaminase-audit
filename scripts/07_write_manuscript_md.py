#!/usr/bin/env python3
# 업데이트: 2026-12-28 23:20 KST
"""07_write_manuscript_md.py — write MANUSCRIPT.md (English, v1.2.0) for the #142 preprint package.

v1.2.0 fix: the earlier v1.0.0 generator reverted MANUSCRIPT.md to "v1.0.0 / DOI pending".
The current manuscript is now maintained as a packaged template
(`scripts/MANUSCRIPT_template_v1_2_0.md`, v1.2.0) whose update stamp is a `{{STAMP}}`
placeholder. This script substitutes `업데이트: <CONJ142_UPDATE_TS>` and writes MANUSCRIPT.md,
so a rebuild reproduces the current v1.2.0 manuscript and never regresses to v1.0.0.
All numerical values in the template were formatted from results/verified_numbers.json
(v1.2.0) when the template was authored; the package verification script (06) checks them.

Usage:
  CONJ142_UPDATE_TS="2026-12-28 23:20 KST" python3 scripts/07_write_manuscript_md.py
"""
import os

HERE = os.path.dirname(os.path.abspath(__file__))
PKG = os.path.dirname(HERE)
TEMPLATE = os.path.join(HERE, "MANUSCRIPT_template_v1_2_0.md")
OUT = os.path.join(PKG, "MANUSCRIPT.md")
UPDATE_TS = os.environ.get("CONJ142_UPDATE_TS", "2026-12-28 23:20 KST")
STAMP = UPDATE_TS
VERSION = "1.2.0"


def main():
    tpl = open(TEMPLATE, encoding="utf-8").read()
    if "{{TS}}" not in tpl:
        raise SystemExit("template has no {{TS}} placeholder")
    out = tpl.replace("{{TS}}", STAMP)
    if "{{TS}}" in out:
        raise SystemExit("unreplaced {{TS}} remains")
    if "Version 1.2.0" not in out or "DOI pending" in out:
        raise SystemExit("template is not the v1.2.0 manuscript (regression guard)")
    with open(OUT, "w", encoding="utf-8") as f:
        f.write(out)
    print(f"wrote {OUT} {os.path.getsize(OUT)} bytes (v{VERSION}, 업데이트: {STAMP})")


if __name__ == "__main__":
    main()
