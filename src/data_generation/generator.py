"""
Synthetic Data Generator for SkillGlobe International
Customer & Sales Analytics Platform
"""

import os
import random
import numpy as np
import pandas as pd
from datetime import datetime, timedelta

# Set seed for reproducibility
SEED = 42
random.seed(SEED)
np.random.seed(SEED)

OUTPUT_DIR = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(__file__))), "data", "raw")

# ---------------------------------------------------------
# CONSTANTS & CONFIGURATION
# ---------------------------------------------------------

START_DATE = datetime(2024, 1, 1)
END_DATE = datetime(2026, 6, 30)
TOTAL_DAYS = (END_DATE - START_DATE).days

REGIONS_COUNTRIES = [
    {"country": "USA", "region": "North America", "aov_multiplier": 1.20, "weight": 0.28},
    {"country": "UK", "region": "Europe", "aov_multiplier": 1.05, "weight": 0.20},
    {"country": "Canada", "region": "North America", "aov_multiplier": 0.95, "weight": 0.12},
    {"country": "Australia", "region": "Asia-Pacific", "aov_multiplier": 1.00, "weight": 0.10},
    {"country": "UAE", "region": "Middle East", "aov_multiplier": 1.35, "weight": 0.10},
    {"country": "India", "region": "South Asia", "aov_multiplier": 0.40, "weight": 0.20},
]

LEAD_SOURCES = [
    {"source": "Partner Referrals", "conv_base": 0.28, "weight": 0.10},
    {"source": "Webinars", "conv_base": 0.24, "weight": 0.15},
    {"source": "LinkedIn Outbound", "conv_base": 0.21, "weight": 0.20},
    {"source": "Organic Search", "conv_base": 0.14, "weight": 0.25},
    {"source": "Paid Search", "conv_base": 0.11, "weight": 0.18},
    {"source": "Meta Ads", "conv_base": 0.085, "weight": 0.12},
]

AGE_GROUPS = ["18-24", "25-34", "35-44", "45-54", "55+"]
AGE_WEIGHTS = [0.15, 0.48, 0.25, 0.09, 0.03]

COURSES = [
    {"course_id": "CRS-101", "course_name": "AI/ML Masterclass", "category": "Advanced Tech", "base_price": 1850},
    {"course_id": "CRS-102", "course_name": "Cloud & DevOps Architect", "category": "Infrastructure", "base_price": 1550},
    {"course_id": "CRS-103", "course_name": "Python for Finance & Analytics", "category": "Data Science", "base_price": 1350},
    {"course_id": "CRS-104", "course_name": "Full-Stack Web Development", "category": "Software Engineering", "base_price": 1250},
    {"course_id": "CRS-105", "course_name": "Data Analytics Bootcamp", "category": "Data Science", "base_price": 1100},
    {"course_id": "CRS-106", "course_name": "Java Microservices", "category": "Software Engineering", "base_price": 1000},
    {"course_id": "CRS-107", "course_name": "Mobile App Development", "category": "Software Engineering", "base_price": 900},
]

