# Research Summary — Galvo-Steered Optical Beam Steering Communication Demonstrator

**Project:** Dynamic Beam Steering Optical Comms Demonstrator (Galvo + OOK + Red Laser)  
**Date:** 2026-06-06  
**Research Depth:** Medium

---

## 1. Technology Landscape

### 1.1 Free-Space Optical (FSO) Communication Overview

Free-space optical (FSO) communication transmits modulated laser beams through open space. Key benefits over RF:

- Unlicensed spectrum, no interference
- High potential data rates (Gbps at scale)
- Narrow beam = inherent physical security

For this demonstrator, the relevant operating regime is **short-range, low-rate, one-way OOK** with emphasis on **beam steering proof** rather than throughput.

**Key finding:** FSO systems at all scales share the same three sub-problems: (1) Modulation/demodulation, (2) Optics/beam shaping, and (3) Acquisition-Pointing-Tracking (APT). This project deliberately decouples them into testable MVP work packages.

---

### 1.2 Galvanometer Scanners as Beam Steerers

Galvo mirrors are the dominant actuator for high-speed, repeatable 2-axis beam steering in the 1–10 kHz mechanical bandwidth range. Key characteristics:

| Parameter              | Typical Value | Relevance to this project             |
| ---------------------- | ------------- | ------------------------------------- |
| Angular range          | ±20° optical  | Sufficient for benchtop LoS alignment |
| Step response          | <1 ms         | Enables kHz-rate position corrections |
| Position repeatability | <10 µrad      | Sufficient for mm-scale spot at 1–5 m |
| Driver/scan card       | Analog ±10 V  | Standard DAC-compatible interface     |

**f-theta lens:** Converts angular displacement to linear position at the focal plane with linear mapping (y = f·θ). At 1060 nm design wavelength, a typical 100 mm FL f-theta lens produces a ~50 µm focused spot. For beam steering comms, the lens is used in **reverse** — the receiver sits in the far field and the galvo steers the collimated (pre-focus) beam toward it.

**Red pilot laser:** The co-axial 650 nm red pilot laser (standard on many galvo heads from SCANLAB, II-VI/Synrad, Thorlabs) is essential for:

- Visible alignment without IR viewer
- Safe wavelength for benchtop work under standard laser safety protocols
- Functional beam path proxy (co-propagates with 1060 nm)

**Prior art — MOEMS / alternative steerers:**

> "MOEMS-based lens-assisted beam steering for free-space optical communication" (TechRxiv, 2022) demonstrates a micro-mirror approach. Galvos offer higher reliability, larger aperture, and simpler driver electronics at benchtop scale, making them the preferred choice here. [1]

---

### 1.3 On-Off Keying (OOK) Modulation

OOK is the simplest intensity-modulation scheme: laser ON = logic 1, laser OFF = logic 0.

**Why OOK for this MVP:**

- Direct-drive with a single transistor or AOM/EOM
- No carrier, no IQ modulator
- Receiver = single photodiode + comparator
- Standard synchronous or asynchronous framing (e.g., UART-like at low rates)

**Typical bit rates for lab demo:** 1 kbps – 1 Mbps is adequate. At 10 kbps, a simple microcontroller (STM32, Arduino) handles both TX framing and RX data recovery without FPGA.

**Key reference:** The indoor FSO demo by Koonen et al. (Eindhoven, published KIVI 2024) uses pencil-beam steering with separate APT and data channels. Our simpler approach collapses these into a single OOK channel with embedded frame markers for alignment feedback. [2]

---

### 1.4 Acquisition, Pointing and Tracking (APT) / Feedback Loop

APT is the hardest sub-problem. Literature consistently identifies it as the primary engineering challenge:

> "The APT device stands out with its low-diffraction optical design and a highly efficient 4-stage closed-loop feedback control system." — SPIE News, 2025 [3]

For the **MVP scope** (low-rate, short-range, visible red laser), the APT loop can be dramatically simplified:

