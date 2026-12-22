# Multi-Branch Retail Analytics — Power BI (PBIP/TMDL) & Excel Power Pivot

An executive, end-to-end **Retail Analytics & Inventory Intelligence** blueprint designed for multi-branch retail operations — built with a clean **Star Schema**, **semi-additive Latest Snapshot inventory governance**, **dynamic Power Query parameters**, and **reproducible synthetic data**.

> **Confidentiality Notice:** All datasets in `sample_data/` are 100% synthetic and anonymized (`Aurelia Concept Store`), generated via `scripts/generate_synthetic_retail_data.py`.

---

## 🏗️ Star Schema Architecture

```mermaid
erDiagram
    Calendar ||--o{ Fact_Sales : "Sales_Date"
    Calendar ||--o{ Fact_Inventory : "Snapshot_Date"
    Calendar ||--o{ Fact_Stock_Movement : "Movement_Date"
    Dim_Product ||--o{ Fact_Sales : "SKU"
    Dim_Product ||--o{ Fact_Inventory : "SKU"
    Dim_Product ||--o{ Fact_Stock_Movement : "SKU"
    Dim_Store ||--o{ Fact_Sales : "Store"
    Dim_Store ||--o{ Fact_Inventory : "Store"
    Dim_Store ||--o{ Fact_Stock_Movement : "Store"
```

---

## 🎯 Key Retail Analytics & Governance Rules Implemented

1. **Semi-Additive Inventory Governance (Latest Snapshot Pattern):**
   - Inventory snapshots are **never summed across dates**. Every stock measure (`Latest On-Hand Units`, `Latest Available Units`, `Latest Stock Value`) resolves the latest `Snapshot_Date` per `(Store, SKU)` pair.
2. **Core Retail KPI Separation:**
   - **ATV** = `Net Sales ÷ Transactions`
   - **UPT** = `Units Sold ÷ Transactions`
   - **ASP** = `Net Sales ÷ Units Sold` *(kept strictly separate from ATV/AOV)*
   - **Discount Rate** = `Discount Amount ÷ Gross Sales`
   - **Sell-Through Rate** = `Units Sold ÷ (Units Sold + Latest On-Hand Units)`
   - **Stock Cover (Days)** = `Latest Available Units ÷ Avg Daily Units Sold`
3. **Reference Cost Discipline:**
   - Static unit costs in master tables are treated as **Reference Cost** for inventory valuation — never fabricated as accounting COGS.
4. **Reserved Measure Table Naming:**
   - Dedicated measures table named **`KPI Measures`** (Power BI) / **`_Measures`** (Excel Power Pivot) to avoid the reserved MDX string `Measures`.
5. **Dynamic Refresh (`pSourceFolder`):**
   - Power Query (`M`) uses a parameterized folder path (`pSourceFolder`) so moving the project directory never breaks refresh.

---

## 📂 Repository Structure

```text
retail-analytics-powerbi-excel/
├── dax/
│   └── kpi_measures.dax                  # Full Retail & Inventory DAX library
├── power_query/
│   └── dynamic_source_parameters.m       # Parameterized M query template
├── scripts/
│   └── generate_synthetic_retail_data.py # Deterministic synthetic data generator
├── sample_data/
│   ├── Product_Master.csv                # 60 anonymized SKUs across 6 categories
│   ├── Sales.csv                         # 600 synthetic POS transactions
│   ├── Inventory_Snapshots.csv           # 600 periodic inventory snapshots
│   └── Stock_Movements.csv               # 400 GRN/Sale/Transfer/Adjustment rows
└── .gitignore                            # Protects against real data/cache leaks
```

---

## ▶️ Quick Start

```bash
python scripts/generate_synthetic_retail_data.py
```

Open Power BI Desktop or Excel Power Pivot, point `pSourceFolder` to `sample_data/`, load the 4 CSVs, create a `Calendar` dimension table, wire the 9 single-direction relationships, and paste the measures from `dax/kpi_measures.dax`.
