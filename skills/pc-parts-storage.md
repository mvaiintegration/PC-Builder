---
name: pc-parts-storage
description: Deep knowledge of PC storage — HDD vs SATA SSD vs NVMe SSD, PCIe generations, form factors, capacity recommendations, and performance tiers. Use when helping users choose storage for a PC build.
origin: custom
---

# PC Parts — Storage (HDD / SSD / NVMe)

Expert knowledge on storage options for PC builds including drives, interfaces, and performance tiers.

## When to Activate

- User is choosing storage for a PC build
- User asks about HDD vs SSD vs NVMe
- User asks about PCIe Gen 4 vs Gen 5 NVMe speeds
- User needs capacity recommendations for gaming or productivity
- User asks about SATA vs M.2 form factors

---

## Storage Types Overview

| Type | Interface | Speed | Use Case |
|---|---|---|---|
| **HDD** | SATA III | 100-200 MB/s | Bulk storage, media libraries |
| **SATA SSD** | SATA III | ~550 MB/s | Budget OS drive, upgrade from HDD |
| **NVMe PCIe 3.0** | M.2 (NVMe) | ~3.5 GB/s | Mid-range OS/game drive |
| **NVMe PCIe 4.0** | M.2 (NVMe) | ~7.4 GB/s | Recommended gaming/OS drive |
| **NVMe PCIe 5.0** | M.2 (NVMe) | ~14 GB/s | Enthusiast / video editing |

---

## HDD (Hard Disk Drive)

### Key Specs
- **RPM:** 5400 RPM (quiet, slow) vs 7200 RPM (faster)
- **Cache:** 64MB–256MB buffer
- **Form factor:** 3.5" (desktop) or 2.5" (laptop)

### Best Use Cases
- Secondary/bulk storage (movies, backups, photos)
- NAS/server drives
- Budget builds where SSD cost is prohibitive

### Recommended Brands
| Brand | Line | Notes |
|---|---|---|
| **Seagate** | Barracuda | Consumer desktop; value pick |
| **WD** | WD Blue / WD Red | Blue = desktop; Red = NAS |
| **WD** | WD Black | Performance desktop HDD |
| **Toshiba** | X300 | Budget bulk storage |

**Note:** Never use HDD as primary OS drive in a new build — SSDs are fast enough and affordable.

---

## SATA SSD

### Key Specs
- **Sequential read/write:** 500-560 MB/s read, 500-530 MB/s write (limited by SATA)
- **Interface:** SATA III 6Gbps
- **Form factors:** 2.5" SATA, M.2 SATA

### Best Use Cases
- Budget OS drive
- Upgrade for old laptops or desktops without M.2
- Secondary game storage

### Top SATA SSDs
| Drive | Capacity | Notes |
|---|---|---|
| Samsung 870 EVO | 250GB–4TB | Best durability, top performer |
| WD Blue SA510 | 250GB–4TB | Solid reliability |
| Crucial MX500 | 250GB–4TB | Best value |
| SK Hynix S31 | 250GB–1TB | Budget pick |

---

## NVMe SSD (PCIe Gen 4 — Recommended)

### Key Specs
- **Sequential read:** 5,000–7,400 MB/s
- **Sequential write:** 4,000–7,000 MB/s
- **Interface:** M.2 (NVMe), PCIe 4.0 x4
- **NAND:** TLC or QLC (TLC preferred for longevity)

### Top PCIe 4.0 NVMe Drives
| Drive | Read | Write | Notes |
|---|---|---|---|
| Samsung 990 Pro | 7,450 MB/s | 6,900 MB/s | Best overall; top endurance |
| WD Black SN850X | 7,300 MB/s | 6,600 MB/s | Gaming optimized |
| Crucial T500 | 7,400 MB/s | 7,000 MB/s | Excellent value |
| Seagate Firecuda 530 | 7,300 MB/s | 6,900 MB/s | High endurance |
| Kingston Fury Renegade | 7,300 MB/s | 7,000 MB/s | Great value |

---

## NVMe SSD (PCIe Gen 5 — Enthusiast)

### Key Specs
- **Sequential read:** 10,000–14,500 MB/s
- **Sequential write:** 8,000–12,700 MB/s
- **Requires:** PCIe 5.0 M.2 slot (X670E, Z790, Z890)
- **Note:** Runs hot; needs heatsink

### Top PCIe 5.0 NVMe Drives
| Drive | Read | Write | Notes |
|---|---|---|---|
| WD Black SN850X v2 | 14,900 MB/s | 13,000 MB/s | Top performance |
| Crucial T705 | 14,500 MB/s | 12,700 MB/s | Competitive pricing |
| Seagate Firecuda 540 | 10,000 MB/s | 10,000 MB/s | Entry Gen 5 |

**Reality check:** For gaming, Gen 5 NVMe provides minimal real-world benefit vs Gen 4. Spend the difference on GPU.

---

## Capacity Recommendations

| Use Case | OS Drive | Secondary Storage |
|---|---|---|
| Budget gaming | 500GB NVMe Gen 4 | 1TB HDD (if needed) |
| Standard gaming | 1TB NVMe Gen 4 | 2TB HDD |
| Game library (heavy) | 1TB NVMe Gen 4 | 4TB HDD |
| Content creator | 2TB NVMe Gen 4 | 4-8TB HDD |
| Professional | 2-4TB NVMe | 8TB+ HDD or NAS |

**Modern games:** 50-150GB each. Plan for 15-20 installed games minimum.

---

## Form Factor Guide

| Form Factor | Interface | Common In |
|---|---|---|
| **M.2 2280** | NVMe or SATA | Most boards (standard size) |
| **M.2 2242** | SATA | Small laptops |
| **M.2 22110** | NVMe | Enterprise / some Z790 boards |
| **2.5" SATA** | SATA | Old laptops, SATA bays |
| **3.5" SATA** | SATA | Desktop HDD only |

---

## Compatibility Rules

1. **M.2 NVMe requires NVMe M.2 slot** — SATA M.2 keys differ (check board spec)
2. **PCIe Gen 5 slot required for Gen 5 NVMe** — Gen 5 drive in Gen 4 slot runs at Gen 4 speed
3. **Using M.2 slots may disable SATA ports** — check motherboard manual
4. **SATA SSD in 2.5" bay** — needs SATA data cable + power cable
5. **Heatsink needed for Gen 5 NVMe** — most boards include one

---

## Quick Selection Guide

1. **Budget?** → Under $60: SATA SSD; $60+: NVMe Gen 4
2. **Primary OS/game drive?** → NVMe Gen 4, 1TB minimum
3. **Bulk media storage?** → 2-4TB HDD secondary drive
4. **Enthusiast build?** → NVMe Gen 5 only if board supports it and budget allows
5. **Laptop upgrade?** → Check form factor (2.5" SATA or M.2)
