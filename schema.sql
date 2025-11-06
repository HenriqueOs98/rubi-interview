-- CIM Deal Database Schema
-- This schema captures structured information from Confidential Information Memorandums

CREATE TABLE IF NOT EXISTS deals (
    deal_id INTEGER PRIMARY KEY AUTOINCREMENT,
    company_name TEXT NOT NULL,
    project_name TEXT,
    deal_date DATE,
    source_file TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE IF NOT EXISTS industries (
    industry_id INTEGER PRIMARY KEY AUTOINCREMENT,
    deal_id INTEGER NOT NULL,
    primary_industry TEXT NOT NULL,
    secondary_industry TEXT,
    industry_description TEXT,
    naic_code TEXT,
    FOREIGN KEY (deal_id) REFERENCES deals(deal_id)
);

CREATE TABLE IF NOT EXISTS financials (
    financial_id INTEGER PRIMARY KEY AUTOINCREMENT,
    deal_id INTEGER NOT NULL,
    year INTEGER,
    revenue REAL,
    revenue_growth_rate REAL,
    ebitda REAL,
    ebitda_margin REAL,
    gross_profit REAL,
    gross_margin REAL,
    net_income REAL,
    capex REAL,
    working_capital REAL,
    FOREIGN KEY (deal_id) REFERENCES deals(deal_id)
);

CREATE TABLE IF NOT EXISTS market_info (
    market_id INTEGER PRIMARY KEY AUTOINCREMENT,
    deal_id INTEGER NOT NULL,
    total_addressable_market REAL,
    serviceable_addressable_market REAL,
    market_growth_rate REAL,
    market_description TEXT,
    competitive_position TEXT,
    FOREIGN KEY (deal_id) REFERENCES deals(deal_id)
);

CREATE TABLE IF NOT EXISTS operational_metrics (
    operational_id INTEGER PRIMARY KEY AUTOINCREMENT,
    deal_id INTEGER NOT NULL,
    employee_count INTEGER,
    customer_count INTEGER,
    top_customer_concentration REAL,  -- % of revenue from top customer
    top_5_customer_concentration REAL,  -- % of revenue from top 5 customers
    top_10_customer_concentration REAL,  -- % of revenue from top 10 customers
    average_customer_tenure REAL,
    customer_retention_rate REAL,
    recurring_revenue_percentage REAL,
    FOREIGN KEY (deal_id) REFERENCES deals(deal_id)
);

CREATE TABLE IF NOT EXISTS geography (
    geography_id INTEGER PRIMARY KEY AUTOINCREMENT,
    deal_id INTEGER NOT NULL,
    headquarters_location TEXT,
    primary_region TEXT,
    geographic_reach TEXT,  -- Local, Regional, National, International
    number_of_locations INTEGER,
    FOREIGN KEY (deal_id) REFERENCES deals(deal_id)
);

CREATE TABLE IF NOT EXISTS business_model (
    model_id INTEGER PRIMARY KEY AUTOINCREMENT,
    deal_id INTEGER NOT NULL,
    business_type TEXT,  -- B2B, B2C, B2B2C
    revenue_model TEXT,  -- Subscription, Transaction, Service, Product
    service_description TEXT,
    key_products TEXT,
    key_differentiators TEXT,
    FOREIGN KEY (deal_id) REFERENCES deals(deal_id)
);

-- Create indexes for faster querying
CREATE INDEX idx_deals_company ON deals(company_name);
CREATE INDEX idx_industries_primary ON industries(primary_industry);
CREATE INDEX idx_financials_deal ON financials(deal_id);
CREATE INDEX idx_market_deal ON market_info(deal_id);
