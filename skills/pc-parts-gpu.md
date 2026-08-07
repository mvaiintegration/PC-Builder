---
name: pc-parts-gpu
description: Deep knowledge of GPUs — VRAM, shader cores, ray tracing, DLSS/FSR, NVIDIA vs AMD vs Intel comparison, power requirements, and resolution tiers. Use when helping users choose or compare graphics cards.
origin: custom
---

# PC Parts — GPU (Graphics Card)

Expert knowledge on GPUs for gaming, creative work, and AI, including specs, resolution tiers, and brand comparison.

## When to Activate

- User is choosing a GPU for a PC build
- User asks about NVIDIA RTX vs AMD RX vs Intel Arc
- User asks about ray tracing, DLSS, FSR, or XeSS
- User needs to understand VRAM requirements
- User asks about GPU power connectors or PCIe slot requirements

---

## Core GPU Specs

| Spec | What It Means | Why It Matters |
|---|---|---|
| **VRAM** | Dedicated video memory (GDDR6/6X) | More = higher resolution textures, larger models |
| **CUDA Cores (NVIDIA)** | Parallel shader processors | More = faster rendering |
| **Stream Processors (AMD)** | AMD's equivalent of CUDA cores | Not directly comparable to NVIDIA counts |
| **TDP / TBP** | Total Board Power (watts) | Drives PSU requirement |
| **PCIe Generation** | PCIe 4.0 or 5.0 x16 slot | Backwards compatible; PCIe 5.0 GPUs work in PCIe 4.0 slots |
| **Memory Bandwidth** | GB/s transfer rate | Critical for 4K and high-refresh gaming |
| **RT Cores (NVIDIA)** | Dedicated ray-tracing hardware | NVIDIA RTX 40xx has 3rd gen; significantly faster than AMD |
| **Tensor Cores (NVIDIA)** | AI/DLSS acceleration | Enables DLSS 3 Frame Generation |

---

## Current GPU Generations (2025)

### NVIDIA GeForce RTX 50 Series (Blackwell)
| GPU | VRAM | TDP | Target |
|---|---|---|---|
| RTX 5090 | 32GB GDDR7 | 575W | Enthusiast 4K/8K |
| RTX 5080 | 16GB GDDR7 | 360W | 4K High-End |
| RTX 5070 Ti | 16GB GDDR7 | 300W | 4K Mid-High |
| RTX 5070 | 12GB GDDR7 | 250W | 1440p/4K |
| RTX 5060 Ti | 16GB GDDR7 | 180W | 1080p/1440p |

### NVIDIA GeForce RTX 40 Series (Ada Lovelace) — Available Now
| GPU | VRAM | TDP | Target |
|---|---|---|---|
| RTX 4090 | 24GB GDDR6X | 450W | 4K Ultra / AI |
| RTX 4080 Super | 16GB GDDR6X | 320W | 4K High-End |
| RTX 4070 Ti Super | 16GB GDDR6X | 285W | 4K |
| RTX 4070 Super | 12GB GDDR6X | 220W | 1440p |
| RTX 4060 Ti | 8GB/16GB | 165W | 1080p/1440p |
| RTX 4060 | 8GB GDDR6 | 115W | 1080p Budget |

### AMD Radeon RX 9000 Series (RDNA 4)
| GPU | VRAM | TDP | Target |
|---|---|---|---|
| RX 9070 XT | 16GB GDDR6 | 304W | 1440p/4K |
| RX 9070 | 16GB GDDR6 | 220W | 1440p |

### AMD Radeon RX 7000 Series (RDNA 3)
| GPU | VRAM | TDP | Target |
|---|---|---|---|
| RX 7900 XTX | 24GB GDDR6 | 355W | 4K Competitor |
| RX 7900 XT | 20GB GDDR6 | 315W | 4K |
| RX 7800 XT | 16GB GDDR6 | 263W | 1440p |
| RX 7700 XT | 12GB GDDR6 | 245W | 1440p Budget |
| RX 7600 | 8GB GDDR6 | 165W | 1080p |

### Intel Arc B-Series (Battlemage)
| GPU | VRAM | TDP | Target |
|---|---|---|---|
| Arc B580 | 12GB GDDR6 | 190W | 1080p/1440p Budget |
| Arc B570 | 10GB GDDR6 | 150W | 1080p |

---

## NVIDIA vs AMD vs Intel — Direct Comparison

| Category | NVIDIA RTX 40/50 | AMD RX 7000/9000 | Intel Arc B-Series |
|---|---|---|---|
| **Rasterization** | Excellent | Excellent | Good |
| **Ray Tracing** | Best (RT Cores gen 3) | Good (RDNA 4 improved) | Decent |
| **DLSS 3** | Yes (Frame Gen, best quality) | No (use FSR 3 instead) | XeSS (competitive quality) |
| **FSR 3** | Supported | Native | Supported |
| **Driver stability** | Excellent | Improved significantly | Still maturing |
| **VRAM per dollar** | Lower | Higher (better value) | Best value |
| **AI/ML workloads** | Best (CUDA ecosystem) | Limited | Limited |
| **Power efficiency** | RTX 4060 Ti excellent; RTX 4090 less so | RDNA 4 very efficient | Efficient |
| **Price/performance** | Premium pricing | Better value mid-range | Best budget value |

---

## Resolution Tier Guide

| Resolution | Target FPS | GPU Tier |
|---|---|---|
| 1080p / 60fps | Casual gaming | RTX 4060, RX 7600, Arc B580 |
| 1080p / 144fps+ | Competitive | RTX 4060 Ti, RX 7700 XT |
| 1440p / 60-100fps | Quality gaming | RTX 4070, RX 7800 XT |
| 1440p / 144fps+ | High refresh | RTX 4070 Super, RX 9070 |
| 4K / 60fps | Cinematic quality | RTX 4080 Super, RX 7900 XTX |
| 4K / 120fps+ | Enthusiast | RTX 4090, RTX 5080 |

---

## VRAM Requirements by Use Case

| Use Case | Minimum VRAM | Recommended |
|---|---|---|
| 1080p Gaming | 8GB | 8GB |
| 1440p Gaming | 10GB | 12GB |
| 4K Gaming | 12GB | 16GB |
| AI Image Generation (SD) | 8GB | 12-16GB |
| AI LLM Local (7B models) | 8GB | 12GB |
| 3D Rendering (Blender) | 8GB | 16GB+ |
| Video Editing (4K) | 8GB | 16GB |

---

## Compatibility Rules

1. **PCIe x16 slot required** — all desktop GPUs; PCIe 4.0/5.0 backwards compatible
2. **PSU wattage:** Add GPU TDP + CPU TDP + 100W overhead = minimum PSU
3. **Power connectors:** RTX 40 series uses 16-pin (12VHPWR) adapter; verify PSU has adapter or native 16-pin
4. **Physical clearance:** Check GPU length vs case max GPU length
5. **PCIe slot spacing:** 2-3 slot height is standard; check case 

---

## Quick Selection Guide

1. **Budget first** → sets the GPU tier
2. **Target resolution** → determines minimum GPU requirement
3. **Ray tracing / DLSS needed?** → lean NVIDIA
4. **VRAM priority?** → lean AMD or Intel Arc (better $/GB)
5. **PSU check** → must support GPU TDP
