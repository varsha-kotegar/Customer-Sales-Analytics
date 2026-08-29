# Power BI Data Model & Architecture Specification

## Overview
This document specifies the **Star Schema** data architecture designed for recreating the **Customer & Sales Analytics Dashboard** in Power BI Desktop.

---

## 1. Data Schema & Relationships (Star Schema)

The analytical data model uses a central **Fact Table (`transactions`)** and **Fact Table (`leads`)** surrounded by dimension tables.

```
                  +-------------------+
                  |   dim_products    |
                  +-------------------+
                  | course_id (PK)    |
                  | course_name       |
                  | category          |
                  | base_price        |
                  +---------+---------:
                            |
                            | (1:N)
                            v
+------------------+     +------------------+     +-----------------------+
|  dim_customers   |     | fact_transactions|     | dim_sales_representatives
+------------------+     +------------------+     +-----------------------+
| customer_id (PK) |<--->| transaction_idPK |<--->| sales_rep_id (PK)     |
| signup_date      | (N:1| customer_id (FK) | (N:1| name                  |
| country          |     | course_id (FK)   |     | tier                  |
| region           |     | sales_rep_id (FK)|     | skill_bonus           |
| customer_segment |     | transaction_date |     | region                |
| lifetime_value   |     | amount           |     +-----------+-----------+
+--------+---------+     | discount_pct     |                 |
         |               +------------------+                 |
         |                                                    | (1:N)
         |               +------------------+                 |
         +-------------->|    fact_leads    |<----------------+
                   (1:N) +------------------+
                         | lead_id (PK)     |
                         | lead_date        |
                         | customer_id (FK) |
                         | lead_source      |
                         | funnel_stage     |
                         | actual_revenue   |
                         +------------------+
```

---

## 2. Table Relationship Specifications

| Left Table | Right Table | Join Keys | Cardinality | Cross Filter Direction |
| :--- | :--- | :--- | :--- | :--- |
| `dim_products` | `fact_transactions` | `course_id` | 1 to Many (1:N) | Single (`dim_products` filters `fact_transactions`) |
| `dim_customers` | `fact_transactions` | `customer_id` | 1 to Many (1:N) | Both / Single |
| `dim_sales_representatives` | `fact_transactions` | `sales_rep_id` | 1 to Many (1:N) | Single |
| `dim_sales_representatives` | `fact_leads` | `sales_rep_id` | 1 to Many (1:N) | Single |
| `dim_customers` | `fact_leads` | `customer_id` | 1 to Many (1:N) | Single |
| `dim_products` | `fact_leads` | `course_interest_id` = `course_id` | 1 to Many (1:N) | Single |
| `DimDate` (Calendar) | `fact_transactions` | `Date` = `transaction_date` | 1 to Many (1:N) | Single |
| `DimDate` (Calendar) | `fact_leads` | `Date` = `lead_date` | 1 to Many (1:N) | Single |

---

## 3. Recommended Date Dimension (`DimDate`) DAX Table

Create a dedicated calendar table in Power BI using this DAX expression:

```dax
DimDate = 
ADDCOLUMNS (
    CALENDAR ( DATE(2024, 1, 1), DATE(2026, 12, 31) ),
    "Year", YEAR ( [Date] ),
    "Quarter", "Q" & FORMAT ( [Date], "Q" ),
    "Month", FORMAT ( [Date], "MMM" ),
    "MonthNumber", MONTH ( [Date] ),
    "YearMonth", FORMAT ( [Date], "YYYY-MM" ),
    "DayOfWeek", FORMAT ( [Date], "DDD" ),
    "IsWeekend", IF ( WEEKDAY ( [Date], 2 ) >= 6, "Weekend", "Weekday" )
)
```
