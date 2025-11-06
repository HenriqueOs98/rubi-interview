"""
Ingest CIM data into the database
"""
import os
import json
from database import DealDatabase
from cim_parser import CIMParser, save_parsed_data


def ingest_cims_to_database(cim_directory: str = "cim-examples",
                             db_path: str = "deals.db",
                             use_cached: bool = False):
    """
    Parse CIMs and ingest them into the database

    Args:
        cim_directory: Directory containing CIM PDFs
        db_path: Path to SQLite database
        use_cached: If True, use cached parsed_deals.json instead of re-parsing
    """

    # Parse CIMs or load cached data
    if use_cached and os.path.exists("parsed_deals.json"):
        print("Loading cached parsed deals...")
        with open("parsed_deals.json", 'r') as f:
            deals = json.load(f)
    else:
        print("Parsing CIM PDFs...")
        parser = CIMParser()
        deals = parser.parse_cim_batch(cim_directory)
        save_parsed_data(deals)

    # Initialize database
    with DealDatabase(db_path) as db:
        # Initialize schema if needed
        if not os.path.exists(db_path):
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
    import sys

    # Allow command-line option for using cached data
    use_cached = "--cached" in sys.argv

    ingest_cims_to_database(use_cached=use_cached)
