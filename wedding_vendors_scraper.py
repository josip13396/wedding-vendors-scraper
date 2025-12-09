import csv
import requests
from bs4 import BeautifulSoup

"""Simple demo scraper that collects wedding vendors into a CSV file.
This is a template: replace `BASE_URL` and selectors with real ones
for a specific wedding directory site.
"""

BASE_URL = "https://example-wedding-directory.com/vendors?page={page}"

def fetch_page(page: int) -> str:
    url = BASE_URL.format(page=page)
    resp = requests.get(url, timeout=10)
    resp.raise_for_status()
    return resp.text

def parse_vendors(html: str):
    soup = BeautifulSoup(html, "html.parser")
    vendors = []
    # Example structure: adapt CSS selectors to real site
    for card in soup.select(".vendor-card"):
        name = card.select_one(".vendor-name")
        category = card.select_one(".vendor-category")
        email = card.select_one("a[href^='mailto:']")

        vendors.append({
            "name": name.get_text(strip=True) if name else "",
            "category": category.get_text(strip=True) if category else "",
            "email": email.get_text(strip=True) if email else "",
        })
    return vendors

def save_to_csv(rows, filename: str = "wedding_vendors_demo.csv"):
    if not rows:
        print("No rows to save.")
        return
    fieldnames = list(rows[0].keys())
    with open(filename, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rows)
    print(f"Saved {len(rows)} vendors to {filename}")

def main():
    all_rows = []
    for page in range(1, 4):  # demo: first 3 pages
        try:
            html = fetch_page(page)
            rows = parse_vendors(html)
            print(f"Page {page}: found {len(rows)} vendors")
            all_rows.extend(rows)
        except Exception as e:
            print(f"Error on page {page}: {e}")

    save_to_csv(all_rows)

if __name__ == "__main__":
    main()
