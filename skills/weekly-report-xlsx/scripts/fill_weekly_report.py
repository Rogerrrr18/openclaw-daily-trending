#!/usr/bin/env python3
"""
Fill a merged-cell weekly report Excel template (like 2-杨皓然--周计划与总结2026.xlsx).

Usage:
  python fill_weekly_report.py \
    --xlsx "C:\\Users\\...\\2-杨皓然--周计划与总结2026.xlsx" \
    --start-date 2026-03-02 \
    --content-json "content.json" \
    --inplace
"""

from __future__ import annotations
import argparse
import datetime as dt
import json
from pathlib import Path
import openpyxl

DAY_START_ROWS = [4, 7, 10, 13, 16, 19]  # Monday-Saturday blocks


def parse_args() -> argparse.Namespace:
    p = argparse.ArgumentParser()
    p.add_argument("--xlsx", required=True, help="Path to weekly xlsx template")
    p.add_argument("--sheet", default="Sheet1", help="Sheet name, default: Sheet1")
    p.add_argument("--start-date", required=True, help="Week start date (Monday), format: YYYY-MM-DD")
    p.add_argument("--content-json", required=True, help="JSON file path (see references/content-schema.md)")
    p.add_argument("--out", default="", help="Output xlsx path (if omitted and --inplace not set, *_filled.xlsx)")
    p.add_argument("--inplace", action="store_true", help="Overwrite original file")
    return p.parse_args()


def build_title(start: dt.date) -> str:
    end = start + dt.timedelta(days=6)
    return (
        "工作周报\n"
        f"                                                  日期：{start.year}年 {start.month} 月 {start.day} 日- "
        f"{end.year}年 {end.month} 月 {end.day} 日"
    )


def main() -> None:
    args = parse_args()
    xlsx_path = Path(args.xlsx)
    data = json.loads(Path(args.content_json).read_text(encoding="utf-8"))
    start = dt.date.fromisoformat(args.start_date)

    wb = openpyxl.load_workbook(xlsx_path)
    ws = wb[args.sheet]

    ws["A1"] = build_title(start)

    # fill date column B for Mon-Sat start rows
    for i, row in enumerate(DAY_START_ROWS):
        ws.cell(row=row, column=2, value=dt.datetime.combine(start + dt.timedelta(days=i), dt.time()))

    # fill content blocks in column C
    daily = data.get("daily", {})
    key_order = ["mon", "tue", "wed", "thu", "fri", "sat"]
    for row, key in zip(DAY_START_ROWS, key_order):
        text = (daily.get(key) or "").strip()
        if text:
            ws.cell(row=row, column=3, value=text)

    # merged plan/problem columns: write only top-left cells D4/E4
    plan = (data.get("plan") or "").strip()
    problems = (data.get("problems_and_actions") or "").strip()
    summary = (data.get("weekly_summary") or "").strip()
    if plan:
        ws["D4"] = plan
    if problems:
        ws["E4"] = problems
    if summary:
        ws["A22"] = summary

    if args.inplace:
        out = xlsx_path
    elif args.out:
        out = Path(args.out)
    else:
        out = xlsx_path.with_name(f"{xlsx_path.stem}_filled{xlsx_path.suffix}")

    wb.save(out)
    print(f"Saved: {out}")


if __name__ == "__main__":
    main()
