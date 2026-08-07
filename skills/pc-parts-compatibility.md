---
name: pc-parts-compatibility
description: Master compatibility guide for PC builds — CPU-motherboard socket matching, RAM type requirements, GPU power connectors, cooler clearance, case form factors, and cross-brand interoperability rules. Use when verifying or planning a full PC build.
origin: custom
---

# PC Parts — Compatibility Master Guide

The definitive compatibility reference for verifying all components in a PC build work together.

## When to Activate

- User presents a parts list and asks if it's compatible
- User is planning a build and needs compatibility verification
- User asks if a specific CPU works with a specific motherboard
- User is upgrading one part and needs to know what else must change
- User mixes components from different brands and generations

---

## The 7 Compatibility Checks

Run these in order for any build:

### 1. CPU ↔ Motherboard Socket

| CPU | Socket | Board Must Have |
|---|---|---|
| Intel Core Ultra 200 (Arrow Lake) | **LGA1851** | Z890, B860, H810 |
| Intel 12th/13th/14th Gen | **LGA1700** | Z790, Z690, B760, B660, H770, H610 |
| AMD Ryzen 7000/9000 (Zen 4/5) | **AM5** | X670E, X670, B650E, B650, A620 |
| AMD Ryzen 5000/3000 (Zen 3/2) | **AM4** | X570, B550, B450, A520 |

**Absolute rule:** Socket must match exactly. No adapters exist. Wrong socket = dead on arrival.

---

### 2. CPU ↔ Motherboard BIOS Compatibility

Even with matching sockets, older boards need a BIOS update to support newer CPUs:

| Scenario | Issue | Fix |
|---|---|---|
| B450 + Ryzen 5000 | BIOS update required | Flash BIOS with Ryzen 3000 CPU first |
| Z690 + 13th Gen Intel | Usually fine; check vendor list | Most Z690 boards support 13th gen |
| B650 + Ryzen 9000 | Most support it; verify vendor CPU support list | Check board maker's CPU compatibility page |
| LGA1700 board + Arrow Lake | **Incompatible** — different socket | Arrow Lake needs LGA1851 |

**Best practice:** Always check the motherboard manufacturer's CPU compatibility list before buying.

---

### 3. Memory Type ↔ Platform

| Platform | Memory Required |
|---|---|
| Intel 12th Gen LGA1700 | DDR4 **or** DDR5 (depends on board) |
| Intel 13th/14th Gen LGA1700 | DDR4 **or** DDR5 (depends on board) |
| Intel Arrow Lake LGA1851 | DDR5 **only** |
| AMD AM4 (any Ryzen) | DDR4 **only** |
| AMD AM5 (Ryzen 7000/9000) | DDR5 **only** |

**DDR4 ≠ DDR5** — different physical notch; cannot be installed in the wrong slot.

---

### 4. GPU ↔ Power Supply

| GPU | Connector | Minimum PSU |
|---|---|---|
| RTX 4060 | 1× 16-pin (12VHPWR) | 550W |
| RTX 4060 Ti | 1× 16-pin | 550W |
| RTX 4070 | 1× 16-pin | 650W |
| RTX 4070 Super | 1× 16-pin | 650W |
| RTX 4070 Ti Super | 1× 16-pin | 700W |
| RTX 4080 Super | 1× 16-pin | 850W |
| RTX 4090 | 1× 16-pin | 1000W |
| RX 7600 | 2× 8-pin | 550W |
| RX 7700 XT | 2× 8-pin | 650W |
| RX 7800 XT | 2× 8-pin | 700W |
| RX 7900 XTX | 2× 8-pin | 900W |
| RX 9070 | 2× 8-pin | 750W |

**Formula:** CPU TDP + GPU TDP + 100W = minimum PSU wattage.

---

### 5. Cooler ↔ CPU Socket

Most aftermarket coolers support multiple sockets via included brackets. Always verify:

| Socket | Bracket Included? | Notes |
|---|---|---|
| AM4 | Standard on most coolers | Included in box |
| AM5 | Separate bracket on older coolers | Many require AM5-specific bracket purchase |
| LGA1700 | Included on post-2021 coolers | Verify on product page |
| LGA1851 | Newer coolers only | Older coolers may not support Arrow Lake yet |

