---
name: microcenter-scraper
description: A complete web scraping tool for microcenter.com — searches for PC parts by keyword or category, extracts price/availability/specs, handles pagination, and returns structured results. Use when the user wants to find specific parts or prices on Micro Center's website.
origin: custom
---

# Micro Center Scraper

A production-ready Python scraper for microcenter.com that searches for PC parts, extracts pricing, availability, and open-box data.

## When to Activate

- User wants to search Micro Center's website for specific parts
- User needs current prices from Micro Center
- User wants to compare prices or find open-box deals programmatically
- User asks to "scrape" or "search" Micro Center for parts

---

## How to Use This Skill

When invoked, build and run a Micro Center scraper using the code templates below based on the user's specific request.

### Step 1: Determine Search Type
1. **Keyword search** — user knows what part they want (e.g., "RTX 4070 Super")
2. **Category browse** — user wants to browse all items in a category (e.g., "all GPUs under $400")
3. **Open-box hunt** — user wants open-box deals in a specific category

### Step 2: Build the Scraper

---

## Core Scraper Code

```python
#!/usr/bin/env python3
"""
Micro Center Product Scraper
Searches microcenter.com for PC parts and returns structured data.
"""

import requests
from bs4 import BeautifulSoup
import time
import json
from urllib.parse import quote_plus

HEADERS = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36",
    "Accept-Language": "en-US,en;q=0.9",
    "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
    "Referer": "https://www.microcenter.com/",
}

BASE_URL = "https://www.microcenter.com"

# Category Node IDs
CATEGORIES = {
    "gpu": "4294966937",
    "cpu": "4294966995",
    "ram": "4294966939",
    "motherboard": "4294966996",
    "storage": "4294966818",
    "psu": "4294966887",
    "case": "4294966867",
    "cooler": "4294966875",
    "monitor": "4294966760",
    "clearance": "4294967292",
}


def search_products(query: str, sort: str = "match", max_pages: int = 3) -> list[dict]:
    """
    Search Micro Center by keyword.
    
    Args:
        query: Search term (e.g., "RTX 4070 Super")
        sort: "match", "pricelow", "pricehigh", "rating"
        max_pages: Max number of result pages to scrape
    
    Returns:
        List of product dicts with name, price, url, availability, sku
    """
    results = []
    
    for page in range(max_pages):
        url = (
            f"{BASE_URL}/search/search_results.aspx"
            f"?Ntk=all&Ntt={quote_plus(query)}&sortby={sort}&rpp=96&page={page}"
        )
        
        page_results = _scrape_results_page(url)
        if not page_results:
            break
        
        results.extend(page_results)
        
        if len(page_results) < 96:  # Last page has fewer than full results
            break
        
        time.sleep(1.5)  # Polite delay between pages
    
    return results


def browse_category(category: str, sort: str = "pricelow", max_pages: int = 3,
                    max_price: int = None, open_box_only: bool = False) -> list[dict]:
    """
    Browse a Micro Center category.
    
    Args:
        category: One of the CATEGORIES keys (gpu, cpu, ram, etc.)
        sort: Sort order
        max_pages: Max result pages
        max_price: Filter to items at or below this price
        open_box_only: If True, only return open-box items
    
    Returns:
        List of product dicts
    """
    cat_id = CATEGORIES.get(category.lower())
    if not cat_id:
        raise ValueError(f"Unknown category: {category}. Options: {list(CATEGORIES.keys())}")
    
    results = []
    
    for page in range(max_pages):
        url = f"{BASE_URL}/search/search_results.aspx?N={cat_id}&sortby={sort}&rpp=96&page={page}"
        
        if open_box_only:
            url += "&Nf=condition|2"
        
        page_results = _scrape_results_page(url)
        if not page_results:
            break
        
        if max_price:
            page_results = [p for p in page_results if p.get("price_num", 9999) <= max_price]
        
        results.extend(page_results)
        
        if len(page_results) < 96:
            break
        
        time.sleep(1.5)
    
    return results


def _scrape_results_page(url: str) -> list[dict]:
    """Scrape a single search results page."""
    try:
        resp = requests.get(url, headers=HEADERS, timeout=15)
        if resp.status_code != 200:
            print(f"[MC] HTTP {resp.status_code} for {url}")
            return []
    except requests.RequestException as e:
        print(f"[MC] Request failed: {e}")
        return []
    
    soup = BeautifulSoup(resp.text, "html.parser")
    products = []
    
    # Product cards are in <li> elements with class "product_wrapper"
    for card in soup.select("li.product_wrapper"):
        product = _parse_product_card(card)
        if product:
            products.append(product)
    
    return products


def _parse_product_card(card) -> dict | None:
    """Parse a single product card from search results."""
    try:
        # Product name
        name_el = card.select_one("a.ProductTitle, h3.h3, .prd-title a")
        if not name_el:
            return None
        name = name_el.get_text(strip=True)
        
        # Product URL
        href = name_el.get("href", "")
        url = BASE_URL + href if href.startswith("/") else href
        
        # Price
        price_el = card.select_one("span.price, .price .sale-price, [itemprop='price']")
        price_text = price_el.get_text(strip=True) if price_el else "N/A"
        price_num = _parse_price(price_text)
        
        # Availability / Stock status
        stock_el = card.select_one(".stock, .availability, .instock, .outofstock")
        stock = stock_el.get_text(strip=True) if stock_el else "Unknown"
        
        # SKU / Product ID
        sku_el = card.select_one("[data-id], [id]")
        sku = ""
        if card.get("data-id"):
            sku = card["data-id"]
        
        # Condition (new vs open-box)
        condition_el = card.select_one(".condition, .open-box-badge")
        condition = condition_el.get_text(strip=True) if condition_el else "New"
        
        # Rating
        rating_el = card.select_one("[itemprop='ratingValue'], .rating-value")
        rating = rating_el.get("content", rating_el.get_text(strip=True)) if rating_el else ""
        
        return {
            "name": name,
            "url": url,
            "price": price_text,
            "price_num": price_num,
            "stock": stock,
            "condition": condition,
            "sku": sku,
            "rating": rating,
        }
    except Exception as e:
        print(f"[MC] Parse error: {e}")
        return None


def _parse_price(price_str: str) -> float:
    """Convert '$399.99' → 399.99, returns 9999 if unparseable."""
    try:
        cleaned = price_str.replace("$", "").replace(",", "").strip()
        return float(cleaned)
    except (ValueError, AttributeError):
        return 9999.0


def get_product_detail(product_url: str) -> dict:
    """
    Fetch detailed info from a specific product page.
    
    Returns:
        Dict with full specs, price, images, availability, open-box price if any
    """
    try:
        resp = requests.get(product_url, headers=HEADERS, timeout=15)
        if resp.status_code != 200:
            return {}
    except requests.RequestException:
        return {}
    
    soup = BeautifulSoup(resp.text, "html.parser")
    
    # Product name
    name = ""
    name_el = soup.select_one("h1[itemprop='name'], h1.prd-title")
    if name_el:
        name = name_el.get_text(strip=True)
    
    # Price
    price = ""
    price_el = soup.select_one("span[itemprop='price'], .price .sale-price")
    if price_el:
        price = price_el.get("content", price_el.get_text(strip=True))
    
    # Brand
    brand = ""
    brand_el = soup.select_one("[itemprop='brand'] [itemprop='name']")
    if brand_el:
        brand = brand_el.get_text(strip=True)
    
    # Model/SKU
    model = ""
    model_el = soup.select_one("#ModelNumber, .model-number")
    if model_el:
        model = model_el.get_text(strip=True)
    
    # Specs table
    specs = {}
    for row in soup.select("#product-specs tr, .spec-table tr"):
        cells = row.select("td, th")
        if len(cells) >= 2:
            key = cells[0].get_text(strip=True)
            val = cells[1].get_text(strip=True)
            specs[key] = val
    
    # Open-box price if available
    open_box_price = ""
    ob_el = soup.select_one(".open-box-price, .ob-price")
    if ob_el:
        open_box_price = ob_el.get_text(strip=True)
    
    # In-store availability text
    availability = ""
    avail_el = soup.select_one("#available, .availability-msg, .storeAvailability")
    if avail_el:
        availability = avail_el.get_text(strip=True)
    
    return {
        "name": name,
        "brand": brand,
        "model": model,
        "price": price,
        "open_box_price": open_box_price,
        "availability": availability,
        "url": product_url,
        "specs": specs,
    }


def format_results(products: list[dict], title: str = "Micro Center Search Results") -> str:
    """Format product list as readable text output."""
    if not products:
        return "No products found."
    
    lines = [f"\n{'='*60}", f"  {title}", f"  {len(products)} results found", f"{'='*60}\n"]
    
    for i, p in enumerate(products[:20], 1):  # Show max 20 results
        condition = f" [{p['condition']}]" if p.get('condition') and p['condition'] != 'New' else ""
        stock = f" | {p['stock']}" if p.get('stock') else ""
        lines.append(f"{i:2}. {p['name']}")
        lines.append(f"    Price: {p['price']}{condition}{stock}")
        lines.append(f"    URL: {p['url']}")
        lines.append("")
    
    if len(products) > 20:
        lines.append(f"... and {len(products) - 20} more results")
    
    return "\n".join(lines)
```

