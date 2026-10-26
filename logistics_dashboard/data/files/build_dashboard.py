"""Build warehouse_metrics_dashboard_custom.json from the core 19.0 dashboard.

Usage:
    python3 build_dashboard.py <odoo>/addons/spreadsheet_dashboard_stock_account/data/files/warehouse_metrics_dashboard.json

Adds the stock.quant "sale_value" measure (logistics_dashboard) to the pivot
behind the inventory value KPI, a "Valeur de vente du stock" row in the Data
sheet and a matching scorecard next to the three core ones.
"""
import json
import os
import sys

KPI_PIVOT_FORMULA_ID = "20"  # "Inventory by Product sort by value", used by Data!B2
SCORECARD_ID = "5a1e5c0d-7a3c-4b1e-9d2f-1c0de0a1f001"

src = sys.argv[1]
dst = os.path.join(os.path.dirname(os.path.abspath(__file__)), "warehouse_metrics_dashboard_custom.json")

with open(src) as f:
    data = json.load(f)

pivot = next(p for p in data["pivots"].values() if str(p.get("formulaId")) == KPI_PIVOT_FORMULA_ID)
if not any(m["fieldName"] == "sale_value" for m in pivot["measures"]):
    pivot["measures"].append({"id": "sale_value", "fieldName": "sale_value", "aggregator": "sum"})

sheets = {s["name"]: s for s in data["sheets"]}
cells = sheets["Data"]["cells"]
assert "A6" not in cells and "B6" not in cells, "Data!A6:B6 already used by the core dashboard"
cells["A6"] = "Valeur de vente du stock"
cells["B6"] = '=FORMAT.LARGE.NUMBER(PIVOT.VALUE(%s,"sale_value"))' % KPI_PIVOT_FORMULA_ID

figures = sheets["Dashboard"]["figures"]
if not any(f["id"] == SCORECARD_ID for f in figures):
    model = next(f for f in figures if f["data"].get("keyValue") == "Data!B5")
    card = json.loads(json.dumps(model))
    card["id"] = card["data"]["chartId"] = SCORECARD_ID
    card["data"]["title"]["text"] = "Valeur de vente du stock"
    card["data"]["keyValue"] = "Data!B6"
    card["offset"] = {"x": model["offset"]["x"] + 246, "y": model["offset"]["y"]}
    figures.append(card)

with open(dst, "w") as f:
    json.dump(data, f, ensure_ascii=False, indent=4)
print("written", dst)
