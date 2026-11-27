"""SEC EDGAR scraper API: DataGuru Python SDK example.

Runs DataGuru's SEC EDGAR APIs and prints the JSON they return:
  - SEC EDGAR Company Filings: $0.0022 per successful request ($2.20 per 1,000)
  - SEC EDGAR Company Search: $0.0012 per successful request ($1.20 per 1,000)

Setup:
    pip install -r requirements.txt
    export DATAGURU_API_KEY="your key"   # free credit at https://dashboard.dataguru.cc

Run:
    python examples/sdk_example.py            # every API below
    python examples/sdk_example.py secedgar-company-filings
"""
import json
import sys
from pathlib import Path

from dataguru import DataGuru, DataGuruError

def secedgar_company_filings(dg):
    """SEC EDGAR Company Filings: Get a company's SEC EDGAR profile and filings, including industry, state of incorporation, fiscal year end, addresses and former names, plus each filing's form type, dates, description and document links."""
    return dg.call(
        "secedgar-company-filings",
        cik="320193",
    )


def secedgar_company_search(dg):
    """SEC EDGAR Company Search: Search SEC EDGAR by company name, person name or ticker and get matching filers with their CIK number, tickers, exchanges, state and EDGAR page links."""
    return dg.call(
        "secedgar-company-search",
        query="apple",
    )


EXAMPLES = {
    "secedgar-company-filings": secedgar_company_filings,
    "secedgar-company-search": secedgar_company_search,
}
DEFAULT = ['secedgar-company-filings', 'secedgar-company-search']


def main(names):
    out = Path("output")
    out.mkdir(exist_ok=True)
    with DataGuru() as dg:  # reads DATAGURU_API_KEY
        for name in names:
            data = EXAMPLES[name](dg)
            (out / f"{name}.json").write_text(json.dumps(data, indent=2, ensure_ascii=False))
            print(f"{name}: saved output/{name}.json")
            print(json.dumps(data, indent=2, ensure_ascii=False)[:1500])


if __name__ == "__main__":
    names = sys.argv[1:] or DEFAULT
    unknown = [n for n in names if n not in EXAMPLES]
    if unknown:
        sys.exit(f"Unknown API {unknown}. Choose from: {', '.join(EXAMPLES)}")
    try:
        main(names)
    except DataGuruError as error:
        sys.exit(f"DataGuru error: {error}")
