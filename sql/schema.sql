-- =========================================================
-- PostgreSQL DDL Schema for SkillGlobe International
-- Customer & Sales Analytics Platform
-- =========================================================

DROP TABLE IF EXISTS transactions CASCADE;
DROP TABLE IF EXISTS interactions CASCADE;
DROP TABLE IF EXISTS customers CASCADE;
DROP TABLE IF EXISTS leads CASCADE;
DROP TABLE IF EXISTS sales_representatives CASCADE;
DROP TABLE IF EXISTS products CASCADE;

-- 1. PRODUCTS / COURSES TABLE
CREATE TABLE products (
    course_id VARCHAR(20) PRIMARY KEY,
    course_name VARCHAR(100) NOT NULL,
    category VARCHAR(50) NOT NULL,
    base_price NUMERIC(10, 2) NOT NULL CHECK (base_price >= 0)
);

-- 2. SALES REPRESENTATIVES TABLE
CREATE TABLE sales_representatives (
    sales_rep_id VARCHAR(20) PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    tier VARCHAR(20) NOT NULL,
    skill_bonus NUMERIC(4, 2) DEFAULT 0.00,
    region VARCHAR(50) NOT NULL
);

-- 3. LEADS TABLE
CREATE TABLE leads (
    lead_id VARCHAR(20) PRIMARY KEY,
    lead_date DATE NOT NULL,
    customer_id VARCHAR(20),
    age_group VARCHAR(20) NOT NULL,
    country VARCHAR(50) NOT NULL,
    region VARCHAR(50) NOT NULL,
    lead_source VARCHAR(50) NOT NULL,
    campaign VARCHAR(100),
    course_interest_id VARCHAR(20) REFERENCES products(course_id),
    customer_segment VARCHAR(50) NOT NULL,
    sales_rep_id VARCHAR(20) REFERENCES sales_representatives(sales_rep_id),
    lead_status VARCHAR(20) NOT NULL,
    funnel_stage VARCHAR(50) NOT NULL,
    demo_booked SMALLINT DEFAULT 0,
    demo_attended SMALLINT DEFAULT 0,
    follow_up_count INT DEFAULT 0,
    conversion_date DATE,
    conversion_status SMALLINT DEFAULT 0,
    expected_value NUMERIC(10, 2) DEFAULT 0.00,
    actual_revenue NUMERIC(10, 2) DEFAULT 0.00
);

-- 4. CUSTOMERS TABLE
CREATE TABLE customers (
    customer_id VARCHAR(20) PRIMARY KEY,
    signup_date DATE NOT NULL,
    country VARCHAR(50) NOT NULL,
    region VARCHAR(50) NOT NULL,
    age_group VARCHAR(20) NOT NULL,
    customer_segment VARCHAR(50) NOT NULL,
    first_course_id VARCHAR(20) REFERENCES products(course_id),
    acquisition_source VARCHAR(50) NOT NULL,
    sales_rep_id VARCHAR(20) REFERENCES sales_representatives(sales_rep_id),
    customer_status VARCHAR(20) NOT NULL,
    last_activity_date DATE NOT NULL,
    total_orders INT DEFAULT 1,
    lifetime_value NUMERIC(10, 2) DEFAULT 0.00,
    retention_status VARCHAR(20) NOT NULL
);

-- Foreign Key constraint on leads.customer_id
ALTER TABLE leads ADD CONSTRAINT fk_leads_customer 
    FOREIGN KEY (customer_id) REFERENCES customers(customer_id) ON DELETE SET NULL;

-- 5. INTERACTIONS TABLE
CREATE TABLE interactions (
    interaction_id VARCHAR(20) PRIMARY KEY,
    lead_id VARCHAR(20) REFERENCES leads(lead_id),
    sales_rep_id VARCHAR(20) REFERENCES sales_representatives(sales_rep_id),
    interaction_date DATE NOT NULL,
    interaction_type VARCHAR(50) NOT NULL,
    duration_mins INT DEFAULT 0,
    outcome VARCHAR(50) NOT NULL,
    next_followup_date DATE
);

-- 6. TRANSACTIONS / ORDERS TABLE
CREATE TABLE transactions (
    transaction_id VARCHAR(20) PRIMARY KEY,
    customer_id VARCHAR(20) REFERENCES customers(customer_id),
    course_id VARCHAR(20) REFERENCES products(course_id),
    sales_rep_id VARCHAR(20) REFERENCES sales_representatives(sales_rep_id),
    transaction_date DATE NOT NULL,
    amount NUMERIC(10, 2) NOT NULL CHECK (amount >= 0),
    discount_pct NUMERIC(4, 2) DEFAULT 0.00,
    payment_status VARCHAR(20) NOT NULL,
    order_type VARCHAR(50) NOT NULL,
    region VARCHAR(50) NOT NULL,
    country VARCHAR(50) NOT NULL
);

-- INDEXES FOR ANALYTICAL QUERY OPTIMIZATION
CREATE INDEX idx_leads_date ON leads(lead_date);
CREATE INDEX idx_leads_source ON leads(lead_source);
CREATE INDEX idx_leads_region ON leads(region);
CREATE INDEX idx_leads_rep ON leads(sales_rep_id);
CREATE INDEX idx_customers_signup ON customers(signup_date);
CREATE INDEX idx_transactions_date ON transactions(transaction_date);
CREATE INDEX idx_transactions_customer ON transactions(customer_id);
CREATE INDEX idx_interactions_lead ON interactions(lead_id);