| Full APT (satellite)      | MVP APT (this project)            |
| ------------------------- | --------------------------------- |
| 4-stage coarse/fine       | 1-stage coarse (galvo only)       |
| Sub-µrad pointing         | ~mrad pointing (mm-spot at 1–5 m) |
| Beacon + feedback laser   | Embedded OOK frame markers        |
| Real-time FPGA            | Microcontroller or PC             |
| Autonomous re-acquisition | Manual or scripted scan           |

**Feedback mechanism:** RX detects loss-of-signal; a low-bandwidth back-channel (second RF link, USB serial, or even same fiber/cable for lab bench) sends a correction vector (ΔX, ΔY) or RSSI to the TX controller. The TX galvo updates its setpoint. This "dumb" feedback proves the closed-loop concept before investing in full reverse-optical-path feedback.

**Survey reference:** Kaur et al., "A Survey on Acquisition, Tracking, and Pointing Mechanisms for FSO Communications" (IEEE COMST, 2018) is the canonical reference for ATP architecture patterns. [4]

---

### 1.5 Industry and Constellation Context

Laser inter-satellite links (ISLs) and ground-to-satellite optical comms are maturing rapidly:

- SpaceX Starlink, Amazon Kuiper, SES O3b all deploying optical ISLs
- TESAT, Mynaric, SA Photonics producing commercial laser terminals
- Key trend: all use galvo or MEMS + larger aperture for coarse/fine APT hierarchy

> "Laser Communication Terminals Spark a Silent Revolution" — Photonics Spectra, Sept 2025 [5]

This project's galvo demonstrator is an accessible entry point to validate the steering + comms integration before investing in larger aperture / higher-power constellation-class hardware.

---

## 2. Standards and Compliance Considerations

| Area                           | Relevant Standard | Notes                                                                     |
| ------------------------------ | ----------------- | ------------------------------------------------------------------------- |
| Laser safety                   | IEC 60825-1:2014  | Red 650 nm visible laser; Class 2 or 3R typical for benchtop power levels |
| EMC                            | IEC 61000         | Galvo drive electronics; use shielded cabling                             |
| Optical fiber safety (if used) | IEC 60825-2       | Only if fiber-coupled source                                              |
| Aerospace (if extended)        | MIL-STD-810       | Vibration/thermal not in MVP scope                                        |

**Safety-first alignment workflow with visible red pilot laser is a hard requirement — matches IEC 60825-1 intent.**

---

## 3. Key Technology Choices and Trade-offs

### Galvo vs. Alternatives for MVP

| Technology                 | Bandwidth  | Cost | Complexity         | Verdict              |
| -------------------------- | ---------- | ---- | ------------------ | -------------------- |
| Galvo (2-axis)             | 1–10 kHz   | $$$  | Low–Medium         | **SELECTED**         |
| MEMS mirror                | 10–100 kHz | $$   | Medium (packaging) | Overkill for MVP     |
| OPA (optical phased array) | MHz        | $$$$ | High               | Research only        |
| Gimbal / pan-tilt          | <100 Hz    | $    | Low                | Too slow for dynamic |

### OOK vs. Alternatives

| Modulation         | Rate   | RX Complexity  | Verdict          |
| ------------------ | ------ | -------------- | ---------------- |
| OOK (NRZ)          | Low    | Minimal        | **SELECTED**     |
| PPM                | Medium | Low            | Next step        |
| BPSK/QPSK coherent | High   | High (LO, DSP) | Out of MVP scope |

### Feedback Channel

| Approach                             | Pros                    | Cons                   |
| ------------------------------------ | ----------------------- | ---------------------- |
| Out-of-band USB/serial               | Simple, zero optical HW | Not fully optical      |
| Embedded OOK frame + software decode | Minimal HW              | Software complexity    |
| Reverse optical path                 | Fully optical           | Doubles HW requirement |

**MVP choice:** Out-of-band USB/serial or BLE back-channel. Proves the loop concept; upgrade to optical back-channel in Phase 2.

