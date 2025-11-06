"""
Find Similar Deals - Main script for finding comparable deals

Usage:
    python find_similar_deals.py --deal-id 1
    python find_similar_deals.py --company "Giant Contracting"
    python find_similar_deals.py --all
"""
import argparse
from similarity_engine import SimilarityEngine, SimilarityResult
from database import DealDatabase
from typing import List
import json


def format_currency(amount: float) -> str:
    """Format currency in millions"""
    if amount is None:
        return "N/A"
    return f"${amount/1_000_000:.1f}M"


def format_percentage(value: float) -> str:
    """Format percentage"""
    if value is None:
        return "N/A"
    return f"{value*100:.1f}%"


def print_deal_summary(deal: dict):
    """Print a summary of a deal"""
    print(f"\n{'='*80}")
    print(f"Company: {deal.get('company_name', 'Unknown')}")
    print(f"Deal ID: {deal.get('deal_id')}")
    print(f"{'='*80}")

    # Industry
    if 'industry' in deal:
        ind = deal['industry']
        print(f"\nIndustry: {ind.get('primary_industry', 'N/A')}")

    # Financials
    if deal.get('financials'):
        fin = deal['financials'][0]
        print(f"\nFinancials:")
        print(f"  Revenue:      {format_currency(fin.get('revenue'))}")
        print(f"  EBITDA:       {format_currency(fin.get('ebitda'))}")
        print(f"  EBITDA Margin: {format_percentage(fin.get('ebitda_margin'))}")
        print(f"  Growth Rate:   {format_percentage(fin.get('revenue_growth_rate'))}")

    # Operational
    if 'operational' in deal:
        ops = deal['operational']
        print(f"\nOperational Metrics:")
        print(f"  Employees:     {ops.get('employee_count', 'N/A')}")
        print(f"  Customers:     {ops.get('customer_count', 'N/A')}")
        print(f"  Top Customer:  {format_percentage(ops.get('top_customer_concentration'))}")
        print(f"  Recurring Rev: {format_percentage(ops.get('recurring_revenue_percentage'))}")

    # Market
    if 'market_info' in deal:
        mkt = deal['market_info']
        print(f"\nMarket Information:")
        print(f"  TAM:           {format_currency(mkt.get('total_addressable_market'))}")
        print(f"  Market Growth: {format_percentage(mkt.get('market_growth_rate'))}")

    # Business Model
    if 'business_model' in deal:
        bm = deal['business_model']
        print(f"\nBusiness Model:")
        print(f"  Type:          {bm.get('business_type', 'N/A')}")
        print(f"  Revenue Model: {bm.get('revenue_model', 'N/A')}")

    # Geography
    if 'geography' in deal:
        geo = deal['geography']
        print(f"\nGeography:")
        print(f"  Location:      {geo.get('headquarters_location', 'N/A')}")
        print(f"  Reach:         {geo.get('geographic_reach', 'N/A')}")


def print_similarity_results(target_deal: dict, results: List[SimilarityResult]):
    """Print similarity results in a nice format"""

    print("\n" + "="*80)
    print("TARGET DEAL")
    print_deal_summary(target_deal)

    print("\n" + "="*80)
    print(f"TOP {len(results)} MOST SIMILAR DEALS")
    print("="*80)

    for i, result in enumerate(results, 1):
        print(f"\n{'#'*80}")
        print(f"MATCH #{i}: {result.company_name}")
        print(f"Overall Similarity Score: {result.overall_score:.2%}")
        print(f"{'#'*80}")

        # Component scores
        print("\nSimilarity Breakdown:")
        print(f"  Industry:       {result.component_scores['industry']:.2%} (weight: 25%)")
        print(f"  Financial:      {result.component_scores['financial']:.2%} (weight: 30%)")
        print(f"  Operational:    {result.component_scores['operational']:.2%} (weight: 20%)")
        print(f"  Market:         {result.component_scores['market']:.2%} (weight: 15%)")
        print(f"  Business Model: {result.component_scores['business_model']:.2%} (weight: 10%)")

        # Explanations
        if result.explanation:
            print("\nWhy This Deal Matches:")
            for exp in result.explanation:
                print(f"  • {exp}")

        # Deal summary
        print_deal_summary(result.deal_data)

    print("\n" + "="*80 + "\n")