---

## Usage Examples

### Search for a specific GPU
```python
results = search_products("RTX 4070 Super", sort="pricelow")
print(format_results(results, "RTX 4070 Super — Micro Center"))
```

### Browse all GPUs under $400, sorted by price
```python
results = browse_category("gpu", sort="pricelow", max_price=400)
print(format_results(results, "GPUs Under $400"))
```

### Find open-box GPUs
```python
results = browse_category("gpu", open_box_only=True, sort="pricelow")
print(format_results(results, "Open Box GPUs"))
```

### Get full detail on a specific product
```python
detail = get_product_detail("https://www.microcenter.com/product/680342/intel-core-i5-14600k")
print(json.dumps(detail, indent=2))
```

### Search for a CPU
```python
results = search_products("Ryzen 7 7700X")
print(format_results(results))
```

---

## Installation

```bash
pip install requests beautifulsoup4 lxml
```

---

## Important Notes

1. **Respect the website:** Add 1-2 second delays between requests
2. **No login required** for product search and pricing
3. **In-store prices** may differ from website prices — scraper gets website prices
4. **Open-box inventory** is highly location-dependent — in-store inspection recommended
5. **Prices change frequently** — data is only valid at time of scrape
6. **Store selection:** Website defaults to showing general availability; local stock varies
