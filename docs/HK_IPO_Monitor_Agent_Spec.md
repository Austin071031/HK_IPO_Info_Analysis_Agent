# HK IPO News & Rumors Monitor AI Agent - Technical Specification

## 1. Overview
The **HK IPO News & Rumors Monitor AI Agent** is a desktop application designed to automate the discovery, analysis, and reporting of Hong Kong IPO-related news and rumors. It leverages **Firecrawl** for web scraping and searching, and **DeepSeek-Reasoner LLM** for intelligent information extraction. The final output is a comprehensive PDF report distributed via email.

## 2. User Interface (GUI)
The application will feature a user-friendly GUI (built with **Tkinter**) with the following sections:

### 2.1. Dashboard / Main Control
- **"Start Monitoring" Button**: Manually triggers the scraping and analysis process.
- **Status Log**: A scrolling text area showing current progress (e.g., "Scanning Yahoo Finance...", "Extracting data with LLM...", "Generating PDF...").
- **Progress Bar**: Visual indication of the task completion.

### 2.2. Configuration Tab
- **Target Websites**:
  - List view of current websites.
  - Add/Remove/Edit URL functionality.
  - Defaults:
    - `https://hk.finance.yahoo.com/`
    - `https://www.etnet.com.hk`
    - `https://www.21jingji.com/`
    - `https://finance.eastmoney.com/`
    - `https://finance.sina.com.cn/stock/hkstock/`
    - `http://www.aastocks.com/en/stocks/market/ipo/iponews.aspx`
    - `https://stcn.com/article/list/gmg.html`
- **Keywords**:
  - Text area to manage keywords (one per line or comma-separated).
  - Defaults: "A + H Dual Listing", "A1 Filling", "Market Rumors", etc.
- **Search Parameters**:
  - **Time Period**: Dropdown (Default: Past 1 Month).
- **API Keys**:
  - Input field for **Firecrawl API Key**.
  - Input field for **DeepSeek API Key**.
  - Keys will be saved locally for convenience.

### 2.3. Email Settings
- **Recipient Email**: Target email address for the report.
- **Email Method**: Opens default email client (Outlook) with draft and attachment.

## 3. Functional Workflows

### 3.1. Monitoring & Scraping (Firecrawl)
- **Trigger**: Manual click on "Start Monitoring".
- **Action**: 
  - Use Firecrawl to crawl/search specified websites.
  - Filter articles published within the selected time period.
  - Match content against provided keywords.

### 3.2. Information Extraction (DeepSeek-Reasoner LLM)
- **Input**: Raw text/HTML of selected news articles.
- **Action**: Pass content to DeepSeek-Reasoner to extract:
  - **Company (EN)**
  - **Company (ZH)**
  - **Current Status**
  - **Notes**
  - **Source**

### 3.3. Enrichment (Company Website & Contact Info)
- **Step A: Find Official Website** (Firecrawl Search).
- **Step B: Extract Contact Info** (Firecrawl Scrape):
  - Phone Number
  - Email Address
  - HK Address
  - Retry logic: 3 attempts, default to "N/A".

### 3.4. Reporting (PDF Generation)
- **Output**: PDF file with a table containing:
  1. Company (EN)
  2. Company (ZH)
  3. Current Status
  4. Notes
  5. Source
  6. Contact_Email_Primary
  7. Contact_Phone_Primary
  8. HK_Address
  9. Website_URL

### 3.5. Notification (Email)
- **Action**: 
  - Generate the PDF.
  - Launch the default mail client (e.g., Outlook) via Windows COM automation or system command.
  - Create a new draft email with:
    - **To**: [User Specified Recipient]
    - **Subject**: "{Date} HongKong IPO Analysis Report"
    - **Attachment**: The generated PDF file.
  - User reviews and clicks "Send".

## 4. Technical Stack
- **Language**: Python 3.x
- **GUI**: Tkinter
- **Web Scraping**: Firecrawl API (via `requests` or SDK).
- **LLM**: DeepSeek API (via `openai` library).
- **PDF**: `reportlab`.
- **Email**: `pywin32` (for Outlook automation) or `os.startfile` (fallback).
- **Packaging**: `pyinstaller`.

## 5. Data Persistence
- **Config**: `config.json` stores API keys, URLs, keywords, and last used email.
