#!/usr/bin/env python3
"""
Micro Center CLI Search Tool
Usage: python search.py "RTX 4070 Super"
       python search.py --category gpu --max-price 400 --sort pricelow
       python search.py --category gpu --open-box
"""

import argparse
import sys
from microcenter import search, browse, get_detail, format_results


def main():
    parser = argparse.ArgumentParser(
        description="Search Micro Center for PC parts",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  python search.py "RTX 4070 Super"
  python search.py "Ryzen 7 7700X" --sort pricelow
  python search.py --category gpu --max-price 400
  python search.py --category gpu --open-box
  python search.py --category cpu --sort pricelow
        """,
    )

    parser.add_argument("query", nargs="?", help="Search keyword (e.g. 'RTX 4070 Super')")
    parser.add_argument("--category", "-c", choices=["gpu", "cpu", "ram", "motherboard",
                        "storage", "psu", "case", "cooler", "monitor", "clearance"],
                        help="Browse a specific category")
    parser.add_argument("--sort", "-s", choices=["match", "pricelow", "pricehigh", "rating"],
                        default="match", help="Sort order (default: match)")
    parser.add_argument("--max-price", "-p", type=float, help="Maximum price filter")
    parser.add_argument("--open-box", "-o", action="store_true", help="Open-box items only")
    parser.add_argument("--pages", "-n", type=int, default=2, help="Max pages to fetch (default: 2)")
    parser.add_argument("--detail", "-d", help="Get detail for a specific product URL")

    args = parser.parse_args()

    if args.detail:
        import json
        result = get_detail(args.detail)
        print(json.dumps(result, indent=2))
        return

    if args.query:
        products = search(args.query, sort=args.sort, max_pages=args.pages)
        title = f"Search: {args.query}"
        if args.max_price:
            products = [p for p in products if p.get("price_num", 9999) <= args.max_price]
    elif args.category:
        products = browse(
            args.category,
            sort=args.sort,
            max_pages=args.pages,
            max_price=args.max_price,
            open_box_only=args.open_box,
        )
        title = f"Category: {args.category.upper()}"
        if args.open_box:
            title += " (Open Box)"
        if args.max_price:
            title += f" (Under ${args.max_price:.0f})"
    else:
        parser.print_help()
        sys.exit(1)

    print(format_results(products, title))


if __name__ == "__main__":
    main()
