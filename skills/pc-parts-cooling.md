---
name: pc-parts-cooling
description: Deep knowledge of PC cooling — air coolers vs AIO liquid coolers, TDP ratings, fan curves, thermal paste, socket compatibility, and top brand recommendations. Use when helping users choose cooling solutions.
origin: custom
---

# PC Parts — Cooling (CPU Cooler & Case Fans)

Expert knowledge on CPU coolers, AIO liquid cooling, case fan setups, and thermal management.

## When to Activate

- User is choosing a CPU cooler
- User asks about air cooling vs AIO (liquid cooling)
- User asks about fan configuration or static pressure vs airflow fans
- User needs to match a cooler to a CPU's TDP
- User asks about thermal paste application

---

## Cooling Types

| Type | How It Works | Pros | Cons |
|---|---|---|---|
| **Air Cooler** | Heat pipes + aluminum fins + fan | Reliable, no failure modes, quiet | Bulky, limited by heatsink size |
| **AIO Liquid** | Pump + radiator + fans | Better thermal headroom, sleek look | Pump can fail, more noise at load |
| **Custom Loop** | Full DIY water cooling | Maximum cooling potential | Expensive, complex, maintenance |
| **Passive** | Heatsink only, no fan | Silent | Only for low TDP CPUs (<65W) |

---

## TDP Matching Guide

| CPU TDP | Cooler Type | Recommended |
|---|---|---|
| 35-65W (eco/base TDP) | 120mm AIO or mid air | Cooler Master Hyper 212 / Deepcool AK400 |
| 65-95W | 240mm AIO or tall air | Noctua NH-U12S, Arctic Liquid Freezer III 240 |
| 95-125W | 240-280mm AIO or dual-tower air | Noctua NH-D15, Thermalright Peerless Assassin |
| 125-253W (i9-14900K) | 360mm AIO minimum | Arctic Liquid Freezer III 360, DeepCool LT720 |
| 170-253W (Ryzen 9 / i9 OC) | 360mm AIO or custom loop | Be Quiet! Silent Loop 3 360, EKWB |

**Rule of thumb:** Cooler TDP rating × 0.75 = safe sustained load. Rated 250W cooler → safe for 185W sustained.

---

## Air Cooler Tiers

### Budget ($20-$40)
| Cooler | TDP Support | Notes |
|---|---|---|
| Cooler Master Hyper 212 | ~150W | Classic, universal compatibility |
| Deepcool AK400 | ~220W | Outstanding value |
| Thermalright Assassin X 120 R SE | ~200W | Quiet, great performance |

### Mid-Range ($40-$80)
| Cooler | TDP Support | Notes |
|---|---|---|
| Deepcool AK620 | ~260W | Dual tower, near Noctua-level |
| Thermalright Peerless Assassin 120 SE | ~260W | Best value dual-tower |
| Noctua NH-U12S Redux | ~150W | Slim, excellent quality |

### High-End ($80+)
| Cooler | TDP Support | Notes |
|---|---|---|
| Noctua NH-D15 | ~250W | Best air cooler ever made |
| be quiet! Dark Rock Pro 5 | ~250W | Very quiet, dual tower |
| Thermalright Frozen Prism 360 | ~280W | Budget 3-fan air option |

---

## AIO Liquid Cooler Tiers

### Radiator Size Guide
| Size | Fans | TDP Supported | Best For |
|---|---|---|---|
| 120mm | 1× 120mm | ~150W | Budget builds, low TDP CPUs |
| 240mm | 2× 120mm | ~200-250W | Most mid-range CPUs |
| 280mm | 2× 140mm | ~250-300W | High-end CPUs (quieter than 360) |
| 360mm | 3× 120mm | ~300W+ | Overclocked i9/Ryzen 9 |
| 420mm | 3× 140mm | ~350W+ | Extreme builds |

### Recommended AIOs

| AIO | Size | Notes |
|---|---|---|
| **Arctic Liquid Freezer III** | 240/280/360 | Best value; excellent cooling |
| **DeepCool LT720** | 360 | Outstanding performance, sleek |
| **Corsair H150i Elite** | 360 | RGB, premium build, strong software |
| **NZXT Kraken** | 240/280/360 | Clean aesthetic, USB-C pump head |
| **be quiet! Silent Loop 3** | 240/360 | Quietest AIO available |
| **Lian Li Galahad II** | 240/360 | Excellent ARGB, good cooling |

---

## Case Fan Configuration

### Airflow Principles
- **Positive pressure** (more intake than exhaust) = less dust accumulation
- **Neutral pressure** = intake = exhaust fans
- **Negative pressure** = more exhaust than intake = sucks dust in

### Recommended Configurations

| Case Size | Config | Fan Placement |
|---|---|---|
| Mid-Tower | 3 intake + 2 exhaust | Front×3 intake, Rear×1 exhaust, Top×1 exhaust |
| Full Tower | 3 intake + 3 exhaust | Front×3, Bottom×2 intake; Rear×1, Top×2 exhaust |
| mATX | 2 intake + 1 exhaust | Front×2 intake, Rear×1 exhaust |

### Fan Types
| Type | Use | Examples |
|---|---|---|
| **Static Pressure** | Radiators, heatsinks | Noctua NF-F12, Arctic P12 |
| **High Airflow** | Case intake/exhaust | Noctua NF-A12x25, Arctic F12 |
| **Hybrid** | Balanced | be quiet! Pure Wings 3 |

### Top Fan Brands
- **Noctua** — quietest, most premium; brown/beige or chromax.black
- **Arctic** — best value; P-series for push-pull on radiators
- **be quiet!** — silent focused, good aesthetics
- **Lian Li** — ARGB aesthetics with solid performance
- **Corsair / NZXT** — RGB ecosystems with decent performance

---

## Thermal Paste Guide

| Paste | Type | Performance | Notes |
|---|---|---|---|
| **Thermal Grizzly Kryonaut** | Ceramic | Excellent | Best non-conductive paste |
| **Noctua NT-H2** | Ceramic | Excellent | Comes with Noctua coolers |
| **Arctic MX-6** | Ceramic | Very Good | Best value |
| **Conductonaut Extreme** | Liquid Metal | Best possible | Conductive — GPU/CPU die only, risky |
| **Stock paste** | Pre-applied | Acceptable | Fine for most builds |

**Application:** Pea-sized dot in center of IHS. Let mounting pressure spread it. Don't spread manually.

---

## Compatibility Checklist

1. **Socket support:** Verify cooler supports your CPU socket (LGA1700, AM5, etc.)
2. **RAM clearance:** Tall air coolers can block first RAM slot — check specs
3. **Case clearance:** Cooler max height vs case max CPU cooler height
4. **Radiator mounting:** AIO radiator must fit in case (240/280/360mm)
5. **Backplate:** Many coolers include universal backplate; some require separate AM5 kit

---

## Quick Selection Guide

1. **What is the CPU TDP?** → Sets minimum cooler tier
2. **Budget?** → Air cooler (best value); AIO (better headroom/aesthetics)
3. **Overclocking?** → Step up one tier minimum
4. **Case size?** → Determines max cooler height and AIO radiator size
5. **Quiet priority?** → Noctua air or be quiet! AIO
