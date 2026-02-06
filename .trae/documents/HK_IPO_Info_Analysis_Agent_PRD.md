# HK IPO Info Analysis Agent - Product Requirements Document

## 1. Product Overview

The HK IPO Info Analysis Agent is a command-line tool that automatically gathers and analyses information about Hong Kong Initial Public Offerings (IPOs). The agent scrapes official HKEX data and financial news from ETNet to generate comprehensive PDF analysis reports for investment research purposes.

**Target Users**: Investment analysts, financial advisors, and retail investors interested in Hong Kong IPO market opportunities.

**Value Proposition**: Automates the time-consuming process of manually collecting and analysing IPO information from multiple sources, providing consolidated insights in a professional PDF format.

## 2. Core Features

### 2.1 User Roles

| Role    | Access Method         | Core Permissions                                  |
| ------- | --------------------- | ------------------------------------------------- |
| Analyst | CLI command execution | Full access to all scraping and analysis features |

### 2.2 Feature Module

The HK IPO Info Analysis Agent consists of the following core modules:

1. **Data Collection Module**: Scrapes HKEX official website for IPO candidates and recently listed stocks from the past month
2. **News Aggregation Module**: Scrapes ETNet financial news platform for IPO-related news and rumours
3. **Analysis Engine**: Processes and correlates collected data using Pandas for data manipulation
4. **Report Generation Module**: Creates professional PDF reports using FPDF library
5. **CLI Interface**: Command-line interface for user interaction and parameter input

### 2.3 Page/Module Details

| Module Name       | Component      | Feature Description                                                                   |
| ----------------- | -------------- | ------------------------------------------------------------------------------------- |
| Data Collection   | HKEX Scraper   | Scrape official HKEX website for IPO candidates and listed stocks within past 30 days |
| Data Collection   | ETNet Scraper  | Scrape ETNet financial news for IPO-related articles and company information          |
| Analysis Engine   | Data Processor | Process scraped data using Pandas for cleaning, filtering, and correlation analysis   |
| Report Generation | PDF Creator    | Generate comprehensive PDF reports with tables, charts, and analysis summaries        |
| CLI Interface     | Command Parser | Parse user commands and parameters for scraping scope and output configuration        |

## 3. Core Process

### User Flow (Analyst)

1. User launches the CLI application
2. User provides Firecrawl API key (via environment variable or command parameter)
3. User specifies analysis scope (past 1 month by default)
4. System scrapes HKEX for IPO data
5. System scrapes ETNet for related news
6. System processes and correlates collected data
7. System generates PDF analysis report
8. Report saved to local file system

```mermaid
graph TD
    A[User Launch CLI] --> B[Input API Key]
    B --> C[Specify Scope]
    C --> D[Scrape HKEX Data]
    D --> E[Scrape ETNet News]
    E --> F[Process Data with Pandas]
    F --> G[Generate PDF Report]
    G --> H[Save Report Locally]
```

## 4. User Interface Design

### 4.1 Design Style

* **Interface Type**: Command-line interface with text-based output

* **Colour Scheme**: Terminal default colours with optional coloured output for status messages

* **Layout**: Progressive disclosure of information during scraping and analysis process

* **Feedback**: Real-time progress updates and status messages

### 4.2 CLI Commands

| Command                  | Parameters                   | Description                                      |
| ------------------------ | ---------------------------- | ------------------------------------------------ |
| `python main.py`         | --api-key, --scope, --output | Main command to run IPO analysis                 |
| `python scrape_etnet.py` | --stock-code                 | Scrape individual company information from ETNet |

### 4.3 Output Format

* **Console Output**: Progress indicators, error messages, and completion status

* **PDF Report**: Professional layout with tables, charts, and analysis summaries

* **File Naming**: Timestamp-based naming convention for generated reports

## 5. Technical Requirements

### 5.1 Functional Requirements

1. **Data Scraping**: Must successfully scrape HKEX official website for IPO information
2. **News Aggregation**: Must extract relevant IPO news from ETNet platform
3. **Data Processing**: Must clean and correlate data using Pandas library
4. **Report Generation**: Must create professional PDF reports with comprehensive analysis
5. **Error Handling**: Must gracefully handle network failures and scraping errors
6. **CLI Interface**: Must provide intuitive command-line interface

### 5.2 Non-Functional Requirements

1. **Performance**: Complete analysis within 5 minutes for standard scope
2. **Reliability**: 95% success rate for data scraping operations
3. **Scalability**: Handle up to 100 IPO candidates in single analysis
4. **Security**: Secure handling of API keys and sensitive data
5. **Maintainability**: Modular code structure for easy updates and maintenance

## 6. Data Flow

```mermaid
graph LR
    A[HKEX Website] -->|Scraping| B[Raw IPO Data]
    C[ETNet Website] -->|Scraping| D[Raw News Data]
    B --> E[Pandas Processing]
    D --> E
    E --> F[Correlated Dataset]
    F --> G[PDF Report Generator]
    G --> H[Local PDF File]
```

## 7. Assumptions and Open Questions

### 7.1 Key Assumptions

1. **Firecrawl API**: User provides valid Firecrawl API key for web scraping
2. **ETNet Module**: 'scrape\_etnet' module is implemented for ETNet-specific scraping
3. **Website Structure**: HKEX and ETNet website structures remain stable
4. **Data Availability**: Relevant IPO information is publicly accessible
5. **Output Location**: Generated PDF reports are saved to local file system
6. **Time Scope**: Default analysis scope is past 1 month of IPO activity

### 7.2 Open Questions for Confirmation

1. **Report Format**: What specific sections should the PDF report contain?
2. **Data Frequency**: Should the tool support real-time updates or periodic batch processing?
3. **Historical Data**: Should the tool maintain historical IPO data for trend analysis?
4. **Filtering Options**: What criteria should be available for filtering IPO candidates?
5. **Notification System**: Should users be notified when new reports are generated?
6. **Data Export**: Should data be exportable in formats other than PDF (CSV, Excel)?
7. **Multi-language Support**: Should the interface support Chinese language for Hong Kong users?
8. **Proxy Support**: Should the tool support proxy configuration for network restrictions?

## 8. Success Metrics

* **User Adoption**: Number of analysts using the tool regularly

* **Report Quality**: User satisfaction with analysis completeness and accuracy

* **Performance**: Average time to generate comprehensive IPO analysis report

* **Reliability**: Percentage of successful data scraping operations

* **Data Coverage**: Percentage of relevant IPOs captured in analysis reports

