# Wedding Vendors Scraper (Demo)

This is a simple **Python + BeautifulSoup** demo project that shows how to scrape
a wedding vendor directory and export the data into a CSV file.

## What it does

- Fetches multiple pages from a (placeholder) wedding directory
- Extracts:
  - Vendor name
  - Category / field
  - Email (if available)
- Saves everything into `wedding_vendors_demo.csv`

## How to use

1. Create and activate a virtual environment (optional but recommended).
2. Install dependencies:

   ```bash
   pip install requests beautifulsoup4
   ```

3. Edit `BASE_URL` and CSS selectors in `wedding_vendors_scraper.py` to match a real site.
4. Run the script:

   ```bash
   python wedding_vendors_scraper.py
   ```

5. Open `wedding_vendors_demo.csv` in Excel / Google Sheets.
