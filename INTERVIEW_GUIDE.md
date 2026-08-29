# Customer & Sales Analytics Dashboard — Resume & Interview Preparation Guide

This master guide prepares you to present this project with confidence during **International Business Development (BD)** job interviews and **MBA Admissions** interviews.

---

## 1. Resume Bullet Points

Add these bullet points to your resume under **Projects / Relevant Experience**:

> **Customer & Sales Analytics Platform | Python, SQL, PostgreSQL, Power BI, Streamlit**
> - **Engineered an End-to-End Business Analytics System** analyzing 15,000+ leads across 6 international markets (USA, UK, Canada, Australia, UAE, India) to evaluate sales funnel conversion rates, regional revenue distribution, customer lifetime value (LTV), and sales representative performance.
> - **Designed & Built Interactive Multi-Page Dashboard (Streamlit & Power BI)** featuring 8 analytical views, automated RFM customer segmentation, month-over-month cohort retention heatmaps, and dynamic business recommendations for BD leadership.
> - **Developed SQL & Python Analytics Pipelines** leveraging CTEs, window functions (`RANK`, `LAG`), and statistical correlation analysis (follow-up cadence vs win rate, discount impact on margins) to identify high-ROI lead channels and optimize sales resource allocation.
> - **Created Automated Reporting Exporters** generating Power BI Star Schema datasets (25+ DAX measures) and formatted Excel workbooks (`.xlsx`) with pivot summaries for executive decision-making.

---

## 2. Business Problem & Domain Overview

### Scenario: *SkillGlobe International*
SkillGlobe is an online education and certification platform selling high-impact professional courses (AI/ML, Cloud DevOps, Python for Finance, Data Analytics) across North America, Europe, Asia-Pacific, the Middle East, and South Asia.

### The Business Challenge:
The Business Development & Sales Manager faced 3 critical operational challenges:
1. **Unclear Channel ROI**: Marketing generated leads across 6 channels (Organic, LinkedIn, Webinars, Meta Ads, Paid Search, Referrals), but leadership lacked visibility into which sources delivered qualified buyers vs cheap volume.
2. **Funnel Stage Leakage**: Leads dropped off between Demo Booking and Demo Attendance, resulting in wasted sales representative capacity.
3. **Regional Pricing Disparities**: Average Order Values (AOV) varied dramatically between premium markets (UAE at \$1,650, USA at \$1,450) and high-volume emerging markets (India at \$480), requiring customized regional pricing strategies.

---

## 3. Explaining the 10 Core Business Questions in Interviews

| # | Business Question | How We Answered It Technically | Strategic BD Impact / Decision |
| :- | :--- | :--- | :--- |
| **1** | **Where are our leads coming from?** | Grouped 15,000 leads by source, evaluating total lead volume vs qualification rate. | Identifies total reach across channels. Organic (25%) & Paid Search (18%) drive volume. |
| **2** | **Which lead sources convert best?** | Calculated conversion rate % and Revenue per Lead (RPL) via SQL aggregation. | **Partner Referrals (28%) & Webinars (24%)** convert best. Reallocated ad spend to high-converting channels. |
| **3** | **Which customer segments are most valuable?** | RFM rule engine categorized customers into High Value, Growth, New, At Risk, and Low Engagement. | **High Value segment ($\ge \$2,500$ LTV)** yields 42% of revenue. Dedicated account management assigned. |
| **4** | **Where are we losing customers in the funnel?** | Created stage-by-stage progression model tracking drop-off from Lead $\rightarrow$ Contacted $\rightarrow$ Qualified $\rightarrow$ Demo $\rightarrow$ Negotiation $\rightarrow$ Converted. | Identified major bottleneck at **Demo Booked $\rightarrow$ Demo Attended** (25% drop-off). Implemented automated SMS/WhatsApp reminders. |
| **5** | **Which regions generate the most revenue?** | Aggregated transactions by Region & Country, computing total revenue, AOV, and customer density. | **North America (USA/Canada) & Middle East (UAE)** generate 55% of revenue due to higher AOVs (\$1,450–\$1,650). |
| **6** | **Which courses/products perform best?** | Joined transactions with products to compute revenue contribution %, total orders, and average deal size. | **AI/ML Masterclass (\$1,850)** & **Cloud DevOps (\$1,550)** lead revenue contribution. |
| **7** | **Which sales reps perform best?** | Window functions (`DENSE_RANK() OVER (ORDER BY revenue DESC)`) built rep leaderboard tracking win rate & deal size. | Top 20% reps generate 48% of revenue. Standardized top-rep playbooks for junior onboarding. |
| **8** | **What is our monthly sales trend?** | Computed monthly revenue totals and MoM Growth % using `LAG()` window function in SQL. | Revealed strong Q1 (New Year resolutions) and Q4 (fall learning) seasonality. |
| **9** | **What is our customer retention rate?** | Calculated month-over-month cohort retention matrices tracking active customer transactions over 12 months. | **32% of customers make repeat purchases**, increasing average LTV by +85% compared to single-course buyers. |
| **10** | **Which customer segments should BD focus on?** | Statistical correlation (follow-up count vs conversion $r=0.285$, discount vs revenue $r=0.190$) & dynamic recommendation algorithms. | Enforced CRM rule: minimum 4 follow-up contacts across 14 days before marking leads as lost. |

