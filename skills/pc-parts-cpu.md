---
name: pc-parts-cpu
description: Deep knowledge of CPUs — architecture, core/thread counts, cache, TDP, socket types, and Intel vs AMD brand comparison for PC building. Use when helping users choose, compare, or understand processors.
origin: custom
---

# PC Parts — CPU (Processor)

Expert knowledge on CPUs for PC builds, including architecture, specs, compatibility, and Intel vs AMD comparison.

## When to Activate

- User is choosing a CPU for a new build
- User asks about Intel vs AMD, Core vs Ryzen
- User asks about overclocking, TDP, thermal performance
- User needs to match a CPU to a motherboard socket
- User asks about integrated graphics (iGPU) in CPUs

---

## Core Concepts

### Key CPU Specs

| Spec | What It Means | Why It Matters |
|---|---|---|
| **Cores** | Independent processing units | More cores = better multitasking / productivity |
| **Threads** | Logical processing paths (via Hyper-Threading/SMT) | 2x threads per core on most modern CPUs |
| **Base Clock** | Default operating frequency (GHz) | Minimum guaranteed speed |
| **Boost Clock** | Max single-core turbo speed | Critical for gaming performance |
| **Cache (L3)** | On-die fast memory | Larger = fewer slow RAM accesses |
| **TDP** | Thermal Design Power (watts) | Drives cooler requirement; actual power can be 1.5-2x TDP |
| **Socket** | Physical interface to motherboard | Must match exactly — no adapters |
| **Process Node** | Manufacturing size (nm) | Smaller = more efficient / higher density |

### Architecture Generations

**Intel (Current)**
| Brand | Socket | Chipset | Notes |
|---|---|---|---|
| Core Ultra 200 (Arrow Lake) | LGA1851 | Z890, B860, H810 | New platform 2024; no Hyper-Threading |
| Core Ultra 200H/HX (Meteor Lake laptop) | BGA | — | Mobile only |
| Core i9/i7/i5/i3 13th/14th Gen (Raptor Lake) | LGA1700 | Z790, B760, H770 | Mature platform, great value |
| Core i9/i7/i5 12th Gen (Alder Lake) | LGA1700 | Z690, B660, H670 | Hybrid P+E cores introduced here |

**AMD (Current)**
| Brand | Socket | Chipset | Notes |
|---|---|---|---|
| Ryzen 9000 (Zen 5) | AM5 | X870E, X870, B850, B840 | Latest; best IPC |
| Ryzen 7000 (Zen 4) | AM5 | X670E, X670, B650E, B650 | First AM5 generation; DDR5 only |
| Ryzen 5000 (Zen 3) | AM4 | X570, B550, A520 | Last AM4 gen; still excellent value |
| Ryzen 3000 (Zen 2) | AM4 | X570, B550, B450 | Budget/used market |

---

## Intel vs AMD — Direct Comparison

| Category | Intel (14th Gen) | AMD (Ryzen 7000/9000) |
|---|---|---|
| **Gaming (1080p)** | Slight edge in some titles | Competitive, catches up at 1440p+ |
| **Productivity (video, 3D)** | Strong multi-core on i9 | Generally better value/core at same price |
| **Platform cost** | LGA1700 boards cheaper | AM5 platform pricier upfront but future-proof |
| **Power consumption** | Higher (i9-14900K = 253W PL2) | More efficient (Zen 4/5) |
| **Overclocking** | Z-series boards required | Unlocked on all Ryzen; any X/B board |
| **Memory** | DDR4 or DDR5 (12th/13th/14th) | DDR5 only (AM5) |
| **Socket longevity** | LGA1700 = 12th–14th gen only | AM5 planned through 2027+ |
| **iGPU** | Most have Intel UHD/Xe | Only "G" suffix (5600G, 7700G, etc.) |

---

## Compatibility Rules

1. **Socket must match motherboard** — LGA1700 ≠ LGA1851; AM4 ≠ AM5
2. **Check BIOS support** — older AM4/LGA1700 boards need BIOS update for newer CPUs
3. **TDP × 1.5 = minimum cooler rating** — a 125W TDP CPU needs a ~190W+ cooler
4. **Overclocking requires:** Intel Z-series board OR any AMD X/B board + unlocked CPU (K suffix for Intel)
5. **Memory:** 12th-14th Gen Intel supports DDR4 + DDR5; AM5 Ryzen 7000/9000 = DDR5 only

---

## Gaming vs Productivity Tiers (2025)

### Budget ($100-$200)
- **Intel:** Core i5-13400F (no iGPU, great gaming)
- **AMD:** Ryzen 5 5600X (AM4, mature ecosystem)

### Mid-Range ($200-$350)
- **Intel:** Core i5-14600K (gaming king at this price)
- **AMD:** Ryzen 7 7700X or Ryzen 9 9700X

### High-End ($350+)
- **Intel:** Core i9-14900K / i9-14900KS (raw performance, high power)
- **AMD:** Ryzen 9 7950X / 9950X (productivity powerhouse)

---

## Overclocking Notes

- **Intel K-series** CPUs are unlocked; requires Z-series motherboard
- **AMD Ryzen** — all unlocked; Precision Boost Overdrive (PBO) is automatic OC
- **Thermal headroom matters more than voltage** — keep under 90°C for longevity
- **RAM overclocking (EXPO/XMP)** is officially supported and recommended

---

## Quick Selection Guide

Ask the user:
1. **Primary use?** Gaming → prioritize boost clock; Productivity → prioritize core count
2. **Budget?** Sets tier immediately
3. **Existing parts?** Socket locks the choice if reusing a board
4. **Will you overclock?** K + Z-board (Intel) or any Ryzen + X/B board
5. **Need iGPU?** Intel most SKUs; AMD only G-series