SALES_REPS = [
    {"sales_rep_id": "REP-101", "name": "Sarah Jenkins", "tier": "Top", "skill_bonus": 0.08, "region": "North America"},
    {"sales_rep_id": "REP-102", "name": "David Chen", "tier": "Top", "skill_bonus": 0.07, "region": "Asia-Pacific"},
    {"sales_rep_id": "REP-103", "name": "Elena Rostova", "tier": "Top", "skill_bonus": 0.06, "region": "Europe"},
    {"sales_rep_id": "REP-104", "name": "Tariq Al-Mansoor", "tier": "Top", "skill_bonus": 0.07, "region": "Middle East"},
    {"sales_rep_id": "REP-105", "name": "Michael Brown", "tier": "Mid", "skill_bonus": 0.01, "region": "North America"},
    {"sales_rep_id": "REP-106", "name": "Jessica Taylor", "tier": "Mid", "skill_bonus": 0.02, "region": "Europe"},
    {"sales_rep_id": "REP-107", "name": "Rajesh Kumar", "tier": "Mid", "skill_bonus": 0.00, "region": "South Asia"},
    {"sales_rep_id": "REP-108", "name": "Priya Sharma", "tier": "Mid", "skill_bonus": 0.03, "region": "South Asia"},
    {"sales_rep_id": "REP-109", "name": "James Wilson", "tier": "Mid", "skill_bonus": 0.01, "region": "North America"},
    {"sales_rep_id": "REP-110", "name": "Emma Watson", "tier": "Mid", "skill_bonus": 0.02, "region": "Europe"},
    {"sales_rep_id": "REP-111", "name": "Carlos Gomez", "tier": "Mid", "skill_bonus": -0.01, "region": "North America"},
    {"sales_rep_id": "REP-112", "name": "Fatima Hassan", "tier": "Mid", "skill_bonus": 0.02, "region": "Middle East"},
    {"sales_rep_id": "REP-113", "name": "Liam Davies", "tier": "Junior", "skill_bonus": -0.04, "region": "Europe"},
    {"sales_rep_id": "REP-114", "name": "Noah Miller", "tier": "Junior", "skill_bonus": -0.05, "region": "North America"},
    {"sales_rep_id": "REP-115", "name": "Ananya Patel", "tier": "Junior", "skill_bonus": -0.03, "region": "South Asia"},
    {"sales_rep_id": "REP-116", "name": "Sophia Zhang", "tier": "Junior", "skill_bonus": -0.04, "region": "Asia-Pacific"},
    {"sales_rep_id": "REP-117", "name": "Lucas Santos", "tier": "Junior", "skill_bonus": -0.05, "region": "North America"},
    {"sales_rep_id": "REP-118", "name": "Chloe Martin", "tier": "Junior", "skill_bonus": -0.03, "region": "Europe"},
    {"sales_rep_id": "REP-119", "name": "Omar Farooq", "tier": "Mid", "skill_bonus": 0.01, "region": "Middle East"},
    {"sales_rep_id": "REP-120", "name": "Oliver White", "tier": "Junior", "skill_bonus": -0.04, "region": "Asia-Pacific"},
]

# Funnel stages in order
FUNNEL_STAGES = [
    "Lead Generated",
    "Contacted",
    "Qualified",
    "Demo Booked",
    "Demo Completed",
    "Follow-up",
    "Negotiation",
    "Converted"
]

