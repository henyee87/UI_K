#!/usr/bin/env python3
"""Common web scraping patterns for accounting firm use cases."""

import asyncio
import json
import sys

async def scrape_bnm_rates(date=None):
    """Scrape BNM exchange rates (for tax/audit purposes)."""
    try:
        from playwright.async_api import async_playwright
        from bs4 import BeautifulSoup
    except ImportError:
        print("ERROR: Install dependencies: pip install playwright beautifulsoup4")
        print("Then run: playwright install chromium")
        sys.exit(1)

    url = "https://www.bnm.gov.my/currency-converter"
    
    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=True)
        page = await browser.new_page()
        
        try:
            await page.goto(url, wait_until="networkidle", timeout=30000)
            html = await page.content()
            
            soup = BeautifulSoup(html, 'html.parser')
            tables = soup.find_all('table')
            
            rates = []
            for table in tables:
                for tr in table.find_all('tr'):
                    cells = [td.get_text(strip=True) for td in tr.find_all('td')]
                    if len(cells) >= 2:
                        rates.append({"currency": cells[0], "rate": cells[1]})
            
            print(json.dumps(rates, indent=2))
            return rates
        except Exception as e:
            print(f"Error scraping BNM rates: {e}")
            return []
        finally:
            await browser.close()

async def scrape_ssm_search(company_name):
    """Search SSM for company information."""
    try:
        from playwright.async_api import async_playwright
    except ImportError:
        print("ERROR: Install playwright: pip install playwright && playwright install chromium")
        sys.exit(1)

    url = "https://www.ssm.com.my"
    
    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=True)
        page = await browser.new_page()
        
        try:
            await page.goto(url, wait_until="networkidle", timeout=30000)
            title = await page.title()
            text = await page.inner_text("body")
            
            result = {
                "url": url,
                "title": title,
                "content_preview": text[:2000],
                "note": "SSM portal requires login for detailed company searches"
            }
            print(json.dumps(result, indent=2))
            return result
        except Exception as e:
            print(f"Error: {e}")
            return {"error": str(e)}
        finally:
            await browser.close()

async def take_screenshot(url, output_path="screenshot.png", full_page=True):
    """Take a screenshot of a web page."""
    try:
        from playwright.async_api import async_playwright
    except ImportError:
        print("ERROR: Install playwright: pip install playwright && playwright install chromium")
        sys.exit(1)

    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=True)
        page = await browser.new_page(viewport={"width": 1920, "height": 1080})
        
        try:
            await page.goto(url, wait_until="networkidle", timeout=30000)
            await page.screenshot(path=output_path, full_page=full_page)
            print(f"Screenshot saved to: {output_path}")
            return output_path
        except Exception as e:
            print(f"Error: {e}")
            return None
        finally:
            await browser.close()

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python scrapers.py <action> [args...]")
        print("Actions: bnm-rates, ssm-search <company>, screenshot <url> [output]")
        sys.exit(1)

    action = sys.argv[1]
    
    if action == "bnm-rates":
        asyncio.run(scrape_bnm_rates())
    elif action == "ssm-search" and len(sys.argv) > 2:
        asyncio.run(scrape_ssm_search(sys.argv[2]))
    elif action == "screenshot" and len(sys.argv) > 2:
        output = sys.argv[3] if len(sys.argv) > 3 else "screenshot.png"
        asyncio.run(take_screenshot(sys.argv[2], output))
    else:
        print(f"Unknown action or missing args: {action}")