**Also check:**
- **CPU cooler height vs case max height** (e.g., case allows 160mm; cooler is 168mm = won't fit)
- **RAM clearance:** Tall air coolers may block first DIMM slot — check cooler dimensions

---

### 6. Motherboard ↔ Case Form Factor

| Motherboard | Case Must Support |
|---|---|
| E-ATX (305×330mm) | Full Tower (explicitly E-ATX) |
| ATX (305×244mm) | Mid Tower or Full Tower |
| Micro-ATX (244×244mm) | mATX case, Mid Tower, or Full Tower |
| Mini-ITX (170×170mm) | ITX case, mATX case, Mid Tower |

**Smaller boards fit in larger cases. Larger boards do NOT fit in smaller cases.**

---

### 7. GPU ↔ Case Physical Fit

Check three dimensions:

| Measurement | How to Check |
|---|---|
| **GPU length** | Case spec says "max GPU length"; GPU card box/spec says length |
| **GPU height (slot width)** | Most GPUs are 2.5-3 slots; check case PCIe slot spacing |
| **GPU thickness** | Rare issue; most cases accommodate 2-3 slot cards |

**Common large GPUs:**
- RTX 4090 Founders Edition: 336mm × 3 slots
- RX 7900 XTX: 287mm × 2.5 slots

---

## Cross-Brand Compatibility

PC building is brand-agnostic for most parts:

| Combination | Compatible? | Notes |
|---|---|---|
| Intel CPU + NVIDIA GPU | ✅ Yes | Standard gaming combo |
| Intel CPU + AMD GPU | ✅ Yes | Works perfectly |
| AMD CPU + NVIDIA GPU | ✅ Yes | Works perfectly |
| AMD CPU + AMD GPU | ✅ Yes | SmartAccess Memory bonus (SAM) |
| Intel CPU + AMD GPU | ✅ Yes | Resizable BAR available |
| Any CPU + Intel Arc GPU | ✅ Yes | Works with any platform |
| NVIDIA GPU + AMD motherboard | ✅ Yes | No compatibility issues |

**The only things that truly must match:**
1. CPU socket ↔ Motherboard socket
2. Memory type ↔ Motherboard/platform
3. GPU power connector type ↔ PSU outputs

---

## Common Build Mistakes

| Mistake | Symptom | Prevention |
|---|---|---|
| Wrong memory type | Doesn't POST | Check platform DDR4/DDR5 requirement |
| CPU not supported by board BIOS | Won't boot | Check CPU support list + BIOS version |
| GPU too long | Won't close case | Measure case max GPU length |
| PSU too weak | Random crashes, no POST | Calculate TDP + 100W buffer |
| CPU cooler too tall | Lid won't close | Check case max CPU cooler height |
| No AIO radiator space | Can't mount cooler | Check case radiator support |
| Missing front USB-C header | Front USB-C dead | Board needs USB-C 3.2 front panel header |
| M.2 disabling SATA port | Missing HDD | Read motherboard manual M.2 vs SATA lane sharing |

---

## Build Verification Checklist

Before purchasing:
- [ ] CPU socket matches motherboard socket
- [ ] CPU in motherboard's supported CPU list (check BIOS version)
- [ ] Memory type (DDR4/DDR5) matches motherboard specification
- [ ] GPU fits case (length check)
- [ ] PSU wattage ≥ CPU TDP + GPU TDP + 100W
- [ ] PSU has correct GPU connectors (16-pin or 8-pin)
- [ ] CPU cooler socket bracket included or available
- [ ] CPU cooler height ≤ case maximum
- [ ] AIO radiator size fits case mounting location
- [ ] Motherboard form factor fits case
- [ ] Enough M.2 and SATA slots for all drives
- [ ] Case has required fan headers / USB-C header if needed

---

## Quick Compatibility Verification Process

1. Start with the CPU → locks socket + memory type
2. Select motherboard → must match socket; choose chipset tier
3. Select RAM → must match DDR type; verify speed is supported
4. Select GPU → calculate PSU needs
5. Select PSU → verify wattage and connectors
6. Select Cooler → verify socket + height clearance
7. Select Case → verify all physical dimensions fit
