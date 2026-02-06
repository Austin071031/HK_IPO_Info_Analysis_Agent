# HK IPO Info Analysis Agent — Requirements

## 1. Purpose

Provide a command-line tool that collects Hong Kong IPO-related information from official HKEX sources and ETNet & Yahoo Finance, correlates it, and generates a professional PDF report for research.

## 2. Goals

- Collect a list of newly listed securities and IPO/applicant/new-listing information relevant to the past 30 days (default).
- Collect IPO-related news and rumours from ETNet & Yahoo Finance for the same time window (default).
- Enrich candidates with company contact information from ETNet when a stock code exists.
- Enrich candidates with company contact information from official company website obtained from ETNet only if the contact information is missing from ETNet.
- Produce a single local PDF report that consolidates findings into tables and concise summaries.
- Provide a simple CLI that supports reproducible runs and configurable output path.

## 3. Non-Goals

- Building a web UI.
- Real-time streaming alerts/notifications.
- Long-term historical database and trend analytics (beyond optional local caching for a single run).
- Trading recommendations or investment advice.

## 4. Users and Use Cases

### 4.1 Primary User

- Analyst: runs the CLI to generate a report for a recent time window.

### 4.2 Key Use Cases

- Generate a report for the default past 30 days.
- Generate a report for a custom date range (start/end) or lookback days.
- Export intermediate datasets (optional) for validation and debugging.

## 5. Definitions

- Candidate: a company potentially relevant to IPO/new listing activity (applicant, prospectus, allotment result, newly listed security).
- Time window: date range used to filter HKEX and ETNet data. Default: past 30 days from run time in Hong Kong time (Asia/Hong_Kong).
- HKEX sources:
  - Newly listed securities pages.
  - New listings / announcement, prospectus, and allotment result pages.

## 6. Functional Requirements (EARS)

### 6.1 CLI

- **R-CLI-1 (Ubiquitous)**: The system shall provide a CLI entrypoint to generate a report.
- **R-CLI-2 (Ubiquitous)**: The CLI shall accept a lookback window in days, defaulting to 30.
- **R-CLI-3 (Option)**: Where the user provides an output path, the system shall write the PDF there; otherwise it shall write to a default `reports/` directory with a timestamped filename.
- **R-CLI-4 (Option)**: Where the user provides a Firecrawl API key argument, the system shall use it for the run; otherwise it shall read it from environment variable `FIRECRAWL_API_KEY`.
- **R-CLI-5 (Option)**: Where the user requests intermediate data export, the system shall export datasets as CSV (and optionally XLSX if available).

### 6.2 HKEX Scraping

- **R-HKEX-1 (Ubiquitous)**: The system shall retrieve newly listed securities relevant to the selected time window.
- **R-HKEX-2 (Ubiquitous)**: The system shall retrieve new listing information (e.g., announcements/prospectuses/allotment results) and identify stock codes and stock names when available, along with listing date, current status, origin, sector.
- **R-HKEX-3 (Ubiquitous)**: The system shall normalize stock codes to HKEX conventions (e.g., numeric codes, zero-padding as needed).
- **R-HKEX-4 (Event-driven)**: When the HKEX source does not provide explicit dates, the system shall record the retrieval timestamp and include provenance (URL + section).

### 6.3 ETNet & Yahoo Finance Scraping (News & Rumours)

- **R-ETNET & YAHOO-1 (Ubiquitous)**: The system shall retrieve IPO-related news and rumours from ETNet & Yahoo Finance relevant to the selected time window, along with listing date, current status, origin, sector.
- **R-ETNET & YAHOO-2 (Ubiquitous)**: The system shall extract at minimum: company name, stock code, listing date, current status, origin, sector, publication date/time (if available), source URL.
- **R-ETNET & YAHOO-3 (Ubiquitous)**: The system shall attempt to detect and extract mentioned company names, stock codes, listing date, current status, origin, sector from ETNet & Yahoo Finance articles when present.

### 6.4 Company Enrichment (ETNet Company Info & Official Company Website)

- **R-ENRICH-1 (Event-driven)**: When a candidate stock code is available, the system shall query ETNet company information and collect address, phone, website, and email where available.
- **R-ENRICH-2 (Ubiquitous)**: The system shall store enrichment failures per stock code without failing the full run.
- **R-ENRICH-3 (Event-driven)**: When a candidate stock code is available but no contact information is found in ETNet, the system shall query the official company website (obtained from ETNet) for contact details.
- **R-ENRICH-4 (Ubiquitous)**: The system shall store official company website contact information in the dataset.

### 6.5 Data Correlation

- **R-CORR-1 (Ubiquitous)**: The system shall correlate HKEX candidates and ETNet articles using stock code matching when available.
- **R-CORR-2 (Fallback)**: Where stock code matching is unavailable, the system shall correlate using normalized company name matching (case/whitespace/punctuation insensitive), with a confidence indicator.
- **R-CORR-3 (Ubiquitous)**: The system shall output two primary tables: (1) HKEX candidate list and (2) ETNet & Yahoo Finance news list, plus an optional joined view.

### 6.6 PDF Report

- **R-PDF-1 (Ubiquitous)**: The system shall generate a PDF report containing: run metadata (timestamp, time window), HKEX candidate table, ETNet & Yahoo Finance news table, and correlation summary.
- **R-PDF-2 (Ubiquitous)**: The report shall include provenance for each record (source + URL).
- **R-PDF-3 (Option)**: Where table rows exceed a single page, the system shall paginate tables with repeating headers.

## 7. Non-Functional Requirements

- **NFR-1 Performance**: Default run should complete within 5 minutes on a typical broadband connection for a 30-day window.
- **NFR-2 Reliability**: The system should degrade gracefully when one source is partially unavailable (produce report with available data).
- **NFR-3 Security**: The system shall not print API keys in logs or embed them in reports.
- **NFR-4 Maintainability**: Scrapers shall be modular and separable by source, with shared normalization and parsing utilities.
- **NFR-5 Reproducibility**: The report shall record configuration used (window, run time, key options) inside the PDF.

## 8. Observability

- The system shall emit structured console logs (info/warn/error) with clear stage boundaries (HKEX scrape, ETNet & Yahoo Finance scrape, enrichment, correlation, PDF).
- The system shall provide a final summary of counts (candidates, articles, correlated matches, enrichment successes/failures).

## 9. Assumptions

- A Firecrawl API key is available for scraping pages that require rendering or robust extraction.
- ETNet company information can be retrieved via a deterministic URL given a stock code.
- Website structures can change; the design must be resilient and include basic selectors/provenance.

## 10. Acceptance Criteria

- Running the CLI with default options generates a PDF in `reports/` containing both primary tables and run metadata.
- A run completes successfully even if ETNet enrichment fails for some stock codes.
- Output tables include source URLs for traceability.
