import requests
from bs4 import BeautifulSoup
from mcp.server.fastmcp import FastMCP

# Initialize FastMCP server
mcp = FastMCP("etnet-scraper")

@mcp.tool()
def get_etnet_company_info(stock_code: str) -> dict:
    """
    Scrapes company information (Address, Phone, Website) from Etnet for a given stock code.
    
    Args:
        stock_code (str): The stock code to scrape (e.g., "2714").
        
    Returns:
        dict: A dictionary containing 'address', 'phone', and 'website'.
              Returns error message in dict if scraping fails.
    """
    # Construct the URL with the provided stock code
    url = f'https://www.etnet.com.hk/www/tc/stocks/realtime/quote_ci_brief.php?code={stock_code}'
    headers = {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'
    }

    try:
        response = requests.get(url, headers=headers)
        response.raise_for_status()
        # etnet is usually utf-8 but sometimes big5 for HK sites. 
        # Let's check encoding or assume utf-8 which is standard now.
        response.encoding = 'utf-8' 

        soup = BeautifulSoup(response.text, 'html.parser')

        def get_value_by_label(soup, label):
            # Search for td containing the label
            # We look for exact match or contains
            tds = soup.find_all('td')
            for i, td in enumerate(tds):
                text = td.get_text(strip=True)
                if label in text and len(text) < 20: # Ensure it's the label, not a long paragraph containing it
                    # Return the next td text
                    if i + 1 < len(tds):
                        return tds[i+1].get_text(strip=True)
            return "Not found"

        address = get_value_by_label(soup, '公司地址')
        phone = get_value_by_label(soup, '電話號碼')
        website = get_value_by_label(soup, '集團網址')
        email = get_value_by_label(soup, '電郵地址')

        return {
            "stock_code": stock_code,
            "address": address,
            "phone": phone,
            "website": website,
            "email": email
        }

    except Exception as e:
        return {"error": str(e)}

if __name__ == "__main__":
    # Run the MCP server
    mcp.run()
