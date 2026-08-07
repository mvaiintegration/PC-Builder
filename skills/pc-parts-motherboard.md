---
name: pc-parts-motherboard
description: Deep knowledge of motherboards — chipsets, form factors, VRM quality, PCIe lanes, M.2 slots, and CPU socket compatibility. Use when helping users choose, compare, or understand motherboards.
origin: custom
---

# PC Parts — Motherboard

Expert knowledge on motherboards for PC builds including chipsets, form factors, and compatibility rules.

## When to Activate

- User is choosing a motherboard for a PC build
- User asks about chipset differences (Z790, B650, X670, etc.)
- User asks about ATX vs Micro-ATX vs Mini-ITX form factors
- User needs to understand VRM quality, PCIe slots, or M.2 slots
- User asks about overclocking support on motherboards

---

## Form Factors

| Form Factor | Size | Use Case |
|---|---|---|
| **E-ATX** | 305×330mm | Workstations, high-end; large cases required |
| **ATX** | 305×244mm | Standard; most compatibility, best expansion |
| **Micro-ATX (mATX)** | 244×244mm | Compact builds; fewer PCIe slots |
| **Mini-ITX (mITX)** | 170×170mm | Small form factor; limited to 1 PCIe + 2 RAM slots |

---

## Intel Chipsets (LGA1700 — 12th/13th/14th Gen)

| Chipset | OC Support | PCIe 5.0 | USB 3.2 Gen 2x2 | Price Tier |
|---|---|---|---|---|
| **Z790** | Full (CPU + RAM) | Yes (CPU + chipset) | Yes | High |
| **Z690** | Full | Limited | Some | Mid (older) |
| **B760** | RAM OC only | Yes (CPU lanes only) | Some | Mid |
| **H770** | No OC | Limited | No | Budget |
| **H610** | No OC | No | No | Entry |

### Intel LGA1851 (Arrow Lake — 14th/15th Gen)
| Chipset | Notes |
|---|---|
| **Z890** | Full OC, PCIe 5.0 |
| **B860** | RAM OC, mid-tier |
| **H810** | No OC, budget |

---

## AMD Chipsets

### AM5 (Ryzen 7000/9000)
| Chipset | OC Support | PCIe 5.0 | M.2 Slots | Price Tier |
|---|---|---|---|---|
| **X670E** | Full + PCIe 5.0 M.2 | Yes (CPU + chipset) | 4+ | Enthusiast |
| **X670** | Full | Yes (CPU) | 3+ | High |
| **B650E** | Full + PCIe 5.0 M.2 | Yes (CPU) | 2+ | Mid-High |
| **B650** | Full (no PCIe 5.0 M.2) | CPU PCIe 5.0 GPU only | 2 | Mid |
| **A620** | No OC | No | 1 | Budget |

### AM4 (Ryzen 1000-5000)
| Chipset | OC | Notes |
|---|---|---|
| **X570** | Full | PCIe 4.0 chipset, active cooling |
| **B550** | Full | PCIe 4.0 CPU lanes, PCIe 3.0 chipset |
| **B450** | Full | PCIe 3.0, budget |
| **A320** | No | Entry level |

---

## VRM (Voltage Regulator Module) Quality

VRM quality determines stability under load, especially during overclocking.

### What to Look For

| Tier | Power Phases | MOSFET Rating | Suitable For |
|---|---|---|---|
| **Budget** | 6-8 phases | 40-50A per phase | Non-OC, mid-tier CPUs |
| **Mid** | 10-14 phases | 50-60A per phase | Standard OC, i7/Ryzen 7 |
| **High** | 16-20+ phases | 60-90A per phase | Heavy OC, i9/Ryzen 9 |

**Trusted brands for VRM:** ASUS ROG/TUF, MSI MEG/MAG, Gigabyte Aorus, ASRock Taichi

---

## PCIe Slots & Lanes

| Slot | Width | Typical Use |
|---|---|---|
| **PCIe x16** | 16 lanes | Primary GPU |
| **PCIe x8** | 8 lanes (x16 physical) | Second GPU or capture card |
| **PCIe x1** | 1 lane | Sound cards, NICs, expansion |
| **M.2 (NVMe)** | PCIe 4.0 or 5.0 x4 | Fast SSD (up to 14 GB/s on Gen 5) |
| **M.2 (SATA)** | SATA interface | Older slower SSDs |

**Important:** Using M.2 slots may disable SATA ports — check motherboard manual.

---

## M.2 Slots Guide

| Gen | Interface | Max Speed | Example SSDs |
|---|---|---|---|
| PCIe 3.0 x4 | NVMe | ~3.5 GB/s | WD Black SN750 |
| PCIe 4.0 x4 | NVMe | ~7.4 GB/s | Samsung 990 Pro, WD Black SN850X |
| PCIe 5.0 x4 | NVMe | ~14 GB/s | Crucial T705, WD Black SN850X v2 |
| SATA M.2 | SATA | ~550 MB/s | Budget SSDs only |

---

## Connectivity Checklist

When evaluating a motherboard:

- **USB ports:** Check rear I/O and front panel headers
  - USB-A 3.2 Gen 1 (5Gbps), Gen 2 (10Gbps), Gen 2x2 (20Gbps)
  - USB-C 3.2 / Thunderbolt 4 / USB4
- **LAN:** 2.5GbE is now standard; 10GbE on high-end
- **WiFi:** Built-in WiFi 6/6E/7 on many mid-high boards
- **Audio:** Look for Realtek ALC1220/4080 or ESS Sabre DAC
- **Video out:** HDMI/DP for iGPU use; not needed if dedicated GPU

---

## Compatibility Rules

1. **CPU socket must match exactly** — AM4 CPU on AM4 board only
2. **BIOS update may be required** for new CPUs on older boards
   - Example: B450 boards needed BIOS update for Ryzen 5000
   - Most vendors ship B650 boards with Ryzen 7000 support already
3. **Memory type fixed** — board supports DDR4 OR DDR5, never both
4. **Form factor determines case compatibility** — ATX board won't fit mATX-only case
5. **M.2 heatsink** — check if board includes M.2 heatsinks

---

## Quick Selection Guide

Ask the user:
1. **Which CPU?** → locks the socket
2. **Overclocking?** → determines chipset tier (Z/X for Intel/AMD)
3. **Case size?** → determines ATX/mATX/mITX form factor
4. **How many M.2 SSDs?** → ensure enough M.2 slots
5. **Budget?** → B-series chipsets for best value; Z/X for enthusiast
