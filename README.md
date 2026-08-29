# Customer & Sales Analytics Dashboard

[![Python](https://img.shields.io/badge/Python-3.10%2B-blue.svg)](https://www.python.org/)
[![Streamlit](https://img.shields.io/badge/Streamlit-1.30%2B-FF4B4B.svg)](https://streamlit.io/)
[![PostgreSQL](https://img.shields.io/badge/PostgreSQL-15%2B-336791.svg)](https://www.postgresql.org/)
[![Power BI](https://img.shields.io/badge/Power_BI-Compatible-F2C811.svg)](https://powerbi.microsoft.com/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

An enterprise-grade, full-stack **Customer & Sales Analytics Platform** engineered for **SkillGlobe International**, a global online education and certification platform selling courses across North America, Europe, Asia-Pacific, the Middle East, and South Asia.

Designed specifically to demonstrate end-to-end capabilities in **Business Analytics, Sales Funnel Optimization, Customer Retention, Regional Strategy, SQL Engineering, Python Modeling, Power BI Architecture, and Excel Automation** for International Business Development (BD) and MBA applications.

---

## 🌐 Business Scenario & Problem Statement

**SkillGlobe International** acquires leads globally across multiple channels (Organic Search, Paid Search, Meta Ads, LinkedIn Outbound, Webinars, Partner Referrals) and sells high-impact professional courses (AI/ML, Cloud DevOps, Python for Finance, Data Analytics).

### Key Challenges Addressed:
1. **Channel Efficiency**: Identifying which lead sources generate high-converting, profitable customers vs low-quality volume.
2. **Sales Funnel Leakage**: Analyzing stage-wise drop-off from initial lead generation down to final deal closure.
3. **Regional Economics**: Evaluating revenue density, conversion rates, and Average Order Value (AOV) across 6 global markets (USA, UK, Canada, Australia, UAE, India).
4. **Sales Rep Productivity**: Benchmarking sales rep win rates, deal sizes, and lead handling capacity.
5. **Customer Retention & LTV**: Segmenting customers by RFM metrics and cohort retention behavior over time.

---

## 📊 Key Analytical Features

- **Executive KPI Dashboard**: Instant visibility into Total Revenue (\$3.5M+), 15,000+ Leads, Conversion Rate %, AOV, Customer LTV, and MoM Growth.
- **Interactive Sales Funnel**: Stage-by-stage drop-off visualization from Lead Generated $\rightarrow$ Contacted $\rightarrow$ Qualified $\rightarrow$ Demo Booked $\rightarrow$ Demo Completed $\rightarrow$ Follow-up $\rightarrow$ Negotiation $\rightarrow$ Converted.
- **Sales Rep Leaderboard**: Dynamic table sorting sales representatives by revenue rank, win rate %, and average deal size.
- **RFM Customer Segmentation**: Classification into *High Value*, *Growth*, *New*, *At Risk*, and *Low Engagement* segments.
- **Month-over-Month Cohort Retention**: Matrix heatmaps tracking customer repurchase rates over 12 months post-acquisition.
- **Automated Dynamic Insights**: Algorithmic engine generating contextual business findings and strategic recommendations for sales leadership.
- **Live SQL Explorer**: Embedded query runner executing pre-packaged and custom SQL queries directly against the database with CSV export capabilities.

---

## 🏗️ Project Architecture & Data Model

```text
CustomerSalesDashboard/
├── data/
│   ├── raw/                  # 6 Synthetic CSV datasets (15,000 leads, 2,691 customers, etc.)
│   ├── processed/            # Processed analytics files
│   └── analytics.db          # Embedded SQLite database (auto-built fallback)
├── src/
│   ├── data_generation/      # Realistic synthetic data generator with mathematical correlations
│   ├── database/             # PostgreSQL / SQLite DB manager & connection engine
│   ├── analytics/            # Funnel, LTV, Cohorts, Segmentation & Statistical modules
│   ├── insights/             # Dynamic rule & statistical business insight generator
│   └── excel_export.py       # Excel report generator with styled formatting & pivot structures
├── sql/
│   ├── schema.sql            # PostgreSQL DDL Schema (PK, FK, Indexes)
│   └── queries/              # 10 Structured SQL queries for core business questions
├── dashboard/
│   ├── app.py                # Main Streamlit application runner
│   ├── components/           # Corporate light UI styling and global sidebar filters
│   └── pages/                # 5 Consolidated corporate analytics pages
│       ├── 1_Executive_Overview.py
│       ├── 2_Sales_Performance.py
│       ├── 3_Customer_Analytics.py
│       ├── 4_Product_Regional_Performance.py
│       └── 5_Retention_Insights.py
│   ├── data_model.md         # Star Schema specification & relationship guide
│   ├── dax_measures.dax      # 25+ DAX metrics formulas
│   └── powerbi_guide.md      # Step-by-step Power BI setup guide
├── excel/
│   └── Customer_Sales_Analytics_Report.xlsx # Formatted Excel workbook
├── notebooks/
│   └── exploratory_analysis.py # EDA & statistical correlation analysis script
├── tests/                    # Pytest unit test suite (100% pass)
├── INTERVIEW_GUIDE.md        # Master Resume & Interview Prep Guide
├── requirements.txt          # Python dependencies
└── README.md
```

### Relational Database Schema (Star Schema):
- `products`: Catalog of courses, categories, and base prices.
- `sales_representatives`: Rep demographics, tier, skill bonuses, and assigned regions.
- `leads`: Lead records, sources, campaigns, funnel stages, follow-ups, and conversion metrics.
- `customers`: Converted customer details, signup dates, segments, LTV, and retention statuses.
- `interactions`: Sales touchpoints (phone calls, email outbounds, demo meetings, outcomes).
- `transactions`: Completed order log, transaction amounts, discount %, and order types.

---

## 🎯 10 Core Business Questions Answered

1. **Where are our leads coming from?** (Organic Search 25%, LinkedIn Outbound 20%, Paid Search 18%, Webinars 15%).
2. **Which lead sources convert best?** (**Partner Referrals 28%** & **Webinars 24%** convert highest).
3. **Which customer segments are most valuable?** (**High Value segment** yields 42% of total revenue with $\ge \$2,500$ LTV).
4. **Where are we losing customers in the sales funnel?** (Primary drop-off occurs between **Demo Booked and Demo Attended**).
5. **Which regions generate the most revenue?** (**North America & Middle East** deliver 55%+ of revenue due to higher AOVs).
6. **Which courses perform best?** (**AI/ML Masterclass \$1,850** & **Cloud DevOps \$1,550** lead catalog sales).
7. **Which sales representatives perform best?** (Top 20% reps generate 48% of total revenue).
8. **What is our monthly sales trend?** (Reveals Q1 career resolution and Q4 fall learning enrollment spikes).
9. **What is our customer retention rate?** (32% repeat purchase rate, driving an +85% LTV increase over single buyers).
10. **Which customer segments should BD focus on?** (Enforcing 4+ follow-up touchpoints increases lead conversion by 4x).

---

## 🛠️ Tech Stack & Technologies Used

- **Language**: Python 3.10+
- **Data Analytics & Statistics**: Pandas, NumPy, SciPy
- **Data Visualization**: Plotly Express, Plotly Graph Objects
- **Web Dashboard**: Streamlit (Multi-Page App Structure)
- **Database Layer**: PostgreSQL DDL, SQLite Embedded Fallback, SQLAlchemy
- **BI Platform**: Power BI Desktop (Star Schema, DAX Measures)
- **Spreadsheet Automation**: Openpyxl, Xlsxwriter
- **Testing Suite**: Pytest

---

## 🚀 How to Run the Project

### 1. Clone & Set Up Virtual Environment
```bash
git clone https://github.com/your-username/CustomerSalesDashboard.git
cd CustomerSalesDashboard

# Create & activate virtual environment
python -m venv venv
# On Windows:
venv\Scripts\activate
```

### 2. Install Dependencies
```bash
pip install -r requirements.txt
```

### 3. Generate Data & Initialize Database
```bash
# Generate 15,000 synthetic leads & populate SQLite analytics database
python src/data_generation/generator.py
python src/database/db_manager.py
```

### 4. Launch Interactive Streamlit Dashboard
```bash
streamlit run dashboard/app.py
```
*The dashboard will automatically open in your web browser at `http://localhost:8501`.*

### 5. Run Automated Unit Tests
```bash
pytest -v
```

### 6. Generate Excel Report Workbook
```bash
python src/excel_export.py
```

---

## 💼 Resume & Interview Value

Refer to [`INTERVIEW_GUIDE.md`](file:///c:/PROJECTS/CustomerSalesDashboard/INTERVIEW_GUIDE.md) for detailed guidance on articulating this project during job interviews and MBA applications.

### Sample Resume Bullet:
> "Built a customer and sales analytics platform analyzing 15,000+ leads across 6 international markets, tracking funnel conversion, revenue, retention, and sales representative performance using Python, SQL, Power BI, and Streamlit."

---

## 📜 License
This project is licensed under the MIT License - see the LICENSE file for details.
