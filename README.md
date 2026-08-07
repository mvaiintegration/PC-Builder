# PC Builder

AI-powered PC part finder and build optimizer using Micro Center data.

## What This Repo Does

- Searches Micro Center for PC parts by keyword, category, and price range
- Finds open-box deals and combo discounts automatically
- Recommends compatible builds based on user budget and use case
- Tracks prices and availability across Micro Center's inventory

## Skills Used

This project uses 17 specialized Claude skills:

### PC Parts Knowledge (11 skills)
| Skill | Description |
|---|---|
| `pc-parts-overview` | Master build guide and orchestrator |
| `pc-parts-cpu` | CPU selection, Intel vs AMD, socket compatibility |
| `pc-parts-gpu` | GPU selection, VRAM, NVIDIA vs AMD vs Intel |
| `pc-parts-ram` | DDR4 vs DDR5, speeds, timings, dual-channel |
| `pc-parts-motherboard` | Chipsets, form factors, VRM quality |
| `pc-parts-storage` | HDD vs SSD vs NVMe, Gen 4 vs Gen 5 |
| `pc-parts-psu` | Wattage calculation, efficiency, brands |
| `pc-parts-cooling` | Air vs AIO, TDP matching, fan configs |
| `pc-parts-case` | Form factors, airflow, GPU clearance |
| `pc-parts-compatibility` | Full compatibility verification checklist |
| `pc-parts-peripherals` | Monitors, keyboards, mice, headsets |

### Micro Center Knowledge (6 skills)
| Skill | Description |
|---|---|
| `microcenter-overview` | Who MC is, locations, why builders prefer them |
| `microcenter-website` | URL structure, search params, category IDs |
| `microcenter-deals` | Open-box, combos, weekly ads, clearance |
| `microcenter-coupons` | Insider program, promo codes, deal stacking |
| `microcenter-pricing` | Price strategy, competitor comparison |
| `microcenter-scraper` | Python scraper for microcenter.com |

## Getting Started

1. Clone this repo
2. Install dependencies: `pip install requests beautifulsoup4 lxml`
3. Run the scraper: `python scraper/search.py "RTX 4070 Super"`

## Structure

```
PC-Builder/
├── scraper/
│   ├── microcenter.py    # Core scraper module
│   └── search.py         # CLI search tool
├── builds/               # Saved build configs and price snapshots
├── skills/               # Linked skill files used by this project
└── README.md
```

## Usage with Claude

This repo is designed to be used with Claude Code. The skills above are loaded automatically when working in this repo. Use natural language to:

- "Find me the best RTX 4070 Super deal at Micro Center"
- "Build me a $1000 gaming PC using Micro Center prices"  
- "What open-box GPUs are available under $300?"
- "Check if this parts list is compatible"
