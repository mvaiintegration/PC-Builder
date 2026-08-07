"""
Micro Center Product Scraper
Core module for searching and parsing microcenter.com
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


def search(query: str, sort: str = "match", max_pages: int = 3) -> list[dict]:
    results = []
    for page in range(max_pages):
        url = (
            f"{BASE_URL}/search/search_results.aspx"
            f"?Ntk=all&Ntt={quote_plus(query)}&sortby={sort}&rpp=96&page={page}"
        )
        page_results = _scrape_page(url)
        if not page_results:
            break
        results.extend(page_results)
        if len(page_results) < 96:
            break
        time.sleep(1.5)
    return results


def browse(category: str, sort: str = "pricelow", max_pages: int = 3,
           max_price: float = None, open_box_only: bool = False) -> list[dict]:
    cat_id = CATEGORIES.get(category.lower())
    if not cat_id:
        raise ValueError(f"Unknown category '{category}'. Options: {list(CATEGORIES.keys())}")

    results = []
    for page in range(max_pages):
        url = f"{BASE_URL}/search/search_results.aspx?N={cat_id}&sortby={sort}&rpp=96&page={page}"
        if open_box_only:
            url += "&Nf=condition|2"

        page_results = _scrape_page(url)
        if not page_results:
            break
        if max_price:
            page_results = [p for p in page_results if p.get("price_num", 9999) <= max_price]
        results.extend(page_results)
        if len(page_results) < 96:
            break
        time.sleep(1.5)
    return results


def get_detail(url: str) -> dict:
    try:
        resp = requests.get(url, headers=HEADERS, timeout=15)
        if resp.status_code != 200:
            return {}
    except requests.RequestException:
        return {}

    soup = BeautifulSoup(resp.text, "html.parser")
    result = {"url": url}

    name_el = soup.select_one("h1[itemprop='name'], h1.prd-title")
    result["name"] = name_el.get_text(strip=True) if name_el else ""

    price_el = soup.select_one("span[itemprop='price'], .price .sale-price")
    result["price"] = price_el.get("content", price_el.get_text(strip=True)) if price_el else ""

    brand_el = soup.select_one("[itemprop='brand'] [itemprop='name']")
    result["brand"] = brand_el.get_text(strip=True) if brand_el else ""

    model_el = soup.select_one("#ModelNumber, .model-number")
    result["model"] = model_el.get_text(strip=True) if model_el else ""

    specs = {}
    for row in soup.select("#product-specs tr"):
        cells = row.select("td, th")
        if len(cells) >= 2:
            specs[cells[0].get_text(strip=True)] = cells[1].get_text(strip=True)
    result["specs"] = specs

    ob_el = soup.select_one(".open-box-price, .ob-price")
    result["open_box_price"] = ob_el.get_text(strip=True) if ob_el else ""

    avail_el = soup.select_one("#available, .availability-msg")
    result["availability"] = avail_el.get_text(strip=True) if avail_el else ""

    return result


def _scrape_page(url: str) -> list[dict]:
    try:
        resp = requests.get(url, headers=HEADERS, timeout=15)
        if resp.status_code != 200:
            print(f"[MC] HTTP {resp.status_code}")
            return []
    except requests.RequestException as e:
        print(f"[MC] Request failed: {e}")
        return []

    soup = BeautifulSoup(resp.text, "html.parser")
    return [p for card in soup.select("li.product_wrapper") if (p := _parse_card(card))]


def _parse_card(card) -> dict | None:
    try:
        name_el = card.select_one("a.ProductTitle, h3.h3, .prd-title a")
        if not name_el:
            return None

        name = name_el.get_text(strip=True)
        href = name_el.get("href", "")
        url = BASE_URL + href if href.startswith("/") else href

        price_el = card.select_one("span.price, .price .sale-price, [itemprop='price']")
        price_text = price_el.get_text(strip=True) if price_el else "N/A"

        try:
            price_num = float(price_text.replace("$", "").replace(",", "").strip())
        except (ValueError, AttributeError):
            price_num = 9999.0

        stock_el = card.select_one(".stock, .availability, .instock, .outofstock")
        stock = stock_el.get_text(strip=True) if stock_el else ""

        condition_el = card.select_one(".condition, .open-box-badge")
        condition = condition_el.get_text(strip=True) if condition_el else "New"

        return {
            "name": name,
            "url": url,
            "price": price_text,
            "price_num": price_num,
            "stock": stock,
            "condition": condition,
        }
    except Exception:
        return None


def format_results(products: list[dict], title: str = "Micro Center Results") -> str:
    if not products:
        return "No products found."

    lines = [
        f"\n{'='*65}",
        f"  {title}",
        f"  {len(products)} results",
        f"{'='*65}\n",
    ]

    for i, p in enumerate(products[:25], 1):
        cond = f" [{p['condition']}]" if p.get("condition") and p["condition"] != "New" else ""
        lines.append(f"{i:2}. {p['name']}{cond}")
        lines.append(f"    {p['price']}  |  {p.get('stock', '')}")
        lines.append(f"    {p['url']}")
        lines.append("")

    if len(products) > 25:
        lines.append(f"... +{len(products) - 25} more")

    return "\n".join(lines)