---

## 4. Technical Architecture & Design Decisions

If asked **"How is the system built under the hood?"**, explain:

1. **Synthetic Data Engine (`src/data_generation/generator.py`)**:
   - Built a custom Python generator using `numpy` and `pandas` to generate 15,000 realistic leads, 2,691 customers, 3,556 transactions, and 54,669 sales interactions.
   - Enforced non-random domain relationships: regional purchasing power multipliers, channel-specific conversion probabilities, sales rep Pareto distributions (top 20% reps produce ~50% revenue), and seasonal enrollment curves.

2. **Relational Database & Dual DB Connector (`src/database/db_manager.py`)**:
   - Designed PostgreSQL schema (`sql/schema.sql`) with primary keys, foreign keys, indexes, and constraints.
   - Built an automated dual-engine connector: connects to PostgreSQL if available, with an automatic fallback to an embedded SQLite database (`analytics.db`), allowing the application to run out-of-the-box in Streamlit.

3. **Advanced SQL Queries (`sql/queries/`)**:
   - Authored 10 structured `.sql` query files utilizing Common Table Expressions (CTEs), Window Functions (`RANK`, `LAG`, `NTILE`), `CASE WHEN`, and multi-table joins.

4. **Multi-Page Streamlit Dashboard (`dashboard/`)**:
   - Built an 8-page interactive web application featuring dark-mode KPI metrics, Plotly interactive visual charts, global sidebar filtering (Date Range, Region, Course, Sales Rep), automated insights, and a live SQL query execution explorer.

5. **Power BI & Excel Exporters (`powerbi/` & `excel/`)**:
   - Provided a Star Schema specification and 25+ DAX measures for Power BI Desktop.
   - Developed an automated Python script using `openpyxl` to build `Customer_Sales_Analytics_Report.xlsx` with KPI summary cards and formatted pivot tables.

---

## 5. Frequently Asked Mock Interview Questions & Answers

### Q1: "Why did you build a synthetic dataset rather than using a public Kaggle dataset?"
> **Answer**: "Public datasets for sales analytics are often static, incomplete, or lack multi-table relational structures (e.g., separating leads, interactions, transactions, and products). To model a realistic international sales operation, I created a synthetic data engine incorporating domain-specific mathematical correlations—such as regional purchasing power parity, channel conversion variances, rep skill distribution, and funnel stage drop-offs. This allowed me to test advanced SQL window functions and cohort retention matrices on a realistic 15,000-lead scale."

### Q2: "How would a Business Development Manager use your dashboard to make strategic decisions?"
> **Answer**: "A BD Manager uses the dashboard in 3 ways:
> 1. **Resource Allocation**: Identifying that LinkedIn Outbound and Webinars convert at 21-24% vs Meta Ads at 8.5%, allowing them to shift acquisition budget to high-ROI channels.
> 2. **Territory Planning**: Seeing that UAE and USA customers have an Average Order Value of \$1,450–\$1,650 compared to India at \$480, helping them deploy specialized enterprise reps to high-margin regions.
> 3. **Sales Process Optimization**: Discovering that leads receiving 3 to 5 follow-ups convert at 4x the rate of single-contact leads, driving them to enforce CRM follow-up SLAs."

### Q3: "Explain how you calculated customer cohort retention."
> **Answer**: "In SQL and Python, I grouped customers into signup cohorts based on their initial purchase month. I then joined their subsequent transaction activity over time, calculating the time difference in months (`period_number`). By measuring the distinct active buyers in each subsequent month relative to the initial cohort size, I built a matrix showing month-over-month retention percentages."

---

## 6. Verification & Test Suite

The project includes an automated **Pytest unit test suite** (`tests/`):
- `test_data_generation.py`: Validates primary key uniqueness, foreign key constraints, and realistic value ranges.
- `test_analytics.py`: Tests KPI formulas, funnel stage monotonicity, and sales rep ranking algorithms.
- `test_database.py`: Validates database connection, table initialization, and verifies that all 10 SQL query files execute without error.
