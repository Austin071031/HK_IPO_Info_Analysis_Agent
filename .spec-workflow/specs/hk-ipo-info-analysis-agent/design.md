# HK IPO Info Analysis Agent — Design

## 1. Overview

This design describes a modular Python CLI application that:

1. Scrapes HKEX sources for newly listed securities and new listing artefacts, listing date, current status, origin, sector.
2. Scrapes ETNet & Yahoo Finance for IPO-related news/rumours, current status, listing date, origin, sector.
3. Enriches candidates with ETNet company contact information when a stock code is available.
4. Correlates datasets and generates a timestamped PDF report.

Primary libraries: Firecrawl (scraping), Pandas (processing), FPDF (PDF generation). The codebase already contains an ETNet MCP tool implementation for company info retrieval at [scrape_etnet.py](file:///d:/05-automation_project/HK_IPO_Info_Analysis_Agent/scrape_etnet.py).

## 2. Architecture

### 2.1 Components

- CLI
  - Parses user parameters (lookback window, output path, export toggles).
  - Orchestrates the pipeline and prints progress summaries.
- Scrapers
  - HKEX scraper: collects candidate list + artefacts (announcement/prospectus/allotment result where available), listing date, current status, origin, sector.
  - ETNet & Yahoo Finance news scraper: collects IPO-related news/rumours, current status, listing date, origin, sector.
- Enrichment
  - ETNet company info: given a stock code, fetch company address/phone/website/email.
  - Official website company info: given a company official website, fetch company phone/email only if the company phone/email is not available in ETNet company info.
- Processing
  - Normalization (codes, names, dates).
  - Correlation (code match, then name match fallback).
- Reporting
  - PDF builder: lays out metadata, summary counts, and tables with pagination.

### 2.2 Data Flow

```mermaid
flowchart LR
  A[CLI] --> B[HKEX Scraper]
  A --> C[ETNet & Yahoo Finance News Scraper]
  B --> D[Normalize + Deduplicate]
  C --> D
  D --> E[ETNet Company Enrichment]
  E --> F[Official Website Company Enrichment]
  F --> G[Correlate]
  G --> H[PDF Report]
  H --> I[Local File]
```

## 3. External Sources

### 3.1 HKEX

The HKEX scraper targets official HKEX pages that list newly listed securities and new listing artefacts, listing date, current status, origin, sector. The scraper stores provenance for each record (source section + URL).

Extraction strategy:

- Use Firecrawl for webisite scraping and extraction (rendering, anti-bot resilience, text extraction).
- Record retrieval timestamp when explicit publication/listing dates are missing.

### 3.2 ETNet & Yahoo Finance News

The ETNet & Yahoo Finance news scraper targets ETNet & Yahoo Finance listings/search pages for IPO-related content, current status, listing date, origin, sector, plus individual article pages.

Extraction strategy:

- Use Firecrawl to extract article title, date/time, url, excerpt/body.
- Apply keyword filters (`IPO`, `招股`, `上市`, `配售`, `聆訊`, `申請上市`, etc.) at collection time and/or post-processing time.
- Attempt entity extraction:
  - Stock code pattern matching (HKEX numeric codes, possibly 4–5 digits).
  - Company name mentions (best-effort string extraction).

### 3.3 ETNet Company Info (Enrichment)

Company info enrichment uses deterministic ETNet URLs keyed by stock code (already implemented as an MCP tool function `get_etnet_company_info` in [scrape_etnet.py](file:///d:/05-automation_project/HK_IPO_Info_Analysis_Agent/scrape_etnet.py)).

Integration modes:

- Direct Python call: import the function into the application and call it as a local helper.
- MCP invocation: run the MCP server in a separate process and call it via MCP client (optional; only if the broader agent system requires MCP runtime integration).

Default design choice: direct Python function call (simplest, fewer moving parts).

### 3.4 Official Website Company Info (Enrichment)

Official website company info enrichment targets company official websites for IPO-related content. The scraper use the official website obtain by 3.3 to targets company official websites that list company contact information.

Extraction strategy:

- Use Firecrawl to extract company contact information (phone/email).
- Target on "contact us", "contact information", "company profile", "联系我们", etc. pages.
- Extract phone numbers and email addresses that are likely to be "general business".
- Apply keyword filters (`contact`, `phone`, `email`, etc.) at collection time and/or post-processing time.

## 4. Data Model

### 4.1 IPO Candidate Record

Fields (minimum):

- `Company` (string, nullable)
- `Chinese Name` (string)
- `Stock_code` (string)
- `Origin` (string)
- `Sector` (string; e.g., `Technology`, `Finance`, `Healthcare`, etc.)
- `Status` (string; e.g., `Listed`, `IPO`)
- `Listing Date` (datetime)


Optional enrichment:

- `company_address`, `company_phone`, `company_website`, `company_email` (string, nullable)

### 4.2 News & Rumours IPO Record

Fields (minimum):

- `Company` (string, nullable)
- `Chinese Name` (string)
- `Stock_code` (string)
- `Origin` (string)
- `Sector` (string; e.g., `Technology`, `Finance`, `Healthcare`, etc.)
- `Current Status` (string; e.g., `Listed`, `IPO`, `IPO Open`, `IPO Pricing`, `IPO Closing`, `Just rumours`, etc.)
- `Listing Date` (datetime)
- `published_at` (datetime, nullable)
- `source_url` (string)
- `source_label` (string; e.g., `ETNet IPO News`)

Optional enrichment:

- `company_address`, `company_phone`, `company_website`, `company_email` (string, nullable)

### 4.3 Correlation Output

- Candidate-to-articles mapping:
  - `stock_code` match: exact normalized code match.
  - Name match fallback: normalized name similarity with `confidence` in {`low`,`medium`,`high`}.

## 5. Normalization and Correlation

### 5.1 Stock Code Normalization

- Normalize to digits-only and left-pad to 4 digits for display (while keeping raw numeric string for matching).
- Preserve original format in a separate field if needed for debugging.

### 5.2 Company Name Normalization

- Case-fold (where applicable), remove punctuation, normalize whitespace.
- Remove common suffixes (Limited, Ltd, 股份有限公司) for better matching.

### 5.3 Matching Strategy

1. Exact stock code match.
2. If missing codes, use normalized name equality.
3. If still ambiguous, use token overlap ratio with a threshold and label as low confidence.

## 6. CLI Design

Command:

- `python -m hk_ipo_info_analysis_agent report`

Arguments:

- `--lookback-days <int>` (default: 30)
- `--start-date <YYYY-MM-DD>` and `--end-date <YYYY-MM-DD>` (optional override)
- `--output <path>` (default: `reports/HK_IPO_Report_<timestamp>.pdf`)
- `--export-data` (flag; exports CSV to `reports/` alongside PDF)
- `--api-key <string>` (optional; otherwise from `FIRECRAWL_API_KEY`)
- `--no-enrichment` (flag; skip ETNet company info enrichment)

## 7. Error Handling and Resilience

- Source isolation: HKEX scrape, ETNet & Yahoo scrape, enrichment, correlation, and PDF steps run as separate stages.
- Per-record fault tolerance:
  - Enrichment failures captured per stock code.
  - Article parse failures skip a single article, not the entire run.
- Retries:
  - Network operations allow small bounded retry (e.g., 2 retries) with backoff.

## 8. Logging and Output

- Console logs:
  - Start/end of each stage.
  - Counts (candidates, articles, enrichment successes/failures).
  - Output file path.
- Optional debug export:
  - CSV files for `hkex_candidates.csv`, `etnet_articles.csv`, `correlations.csv`.

## 9. Security and Compliance

- Never print API keys to the console.
- Avoid storing scraped full-text when not necessary; store excerpt + URL for traceability.
- Respect robots and rate limits where applicable; prefer Firecrawl’s compliant mechanisms.

## 10. Testing Strategy

- Unit tests:
  - Normalization helpers (stock code, company name).
  - Correlation matching (code and name fallback).
- Contract tests (offline fixtures):
  - Stored HTML/markdown fixtures for representative HKEX and ETNet pages to ensure parsers remain stable.
- Smoke test:
  - End-to-end run in a small window producing a PDF and CSV exports.