def generate_dataset(num_leads=15000):
    print(f"Generating synthetic dataset with {num_leads} leads...")
    os.makedirs(OUTPUT_DIR, exist_ok=True)

    # 1. Products DataFrame
    df_products = pd.DataFrame(COURSES)

    # 2. Sales Reps DataFrame
    df_sales_reps = pd.DataFrame(SALES_REPS)

    # 3. Generate Leads & Funnel Progression
    leads = []
    customers = []
    transactions = []
    interactions = []

    cust_counter = 1000
    tx_counter = 50000
    inter_counter = 100000

    rep_ids = [r["sales_rep_id"] for r in SALES_REPS]
    rep_dict = {r["sales_rep_id"]: r for r in SALES_REPS}

    # Pre-select distributions
    country_choices = np.random.choice(
        REGIONS_COUNTRIES, size=num_leads, p=[c["weight"] for c in REGIONS_COUNTRIES]
    )
    source_choices = np.random.choice(
        LEAD_SOURCES, size=num_leads, p=[s["weight"] for s in LEAD_SOURCES]
    )
    age_choices = np.random.choice(AGE_GROUPS, size=num_leads, p=AGE_WEIGHTS)
    course_choices = np.random.choice(COURSES, size=num_leads)

    for i in range(1, num_leads + 1):
        lead_id = f"LD-{i:06d}"
        
        # Lead date with seasonality
        # Seasonality logic: Jan (+35%), Sept (+25%), Dec (-20%), Jul (-15%)
        rand_days = np.random.randint(0, TOTAL_DAYS)
        lead_date = START_DATE + timedelta(days=int(rand_days))
        
        # Adjust date distribution slightly for realism
        month = lead_date.month
        if month in [1, 9] and random.random() < 0.2:
            pass # Keep seasonal spikes
        elif month in [7, 12] and random.random() < 0.15:
            # Re-pick date if in slump to smooth out slightly
            rand_days = np.random.randint(0, TOTAL_DAYS)
            lead_date = START_DATE + timedelta(days=int(rand_days))

        country_info = country_choices[i - 1]
        country = country_info["country"]
        region = country_info["region"]
        aov_mult = country_info["aov_multiplier"]

        source_info = source_choices[i - 1]
        lead_source = source_info["source"]
        conv_base = source_info["conv_base"]

        age_group = age_choices[i - 1]
        intended_course = course_choices[i - 1]

        # Assign Sales Rep (prefer region match 70% of time)
        matching_reps = [r["sales_rep_id"] for r in SALES_REPS if r["region"] == region]
        if matching_reps and random.random() < 0.7:
            rep_id = random.choice(matching_reps)
        else:
            rep_id = random.choice(rep_ids)

        rep_info = rep_dict[rep_id]

        # Compute lead conversion probability
        # Factors: Source + Rep bonus + Course modifier + random noise
        prob_conv = conv_base + rep_info["skill_bonus"]
        if intended_course["course_name"] in ["AI/ML Masterclass", "Cloud & DevOps Architect"]:
            prob_conv += 0.02
        
        # Clip probability
        prob_conv = max(0.03, min(0.45, prob_conv))

        # Determine if converted
        is_converted = random.random() < prob_conv

        # Determine funnel progression
        if is_converted:
            funnel_stage = "Converted"
            lead_status = "Converted"
            demo_booked = True
            demo_attended = True
            follow_up_count = int(np.random.choice([2, 3, 4, 5, 6, 7], p=[0.1, 0.25, 0.35, 0.15, 0.10, 0.05]))
            conv_delay = int(np.random.exponential(scale=14)) + 3 # 3 to 45 days
            conversion_date = lead_date + timedelta(days=conv_delay)
            if conversion_date > END_DATE:
                conversion_date = END_DATE
        else:
            lead_status = "Lost"
            conversion_date = None
            # Drop-off at stage
            drop_stage_p = [0.25, 0.30, 0.20, 0.12, 0.08, 0.05]
            stages_lost = ["Contacted", "Qualified", "Demo Booked", "Demo Completed", "Follow-up", "Negotiation"]
            funnel_stage = np.random.choice(stages_lost, p=drop_stage_p)

            demo_booked = funnel_stage in ["Demo Booked", "Demo Completed", "Follow-up", "Negotiation"]
            demo_attended = funnel_stage in ["Demo Completed", "Follow-up", "Negotiation"] if demo_booked else False
            
            if funnel_stage == "Contacted":
                follow_up_count = np.random.choice([0, 1], p=[0.6, 0.4])
            elif funnel_stage == "Qualified":
                follow_up_count = np.random.choice([1, 2], p=[0.5, 0.5])
            else:
                follow_up_count = np.random.randint(2, 6)

        # Values
        base_price = intended_course["base_price"]
        expected_value = round(base_price * aov_mult, 2)
        
        if is_converted:
            # Discount applied during negotiation (0% to 20%)
            discount_pct = np.random.choice([0.0, 0.05, 0.10, 0.15, 0.20], p=[0.40, 0.25, 0.20, 0.10, 0.05])
            actual_revenue = round(expected_value * (1 - discount_pct), 2)
        else:
            actual_revenue = 0.0
            discount_pct = 0.0

        # Create Customer record if converted
        customer_id = None
        if is_converted:
            cust_counter += 1
            customer_id = f"CUST-{cust_counter:05d}"
            
            # Initial Customer details
            signup_date = conversion_date
            
            # Interactions generation
            num_interactions = follow_up_count + np.random.randint(1, 4)
            for j in range(num_interactions):
                inter_counter += 1
                inter_delay = int(j * (conv_delay / max(1, num_interactions)))
                inter_date = lead_date + timedelta(days=inter_delay)
                inter_type = random.choice(["Email Outbound", "Phone Call", "Demo Meeting", "WhatsApp Message", "Negotiation Call"])
                outcome = "Successful" if (j == num_interactions - 1 and is_converted) else random.choice(["Answered", "Interested", "Rescheduled", "Follow-up Required"])
                
                interactions.append({
                    "interaction_id": f"INT-{inter_counter:06d}",
                    "lead_id": lead_id,
                    "sales_rep_id": rep_id,
                    "interaction_date": inter_date.strftime("%Y-%m-%d"),
                    "interaction_type": inter_type,
                    "duration_mins": random.randint(5, 45),
                    "outcome": outcome,
                    "next_followup_date": (inter_date + timedelta(days=random.randint(2, 7))).strftime("%Y-%m-%d")
                })

            # Transactions generation (Initial purchase)
            tx_counter += 1
            transactions.append({
                "transaction_id": f"TX-{tx_counter:06d}",
                "customer_id": customer_id,
                "course_id": intended_course["course_id"],
                "sales_rep_id": rep_id,
                "transaction_date": conversion_date.strftime("%Y-%m-%d"),
                "amount": actual_revenue,
                "discount_pct": discount_pct,
                "payment_status": "Completed",
                "order_type": "Initial Certification",
                "region": region,
                "country": country
            })

            # Repeat Purchases (LTV & Retention simulation)
            # ~32% repeat purchase probability
            total_orders = 1
            ltv = actual_revenue
            last_activity = conversion_date

            if random.random() < 0.32:
                repeat_count = np.random.choice([1, 2], p=[0.8, 0.2])
                for r_idx in range(repeat_count):
                    tx_counter += 1
                    total_orders += 1
                    repeat_delay = random.randint(45, 240) # days later
                    repeat_date = conversion_date + timedelta(days=repeat_delay)
                    if repeat_date <= END_DATE:
                        repeat_course = random.choice(COURSES)
                        repeat_price = round(repeat_course["base_price"] * aov_mult * random.uniform(0.9, 1.1), 2)
                        ltv += repeat_price
                        last_activity = repeat_date
                        
                        transactions.append({
                            "transaction_id": f"TX-{tx_counter:06d}",
                            "customer_id": customer_id,
                            "course_id": repeat_course["course_id"],
                            "sales_rep_id": rep_id,
                            "transaction_date": repeat_date.strftime("%Y-%m-%d"),
                            "amount": repeat_price,
                            "discount_pct": 0.05,
                            "payment_status": "Completed",
                            "order_type": "Upsell / Advanced Module",
                            "region": region,
                            "country": country
                        })

            # Customer Segment & Retention Status
            days_since_last = (END_DATE - last_activity).days
            if days_since_last > 180:
                retention_status = "Churned"
            elif days_since_last > 90:
                retention_status = "At Risk"
            else:
                retention_status = "Active"

            if ltv >= 2500:
                customer_segment = "High Value"
            elif total_orders > 1:
                customer_segment = "Growth"
            elif days_since_last <= 60:
                customer_segment = "New"
            elif retention_status == "At Risk":
                customer_segment = "At Risk"
            else:
                customer_segment = "Low Engagement"

            customers.append({
                "customer_id": customer_id,
                "signup_date": signup_date.strftime("%Y-%m-%d"),
                "country": country,
                "region": region,
                "age_group": age_group,
                "customer_segment": customer_segment,
                "first_course_id": intended_course["course_id"],
                "acquisition_source": lead_source,
                "sales_rep_id": rep_id,
                "customer_status": "Active" if retention_status != "Churned" else "Inactive",
                "last_activity_date": last_activity.strftime("%Y-%m-%d"),
                "total_orders": total_orders,
                "lifetime_value": round(ltv, 2),
                "retention_status": retention_status
            })

        else:
            # Generate interactions for lost leads as well
            num_interactions = follow_up_count + 1
            for j in range(num_interactions):
                inter_counter += 1
                inter_date = lead_date + timedelta(days=j * 3 + random.randint(0, 2))
                if inter_date > END_DATE:
                    inter_date = END_DATE
                interactions.append({
                    "interaction_id": f"INT-{inter_counter:06d}",
                    "lead_id": lead_id,
                    "sales_rep_id": rep_id,
                    "interaction_date": inter_date.strftime("%Y-%m-%d"),
                    "interaction_type": random.choice(["Email Outbound", "Phone Call", "WhatsApp Message"]),
                    "duration_mins": random.randint(2, 20),
                    "outcome": random.choice(["No Answer", "Not Interested", "Unreachable", "Budget Constraint"]),
                    "next_followup_date": (inter_date + timedelta(days=5)).strftime("%Y-%m-%d")
                })
            customer_segment = "Lead Only"

        campaign = f"{lead_source.replace(' ', '_')}_2024_Q{random.randint(1, 4)}"

        leads.append({
            "lead_id": lead_id,
            "lead_date": lead_date.strftime("%Y-%m-%d"),
            "customer_id": customer_id if customer_id else "",
            "age_group": age_group,
            "country": country,
            "region": region,
            "lead_source": lead_source,
            "campaign": campaign,
            "course_interest_id": intended_course["course_id"],
            "customer_segment": customer_segment,
            "sales_rep_id": rep_id,
            "lead_status": lead_status,
            "funnel_stage": funnel_stage,
            "demo_booked": 1 if demo_booked else 0,
            "demo_attended": 1 if demo_attended else 0,
            "follow_up_count": follow_up_count,
            "conversion_date": conversion_date.strftime("%Y-%m-%d") if conversion_date else "",
            "conversion_status": 1 if is_converted else 0,
            "expected_value": expected_value,
            "actual_revenue": actual_revenue
        })

    # Save to CSV
    df_leads = pd.DataFrame(leads)
    df_customers = pd.DataFrame(customers)
    df_transactions = pd.DataFrame(transactions)
    df_interactions = pd.DataFrame(interactions)

    df_leads.to_csv(os.path.join(OUTPUT_DIR, "leads.csv"), index=False)
    df_customers.to_csv(os.path.join(OUTPUT_DIR, "customers.csv"), index=False)
    df_products.to_csv(os.path.join(OUTPUT_DIR, "products.csv"), index=False)
    df_sales_reps.to_csv(os.path.join(OUTPUT_DIR, "sales_representatives.csv"), index=False)
    df_interactions.to_csv(os.path.join(OUTPUT_DIR, "interactions.csv"), index=False)
    df_transactions.to_csv(os.path.join(OUTPUT_DIR, "transactions.csv"), index=False)

    print(f"Data generation complete! Saved to {OUTPUT_DIR}:")
    print(f" - Leads: {len(df_leads):,}")
    print(f" - Customers: {len(df_customers):,}")
    print(f" - Transactions: {len(df_transactions):,}")
    print(f" - Interactions: {len(df_interactions):,}")
    print(f" - Products: {len(df_products):,}")
    print(f" - Sales Reps: {len(df_sales_reps):,}")

    return {
        "leads": df_leads,
        "customers": df_customers,
        "products": df_products,
        "sales_reps": df_sales_reps,
        "interactions": df_interactions,
        "transactions": df_transactions
    }

if __name__ == "__main__":
    generate_dataset()
