"""Rebuild data/stock_universe.xlsx from the JSON files in data/. Usage: python scripts/build_excel.py (needs openpyxl)."""
import json
from pathlib import Path
from openpyxl import Workbook
from openpyxl.styles import Alignment, Font, PatternFill
from openpyxl.utils import get_column_letter

DATA = Path(__file__).resolve().parent.parent / "data"
SHEETS = [("Active", "active.json"), ("Restricted - Tracking", "restricted_tracking.json"),
          ("Restricted - Oversold only", "restricted_value_only.json"), ("Research candidates", "research_candidates.json"),
          ("Rejected - summary", "rejected_summary.json"), ("Rejected - examples", "rejected_examples.json")]
HDR = PatternFill("solid", fgColor="1F3A5F")
WRAP = ("note", "description")


def main():
    wb = Workbook(); ws = wb.active; ws.title = "README"
    loaded = {n: json.loads((DATA / f).read_text()) for n, f in SHEETS}
    ws.append(["Stock Universe & Tier Notes (Excel view of the JSON files in /data)"]); ws.append([""])
    ws.append(["Sheet", "What it holds", "Rows"])
    for n, f in SHEETS: ws.append([n, f"data/{f}", len(loaded[n])])
    ws.append([""])
    ws.append(["Research notes only. Not investment advice. Not SEBI registered. Backtests are historical and do not predict future results."])
    ws.append(["Same content as the JSON files: if they differ, the JSON files are the source."])
    ws["A1"].font = Font(bold=True, size=14)
    for c in ws[3]: c.font = Font(bold=True, color="FFFFFF"); c.fill = HDR
    ws.column_dimensions["A"].width = 30; ws.column_dimensions["B"].width = 40
    for name, _ in SHEETS:
        d = loaded[name]; s = wb.create_sheet(name[:31])
        cols = list(dict.fromkeys(k for r in d for k in r))
        s.append(cols)
        for r in d: s.append([r.get(k) for k in cols])
        for c in s[1]: c.font = Font(bold=True, color="FFFFFF"); c.fill = HDR
        s.freeze_panes = "A2"; s.auto_filter.ref = s.dimensions
        for i, k in enumerate(cols, 1):
            w = max([len(str(k))] + [len(str(r.get(k, ""))) for r in d])
            s.column_dimensions[get_column_letter(i)].width = min(max(w + 2, 10), 80 if k in WRAP else 60)
            if k in WRAP:
                for row in s.iter_rows(min_row=2, min_col=i, max_col=i):
                    for c in row: c.alignment = Alignment(wrap_text=True, vertical="top")
    wb.save(DATA / "stock_universe.xlsx")
    print({n: len(v) for n, v in loaded.items()})


if __name__ == "__main__":
    main()
