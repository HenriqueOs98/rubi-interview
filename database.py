"""
Database management for CIM deal data
"""
import sqlite3
from typing import Dict, List, Optional, Any
from datetime import datetime
import json


class DealDatabase:
    """Manages the SQLite database for deal information"""

    def __init__(self, db_path: str = "deals.db"):
        self.db_path = db_path
        self.conn = None

    def __enter__(self):
        self.connect()
        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        self.close()

    def connect(self):
        """Connect to the database"""
        self.conn = sqlite3.connect(self.db_path)
        self.conn.row_factory = sqlite3.Row

    def close(self):
        """Close the database connection"""
        if self.conn:
            self.conn.close()

    def initialize_schema(self, schema_file: str = "schema.sql"):
        """Initialize the database schema from SQL file"""
        with open(schema_file, 'r') as f:
            schema_sql = f.read()

        cursor = self.conn.cursor()
        cursor.executescript(schema_sql)
        self.conn.commit()
        print(f"Database schema initialized successfully")

    def insert_deal(self, deal_data: Dict[str, Any]) -> int:
        """
        Insert a complete deal with all related information
        Returns the deal_id
        """
        cursor = self.conn.cursor()

        # Insert main deal record
        cursor.execute("""
            INSERT INTO deals (company_name, project_name, deal_date, source_file)
            VALUES (?, ?, ?, ?)
        """, (
            deal_data.get('company_name'),
            deal_data.get('project_name'),
            deal_data.get('deal_date'),
            deal_data.get('source_file')
        ))
        deal_id = cursor.lastrowid

        # Insert industry data
        if 'industry' in deal_data:
            ind = deal_data['industry']
            cursor.execute("""
                INSERT INTO industries (deal_id, primary_industry, secondary_industry,
                                       industry_description, naic_code)
                VALUES (?, ?, ?, ?, ?)
            """, (
                deal_id,
                ind.get('primary_industry'),
                ind.get('secondary_industry'),
                ind.get('industry_description'),
                ind.get('naic_code')
            ))

        # Insert financial data (can be multiple years)
        if 'financials' in deal_data:
            for fin in deal_data['financials']:
                cursor.execute("""
                    INSERT INTO financials (deal_id, year, revenue, revenue_growth_rate,
                                          ebitda, ebitda_margin, gross_profit, gross_margin,
                                          net_income, capex, working_capital)
                    VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
                """, (
                    deal_id,
                    fin.get('year'),
                    fin.get('revenue'),
                    fin.get('revenue_growth_rate'),
                    fin.get('ebitda'),
                    fin.get('ebitda_margin'),
                    fin.get('gross_profit'),
                    fin.get('gross_margin'),
                    fin.get('net_income'),
                    fin.get('capex'),
                    fin.get('working_capital')
                ))

        # Insert market information
        if 'market_info' in deal_data:
            mkt = deal_data['market_info']
            cursor.execute("""
                INSERT INTO market_info (deal_id, total_addressable_market,
                                        serviceable_addressable_market, market_growth_rate,
                                        market_description, competitive_position)
                VALUES (?, ?, ?, ?, ?, ?)
            """, (
                deal_id,
                mkt.get('total_addressable_market'),
                mkt.get('serviceable_addressable_market'),
                mkt.get('market_growth_rate'),
                mkt.get('market_description'),
                mkt.get('competitive_position')
            ))

        # Insert operational metrics
        if 'operational' in deal_data:
            ops = deal_data['operational']
            cursor.execute("""
                INSERT INTO operational_metrics (deal_id, employee_count, customer_count,
                                                top_customer_concentration, top_5_customer_concentration,
                                                top_10_customer_concentration, average_customer_tenure,
                                                customer_retention_rate, recurring_revenue_percentage)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
            """, (
                deal_id,
                ops.get('employee_count'),
                ops.get('customer_count'),
                ops.get('top_customer_concentration'),
                ops.get('top_5_customer_concentration'),
                ops.get('top_10_customer_concentration'),
                ops.get('average_customer_tenure'),
                ops.get('customer_retention_rate'),
                ops.get('recurring_revenue_percentage')
            ))

        # Insert geography
        if 'geography' in deal_data:
            geo = deal_data['geography']
            cursor.execute("""
                INSERT INTO geography (deal_id, headquarters_location, primary_region,
                                      geographic_reach, number_of_locations)
                VALUES (?, ?, ?, ?, ?)
            """, (
                deal_id,
                geo.get('headquarters_location'),
                geo.get('primary_region'),
                geo.get('geographic_reach'),
                geo.get('number_of_locations')
            ))

        # Insert business model
        if 'business_model' in deal_data:
            bm = deal_data['business_model']
            cursor.execute("""
                INSERT INTO business_model (deal_id, business_type, revenue_model,
                                           service_description, key_products, key_differentiators)
                VALUES (?, ?, ?, ?, ?, ?)
            """, (
                deal_id,
                bm.get('business_type'),
                bm.get('revenue_model'),
                bm.get('service_description'),
                bm.get('key_products'),
                bm.get('key_differentiators')
            ))

        self.conn.commit()
        return deal_id

    def get_deal(self, deal_id: int) -> Optional[Dict[str, Any]]:
        """Retrieve a complete deal with all related information"""
        cursor = self.conn.cursor()

        # Get main deal info
        cursor.execute("SELECT * FROM deals WHERE deal_id = ?", (deal_id,))
        deal = cursor.fetchone()
        if not deal:
            return None

        result = dict(deal)

        # Get industry
        cursor.execute("SELECT * FROM industries WHERE deal_id = ?", (deal_id,))
        industry = cursor.fetchone()
        if industry:
            result['industry'] = dict(industry)

        # Get financials
        cursor.execute("SELECT * FROM financials WHERE deal_id = ? ORDER BY year DESC", (deal_id,))
        financials = cursor.fetchall()
        result['financials'] = [dict(f) for f in financials]

        # Get market info
        cursor.execute("SELECT * FROM market_info WHERE deal_id = ?", (deal_id,))
        market = cursor.fetchone()
        if market:
            result['market_info'] = dict(market)

        # Get operational metrics
        cursor.execute("SELECT * FROM operational_metrics WHERE deal_id = ?", (deal_id,))
        ops = cursor.fetchone()
        if ops:
            result['operational'] = dict(ops)

        # Get geography
        cursor.execute("SELECT * FROM geography WHERE deal_id = ?", (deal_id,))
        geo = cursor.fetchone()
        if geo:
            result['geography'] = dict(geo)

        # Get business model
        cursor.execute("SELECT * FROM business_model WHERE deal_id = ?", (deal_id,))
        bm = cursor.fetchone()
        if bm:
            result['business_model'] = dict(bm)

        return result

    def get_all_deals(self) -> List[Dict[str, Any]]:
        """Retrieve all deals with complete information"""
        cursor = self.conn.cursor()
        cursor.execute("SELECT deal_id FROM deals")
        deal_ids = [row['deal_id'] for row in cursor.fetchall()]

        return [self.get_deal(deal_id) for deal_id in deal_ids]

    def deal_exists(self, source_file: str) -> bool:
        """Check if a deal from a specific source file already exists"""
        cursor = self.conn.cursor()
        cursor.execute("SELECT COUNT(*) as count FROM deals WHERE source_file = ?", (source_file,))
        return cursor.fetchone()['count'] > 0
