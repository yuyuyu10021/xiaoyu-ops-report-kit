# -*- coding: utf-8 -*-
r"""
ops-report-kit/scripts/inspect_sources.py —— 摸底工具
打印一个文件夹内所有 .xlsx 的结构：sheet、维度、合并单元格、全部单元格值。
用法:
  SOURCE_DIR="D:\某文件夹" python -I inspect_sources.py
未设置 SOURCE_DIR 时扫描当前目录。跳过 Excel 锁文件(~$开头)。
"""
import os
import sys
from pathlib import Path

from openpyxl import load_workbook

sys.stdout.reconfigure(encoding="utf-8")

SRC = Path(os.environ.get("SOURCE_DIR") or Path.cwd())
if not SRC.exists():
    print(f"文件夹不存在: {SRC}")
    raise SystemExit(1)

files = sorted(p for p in SRC.glob("*.xlsx") if not p.name.startswith("~$"))
if not files:
    print(f"未找到 .xlsx: {SRC}")
    raise SystemExit(1)

for f in files:
    print("=" * 80)
    print("FILE:", f.name)
    try:
        wb = load_workbook(f, data_only=True)
    except Exception as e:
        print("  无法读取:", e)
        continue
    for ws in wb.worksheets:
        print(f"  SHEET: {ws.title!r}  dims={ws.dimensions}  max_row={ws.max_row} max_col={ws.max_column}")
        if ws.merged_cells.ranges:
            print("  MERGED:", [str(r) for r in ws.merged_cells.ranges])
        for row in ws.iter_rows(min_row=1, max_row=min(ws.max_row, 200)):
            vals = [f"{c.coordinate}={c.value!r}" for c in row if c.value is not None]
            if vals:
                print("   ", " | ".join(vals))
    wb.close()
