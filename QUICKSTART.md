# Quick Start Guide

Get up and running with the CIM Similarity Engine in 5 minutes.

## Prerequisites

- Python 3.8 or higher
- Anthropic API key

## Step 1: Install Dependencies

```bash
pip install -r requirements.txt
```

## Step 2: Set Up API Key

Create a `.env` file in the project root:

```bash
echo "ANTHROPIC_API_KEY=your_key_here" > .env
```

Or export it as an environment variable:

```bash
export ANTHROPIC_API_KEY='your_key_here'
```

## Step 3: Initialize Database and Parse CIMs

This will parse all PDFs in `cim-examples/` and load them into the database:

```bash
python ingest_deals.py
```

Expected output:
```
Parsing CIM PDFs...
Found 10 PDF files to process
Parsing CIM: file1.pdf
✓ Successfully parsed file1.pdf
...
Saved parsed data to parsed_deals.json
Initializing database schema...
✓ Inserted deal 1: Company Name from file1.pdf
...
Ingestion complete:
  - Inserted: 10 deals
  - Skipped: 0 deals
  - Total in database: 10 deals
```

## Step 4: View Available Deals

```bash
python find_similar_deals.py
```

This shows all deals in the database with their IDs.

## Step 5: Find Similar Deals

Find similar deals for a specific company:

```bash
python find_similar_deals.py --deal-id 1 --top-n 5
```

Or by company name:

```bash
python find_similar_deals.py --company "Giant Contracting"
```

## Step 6: Explore Results

The output will show:
- Target deal summary
- Top N most similar deals
- Overall similarity scores
- Component breakdowns
- Detailed explanations

## Optional: Run Jupyter Notebook

For an interactive experience:

```bash
jupyter notebook demo.ipynb
```

## Troubleshooting

### "No module named 'anthropic'"
Run: `pip install -r requirements.txt`

### "API key not found"
Make sure your `.env` file exists and contains the correct API key, or export it as an environment variable.

### "No such file or directory: 'deals.db'"
Run `python ingest_deals.py` first to create the database.

### Parsing is slow
PDF parsing uses the Claude API and can take 10-30 seconds per document. Use `--cached` flag to skip re-parsing:
```bash
python ingest_deals.py --cached
```

## Next Steps

- Read the full [README.md](README.md) for detailed documentation
- Explore the [demo notebook](demo.ipynb) for interactive examples
- Customize similarity weights in `similarity_engine.py`
- Add your own CIM PDFs to `cim-examples/` and re-run ingestion
