"""
Simple data ingestion script that loads from parsed JSON
"""
import json
import os
from database import DealDatabase


def ingest_from_json(json_file: str = "parsed_deals.json", db_path: str = "deals.db"):
    """
    Load deals from JSON file and ingest into database
    """

    # Load parsed deals
    print(f"Loading deals from {json_file}...")
    with open(json_file, 'r') as f:
        deals = json.load(f)

    print(f"Loaded {len(deals)} deals")

    # Initialize database
    with DealDatabase(db_path) as db:
        # Always initialize schema (will skip if tables exist)
        print("Initializing database schema...")
        db.initialize_schema()

        # Insert deals
        inserted_count = 0
        skipped_count = 0

        for deal in deals:
            source_file = deal.get('source_file')

            # Check if deal already exists
            if db.deal_exists(source_file):
                print(f"Skipping {source_file} - already in database")
                skipped_count += 1
                continue

            try:
                deal_id = db.insert_deal(deal)
                print(f"✓ Inserted deal {deal_id}: {deal.get('company_name')} from {source_file}")
                inserted_count += 1
            except Exception as e:
                print(f"✗ Error inserting {source_file}: {e}")

        print(f"\nIngestion complete:")
        print(f"  - Inserted: {inserted_count} deals")
        print(f"  - Skipped: {skipped_count} deals")
        print(f"  - Total in database: {inserted_count + skipped_count} deals")


if __name__ == "__main__":
    ingest_from_json()