def save_results_to_json(target_deal: dict, results: List[SimilarityResult], output_file: str):
    """Save results to JSON file"""
    output = {
        'target_deal': {
            'deal_id': target_deal.get('deal_id'),
            'company_name': target_deal.get('company_name'),
        },
        'matches': []
    }

    for result in results:
        output['matches'].append({
            'rank': len(output['matches']) + 1,
            'deal_id': result.deal_id,
            'company_name': result.company_name,
            'overall_score': result.overall_score,
            'component_scores': result.component_scores,
            'explanations': result.explanation
        })

    with open(output_file, 'w') as f:
        json.dump(output, f, indent=2)

    print(f"Results saved to {output_file}")


def main():
    parser = argparse.ArgumentParser(description='Find similar deals to a target deal')
    parser.add_argument('--deal-id', type=int, help='Deal ID to find matches for')
    parser.add_argument('--company', type=str, help='Company name to find matches for')
    parser.add_argument('--top-n', type=int, default=5, help='Number of matches to return (default: 5)')
    parser.add_argument('--output', type=str, help='Output JSON file for results')
    parser.add_argument('--all', action='store_true', help='Show similar deals for all deals in database')
    parser.add_argument('--db', type=str, default='deals.db', help='Database path')

    args = parser.parse_args()

    engine = SimilarityEngine(db_path=args.db)

    with DealDatabase(args.db) as db:
        # Find target deal
        target_deal = None

        if args.all:
            # Process all deals
            all_deals = db.get_all_deals()
            print(f"\nFinding similar deals for all {len(all_deals)} deals in database...")

            for deal in all_deals:
                results = engine.find_similar_deals(
                    deal,
                    top_n=min(args.top_n, len(all_deals) - 1),
                    exclude_deal_id=deal['deal_id']
                )
                print_similarity_results(deal, results)

                if args.output:
                    output_file = args.output.replace('.json', f"_deal_{deal['deal_id']}.json")
                    save_results_to_json(deal, results, output_file)

            return

        elif args.deal_id:
            target_deal = db.get_deal(args.deal_id)
            if not target_deal:
                print(f"Error: Deal with ID {args.deal_id} not found")
                return

        elif args.company:
            # Search by company name
            all_deals = db.get_all_deals()
            for deal in all_deals:
                if args.company.lower() in deal.get('company_name', '').lower():
                    target_deal = deal
                    break

            if not target_deal:
                print(f"Error: No deal found matching company name '{args.company}'")
                print("\nAvailable companies:")
                for deal in all_deals:
                    print(f"  - {deal.get('company_name')} (ID: {deal.get('deal_id')})")
                return

        else:
            # Show available deals
            all_deals = db.get_all_deals()
            print("\nAvailable deals in database:")
            print("="*80)
            for deal in all_deals:
                print(f"ID {deal['deal_id']}: {deal.get('company_name')} - {deal.get('source_file')}")
            print("="*80)
            print("\nUsage:")
            print("  python find_similar_deals.py --deal-id 1")
            print("  python find_similar_deals.py --company 'Company Name'")
            print("  python find_similar_deals.py --all")
            return

    # Find similar deals
    print(f"\nSearching for top {args.top_n} similar deals...")
    results = engine.find_similar_deals(
        target_deal,
        top_n=args.top_n,
        exclude_deal_id=target_deal['deal_id']
    )

    # Print results
    print_similarity_results(target_deal, results)

    # Save to JSON if requested
    if args.output:
        save_results_to_json(target_deal, results, args.output)


if __name__ == "__main__":
    main()
