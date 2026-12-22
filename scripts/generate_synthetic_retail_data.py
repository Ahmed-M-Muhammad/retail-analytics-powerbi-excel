"""
Synthetic Multi-Branch Retail Analytics Data Generator
Generates 100% fictional, anonymized retail datasets (Aurelia Concept Store)
for Power BI (PBIP/TMDL) and Excel Power Pivot star-schema modeling.
"""
import csv
import os
import random
from datetime import date, timedelta

random.seed(42)

OUT_DIR = os.path.join(os.path.dirname(os.path.dirname(__file__)), "sample_data")
os.makedirs(OUT_DIR, exist_ok=True)

STORES = ["Downtown Flagship", "Westside Mall", "East Plaza"]
CATEGORIES = [
    ("Fashion", "Atelier Solis", 1800, 4500),
    ("Bags", "Veloce Leather", 2200, 5800),
    ("Footwear", "Studio Nord", 1600, 3900),
    ("Jewelry", "Casa Lumina", 900, 2800),
    ("Beauty", "Botanica Pure", 350, 1200),
    ("Perfumes", "Maison Verve", 1100, 3200),
]

# 1. Product Master (60 SKUs)
products = []
sku_idx = 1
for cat, vendor, pmin, pmax in CATEGORIES:
    for i in range(1, 11):
        price = round(random.randrange(pmin, pmax, 50), 2)
        ref_cost = round(price * random.uniform(0.45, 0.62), 2)
        reorder_lvl = random.choice([8, 10, 12, 15, 20])
        products.append({
            "SKU": f"AUR-{sku_idx:03d}",
            "Product_Name": f"{vendor} {cat} Item {i:02d}",
            "Category": cat,
            "Vendor": vendor,
            "Retail_Price": price,
            "Reference_Cost": ref_cost,
            "Reorder_Level": reorder_lvl,
        })
        sku_idx += 1

with open(os.path.join(OUT_DIR, "Product_Master.csv"), "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=list(products[0].keys()))
    w.writeheader()
    w.writerows(products)

# 2. Sales Transactions (600 lines across Jan-Oct 2026)
start_date = date(2026, 1, 2)
sales = []
for tx_id in range(1, 601):
    dt = start_date + timedelta(days=random.randint(0, 295))
    store = random.choice(STORES)
    prod = random.choice(products)
    qty = random.choices([1, 2, 3, 4], weights=[55, 28, 12, 5])[0]
    disc_pct = random.choices([0.0, 0.05, 0.10, 0.15, 0.20], weights=[60, 15, 12, 8, 5])[0]
    gross = round(qty * prod["Retail_Price"], 2)
    disc_amt = round(gross * disc_pct, 2)
    net = round(gross - disc_amt, 2)
    sales.append({
        "Transaction_ID": f"TX-{tx_id:05d}",
        "Sales_Date": dt.isoformat(),
        "Store": store,
        "SKU": prod["SKU"],
        "Quantity": qty,
        "Unit_Price": prod["Retail_Price"],
        "Gross_Sales": gross,
        "Discount_Amount": disc_amt,
        "Net_Sales": net,
    })

with open(os.path.join(OUT_DIR, "Sales.csv"), "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=list(sales[0].keys()))
    w.writeheader()
    w.writerows(sales)

# 3. Periodic Inventory Snapshots (10 bi-weekly snapshots x 3 stores x 20 sampled SKUs = 600 rows)
snapshots = []
snap_dates = [date(2026, 1, 15) + timedelta(days=14 * k) for k in range(10)]
sampled_prods = products[:20]
for s_dt in snap_dates:
    for store in STORES:
        for prod in sampled_prods:
            on_hand = random.randint(2, 45)
            reserved = random.randint(0, min(5, on_hand))
            available = on_hand - reserved
            snapshots.append({
                "Snapshot_Date": s_dt.isoformat(),
                "Store": store,
                "SKU": prod["SKU"],
                "On_Hand": on_hand,
                "Reserved": reserved,
                "Available": available,
                "Reference_Stock_Value": round(on_hand * prod["Reference_Cost"], 2),
            })

with open(os.path.join(OUT_DIR, "Inventory_Snapshots.csv"), "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=list(snapshots[0].keys()))
    w.writeheader()
    w.writerows(snapshots)

# 4. Stock Movements (400 rows)
move_types = [
    ("GRN", 1), ("Transfer In", 1), ("Return", 1), ("Adjustment", 1),
    ("Sale", -1), ("Transfer Out", -1),
]
movements = []
for m_id in range(1, 401):
    dt = start_date + timedelta(days=random.randint(0, 295))
    store = random.choice(STORES)
    prod = random.choice(products)
    mtype, sign = random.choice(move_types)
    qty = sign * random.randint(1, 12)
    movements.append({
        "Movement_ID": f"MV-{m_id:05d}",
        "Movement_Date": dt.isoformat(),
        "Store": store,
        "SKU": prod["SKU"],
        "Movement_Type": mtype,
        "Signed_Quantity": qty,
        "Ref_Movement_Value": round(qty * prod["Reference_Cost"], 2),
    })

with open(os.path.join(OUT_DIR, "Stock_Movements.csv"), "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=list(movements[0].keys()))
    w.writeheader()
    w.writerows(movements)

print(f"Generated synthetic datasets in {OUT_DIR}:")
print(f"  Product_Master: {len(products)} SKUs | Sales: {len(sales)} rows | Snapshots: {len(snapshots)} rows | Movements: {len(movements)} rows")