---

## 4. Prior Art Summary

| Reference                                   | Key Result                                                      | Relevance                                            |
| ------------------------------------------- | --------------------------------------------------------------- | ---------------------------------------------------- |
| Koonen et al., indoor FSO (Optica AO, 2023) | Dynamic indoor FSO with beam steering + passive beacons         | Direct prior art; shows FSO + steering integration   |
| MOEMS lens-assisted FSO (TechRxiv, 2022)    | MOEMS micro-mirror for FSO; demonstrates lens-assisted approach | Shows alternative to galvo; validates lens choice    |
| Kaur et al. ATP survey (IEEE COMST, 2018)   | Comprehensive ATP survey; taxonomy of pointing architectures    | Foundation reference for APT design choices          |
| Miniaturized FSO APT (SPIE, 2025)           | 4-stage closed-loop, low-diffraction design                     | Shows full-scale APT; informs MVP simplification     |
| NASA OPA report (NTRS, 2005)                | 2D LCoS OPA for FSO; early beam steering study                  | Shows non-galvo alternatives; validates galvo choice |

---

## 5. Recommended Architecture for MVP

Based on research:

1. **TX chain:** Red pilot laser co-axial with 1060 nm source → OOK modulator (direct laser drive or AOM) → 2-axis galvo head → f-theta or collimating optics → free-space to RX
2. **RX chain:** Collimating RX lens → PIN/APD photodiode → TIA + comparator → UART/SPI decode → alignment RSSI output
3. **Control loop:** TX microcontroller (STM32 or Raspberry Pi) drives scan card via ±10 V DAC; receives RSSI/alignment correction over back-channel (USB serial); executes raster scan acquisition then hold-and-track
4. **Modulation:** 10–100 kbps OOK NRZ; UART framing; no forward error correction in MVP

---

## 6. References

[1] "MOEMS-based Lens-Assisted Beam Steering for Free-Space Optical Communication," TechRxiv, 2022. https://www.techrxiv.org/doi/pdf/10.36227/techrxiv.20063438

[2] T. Koonen et al., "Dynamic indoor free-space optical communication enabled by beam steering," _Applied Optics_, 2023. https://pubmed.ncbi.nlm.nih.gov/37132876/  
Also: KIVI Telecom Webinar slides, 2024. https://kivi.nl/_Resources/Persistent/e/1/6/a/e16a28c6eacaa1528296292cdebf810fdfb80874/high-cap-owc-by-directed-narrow-beams-kivi-telecom-webinar-ton-koonen-241016-v2.pdf

[3] "Miniaturized FSO breakthrough unlocks high-speed wireless communication anywhere," SPIE News, 2025. https://spie.org/news/miniaturized-fso-breakthrough-unlocks-high-speed-wireless-communication-anywhere

[4] R. Kaur et al., "A Survey on Acquisition, Tracking, and Pointing Mechanisms for Free-Space Optical Communications," IEEE COMST, 2018. https://web.njit.edu/~rojasces/publications/2018kayrocomst.pdf

[5] "Laser Communication Terminals Spark a Silent Revolution," _Photonics Spectra_, Sept 2025. https://www.photonics.com/Articles/Laser-Communication-Terminals-Spark-a-Silent/a70691

[6] "High-speed free-space optical communication using standard fiber communication," _Advanced Photonics Nexus_, 2023. https://www.spiedigitallibrary.org/journals/advanced-photonics-nexus/volume-2/issue-06/065001

[7] "Laser Beam Steering/shaping for Free Space Optical Communication," NASA NTRS, 2005. https://ntrs.nasa.gov/citations/20050051758

[8] Thorlabs F-Theta Scan Lenses (1064 nm). https://www.thorlabs.com/f-theta-scan-lenses

[9] SCANLAB Scan Lenses product page. https://www.scanlab.de/en/products/scan-components/scan-lenses

[10] "Development of multitarget acquisition, pointing, and tracking system," 2018. (CrossRef, Google Scholar)
