---
name: pc-parts-ram
description: Deep knowledge of RAM — DDR4 vs DDR5, speed ratings, CAS latency timings, dual-channel, capacity recommendations, and compatibility with CPUs/motherboards. Use when helping users choose or compare memory.
origin: custom
---

# PC Parts — RAM (Memory)

Expert knowledge on RAM for PC builds including DDR4/DDR5, speeds, timings, and compatibility rules.

## When to Activate

- User is choosing RAM for a PC build
- User asks about DDR4 vs DDR5
- User asks about RAM speed, timings, or XMP/EXPO
- User needs to understand dual-channel vs single-channel
- User asks about RAM capacity recommendations

---

## Core RAM Specs

| Spec | What It Means | Why It Matters |
|---|---|---|
| **DDR Generation** | DDR4 vs DDR5 | Platform-dependent; not cross-compatible |
| **Speed (MT/s)** | Megatransfers per second (e.g., DDR4-3200) | Higher = more bandwidth |
| **CAS Latency (CL)** | Cycles before data is delivered (CL16, CL36) | Lower = less latency |
| **Capacity** | GB per stick | More = handles larger workloads |
| **Channels** | Dual-channel (2 sticks) vs single | Dual ~15-20% better bandwidth |
| **XMP / EXPO** | Factory OC profile (Intel XMP, AMD EXPO) | Enables rated speed from JEDEC default |
| **JEDEC Default** | Safe baseline speed (DDR4-2133/2400, DDR5-4800) | What RAM runs at without XMP |

---

## DDR4 vs DDR5

| Feature | DDR4 | DDR5 |
|---|---|---|
| **Base speed** | 2133-3200 MT/s | 4800-6400 MT/s |
| **Typical XMP speed** | 3200-4000 MT/s | 6000-7200 MT/s |
| **Voltage** | 1.35V typical | 1.1V JEDEC, 1.35-1.45V XMP |
| **On-die ECC** | No | Yes (improves stability) |
| **Capacity per stick** | Up to 32GB common | Up to 48GB/64GB available |
| **Price** | Cheap (mature) | More expensive but dropping |
| **Platform** | Intel 10-14th Gen (some), AMD AM4 | Intel 12-14th Gen (some), AM5, Arrow Lake |
| **Latency** | Lower absolute latency | Higher absolute latency but more bandwidth |

**Rule:** Check your motherboard spec — it will say DDR4 or DDR5, never both.

---

## Platform Memory Compatibility

| Platform | Memory Type |
|---|---|
| Intel LGA1700 (12th/13th/14th Gen) | DDR4 OR DDR5 (check board spec) |
| Intel LGA1851 (Arrow Lake) | DDR5 only |
| AMD AM4 (Ryzen 1000-5000) | DDR4 only |
| AMD AM5 (Ryzen 7000-9000) | DDR5 only |

---

## Speed Recommendations

### DDR4 (AM4 / LGA1700 DDR4 boards)
| Use Case | Minimum | Recommended | Sweet Spot |
|---|---|---|---|
| Gaming | DDR4-3200 CL16 | DDR4-3600 CL16 | DDR4-3600 CL16 |
| Productivity | DDR4-3200 CL16 | DDR4-3600 CL16 | DDR4-4000 CL18 |
| AMD Ryzen (FCLK) | DDR4-3600 | DDR4-3733 CL16 | DDR4-3600 (1:1 FCLK) |

### DDR5 (AM5 / LGA1700 DDR5 / LGA1851)
| Use Case | Minimum | Recommended | Sweet Spot |
|---|---|---|---|
| Gaming | DDR5-5600 | DDR5-6000 | DDR5-6000 CL30 |
| Productivity | DDR5-5600 | DDR5-6400 | DDR5-6400 CL32 |
| AMD Ryzen 7000/9000 | DDR5-5600 | DDR5-6000 EXPO | DDR5-6000 CL30 (1:1 UCLK) |

---

## CAS Latency — Understanding Timings

RAM timings format: **CL-tRCD-tRP-tRAS** (e.g., 16-18-18-36)

- **CL (CAS Latency)** — most important; lower is faster
- **True latency (ns) = (CL / speed_MHz) × 2000**

| RAM | True Latency |
|---|---|
| DDR4-3600 CL16 | 8.9 ns |
| DDR4-4000 CL18 | 9.0 ns |
| DDR5-6000 CL30 | 10.0 ns |
| DDR5-7200 CL36 | 10.0 ns |

Higher speed with proportionally higher CL doesn't improve real latency — prioritize CL/speed ratio.

---

## Capacity Guide

| Use Case | Minimum | Recommended |
|---|---|---|
| Light gaming (esports) | 8GB | 16GB |
| General gaming | 16GB | 16GB |
| Gaming + streaming | 16GB | 32GB |
| Content creation (video/3D) | 32GB | 64GB |
| Professional / AI workloads | 64GB | 128GB |
| General everyday computing | 8GB | 16GB |

**Note:** 16GB dual-channel (2×8GB) outperforms 16GB single-channel (1×16GB) — always use matched pairs.

---

## Dual-Channel Rules

- **Always buy in matched pairs** for dual-channel (same kit, same speed, same brand)
- Install in the correct slots — usually A2+B2 (slots 2 and 4) on ATX boards
- Check motherboard manual for dual-channel slot layout
- Mixing different RAM kits can work but may reduce speed or cause instability

---

## XMP / EXPO Setup

1. Enter BIOS after boot
2. Find "DRAM Frequency" or "XMP/EXPO Profile"
3. Select the XMP (Intel) or EXPO (AMD) profile
4. Save and reboot
5. Verify in Windows Task Manager → Performance → Memory (check speed)

**Without XMP/EXPO enabled**, DDR4-3600 kits run at DDR4-2133 and DDR5-6000 kits run at DDR5-4800.

---

## Compatibility Rules

1. **DDR4 ≠ DDR5** — different physical notch; cannot mix or swap
2. **Speed cap:** RAM runs at the lowest speed of any stick in the system
3. **Capacity cap:** Check motherboard max capacity (typically 64GB or 128GB)
4. **Slot count:** 2-slot boards = 2 DIMMs max; 4-slot boards allow 4 DIMMs
5. **Mixed kits:** If adding a second kit, match speed and timings exactly; run XMP manually

---

## Quick Selection Guide

1. **What platform?** → determines DDR4 vs DDR5
2. **What's the use case?** → determines capacity
3. **Gaming priority?** → DDR4-3600 CL16 or DDR5-6000 CL30 sweet spots
4. **AMD Ryzen AM4?** → DDR4-3600 for perfect FCLK 1:1 ratio
5. **AMD Ryzen AM5?** → DDR5-6000 EXPO for 1:1 UCLK ratio
