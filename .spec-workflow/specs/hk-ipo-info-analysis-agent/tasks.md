# HK IPO Info Analysis Agent — Tasks

Status markers:

- `[ ]` pending
- `[-]` in progress
- `[x]` complete

## Task List

### 1) Project skeleton and CLI

- [ ] **T1: Create Python package skeleton and CLI entrypoint**
  - _Requirements: R-CLI-1, R-CLI-2, R-CLI-3, R-CLI-4
  - _Files:
    - `hk_ipo_info_analysis_agent/__init__.py`
    - `hk_ipo_info_analysis_agent/__main__.py`
    - `hk_ipo_info_analysis_agent/cli.py`
  - _Prompt:
    - Implement the task for spec hk-ipo-info-analysis-agent, first run spec-workflow-guide to get the workflow guide then implement the task:
    - Role: Python CLI developer
    - Task: Add a minimal, stable CLI command `report` that accepts lookback and output options and orchestrates the pipeline (stubbed dependencies allowed initially, but CLI parsing and configuration flow must be real).
    - Restrictions: Do not add web UI. Do not print secrets. Do not add comments unless already present in repo conventions.
    - _Leverage: Use existing `requirements.txt` dependencies; keep entrypoint runnable on Windows.
    - _Requirements: Ensure the CLI supports reading `FIRECRAWL_API_KEY` from environment and supports `--api-key` override.
    - Success: `python -m hk_ipo_info_analysis_agent report --lookback-days 30 --output reports/test.pdf` reaches pipeline entry with clear stage logs.
    - Workflow: Mark this task `[-]` before coding, log-implementation after completion, then mark `[x]`.

### 2) Configuration and utilities

- [ ] **T2: Add configuration loading and shared utilities**
  - _Requirements: R-CLI-4, NFR-3, NFR-5
  - _Files:
    - `hk_ipo_info_analysis_agent/config.py`
    - `hk_ipo_info_analysis_agent/utils/time.py`
    - `hk_ipo_info_analysis_agent/utils/text.py`
  - _Prompt:
    - Implement the task for spec hk-ipo-info-analysis-agent, first run spec-workflow-guide to get the workflow guide then implement the task:
    - Role: Python backend developer
    - Task: Implement configuration object (lookback window/date range, output path, export flags, enrichment toggle, firecrawl key) and add normalization helpers for stock codes and company names.
    - Restrictions: Do not log API keys. Avoid introducing new third-party dependencies.
    - _Leverage: Follow patterns in existing files in the repo; prefer standard library + pandas where needed.
    - _Requirements: Ensure helper functions are unit-testable.
    - Success: CLI creates a config instance and utilities cover required normalization behavior.
    - Workflow: Mark this task `[-]` before coding, log-implementation after completion, then mark `[x]`.

### 3) HKEX scraper

- [ ] **T3: Implement HKEX scraping module**
  - _Requirements: R-HKEX-1, R-HKEX-2, R-HKEX-3, R-HKEX-4, NFR-2
  - _Files:
    - `hk_ipo_info_analysis_agent/scrapers/hkex.py`
    - `hk_ipo_info_analysis_agent/models.py`
  - _Prompt:
    - Implement the task for spec hk-ipo-info-analysis-agent, first run spec-workflow-guide to get the workflow guide then implement the task:
    - Role: Web scraping engineer
    - Task: Use Firecrawl to fetch and parse HKEX pages for newly listed securities and new listing information, including listing date, current status, origin, sector. Emit normalized candidate records with provenance and retrieval timestamp.
    - Restrictions: Do not hardcode brittle selectors without fallback; store source URLs for every record.
    - _Leverage: Use `firecrawl-py` library already in requirements; structure scrapers so they can be unit-tested with fixtures.
    - _Requirements: Implement date handling: when explicit dates are absent, set `event_date=None` and record `retrieved_at`.
    - Success: Running the scraper returns a dataframe/list of candidate records for a known sample run without crashing.
    - Workflow: Mark this task `[-]` before coding, log-implementation after completion, then mark `[x]`.

