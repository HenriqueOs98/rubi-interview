# CIM Similarity Engine

A comprehensive benchmarking system for identifying the most similar historical deals to a newly uploaded Confidential Information Memorandum (CIM).

## Overview

This system parses CIM documents, extracts structured deal data, stores it in a SQL database, and implements a multi-dimensional similarity engine that returns the most comparable deals based on financial, operational, and market characteristics.

## Features

- **Intelligent PDF Parsing**: Uses Claude AI to extract structured data from CIM PDFs
- **Comprehensive Database Schema**: Stores financial, operational, market, and business model data
- **Multi-Dimensional Similarity Scoring**: Evaluates deals across 5 key dimensions:
  - Industry (25% weight)
  - Financial metrics (30% weight)
  - Operational metrics (20% weight)
  - Market information (15% weight)
  - Business model (10% weight)
- **Explainable Results**: Provides detailed explanations for why each deal matches
- **Flexible Interface**: Command-line tool and Python API

## Project Structure

```
.
├── schema.sql              # Database schema definition
├── database.py             # Database management class
├── cim_parser.py          # CIM PDF parser using Claude AI
├── ingest_deals.py        # Data ingestion script
├── similarity_engine.py   # Core similarity scoring engine
├── find_similar_deals.py  # Main CLI tool
├── requirements.txt       # Python dependencies
├── cim-examples/          # Sample CIM PDFs
└── README.md             # This file
```

## Installation

1. Install Python dependencies:
```bash
pip install -r requirements.txt
```

2. Set up your Anthropic API key:
```bash
export ANTHROPIC_API_KEY='your-api-key-here'
```

Or create a `.env` file:
```
ANTHROPIC_API_KEY=your-api-key-here
```

## Database Schema

The system uses a relational SQLite database with the following tables:

- **deals**: Core deal information (company name, project name, date)
- **industries**: Industry classification and descriptions
- **financials**: Financial metrics (revenue, EBITDA, margins, growth rates)
- **market_info**: Market size, growth rate, competitive position
- **operational_metrics**: Operational KPIs (employees, customers, concentration, retention)
- **geography**: Geographic information and reach
- **business_model**: Business type, revenue model, differentiators

## Usage

### 1. Parse CIMs and Load Data

Parse all CIM PDFs in the `cim-examples` directory and load them into the database:

```bash
python ingest_deals.py
```

This will:
- Extract text from each PDF
- Use Claude AI to parse structured data
- Store the data in `deals.db`
- Save parsed data to `parsed_deals.json` for inspection

To use cached parsed data (skip re-parsing):
```bash
python ingest_deals.py --cached
```

### 2. Find Similar Deals

#### By Deal ID:
```bash
python find_similar_deals.py --deal-id 1 --top-n 5
```

#### By Company Name:
```bash
python find_similar_deals.py --company "Giant Contracting"
```

#### For All Deals:
```bash
python find_similar_deals.py --all --top-n 3
```

#### Save Results to JSON:
```bash
python find_similar_deals.py --deal-id 1 --output results.json
```

#### List All Available Deals:
```bash
python find_similar_deals.py
```

### 3. Using the Python API

```python
from similarity_engine import SimilarityEngine
from database import DealDatabase

# Initialize the engine
engine = SimilarityEngine(db_path="deals.db")

# Find similar deals by ID
results = engine.find_similar_deals_by_id(deal_id=1, top_n=5)

# Print results
for i, result in enumerate(results, 1):
    print(f"{i}. {result.company_name} - Score: {result.overall_score:.2%}")
    print(f"   Component Scores:")
    for component, score in result.component_scores.items():
        print(f"     {component}: {score:.2%}")
    print(f"   Why: {result.explanation[0]}")
```

## Similarity Scoring Methodology

The similarity engine uses a weighted multi-dimensional approach:

### 1. Industry Similarity (25%)
- Exact match on primary industry: 1.0
- Related industries (keyword overlap): 0.6
- Different industries: 0.2

