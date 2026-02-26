# HK IPO News & Rumors Monitor AI Agent

A desktop application powered by AI to monitor, analyze, and enrich information about companies planning or rumored to list on the Hong Kong Stock Exchange (HK IPO).

## Features

-   **Automated Monitoring**: Scrapes multiple financial news websites for HK IPO-related news and rumors.
-   **AI Analysis**: Uses DeepSeek AI to analyze news content, identifying company names and relevant details.
-   **Data Enrichment**: Automatically gathers additional contact information for identified companies.
-   **Reporting**: Generates comprehensive Markdown reports with collected insights.
-   **User-Friendly GUI**: Built with Tkinter, providing a step-by-step dashboard for managing the workflow and a configuration panel for settings.

## Prerequisites

-   Python 3.8+
-   **Firecrawl API Key**: For web scraping.
-   **DeepSeek API Key**: For AI analysis.

## Installation

1.  **Clone the repository**:
    ```bash
    git clone <repository-url>
    cd HK_IPO_Info_Analysis_Agent
    ```

2.  **Install dependencies**:
    ```bash
    pip install -r requirements.txt
    ```

## Usage

1.  **Run the application**:
    ```bash
    python run.py
    ```

2.  **Configuration**:
    -   Go to the **Configuration** tab.
    -   Enter your **Firecrawl API Key** and **DeepSeek API Key**.
    -   (Optional) Customize target websites, search keywords, and other settings.
    -   Click **Save Configuration**.

3.  **Start Monitoring**:
    -   Go to the **Dashboard** tab.
    -   The process is divided into three steps:
        1.  **Step 1: Scrape**: Scans websites for news.
        2.  **Step 2: Analyze**: Processes news items to extract company info.
        3.  **Step 3: Enrich & Report**: Gathers extra details and generates the report.
    -   Click the **Start** button to proceed through each step.

## Project Structure

-   `run.py`: Entry point of the application.
-   `src/`: Source code directory.
    -   `main.py`: Main GUI application logic.
    -   `scraper.py`: Handles web scraping using Firecrawl.
    -   `analyzer.py`: AI analysis using DeepSeek.
    -   `enricher.py`: Enriches company data.
    -   `reporter.py`: Generates reports.
    -   `config.py`: Configuration management.
-   `config.json`: Stores user configurations (API keys, keywords, etc.).
-   `output/`: Generated reports are saved here.
-   `docs/`: Documentation files.

## License

[License Name]
