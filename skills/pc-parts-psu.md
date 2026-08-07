---
name: pc-parts-psu
description: Deep knowledge of PSUs — wattage calculation, 80+ efficiency ratings, modular vs non-modular, rail quality, and brand tiers. Use when helping users choose a power supply for a PC build.
origin: custom
---

# PC Parts — PSU (Power Supply Unit)

Expert knowledge on power supplies including wattage, efficiency, modularity, and brand recommendations.

## When to Activate

- User is choosing a PSU for a PC build
- User asks about wattage requirements
- User asks about 80+ Bronze/Gold/Platinum/Titanium ratings
- User needs to understand modular vs semi-modular vs non-modular
- User asks about PSU connectors (16-pin, 8-pin, 12VHPWR)

---

## Core PSU Specs

| Spec | What It Means | Why It Matters |
|---|---|---|
| **Wattage** | Total power output capacity | Must exceed system's peak draw |
| **80+ Rating** | Efficiency at 20/50/100% load | Higher efficiency = less wasted heat |
| **Modularity** | Whether cables are fixed or removable | Affects cable management |
| **Rail quality** | +12V rail stability and ripple | Affects component longevity |
| **ATX spec** | ATX 2.x vs ATX 3.0 / 3.1 | ATX 3.0+ required for 16-pin (12VHPWR) |
| **Ripple** | Voltage variance at load | Under 1% preferred; CYBENETICS tests this |

---

## Efficiency Ratings

| Rating | Efficiency at 50% Load | Heat Generated |
|---|---|---|
| **80+ White** | 80% | Most heat |
| **80+ Bronze** | 85% | Standard budget |
| **80+ Gold** | 90% | Most common recommendation |
| **80+ Platinum** | 92% | High-end builds |
| **80+ Titanium** | 94% | Server / extreme efficiency |

**Recommendation:** 80+ Gold minimum for any serious build. The efficiency difference saves money on electricity and produces less heat.

---

## Wattage Calculation

### Formula
**PSU Wattage = CPU TDP + GPU TBP + 100W (overhead)**

Then round up to the next standard size (550W, 650W, 750W, 850W, 1000W, 1200W, 1600W).

### Common Build Wattage Guide

| Build Type | CPU | GPU | Recommended PSU |
|---|---|---|---|
| Budget gaming | i5 / Ryzen 5 (65W) | RTX 4060 (115W) | **550W** |
| Mid-range | i5/i7 (125W) | RTX 4070 (200W) | **650W** |
| High-end | i7 (125W) | RTX 4080 Super (320W) | **850W** |
| Enthusiast | i9-14900K (253W peak) | RTX 4090 (450W) | **1000-1200W** |
| AMD AM5 high-end | Ryzen 9 7950X (170W) | RX 7900 XTX (355W) | **850-1000W** |

**Important:** Add 10-15% buffer for headroom and longevity. Running a PSU at 90%+ load stresses it.

---

## Modularity Types

| Type | Description | Pros | Cons |
|---|---|---|---|
| **Non-modular** | All cables permanently attached | Cheapest | Cable clutter; harder to manage |
| **Semi-modular** | Essential cables fixed; extras removable | Balance of cost/cleanliness | Some fixed cables still present |
| **Fully modular** | All cables removable | Cleanest cable management | Most expensive |

**Recommendation:** Semi-modular for most builds; fully modular for windowed cases or show builds.

---

## Key Connectors

| Connector | Use |
|---|---|
| **24-pin ATX** | Motherboard main power |
| **8-pin EPS (CPU)** | CPU power (some boards use dual 8-pin) |
| **6+2 PCIe** | GPU power (older GPUs) |
| **16-pin (12VHPWR)** | RTX 40/50 Series GPUs (replaces multiple 6+2) |
| **SATA power** | Drives, fans, accessories |
| **4-pin Molex** | Legacy fans, adapters |

**12VHPWR Warning:** RTX 40 Series comes with 12VHPWR adapters. Use native 16-pin PSU cables if available (ATX 3.0+ PSUs). Avoid daisy-chained adapters — they caused connector melt incidents on early RTX 4090 launches.

---

## ATX 3.0 / 3.1

ATX 3.0 introduced to support RTX 40 Series power spikes:
- Native 16-pin (12VHPWR / 12V-2x6) connector
- Handles 600W+ power spikes (RTX 4090 spikes can hit 600W+)
- More stable ripple under transient loads

**Recommendation:** For RTX 4090 or RTX 5080/5090, use an ATX 3.0 or 3.1 PSU with native 16-pin connector.

---

## Tier List — Recommended PSU Brands

### Tier 1 — Excellent (Buy Without Hesitation)
- **Seasonic Focus GX / Prime** (made by Seasonic themselves)
- **Corsair HX / RM series** (proven reliability)
- **be quiet! Dark Power Pro / Straight Power**
- **EVGA SuperNOVA G6** (discontinued brand but units available)

### Tier 2 — Very Good
- **Fractal Design Ion / Torrent**
- **Thermaltake Toughpower GF / PF**
- **MSI MEG / MPG Ai1300P**
- **ASUS ROG Thor**

### Tier 3 — Acceptable (Mid-Range Value)
- **Corsair CX / TX** (budget Corsair lines)
- **Cooler Master MWE Gold**
- **Super Flower Leadex Gold**

### Avoid
- **APEVIA, Logisys, Diablotek, Raidmax** — poor voltage regulation, fire risk
- No-name bulk PSUs from Amazon — dangerous

---

## PSU Lifespan & Warranties

| Brand | Warranty | Expected Lifespan |
|---|---|---|
| Seasonic | 10-12 years | 10+ years |
| Corsair HX/RM | 7-10 years | 8-10 years |
| be quiet! | 5-7 years | 7-8 years |
| Budget tier | 3-5 years | 3-5 years |

**Rule:** A quality PSU can outlive 2-3 builds. Invest once, reuse across upgrades.

---

## Compatibility Rules

1. **Check cable types match GPU** — RTX 40/50 needs 16-pin or adapter from PSU
2. **CPU power:** High-end boards (Z790/X670E) may need dual 8-pin EPS — verify PSU has 2× CPU cables
3. **ATX form factor:** Standard ATX PSU fits mid/full tower; SFX for small form factor (ITX)
4. **Wattage ≥ system peak load** — never run at 100% capacity long-term

---

## Quick Selection Guide

1. **Calculate total system TDP** → CPU + GPU + 100W buffer
2. **Round up to next standard wattage tier**
3. **Pick 80+ Gold minimum**
4. **Choose semi-modular or fully modular** for cable management
5. **Verify it's ATX 3.0 if using RTX 40/50 Series GPU**
6. **Stick to Tier 1 or Tier 2 brands only**
