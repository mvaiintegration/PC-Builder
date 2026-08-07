---
name: pc-parts-overview
description: Master PC building guide — orchestrates all PC parts skills (CPU, GPU, RAM, motherboard, storage, PSU, cooling, case) to guide users through a complete build. The primary entry point for any PC building task.
origin: custom
---

# PC Parts — Master Build Guide

The primary skill for guiding users through complete PC builds. Orchestrates all component knowledge to produce optimized, compatible part lists.

## When to Activate

- User says "help me build a PC" or "I want to build a gaming PC"
- User asks for a full parts list or recommendations
- User has a budget and wants optimized component choices
- User wants to understand how all PC parts work together
- User is comparing complete builds

---

## The 8 Core PC Components

Every desktop PC consists of these components:

| # | Component | Role | Companion Skill |
|---|---|---|---|
| 1 | **CPU** | Processes all instructions | `pc-parts-cpu` |
| 2 | **GPU** | Renders graphics / AI workloads | `pc-parts-gpu` |
| 3 | **RAM** | Short-term fast memory | `pc-parts-ram` |
| 4 | **Motherboard** | Connects all components | `pc-parts-motherboard` |
| 5 | **Storage** | Long-term data storage | `pc-parts-storage` |
| 6 | **PSU** | Provides power to all parts | `pc-parts-psu` |
| 7 | **CPU Cooler** | Keeps CPU at safe temperature | `pc-parts-cooling` |
| 8 | **Case** | Houses all components | `pc-parts-case` |

Optional: Monitor, Keyboard, Mouse, Speakers, Headset, WiFi card, Sound card, Capture card.

---

## How Parts Interact

```
POWER FLOW:
PSU → Motherboard (24-pin) → All components via board
PSU → CPU (8-pin EPS)
PSU → GPU (6+2 or 16-pin 12VHPWR)
PSU → Storage (SATA power or via M.2 slot)

DATA FLOW:
CPU ↔ Motherboard (socket) ↔ RAM (DIMM slots)
CPU ↔ PCIe lanes → GPU (PCIe x16 slot)
CPU/Chipset ↔ NVMe SSD (M.2 slot)
CPU/Chipset ↔ SATA SSDs/HDDs (SATA ports)
```

---

## Build Process

### Step 1: Define Goals

Ask the user:
1. **Primary use?**
   - Gaming → prioritize GPU + fast storage
   - Video editing → prioritize CPU cores + RAM + storage
   - 3D rendering → prioritize CPU (many cores) + RAM
   - Everyday computing → budget-friendly, balanced
   - AI/ML → prioritize GPU VRAM

2. **Target resolution and refresh rate?**
   - 1080p/60fps → budget GPU
   - 1080p/144fps+ → mid-range GPU
   - 1440p/144fps → high-end GPU
   - 4K → very high-end GPU

3. **Total budget?** (USD)
   - Under $500: Budget build
   - $500-$800: Entry gaming
   - $800-$1200: Mid-range gaming
   - $1200-$1800: High-end gaming
   - $1800-$2500: Enthusiast
   - $2500+: No-compromise

4. **Any existing parts to reuse?** (locks certain choices)

---

### Step 2: Budget Allocation

Typical budget splits for a gaming PC:

| Budget | GPU | CPU | RAM | Storage | Mobo | PSU | Cooler | Case |
|---|---|---|---|---|---|---|---|---|
| $500 | 40% | 18% | 10% | 10% | 10% | 7% | 3% | 5% |
| $800 | 45% | 15% | 9% | 9% | 10% | 6% | 3% | 5% |
| $1200 | 45% | 17% | 8% | 8% | 10% | 6% | 3% | 5% |
| $1800 | 45% | 17% | 7% | 8% | 10% | 6% | 3% | 5% |

**GPU gets the most money in a gaming build.** It's the single biggest performance lever.

---

### Step 3: Recommended Builds by Budget

#### Budget Gaming (~$600)
| Part | Component |
|---|---|
| CPU | AMD Ryzen 5 5600X |
| GPU | NVIDIA RTX 4060 |
| RAM | 16GB DDR4-3600 CL16 |
| Motherboard | MSI B550-A Pro |
| Storage | 1TB NVMe Gen 3 |
| PSU | Corsair CX650M (650W 80+ Bronze) |
| Cooler | Deepcool AK400 |
| Case | Fractal Meshify C |

#### Mid-Range Gaming (~$1,000)
| Part | Component |
|---|---|
| CPU | Intel Core i5-14600K |
| GPU | NVIDIA RTX 4070 Super |
| RAM | 32GB DDR4-3600 CL16 |
| Motherboard | MSI MAG Z790 Tomahawk |
| Storage | 1TB NVMe Gen 4 (Samsung 990 Pro) |
| PSU | Corsair RM750e (750W 80+ Gold) |
| Cooler | Deepcool AK620 |
| Case | Lian Li Lancool III |

#### High-End Gaming (~$1,800)
| Part | Component |
|---|---|
| CPU | AMD Ryzen 7 9800X3D |
| GPU | NVIDIA RTX 4080 Super |
| RAM | 32GB DDR5-6000 CL30 |
| Motherboard | ASUS ROG Strix X670E-F |
| Storage | 2TB NVMe Gen 4 (WD Black SN850X) |
| PSU | Seasonic Focus GX-850 (850W 80+ Gold) |
| Cooler | Noctua NH-D15 or Arctic 360 AIO |
| Case | Fractal Torrent |

---

### Step 4: Verify Compatibility

Use `pc-parts-compatibility` skill to verify:
- [ ] CPU socket matches motherboard
- [ ] RAM type (DDR4/5) matches platform
- [ ] GPU fits case
- [ ] PSU wattage sufficient
- [ ] Cooler fits case and is socket-compatible
- [ ] All M.2/SATA needs met

---

### Step 5: Shopping

Use `microcenter-scraper` to find prices and availability:
- Search by exact part name on Microcenter
- Check for open-box deals (same performance, 10-20% savings)
- Look for combo deals (CPU + motherboard bundles)
- Verify in-store availability if near a location

---

## Performance Hierarchy

For gaming, performance impact order (highest to lowest):
1. **GPU** — 60-70% of gaming performance
2. **CPU** — important for high FPS at 1080p; less at 4K
3. **RAM** — speed/capacity matters; dual-channel essential
4. **Storage** — fast NVMe = faster load times; no FPS impact
5. **Cooling** — affects sustained performance (throttling)
6. **Motherboard** — minimal direct performance impact
7. **PSU** — stability; no performance gain from overpaying
8. **Case** — thermals affect sustained performance slightly

---

## Parts List Output Format

When generating a parts list, always include:

```
PC BUILD — [Build Name] — [Budget]

CPU:         [Brand Model] - $[price]
GPU:         [Brand Model] - $[price]
RAM:         [Kit] [speed] [capacity] - $[price]
Motherboard: [Brand Model] [chipset] - $[price]
Storage:     [Brand Model] [capacity] - $[price]
PSU:         [Brand Model] [wattage] [rating] - $[price]
Cooler:      [Brand Model] - $[price]
Case:        [Brand Model] - $[price]
─────────────────────────────────────
TOTAL:       $[total]

COMPATIBILITY: ✅ Verified
ESTIMATED PERFORMANCE: [1080p/1440p/4K @ Xfps in [target games]]
```