### 4) ETNet & Yahoo Finance news scraper

- [ ] **T4: Implement ETNet & Yahoo Finance news scraping module**
  - _Requirements: R-ETNET & YAHOO-1, R-ETNET & YAHOO-2, R-ETNET & YAHOO-3, NFR-2
  - _Files:
    - `hk_ipo_info_analysis_agent/scrapers/etnet_news.py`
    - `hk_ipo_info_analysis_agent/models.py`
  - _Prompt:
    - Implement the task for spec hk-ipo-info-analysis-agent, first run spec-workflow-guide to get the workflow guide then implement the task:
    - Role: Web scraping engineer
    - Task: Collect ETNet & Yahoo Finance IPO-related articles within the time window, extract date/time (if present), url, and attempt to extract mentioned stock codes/company names, current status, listing date, origin, sector.
    - Restrictions: Keep extraction best-effort; failures on single pages must not fail the run.
    - _Leverage: Firecrawl for article extraction; shared normalization utilities.
    - _Requirements: Include provenance (`source_label`, `source_url`) for each article.
    - Success: ETNet & Yahoo Finance scraper returns a dataset of articles with stable fields even when some metadata is missing.
    - Workflow: Mark this task `[-]` before coding, log-implementation after completion, then mark `[x]`.

### 5) Company enrichment

- [ ] **T5: Integrate ETNet company info enrichment**
  - _Requirements: R-ENRICH-1, R-ENRICH-2, R-ENRICH-3, NFR-2
  - _Files:
    - `hk_ipo_info_analysis_agent/enrichment/etnet_company.py`
    - `scrape_etnet.py` (reuse; do not redesign tool unless needed)
  - _Prompt:
    - Implement the task for spec hk-ipo-info-analysis-agent, first run spec-workflow-guide to get the workflow guide then implement the task:
    - Role: Python integration engineer
    - Task: Add enrichment step that, for each candidate with a stock code, fetches contact fields from ETNet and attaches them to candidate records, including current status, listing date, origin, sector. then, for the candiate still lacks of contact phonr/email, use the official website obtained from ETNet to fetch the contact information. 
    - Restrictions: Do not make enrichment a hard dependency for report generation; capture per-code failures; Fetch from the official website of company only if the contact information is not available in ETNet.
    - _Leverage: Reuse `get_etnet_company_info` in `scrape_etnet.py` as the default implementation.
    - _Requirements: Ensure enrichment can be disabled via `--no-enrichment`.
    - Success: Pipeline runs with enrichment enabled/disabled and produces consistent outputs.
    - Workflow: Mark this task `[-]` before coding, log-implementation after completion, then mark `[x]`.

### 6) Correlation engine

- [ ] **T6: Implement correlation logic between candidates and articles**
  - _Requirements: R-CORR-1, R-CORR-2, R-CORR-3
  - _Files:
    - `hk_ipo_info_analysis_agent/processing/correlation.py`
    - `hk_ipo_info_analysis_agent/utils/text.py`
  - _Prompt:
    - Implement the task for spec hk-ipo-info-analysis-agent, first run spec-workflow-guide to get the workflow guide then implement the task:
    - Role: Data engineer
    - Task: Implement correlation based on stock code match first, then normalized name fallback with a confidence label.
    - Restrictions: Keep logic deterministic and explainable; avoid opaque ML dependencies.
    - _Leverage: Pandas for joining/grouping; utilities for normalization.
    - _Requirements: Produce (1) HKEX table, (2) ETNet & Yahoo Finance table, and (3) a joined mapping dataset.
    - Success: Correlation outputs stable schemas and reasonable match counts on sample runs.
    - Workflow: Mark this task `[-]` before coding, log-implementation after completion, then mark `[x]`.

### 7) PDF report generation