### 2. Financial Similarity (30%)
- Revenue scale (40% of financial score)
- EBITDA margin (30%)
- Gross margin (20%)
- Revenue growth rate (10%)

Uses exponential decay function for numerical similarity:
```python
similarity = exp(-|value1 - value2| / average_value)
```

### 3. Operational Similarity (20%)
- Employee count (30% of operational score)
- Customer concentration (30%)
- Recurring revenue percentage (25%)
- Customer retention rate (15%)

### 4. Market Similarity (15%)
- Total addressable market (40% of market score)
- Market growth rate (40%)
- Competitive position (20%)

### 5. Business Model Similarity (10%)
- Business type (B2B, B2C) (40% of business model score)
- Revenue model (Subscription, Transaction) (40%)
- Geographic reach (20%)

## Output Format

The system provides detailed output including:

1. **Target Deal Summary**: Complete profile of the deal being analyzed
2. **Top N Matches**: Ranked list of most similar deals
3. **Overall Similarity Score**: Weighted composite score (0-100%)
4. **Component Scores**: Breakdown by dimension
5. **Explanations**: Specific reasons why each deal matches

Example output:
```
================================================================================
MATCH #1: Agile Services Group
Overall Similarity Score: 87.3%
================================================================================

Similarity Breakdown:
  Industry:       95.0% (weight: 25%)
  Financial:      85.2% (weight: 30%)
  Operational:    88.1% (weight: 20%)
  Market:         82.5% (weight: 15%)
  Business Model: 90.0% (weight: 10%)

Why This Deal Matches:
  • Same primary industry: Professional Services
  • Similar revenue scale: $45.2M vs $48.7M
  • Similar EBITDA margins: 22.3% vs 24.1%
  • Similar company size: 245 vs 268 employees
  • Same business type: B2B
```

## Sample Output

Sample outputs are provided in the repository showing:
- Parsed CIM data (`parsed_deals.json`)
- Similarity results for example queries
- JSON export format for integration with other systems

## Extending the System

### Adding New Similarity Dimensions

To add a new dimension to the similarity scoring:

1. Add the dimension to the schema (if needed)
2. Create a new similarity method in `similarity_engine.py`:
```python
def new_dimension_similarity(self, deal1, deal2):
    score = # calculate score
    explanations = ["why it matches"]
    return score, explanations
```

3. Add to the weight dictionary and overall calculation

### Customizing Weights

Modify the weights in `similarity_engine.py`:
```python
self.weights = {
    'industry': 0.30,  # Increase industry importance
    'financial': 0.25,
    'operational': 0.20,
    'market': 0.15,
    'business_model': 0.10
}
```

### Using Different Databases

The system uses SQLite by default but can be adapted to use PostgreSQL or MySQL by modifying `database.py`.

## Data Quality Considerations

- **Missing Data**: The system handles missing data gracefully with neutral scores (0.5)
- **Normalization**: All numerical values are normalized to account for scale differences
- **Outliers**: Exponential decay function reduces sensitivity to extreme outliers
- **Text Matching**: Basic keyword matching is used for text fields (can be enhanced with NLP)

## Future Enhancements

Potential improvements:
- Advanced NLP for text similarity (industry descriptions, differentiators)
- Machine learning to optimize similarity weights based on past deal outcomes
- Time-series analysis for multi-year financial trends
- Peer group analysis and industry benchmarking
- Integration with external data sources (market data, news, etc.)
- Web interface for easier interaction

## Testing

To verify the system is working:

1. Initialize database and parse CIMs:
```bash
python ingest_deals.py
```

2. Check database contents:
```bash
python find_similar_deals.py
```

3. Find similar deals for first entry:
```bash
python find_similar_deals.py --deal-id 1
```

## Performance

- PDF parsing: ~10-30 seconds per CIM (depends on API latency)
- Similarity calculation: <1 second for 100 deals
- Database queries: <100ms for typical operations

## License

This is a technical challenge submission.

## Author

Built for Rubi Technical Challenge
