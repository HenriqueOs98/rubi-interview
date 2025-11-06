"""
CIM Parser - Extracts structured data from Confidential Information Memorandum PDFs
Uses Claude API for intelligent extraction of financial and operational data
"""
import os
import json
import base64
from typing import Dict, Any, Optional
from pathlib import Path
import anthropic
from dotenv import load_dotenv
import pdfplumber

load_dotenv()


class CIMParser:
    """Parse CIM PDFs and extract structured deal information"""

    def __init__(self, api_key: Optional[str] = None):
        self.client = anthropic.Anthropic(api_key=api_key or os.getenv('ANTHROPIC_API_KEY'))

    def extract_text_from_pdf(self, pdf_path: str, max_pages: int = 50) -> str:
        """Extract text from PDF using pdfplumber"""
        text_content = []

        with pdfplumber.open(pdf_path) as pdf:
            # Limit pages to avoid token limits
            pages_to_process = min(len(pdf.pages), max_pages)

            for i, page in enumerate(pdf.pages[:pages_to_process]):
                text = page.extract_text()
                if text:
                    text_content.append(f"--- Page {i+1} ---\n{text}\n")

        return "\n".join(text_content)

    def parse_cim_with_claude(self, pdf_path: str) -> Dict[str, Any]:
        """
        Use Claude to extract structured information from CIM
        """
        print(f"Parsing CIM: {os.path.basename(pdf_path)}")

        # Extract text from PDF
        pdf_text = self.extract_text_from_pdf(pdf_path)

        # Prepare prompt for Claude
        prompt = """You are analyzing a Confidential Information Memorandum (CIM) for a private equity deal.
Extract the following structured information from the document and return it as a JSON object.

Please extract the following fields (use null for missing data):

{
  "company_name": "Name of the company",
  "project_name": "Code name for the deal (e.g., Project Phoenix)",
  "deal_date": "Date in YYYY-MM-DD format if available",
  "industry": {
    "primary_industry": "Main industry (e.g., Healthcare Services, Manufacturing)",
    "secondary_industry": "Secondary industry if applicable",
    "industry_description": "Brief description of the industry",
    "naic_code": "NAIC code if mentioned"
  },
  "financials": [
    {
      "year": 2024,
      "revenue": 50000000,
      "revenue_growth_rate": 0.15,
      "ebitda": 10000000,
      "ebitda_margin": 0.20,
      "gross_profit": 20000000,
      "gross_margin": 0.40,
      "net_income": 7000000,
      "capex": 1000000,
      "working_capital": 5000000
    }
  ],
  "market_info": {
    "total_addressable_market": 1000000000,
    "serviceable_addressable_market": 500000000,
    "market_growth_rate": 0.10,
    "market_description": "Description of the market opportunity",
    "competitive_position": "Market leader/challenger/niche player"
  },
  "operational": {
    "employee_count": 250,
    "customer_count": 500,
    "top_customer_concentration": 0.15,
    "top_5_customer_concentration": 0.35,
    "top_10_customer_concentration": 0.50,
    "average_customer_tenure": 5.5,
    "customer_retention_rate": 0.92,
    "recurring_revenue_percentage": 0.80
  },
  "geography": {
    "headquarters_location": "City, State",
    "primary_region": "Northeast/Southeast/Midwest/Southwest/West/National",
    "geographic_reach": "Local/Regional/National/International",
    "number_of_locations": 5
  },
  "business_model": {
    "business_type": "B2B/B2C/B2B2C",
    "revenue_model": "Subscription/Transaction/Service/Product/Mixed",
    "service_description": "Brief description of services/products",
    "key_products": "List of key products or services",
    "key_differentiators": "What makes this company unique"
  }
}

IMPORTANT INSTRUCTIONS:
1. Extract actual numerical values - convert percentages to decimals (e.g., 15% = 0.15)
2. Convert financial amounts to actual numbers (e.g., $50M = 50000000)
3. If multiple years of financials are shown, include all of them in the financials array
4. Use null for any field where information is not available
5. Return ONLY valid JSON with no additional commentary
6. Be as precise as possible with numbers

Here is the CIM document text:

"""

        try:
            # Call Claude API
            message = self.client.messages.create(
                model="claude-3-5-sonnet-20241022",
                max_tokens=4096,
                messages=[
                    {
                        "role": "user",
                        "content": prompt + pdf_text
                    }
                ]
            )

            # Extract JSON from response
            response_text = message.content[0].text

            # Try to parse JSON
            # Sometimes Claude adds markdown code blocks, so clean that up
            if "```json" in response_text:
                response_text = response_text.split("```json")[1].split("```")[0].strip()
            elif "```" in response_text:
                response_text = response_text.split("```")[1].split("```")[0].strip()

            deal_data = json.loads(response_text)

            # Add source file
            deal_data['source_file'] = os.path.basename(pdf_path)

            return deal_data

        except Exception as e:
            print(f"Error parsing CIM {pdf_path}: {e}")
            # Return minimal data structure
            return {
                'company_name': os.path.basename(pdf_path).replace('.pdf', ''),
                'source_file': os.path.basename(pdf_path),
                'project_name': None,
                'deal_date': None
            }

    def parse_cim_batch(self, directory: str) -> list[Dict[str, Any]]:
        """Parse all CIM PDFs in a directory"""
        pdf_files = list(Path(directory).glob("*.pdf"))
        print(f"Found {len(pdf_files)} PDF files to process")

        results = []
        for pdf_file in pdf_files:
            try:
                deal_data = self.parse_cim_with_claude(str(pdf_file))
                results.append(deal_data)
                print(f"✓ Successfully parsed {pdf_file.name}")
            except Exception as e:
                print(f"✗ Failed to parse {pdf_file.name}: {e}")

        return results


def save_parsed_data(data: list[Dict[str, Any]], output_file: str = "parsed_deals.json"):
    """Save parsed data to JSON file for inspection"""
    with open(output_file, 'w') as f:
        json.dump(data, f, indent=2)
    print(f"Saved parsed data to {output_file}")


if __name__ == "__main__":
    # Example usage
    parser = CIMParser()

    # Parse all CIMs in the examples directory
    deals = parser.parse_cim_batch("cim-examples")

    # Save results
    save_parsed_data(deals)

    print(f"\nParsed {len(deals)} deals successfully")