- [ ] **T7: Implement PDF report builder**
  - _Requirements: R-PDF-1, R-PDF-2, R-PDF-3, NFR-5
  - _Files:
    - `hk_ipo_info_analysis_agent/reporting/pdf_report.py`
  - _Prompt:
    - Implement the task for spec hk-ipo-info-analysis-agent, first run spec-workflow-guide to get the workflow guide then implement the task:
    - Role: Python reporting engineer
    - Task: Generate a PDF with run metadata, summary counts, and paginated tables (HKEX candidates and ETNet & Yahoo Finance candidates). Include source URLs in the tables.
    - Restrictions: No external PDF libraries beyond those already in requirements unless absolutely necessary; avoid embedding secrets.
    - _Leverage: Use `fpdf` from requirements; keep layout predictable on A4.
    - _Requirements: Ensure tables paginate with repeating headers.
    - Success: PDF renders without exceptions, is readable, and includes both primary tables plus metadata.
    - Workflow: Mark this task `[-]` before coding, log-implementation after completion, then mark `[x]`.

### 8) Pipeline orchestration and exports

- [ ] **T8: Wire full pipeline and optional data exports**
  - _Requirements: R-CLI-5, NFR-1, NFR-2, Observability
  - _Files:
    - `hk_ipo_info_analysis_agent/pipeline.py`
    - `hk_ipo_info_analysis_agent/cli.py`
  - _Prompt:
    - Implement the task for spec hk-ipo-info-analysis-agent, first run spec-workflow-guide to get the workflow guide then implement the task:
    - Role: Python application engineer
    - Task: Orchestrate scraping → processing → enrichment → correlation → reporting. Add `--export-data` to write CSV outputs alongside the PDF.
    - Restrictions: Keep runtime bounded; handle partial failures gracefully.
    - _Leverage: Pandas for export; existing logging approach.
    - _Requirements: Print final run summary (counts + output paths).
    - Success: One command generates PDF + CSV exports and finishes cleanly even with partial scrape/enrichment failures.
    - Workflow: Mark this task `[-]` before coding, log-implementation after completion, then mark `[x]`.

### 9) Tests and fixtures

- [ ] **T9: Add unit tests and parsing fixtures**
  - _Requirements: Maintainability, NFR-2
  - _Files:
    - `tests/test_normalization.py`
    - `tests/test_correlation.py`
    - `tests/fixtures/` (sample HTML/markdown)
  - _Prompt:
    - Implement the task for spec hk-ipo-info-analysis-agent, first run spec-workflow-guide to get the workflow guide then implement the task:
    - Role: Python test engineer
    - Task: Add tests for normalization and correlation logic; add offline fixtures for representative pages to validate parsers without hitting live sites.
    - Restrictions: Use the project’s existing test framework (introduce one only if the repo has none, and keep it minimal).
    - _Leverage: Utilities and processing modules created in earlier tasks.
    - _Requirements: Ensure tests run on Windows.
    - Success: Tests run green and cover critical transformations.
    - Workflow: Mark this task `[-]` before coding, log-implementation after completion, then mark `[x]`.

### 10) Documentation

- [ ] **T10: Add usage documentation and examples**
  - _Requirements: R-CLI-1, Observability
  - _Files:
    - `README.md`
  - _Prompt:
    - Implement the task for spec hk-ipo-info-analysis-agent, first run spec-workflow-guide to get the workflow guide then implement the task:
    - Role: Developer experience engineer
    - Task: Document installation, configuration (API key), CLI usage examples, and expected outputs (PDF + optional CSV).
    - Restrictions: Do not include any real API keys or secrets.
    - _Leverage: Existing PRD for feature descriptions.
    - _Requirements: Include troubleshooting section for common scraping failures.
    - Success: A new user can follow README to run the report end-to-end.
    - Workflow: Mark this task `[-]` before coding, log-implementation after completion, then mark `[x]`.
