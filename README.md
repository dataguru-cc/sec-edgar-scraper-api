# SEC EDGAR Scraper API

Scrape SEC EDGAR with a JSON API. This repo has working Python examples for DataGuru's SEC EDGAR scraper APIs: SEC EDGAR Company Filings and SEC EDGAR Company Search.

[DataGuru](https://dataguru.cc) runs the scraping, proxies, retries and parsing, and returns clean JSON. You pay only for successful requests, from $0.0006 per request, out of a prepaid balance: no subscription. New accounts get $1.00 of free credit.

## SEC EDGAR APIs

| API | What it returns | Price | Page |
| --- | --- | --- | --- |
| [SEC EDGAR Company Filings](#sec-edgar-company-filings) | Get a company's SEC EDGAR profile and filings, including industry, state of incorporation, fiscal year end, addresses and former names, plus each filing's form type, dates, description and document links. | $0.0006 | [https://dataguru.cc/apis/secedgar-company-filings/](https://dataguru.cc/apis/secedgar-company-filings/) |
| [SEC EDGAR Company Search](#sec-edgar-company-search) | Search SEC EDGAR by company name, person name or ticker and get matching filers with their CIK number, tickers, exchanges, state and EDGAR page links. | $0.0006 | [https://dataguru.cc/apis/secedgar-company-search/](https://dataguru.cc/apis/secedgar-company-search/) |

## Quick start

1. Create a free account and an API key at [dashboard.dataguru.cc](https://dashboard.dataguru.cc).
2. Install and run:

```bash
git clone https://github.com/dataguru-cc/sec-edgar-scraper-api.git
cd sec-edgar-scraper-api
pip install -r requirements.txt
export DATAGURU_API_KEY="your key"
python examples/sdk_example.py secedgar-company-filings
```

## Examples

Every example covers all 2 SEC EDGAR APIs. Pass an API name to run just one; with no name each script runs them all, and each call is billed at the price above.

| File | Style | Run |
| --- | --- | --- |
| [`examples/sdk_example.py`](examples/sdk_example.py) | [DataGuru Python SDK](https://github.com/dataguru-cc/dataguru-python) (`pip install dataguru-sdk`), one function per API, saves JSON to `output/` | `python examples/sdk_example.py` |
| [`examples/requests_example.py`](examples/requests_example.py) | Plain `requests`, synchronous | `python examples/requests_example.py` |
| [`examples/async_example.py`](examples/async_example.py) | `asyncio` + `httpx`, concurrent with a limit | `python examples/async_example.py` |
| [`examples/scrapy_spider.py`](examples/scrapy_spider.py) | Scrapy spider, items to JSON/CSV | `scrapy runspider examples/scrapy_spider.py -O sec-edgar.json` |

All requests use the header `Authorization: Api-Key YOUR_API_KEY`. Errors return `{"success": false, "error": {"code", "message", "request_id"}}`, with HTTP 402 when the balance runs out and 429 (with `Retry-After`) when rate limited. Failed requests are not charged.

## API reference

### SEC EDGAR Company Filings

Get a company's SEC EDGAR profile and filings, including industry, state of incorporation, fiscal year end, addresses and former names, plus each filing's form type, dates, description and document links.

- Endpoint: `POST https://api.dataguru.cc/api/v1/secedgar/companies/filings`
- Price: $0.0006 per successful request ($0.60 per 1,000)
- Rate limit: 100 requests/minute
- Page and live playground: https://dataguru.cc/apis/secedgar-company-filings/
- Documentation: https://dataguru.cc/documentation/secedgar-company-filings/

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `cik` | string | yes | CIK number (e.g. 320193), stock ticker (e.g. AAPL) or EDGAR company URL (e.g. https://www.sec.gov/edgar/browse/?CIK=320193). |
| `form_type` | string | no | Only return these form types, comma separated (e.g. "10-K,10-Q,8-K"). Leave empty for all forms. |
| `limit` | integer | no | Maximum number of filings to return (1-200). Default: `20`. |

**Response fields:** `cik`, `name`, `url`, `entity_type`, `tickers`, `exchanges`, `sic`, `sic_description`, `filer_category`, `ein`, `state_of_incorporation`, `fiscal_year_end`, `phone`, `website`, `business_address`, `mailing_address`, `former_names`, `form_types`, `total_filings`, `returned_filings`, `filings`, `error`, plus `_metadata`

```bash
curl -X POST "https://api.dataguru.cc/api/v1/secedgar/companies/filings" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"cik": "320193"}'
```

<details><summary>Response schema</summary>

Values are type placeholders from the API's published schema, not real data.

```json
{
  "cik": "0000320193",
  "name": "Apple Inc.",
  "url": "https://www.sec.gov/edgar/browse/?CIK=320193",
  "entity_type": "operating",
  "tickers": [
    "AAPL"
  ],
  "exchanges": [
    "Nasdaq"
  ],
  "sic": "3571",
  "sic_description": "Electronic Computers",
  "filer_category": "Large accelerated filer",
  "ein": "942404110",
  "state_of_incorporation": "CA",
  "fiscal_year_end": "09-25",
  "phone": "+1 555-0100",
  "website": "",
  "business_address": {
    "street1": "ONE APPLE PARK WAY",
    "street2": "",
    "city": "CUPERTINO",
    "state_or_country": "CA",
    "zip_code": "95014"
  },
  "mailing_address": {
    "street1": "ONE APPLE PARK WAY",
    "street2": "",
    "city": "CUPERTINO",
    "state_or_country": "CA",
    "zip_code": "95014"
  },
  "former_names": [
    {
      "name": "APPLE INC",
      "from": "2007-01-10",
      "to": "2019-08-05"
    },
    {
      "name": "APPLE COMPUTER INC",
      "from": "1994-01-26",
      "to": "2007-01-04"
    },
    {
      "name": "APPLE COMPUTER INC/ FA",
      "from": "1997-07-28",
      "to": "1997-07-28"
    }
  ],
  "form_types": [],
  "total_filings": 2289,
  "returned_filings": 20,
  "filings": [
    {
      "accession_number": "0001140361-26-042798",
      "form": "8-K",
      "filing_date": "2026-11-09",
      "report_date": "2026-11-05",
      "acceptance_datetime": "2026-11-09T21:30:40.000Z",
      "description": "",
      "items": [
        "8.01",
        "9.01"
      ],
      "file_number": "001-36743",
      "size_bytes": 1029343,
      "is_xbrl": true,
      "primary_document": "ef20085077_8k.htm",
      "document_url": "https://www.sec.gov/Archives/edgar/data/320193/000114036126042798/ef20085077_8k.htm",
      "filing_index_url": "https://www.sec.gov/Archives/edgar/data/320193/000114036126042798/0001140361-26-042798-index.htm"
    },
    {
      "accession_number": "0000320193-26-000026",
      "form": "10-K",
      "filing_date": "2026-11-03",
      "report_date": "2026-09-26",
      "acceptance_datetime": "2026-11-03T13:05:15.000Z",
      "description": "10-K",
      "items": [],
      "file_number": "001-36743",
      "size_bytes": 10902198,
      "is_xbrl": true,
      "primary_document": "aapl-20260926.htm",
      "document_url": "https://www.sec.gov/Archives/edgar/data/320193/000032019326000026/aapl-20260926.htm",
      "filing_index_url": "https://www.sec.gov/Archives/edgar/data/320193/000032019326000026/0000320193-26-000026-index.htm"
    },
    {
      "accession_number": "0000320193-26-000024",
      "form": "8-K",
      "filing_date": "2026-11-02",
      "report_date": "2026-11-02",
      "acceptance_datetime": "2026-11-02T21:30:23.000Z",
      "description": "8-K",
      "items": [
        "2.02",
        "9.01"
      ],
      "file_number": "001-36743",
      "size_bytes": 420455,
      "is_xbrl": true,
      "primary_document": "aapl-20261102.htm",
      "document_url": "https://www.sec.gov/Archives/edgar/data/320193/000032019326000024/aapl-20261102.htm",
      "filing_index_url": "https://www.sec.gov/Archives/edgar/data/320193/000032019326000024/0000320193-26-000024-index.htm"
    }
  ],
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "SEC EDGAR Company Filings",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

</details>

### SEC EDGAR Company Search

Search SEC EDGAR by company name, person name or ticker and get matching filers with their CIK number, tickers, exchanges, state and EDGAR page links.

- Endpoint: `POST https://api.dataguru.cc/api/v1/secedgar/companies/search`
- Price: $0.0006 per successful request ($0.60 per 1,000)
- Rate limit: 100 requests/minute
- Page and live playground: https://dataguru.cc/apis/secedgar-company-search/
- Documentation: https://dataguru.cc/documentation/secedgar-company-search/

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `limit` | integer | no | Maximum number of results to return (1-100). Default: `20`. |
| `query` | string | yes | Company name, person name or ticker, e.g. "apple" or "TSLA". |

**Response fields:** `query`, `total_results`, `returned_results`, `results`, `error`, plus `_metadata`

```bash
curl -X POST "https://api.dataguru.cc/api/v1/secedgar/companies/search" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"query": "apple"}'
```

<details><summary>Response schema</summary>

Values are type placeholders from the API's published schema, not real data.

```json
{
  "query": "apple",
  "total_results": 231,
  "returned_results": 20,
  "results": [
    {
      "cik": "0000320193",
      "name": "Apple Inc.",
      "tickers": [
        "AAPL"
      ],
      "exchanges": [
        "Nasdaq"
      ],
      "state": "",
      "url": "https://www.sec.gov/edgar/browse/?CIK=320193",
      "filings_url": "https://www.sec.gov/cgi-bin/browse-edgar?action=getcompany&CIK=0000320193&owner=include"
    },
    {
      "cik": "0001418121",
      "name": "Apple Hospitality REIT, Inc.",
      "tickers": [
        "APLE"
      ],
      "exchanges": [
        "NYSE"
      ],
      "state": "",
      "url": "https://www.sec.gov/edgar/browse/?CIK=1418121",
      "filings_url": "https://www.sec.gov/cgi-bin/browse-edgar?action=getcompany&CIK=0001418121&owner=include"
    },
    {
      "cik": "0000903042",
      "name": "APPLEBAUM EUGENE",
      "tickers": [],
      "exchanges": [],
      "state": "MI",
      "url": "https://www.sec.gov/edgar/browse/?CIK=903042",
      "filings_url": "https://www.sec.gov/cgi-bin/browse-edgar?action=getcompany&CIK=0000903042&owner=include"
    }
  ],
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "SEC EDGAR Company Search",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

</details>

## More

- Python SDK and examples for all DataGuru APIs: [github.com/dataguru-cc/dataguru-python](https://github.com/dataguru-cc/dataguru-python) ([docs](https://dataguru-python.readthedocs.io/))
- Every API, with a live playground: [https://dataguru.cc/apis/](https://dataguru.cc/apis/)
- Use DataGuru from Claude, ChatGPT or Cursor through the MCP server: [https://dataguru.cc/mcp/](https://dataguru.cc/mcp/)
- Run thousands of inputs from a CSV at half price with batch jobs: [https://dataguru.cc/documentation/](https://dataguru.cc/documentation/)
- Other scraper APIs: [1688](https://github.com/dataguru-cc/1688-scraper-api), [Airbnb](https://github.com/dataguru-cc/airbnb-scraper-api), [Alibaba](https://github.com/dataguru-cc/alibaba-scraper-api), [AliExpress](https://github.com/dataguru-cc/aliexpress-scraper-api), [Amazon](https://github.com/dataguru-cc/amazon-scraper-api), [Apple App Store](https://github.com/dataguru-cc/apple-app-store-scraper-api), [arXiv](https://github.com/dataguru-cc/arxiv-scraper-api), [ASOS](https://github.com/dataguru-cc/asos-scraper-api), [Best Buy](https://github.com/dataguru-cc/best-buy-scraper-api), [Booking.com](https://github.com/dataguru-cc/booking-scraper-api), [Brave Search](https://github.com/dataguru-cc/brave-search-scraper-api), [CA State Bar](https://github.com/dataguru-cc/california-state-bar-scraper-api), [Capterra](https://github.com/dataguru-cc/capterra-scraper-api), [CoinGecko](https://github.com/dataguru-cc/coingecko-scraper-api), [CoinMarketCap](https://github.com/dataguru-cc/coinmarketcap-scraper-api), [Companies House](https://github.com/dataguru-cc/companies-house-scraper-api), [Costco](https://github.com/dataguru-cc/costco-scraper-api), [CourtListener](https://github.com/dataguru-cc/courtlistener-scraper-api), [Crunchbase](https://github.com/dataguru-cc/crunchbase-scraper-api), [Direct Macro](https://github.com/dataguru-cc/direct-macro-scraper-api), [Discord](https://github.com/dataguru-cc/discord-scraper-api), [DoorDash](https://github.com/dataguru-cc/doordash-scraper-api), [eBay](https://github.com/dataguru-cc/ebay-scraper-api), [Etsy](https://github.com/dataguru-cc/etsy-scraper-api), [Expedia](https://github.com/dataguru-cc/expedia-scraper-api), [Fiverr](https://github.com/dataguru-cc/fiverr-scraper-api), [FL Attorneys](https://github.com/dataguru-cc/florida-attorneys-scraper-api), [Flipkart](https://github.com/dataguru-cc/flipkart-scraper-api), [GitHub](https://github.com/dataguru-cc/github-scraper-api), [Glassdoor](https://github.com/dataguru-cc/glassdoor-scraper-api), [Google Flights](https://github.com/dataguru-cc/google-flights-scraper-api), [Google Patents](https://github.com/dataguru-cc/google-patents-scraper-api), [Google Play](https://github.com/dataguru-cc/google-play-scraper-api), [Google Scholar](https://github.com/dataguru-cc/google-scholar-scraper-api), [Google Search](https://github.com/dataguru-cc/google-search-scraper-api), [Grubhub](https://github.com/dataguru-cc/grubhub-scraper-api), [Home Depot](https://github.com/dataguru-cc/home-depot-scraper-api), [Hotels.com](https://github.com/dataguru-cc/hotels-com-scraper-api), [Instagram](https://github.com/dataguru-cc/instagram-scraper-api), [Investing.com](https://github.com/dataguru-cc/investing-com-scraper-api), [Justia](https://github.com/dataguru-cc/justia-scraper-api), [Kayak](https://github.com/dataguru-cc/kayak-scraper-api), [Kick](https://github.com/dataguru-cc/kick-scraper-api), [Lazada](https://github.com/dataguru-cc/lazada-scraper-api), [LinkedIn](https://github.com/dataguru-cc/linkedin-scraper-api), [MarketWatch](https://github.com/dataguru-cc/marketwatch-scraper-api), [Mercado Libre](https://github.com/dataguru-cc/mercado-libre-scraper-api), [Monster](https://github.com/dataguru-cc/monster-scraper-api), [NY Attorneys](https://github.com/dataguru-cc/new-york-attorneys-scraper-api), [OpenCorporates](https://github.com/dataguru-cc/opencorporates-scraper-api), [OpenTable](https://github.com/dataguru-cc/opentable-scraper-api), [PACER](https://github.com/dataguru-cc/pacer-scraper-api), [Pennsylvania Attorneys](https://github.com/dataguru-cc/pennsylvania-attorneys-scraper-api), [PitchBook](https://github.com/dataguru-cc/pitchbook-scraper-api), [Product Hunt](https://github.com/dataguru-cc/product-hunt-scraper-api), [PubMed](https://github.com/dataguru-cc/pubmed-scraper-api), [Reddit](https://github.com/dataguru-cc/reddit-scraper-api), [Redfin](https://github.com/dataguru-cc/redfin-scraper-api), [Resy](https://github.com/dataguru-cc/resy-scraper-api), [Rightmove](https://github.com/dataguru-cc/rightmove-scraper-api), [Seeking Alpha](https://github.com/dataguru-cc/seeking-alpha-scraper-api), [SHEIN](https://github.com/dataguru-cc/shein-scraper-api), [Shopee](https://github.com/dataguru-cc/shopee-scraper-api), [Skyscanner](https://github.com/dataguru-cc/skyscanner-scraper-api), [Stack Overflow](https://github.com/dataguru-cc/stack-overflow-scraper-api), [State Bar of Texas](https://github.com/dataguru-cc/state-bar-of-texas-scraper-api), [Taobao](https://github.com/dataguru-cc/taobao-scraper-api), [Target](https://github.com/dataguru-cc/target-scraper-api), [TikTok](https://github.com/dataguru-cc/tiktok-scraper-api), [TradingView](https://github.com/dataguru-cc/tradingview-scraper-api), [TripAdvisor](https://github.com/dataguru-cc/tripadvisor-scraper-api), [Trulia](https://github.com/dataguru-cc/trulia-scraper-api), [TrustRadius](https://github.com/dataguru-cc/trustradius-scraper-api), [Twitch](https://github.com/dataguru-cc/twitch-scraper-api), [Uber Eats](https://github.com/dataguru-cc/uber-eats-scraper-api), [Upwork](https://github.com/dataguru-cc/upwork-scraper-api), [USPTO](https://github.com/dataguru-cc/uspto-scraper-api), [Vrbo](https://github.com/dataguru-cc/vrbo-scraper-api), [Walmart](https://github.com/dataguru-cc/walmart-scraper-api), [Wayfair](https://github.com/dataguru-cc/wayfair-scraper-api), [WIPO](https://github.com/dataguru-cc/wipo-scraper-api), [X (Twitter)](https://github.com/dataguru-cc/twitter-scraper-api), [Yahoo Finance](https://github.com/dataguru-cc/yahoo-finance-scraper-api), [Yelp](https://github.com/dataguru-cc/yelp-scraper-api), [YouTube](https://github.com/dataguru-cc/youtube-scraper-api), [Zillow](https://github.com/dataguru-cc/zillow-scraper-api), [ZoomInfo](https://github.com/dataguru-cc/zoominfo-scraper-api), [Zoopla](https://github.com/dataguru-cc/zoopla-scraper-api)

## License

The example code is MIT licensed. Use of the DataGuru API is subject to the [terms of service](https://dataguru.cc/terms/).
