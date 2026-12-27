import csv
from collections import defaultdict
from decimal import Decimal
from pathlib import Path

source = Path(__file__).resolve().parent.parent / "export-predajov.csv"
with source.open(encoding="utf-8", newline="") as f:
    rows = list(csv.DictReader(f))

monthly = defaultdict(Decimal)
regions = defaultdict(Decimal)
for row in rows:
    if row["status"] == "completed" and row["net_revenue_eur"]:
        monthly[row["date"][:7]] += Decimal(row["net_revenue_eur"])
for row in rows:
    if row["status"] == "completed" and row["net_revenue_eur"]:
        regions[row["region"] or "Neznamy"] += Decimal(row["net_revenue_eur"])

print("# Mesacny report")
print("## Mesiace")
for key, value in sorted(monthly.items()):
    print(f"- {key}: {value:.2f} EUR")
print("## Regiony")
for key, value in sorted(regions.items()):
    print(f"- {key}: {value:.2f} EUR")
