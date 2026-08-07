---
name: microcenter-website
description: How to navigate microcenter.com — URL structure, search parameters, category filters, product pages, store stock checking, and how to build targeted search URLs for PC parts. Essential for scraping or searching Micro Center programmatically.
origin: custom
---

# Micro Center — Website Navigation Guide

Technical knowledge of microcenter.com's structure for both manual navigation and programmatic searching.

## When to Activate

- User wants to search microcenter.com for specific parts
- Need to build a Micro Center search URL programmatically
- Scraping or parsing Micro Center product data
- User wants to check in-store availability at their local store
- Need to understand how Micro Center's filters work

---

## Site Structure

```
microcenter.com/
├── /search/search_results.aspx  ← Main search/category page
├── /product/[id]/[slug]         ← Individual product page
├── /site/categories/            ← Browse by category
├── /deals                       ← Current deals/sales
├── /site/weekly-ad              ← Weekly circular ad
└── /account/                    ← User account
```

---

## Search URL Structure

### Basic Search
```
https://www.microcenter.com/search/search_results.aspx?Ntk=all&Ntt=RTX+4070
```

Parameters:
| Parameter | Purpose | Values |
|---|---|---|
| `Ntk` | Search field | `all` (all fields), `product` (product name) |
| `Ntt` | Search query | URL-encoded search string |
| `N` | Category node | Category ID number |
| `sortby` | Sort order | `match`, `pricelow`, `pricehigh`, `rating` |
| `rpp` | Results per page | `36`, `96` (max useful) |
| `page` | Page number | `0`, `1`, `2`... |
| `Nf` | Price filter | `price|[min]+[max]` |

### Search URL Examples

**Search for RTX 4070:**
```
https://www.microcenter.com/search/search_results.aspx?Ntk=all&Ntt=RTX+4070&sortby=match&rpp=96
```

**Search sorted by lowest price:**
```
https://www.microcenter.com/search/search_results.aspx?Ntk=all&Ntt=RTX+4070&sortby=pricelow&rpp=96
```

**Filter by price range ($200-$500):**
```
https://www.microcenter.com/search/search_results.aspx?Ntk=all&Ntt=GPU&Nf=price|200+500
```

---

## Category Node IDs (N parameter)

Use these to browse specific categories directly:

| Category | N Value |
|---|---|
| CPUs / Processors | `4294966995` |
| Video Cards / GPUs | `4294966937` |
| Memory / RAM | `4294966939` |
| Motherboards | `4294966996` |
| Hard Drives / SSDs | `4294966818` |
| Power Supplies | `4294966887` |
| Computer Cases | `4294966867` |
| CPU Coolers | `4294966875` |
| Monitors | `4294966760` |
| Clearance | `4294967292` |
| Open Box | Add `&Nf=condition|2` |

### Category URL Examples

**Browse all GPUs, sorted by price (low to high):**
```
https://www.microcenter.com/search/search_results.aspx?N=4294966937&sortby=pricelow&rpp=96
```

**Browse all CPUs:**
```
https://www.microcenter.com/search/search_results.aspx?N=4294966995&sortby=pricelow&rpp=96
```

---

## Store Selection

To check availability at a specific store, the site uses store IDs:

| Store City | Store ID |
|---|---|
| Cambridge, MA | 025 |
| Paterson, NJ | 029 |
| Westbury, NY | 055 |
| Westmont, IL | 044 |
| Sharonville (Cincinnati), OH | 001 |
| Madison Heights, MI | 010 |
| Dallas, TX | 121 |
| Tustin, CA | 061 |
| Atlanta, GA | 151 |
| Denver, CO | 122 |

**Store selection is set via cookie/session** when you click "My Store" on the website. For scraping, pass the store cookie or use the store filter in the URL.

---

## Product Page Structure

A product URL looks like:
```
https://www.microcenter.com/product/[PRODUCT_ID]/[slug]
```

Example:
```
https://www.microcenter.com/product/680342/intel-core-i5-14600k
```

### Key Data on Product Pages (for scraping)

| Data Point | HTML Location |
|---|---|
| Product name | `<h1 class="prd-title">` or `h1[itemprop="name"]` |
| Price | `span[itemprop="price"]` or `.price` element |
| SKU/Model # | `#ModelNumber` or `span.sku` |
| Stock status | `.btn-add-to-cart` text or `#available` |
| In-store availability | `#storeInfo` section |
| Product image | `img.primary-image` |
| Specifications | `#product-specs` table |
| Open-box price | `.open-box-price` if present |

---

## Filtering Options on Search Results

Available filters (left sidebar on results page):
- **Brand** — e.g., NVIDIA, AMD, Intel, ASUS, MSI, Gigabyte
- **Price range** — slider or min/max input
- **Condition** — New, Open Box
- **Rating** — 4+ stars, etc.
- **Specific product attributes** — varies by category (socket type, capacity, etc.)

---

## Checking In-Store Availability

To check if an item is in stock at your local store:
1. Navigate to the product page
2. Select "My Store" at top of page (or set store preference)
3. The "Add to Cart" button changes to show local availability
4. "Pick Up In Store" = in stock locally; "Ship to Store" = needs to be ordered

**For scraping:** The store availability is loaded dynamically via AJAX calls to:
```
https://www.microcenter.com/product/availability/[PRODUCT_ID]?storeId=[STORE_ID]
```

---

## Search Tips for PC Part Shopping

### Exact Model Searches
For precise results, use the full model name:
```
search: "Ryzen 7 7700X" → better than "AMD CPU"
search: "RTX 4070 Super" → better than "NVIDIA GPU"
search: "DDR5-6000 32GB" → good RAM search
```

### Open-Box Filter
Add `&Nf=condition|2` to any search URL to filter for open-box only:
```
https://www.microcenter.com/search/search_results.aspx?N=4294966937&Nf=condition|2&sortby=pricelow
```

### Best Value Search Strategy
1. Search the specific part name
2. Sort by `pricelow`
3. Check open-box listings (usually appear mixed in with new)
4. Check if a combo deal applies (visible on product page)

---

## Anti-Bot Considerations

Micro Center's website:
- Does NOT require JavaScript for basic product listing pages
- HTML is server-rendered (scrape-friendly)
- Rate limiting: Space requests 1-3 seconds apart to be polite
- User-Agent: Use a realistic browser string
- No CAPTCHA on product/search pages (as of 2025)
- Cookie: Set store preference via cookie for local availability data

**Polite scraping headers:**
```python
headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36",
    "Accept-Language": "en-US,en;q=0.9",
    "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
}
```
