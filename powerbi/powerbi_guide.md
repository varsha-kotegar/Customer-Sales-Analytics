# Step-by-Step Power BI Setup & Reconstruction Guide

## Objective
Recreate the interactive **Customer & Sales Analytics Dashboard** in **Power BI Desktop** using the generated dataset and DAX measures provided in this repository.

---

## Step 1: Data Ingestion
1. Open **Power BI Desktop**.
2. Click **Get Data** $\rightarrow$ **Folder** or **CSV**.
3. Point Power BI to the directory: `CustomerSalesDashboard/data/raw/`.
4. Load the 6 CSV files:
   - `leads.csv`
   - `customers.csv`
   - `products.csv`
   - `sales_representatives.csv`
   - `transactions.csv`
   - `interactions.csv`

*(Alternatively, connect directly to PostgreSQL if running PostgreSQL locally using the PostgreSQL Database Connector).*

---

## Step 2: Establish Model Relationships
Navigate to the **Model View** tab in Power BI and configure the relationships as defined in [`data_model.md`](file:///c:/PROJECTS/CustomerSalesDashboard/powerbi/data_model.md):
- `dim_products` (`course_id`) $\rightarrow$ `fact_transactions` (`course_id`) (1:N)
- `dim_customers` (`customer_id`) $\rightarrow$ `fact_transactions` (`customer_id`) (1:N)
- `dim_sales_representatives` (`sales_rep_id`) $\rightarrow$ `fact_transactions` (`sales_rep_id`) (1:N)
- `dim_sales_representatives` (`sales_rep_id`) $\rightarrow$ `fact_leads` (`sales_rep_id`) (1:N)
- Create a `DimDate` table using the DAX script provided in `data_model.md` and link `DimDate[Date]` to `fact_transactions[transaction_date]` (Active) and `fact_leads[lead_date]` (Inactive/Active via `USERELATIONSHIP`).

---

## Step 3: Add DAX Measures
1. Create a **New Measure Table** named `_Measures`.
2. Open [`dax_measures.dax`](file:///c:/PROJECTS/CustomerSalesDashboard/powerbi/dax_measures.dax).
3. Copy and paste each DAX formula into Power BI measures:
   - `Total Revenue`
   - `Average Order Value (AOV)`
   - `Lead Conversion Rate %`
   - `MoM Revenue Growth %`
   - `Repeat Purchase Rate %`
   - `Rep Revenue Rank`

---

## Step 4: Build Canvas Visuals (Layout & Formatting)

### Page 1 — Executive Overview
- **Header**: Insert Title Block *"SkillGlobe Executive Analytics"*.
- **KPI Cards Row**: 4 Card Visuals for `[Total Revenue]`, `[Total Leads]`, `[Lead Conversion Rate %]`, and `[Average Order Value (AOV)]`.
- **Line Chart**: `DimDate[YearMonth]` on X-Axis, `[Total Revenue]` on Y-Axis.
- **Funnel Visual**: `fact_leads[funnel_stage]` on Category, `COUNT(lead_id)` on Values.
- **Donut Chart**: `dim_customers[region]` on Legend, `[Total Revenue]` on Values.

### Page 2 — Sales Representative Leaderboard
- **Table Visual**: `dim_sales_representatives[name]`, `[Total Leads]`, `[Total Qualified Leads]`, `[Total Converted Customers]`, `[Lead Conversion Rate %]`, `[Total Revenue]`.
- Apply **Conditional Formatting** (Data Bars or Background Color gradient) on `[Total Revenue]` and `[Lead Conversion Rate %]`.

---

## Step 5: Publish & Export
- Click **File** $\rightarrow$ **Save As** `Customer_Sales_Analytics.pbix`.
- Click **Publish** to publish to Power BI Service workspace for sharing with executive stakeholders.
