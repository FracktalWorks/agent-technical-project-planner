# Technical Project Plan — Galvo Optical Beam Steering Comms Demonstrator

_Generated: June 06, 2026_
_Document Version: 1.0 (Draft)_

---

## Table of Contents

1. [Executive Summary](#1-executive-summary)
2. [Project Scope & Objectives](#2-project-scope--objectives)
3. [Requirements Summary](#3-requirements-summary)
4. [Research Findings](#4-research-findings)
5. [System Architecture](#5-system-architecture)
6. [Work Breakdown Structure](#6-work-breakdown-structure)
7. [Project Schedule](#7-project-schedule)
8. [Risk Register](#8-risk-register)
9. [Resource Plan](#9-resource-plan)
10. [Quality Plan](#10-quality-plan)
11. [Communication Plan](#11-communication-plan)
12. [References](#12-references)

## 1. Executive Summary

This project delivers a **benchtop demonstrator** for one-way free-space optical (FSO) communication with active galvanometer beam steering, targeting the foundational capability required for future constellation-class optical inter-satellite and ground links.

The demonstrator integrates a 2-axis galvo scanner (with co-axial 650 nm red pilot laser and 1060 nm IR source) with an OOK-modulated data link and a low-rate closed-loop feedback mechanism for beam alignment and correction. The objective is to prove three capabilities simultaneously: (1) steered beam delivery to a receiver, (2) correct one-way OOK payload reception, and (3) feedback-driven alignment correction.

**Key deliverables:** Working TX galvo + OOK subsystem, working RX detection chain, functional closed-loop APT feedback, and a full end-to-end demonstration with measured BER at multiple ranges.

**Timeline:** ~15.5 calendar weeks (June 16 – October 2, 2026), with WP-1 (TX) and WP-2 (RX) running in parallel during weeks 1–6.

**Critical risk:** Galvo scanner procurement lead time (4–8 weeks, SCANLAB/II-VI). Purchase orders must be placed on project Day 1.

**Success criteria:** (1) Beam steers toward receiver, (2) alignment corrects via feedback loop, (3) one-way OOK payload is correctly received and decoded.

---

## 2. Project Scope & Objectives

### 2.1 Objectives

1. Demonstrate 2-axis galvo beam steering of a co-axial 650 nm / 1060 nm laser toward a fixed receiver
2. Transmit and correctly decode a one-way OOK data payload over the steered free-space link
3. Implement and characterise a low-bandwidth closed-loop feedback mechanism that corrects beam pointing using RSSI from the RX node

### 2.2 Scope

**In scope:**

- 2-axis galvo head integration with scan card
- Co-axial 650 nm red pilot laser (visible, safe) + 1060 nm IR source
- Direct-drive OOK modulation (TTL/GPIO) at 10–100 kbps
- Si PIN (red) or InGaAs (IR) photodetector + TIA receive chain
- OOK NRZ UART decode firmware
- Raster-scan acquisition + closed-loop RSSI-based tracking
- Out-of-band USB serial back-channel for RX→TX feedback
- Benchtop range: 0.5–5 m

**Out of scope (Phase 2):**

- Reverse-optical back-channel (fully optical APT)
- Coarse/fine APT hierarchy (gimbal + FSM)
- Forward error correction
- Coherent modulation (BPSK, QPSK)
- Atmospheric turbulence testing
- Radiation / space qualification

### 2.3 Success Criteria

| #    | Criterion                                 | Verification Method                                                        |
| ---- | ----------------------------------------- | -------------------------------------------------------------------------- |
| SC-1 | Beam can be steered toward receiver       | Visual confirmation with red pilot; beam profiler or burn paper            |
| SC-2 | Alignment can be corrected using feedback | Manually displace RX; verify automatic re-acquisition via galvo correction |
| SC-3 | One-way OOK payload correctly received    | Known data pattern transmitted and decoded; BER < 1×10⁻³ at 1 m            |

---

## 3. Requirements Summary

### 3.1 Functional Requirements

| ID   | Requirement                                                                                             |
| ---- | ------------------------------------------------------------------------------------------------------- |
| FR-1 | The TX subsystem shall steer a collimated laser beam in 2 axes using galvanometer mirrors               |
| FR-2 | The TX subsystem shall modulate the laser beam with OOK NRZ at a selectable rate of 9600–115200 baud    |
| FR-3 | The TX subsystem shall include a co-axial visible red (650 nm) pilot laser for alignment                |
| FR-4 | The RX subsystem shall detect and demodulate the OOK signal and decode the data payload                 |
| FR-5 | The RX subsystem shall compute an RSSI metric and report it to the TX controller via back-channel       |
| FR-6 | The control system shall perform a raster-scan acquisition to locate the RX                             |
| FR-7 | The control system shall lock onto the peak-RSSI position and maintain beam pointing                    |
| FR-8 | The control system shall accept RSSI-based correction vectors from the RX and update the galvo setpoint |

### 3.2 Non-Functional Requirements

| ID    | Requirement                                                                                 |
| ----- | ------------------------------------------------------------------------------------------- |
| NFR-1 | Acquisition time shall be < 30 seconds for the full galvo angular range                     |
| NFR-2 | Tracking update rate shall be ≥ 1 Hz                                                        |
| NFR-3 | BER at 1 m range with OOK at 9600 baud shall be < 1×10⁻³                                    |
| NFR-4 | The system shall operate within IEC 60825-1 laser safety limits; red pilot laser class ≤ 3R |
| NFR-5 | All alignment procedures shall be performed with the red pilot laser before IR enable       |
| NFR-6 | Software shall run on commodity hardware (Raspberry Pi 4 or STM32 MCU + Python host)        |

### 3.3 Constraints

| Constraint | Description                                                                                         |
| ---------- | --------------------------------------------------------------------------------------------------- |
| Hardware   | Galvo scanner with f-theta lens (1060 nm), red pilot co-axial, and compatible scan card — mandatory |
| Safety     | IEC 60825-1 compliance required; red-pilot-first alignment SOP is a hard requirement                |
| Scope      | One-direction communication only (TX→RX); no full-duplex optical path                               |
| Budget     | COTS hardware preferred; custom PCB limited to RX TIA/comparator circuit                            |
| Modulation | OOK only in MVP; no coherent modulation                                                             |
| Feedback   | Out-of-band back-channel (USB serial/BLE) acceptable for MVP                                        |

## 4. Research Findings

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

## 5. System Architecture

**Project:** Dynamic Beam Steering Optical Comms Demonstrator  
**Version:** 1.0 | **Date:** 2026-06-06

---

## 1. System Context (C4 Level 1)

```mermaid
C4Context
    title System Context — Galvo Optical Comms Demonstrator

    Person(operator, "Operator", "Runs alignment, monitors link quality, triggers test payload")

    System_Boundary(demo, "Galvo-OOK Demo System") {
        System(tx, "TX Node", "Galvo head + OOK modulator + red pilot laser + scan card")
        System(rx, "RX Node", "Receiver optics + photodetector + data decoder")
        System(ctrl, "Control PC / MCU", "Galvo position control, OOK TX, feedback processing")
    }

    Rel(operator, ctrl, "Commands, monitors")
    Rel(ctrl, tx, "Galvo ±10V commands + OOK data")
    Rel(tx, rx, "Modulated red/IR free-space beam")
    Rel(rx, ctrl, "RSSI / decoded data / alignment error (back-channel)")
```

---

## 2. Container Diagram (C4 Level 2)

```mermaid
C4Container
    title Container Diagram — TX and RX Nodes

    System_Boundary(tx_node, "TX Node") {
        Container(laser_src, "Laser Source", "650nm red + 1060nm IR co-axial", "OOK-modulated; red for alignment, IR for comms")
        Container(ook_mod, "OOK Modulator", "Direct laser drive (TTL/PWM) or AOM", "Converts data bits to optical pulses")
        Container(galvo_head, "2-Axis Galvo Head", "Galvo mirrors + motor drivers", "Steers beam in X and Y")
        Container(ftheta, "f-theta / Collimating Optic", "1060 nm AR-coated lens", "Collimates steered beam to far field")
        Container(scan_card, "Scan Card", "±10V DAC, position servo", "Controls galvo XY position")
    }

    System_Boundary(ctrl_sys, "Control PC / MCU") {
        Container(tx_ctrl, "TX Controller", "STM32 / Raspberry Pi", "Generates OOK data + galvo XY commands")
        Container(acq_sw, "Acquisition & Tracking SW", "Python / C firmware", "Raster scan → lock → closed-loop correction")
        Container(back_chan, "Back-Channel Interface", "USB Serial / BLE", "Receives RSSI / alignment error from RX")
    }

    System_Boundary(rx_node, "RX Node") {
        Container(rx_optic, "RX Collection Optic", "Lens or mirror, 25–75 mm aperture", "Collects incoming beam onto detector")
        Container(detector, "Photodetector", "Si PIN / APD + TIA", "Converts optical signal to current/voltage")
        Container(comparator, "Threshold Comparator + UART", "Analog comparator + MCU UART", "Recovers OOK bits, measures RSSI")
        Container(rx_ctrl, "RX Controller", "Arduino / STM32", "Decodes data, computes RSSI, sends feedback")
    }

    Rel(tx_ctrl, scan_card, "XY position setpoints (SPI/analog)")
    Rel(tx_ctrl, ook_mod, "OOK data (GPIO/TTL)")
    Rel(scan_card, galvo_head, "±10V servo drive")
    Rel(galvo_head, ftheta, "Steered beam")
    Rel(laser_src, ook_mod, "CW laser in")
    Rel(ook_mod, galvo_head, "Modulated beam")
    Rel(ftheta, rx_optic, "Free-space beam")
    Rel(rx_optic, detector, "Collected light")
    Rel(detector, comparator, "Analog signal")
    Rel(comparator, rx_ctrl, "Digital OOK bits + RSSI")
    Rel(rx_ctrl, back_chan, "Alignment error / RSSI")
    Rel(back_chan, acq_sw, "Feedback data")
    Rel(acq_sw, tx_ctrl, "Corrected XY setpoint")
```

---

## 3. TX Node — Detailed Block Diagram

```mermaid
block-beta
    columns 4
    A["Laser Source\n(650 nm red pilot\n+ 1060 nm IR)"] --> B["OOK Modulator\n(Direct drive TTL\nor AOM)"]
    B --> C["Beam Combiner /\nExpander (optional)"]
    C --> D["2-Axis Galvo Head\n(X mirror + Y mirror)"]
    D --> E["f-theta Lens\n(1060 nm, FL~100 mm)\nor collimating optic"]
    E --> F["Free-Space\nPropagation"]
    G["Scan Card\n(±10V DAC)"] --> D
    H["TX Controller MCU\n(STM32 / RPi)"] --> G
    H --> B
```

**Key TX design decisions:**

| Decision                     | Choice                                      | Rationale                                                    |
| ---------------------------- | ------------------------------------------- | ------------------------------------------------------------ |
| Laser modulation method      | Direct drive (TTL to laser enable pin)      | Simplest; adequate for <1 Mbps OOK                           |
| Galvo driver                 | Scan card with on-board PID servo           | Eliminates custom motor control; plug-and-play               |
| Wavelength for alignment     | 650 nm red pilot co-axial                   | Visible, safe, co-propagates with IR                         |
| f-theta vs. collimating lens | Collimating lens in reverse (beam expander) | Reduces far-field divergence; f-theta not required for comms |
| Aperture at TX               | ~5–10 mm beam diameter out of galvo         | Balances divergence vs. aperture fill                        |

---

## 4. RX Node — Detailed Block Diagram

```mermaid
block-beta
    columns 4
    A["Incoming Beam\n(free-space)"] --> B["RX Collection Lens\n(25–75 mm aperture)"]
    B --> C["Optical Filter\n(650 nm or 1060 nm BPF)"]
    C --> D["PIN Photodiode\n(Si: 650 nm / InGaAs: 1060 nm)"]
    D --> E["TIA\n(Transimpedance Amp)"]
    E --> F["Comparator\n+ AGC"]
    F --> G["UART / OOK\nDecoder MCU"]
    G --> H["RSSI + Data\nOutput"]
    H --> I["Back-Channel\n(USB Serial / BLE)"]
```

**Key RX design decisions:**

| Decision      | Choice                                      | Rationale                                        |
| ------------- | ------------------------------------------- | ------------------------------------------------ |
| Detector type | Si PIN (for 650 nm red) or InGaAs (1060 nm) | Red pilot: Si PIN ($); IR: InGaAs ($$)           |
| TIA           | OPA657 or similar wideband                  | Bandwidth >1 MHz covers 100 kbps OOK with margin |
| AGC           | Optional for MVP                            | Manual threshold setting sufficient for benchtop |
| Data framing  | UART-like (8N1) at 9600–115200 baud         | Standard, zero custom FPGA logic                 |
| RSSI output   | Peak detector on TIA output                 | Simple analog circuit; feeds back to TX          |

---

## 5. Closed-Loop Alignment / APT Architecture

```mermaid
sequenceDiagram
    participant Op as Operator
    participant TX as TX Controller
    participant GV as Galvo Head
    participant FS as Free Space
    participant RX as RX Node
    participant BC as Back-Channel

    Op->>TX: Start acquisition
    TX->>GV: Raster scan (XY sweep)
    GV->>FS: Steer beam across RX FOV
    FS->>RX: Beam incident on detector
    RX->>BC: RSSI peak detected, send (ΔX, ΔY)
    BC->>TX: Alignment correction vector
    TX->>GV: Update setpoint to peak RSSI position
    Note over TX,RX: Link acquired — begin OOK data TX
    loop Periodic tracking
        RX->>BC: RSSI drift detected
        BC->>TX: Micro-correction
        TX->>GV: Fine-adjust position
    end
```

**Control loop parameters (target):**

| Parameter                      | MVP Target                  | Notes                                          |
| ------------------------------ | --------------------------- | ---------------------------------------------- |
| Acquisition scan rate          | 10–100 Hz raster            | Galvo bandwidth >> scan rate                   |
| Acquisition field              | ±10° (full galvo range)     | Coarse search                                  |
| Lock-on criterion              | RSSI > threshold for 100 ms | Debounce false positives                       |
| Tracking update rate           | 1–10 Hz                     | Low-rate; sufficient for static/slow-moving RX |
| Position correction resolution | ~1 mrad (galvo step)        | ~1 mm spot shift at 1 m                        |
| Back-channel latency           | <100 ms (USB serial)        | Non-critical for static bench demo             |

---

## 6. Hardware-Software Partitioning

```mermaid
block-beta
    columns 2

    block:hw["Hardware"]:1
        H1["Galvo Head + Motors"]
        H2["Scan Card (analog servo)"]
        H3["Laser Source + OOK driver"]
        H4["f-theta / collimating optic"]
        H5["RX collection optic"]
        H6["PIN/APD photodiode + TIA"]
        H7["Comparator circuit"]
    end

    block:sw["Software / Firmware"]:1
        S1["Acquisition scan pattern (Python/C)"]
        S2["OOK data framer / UART TX"]
        S3["RSSI peak-finding algorithm"]
        S4["Tracking feedback loop (PID/simple delta)"]
        S5["Back-channel protocol (USB serial)"]
        S6["RX UART decoder + RSSI reporter"]
        S7["Test harness + logging"]
    end
```

---

## 7. Interface Definitions

| Interface                | Signal Type            | Connector | Notes                    |
| ------------------------ | ---------------------- | --------- | ------------------------ |
| TX MCU → Scan Card       | SPI or ±10V analog     | DB9 / BNC | XY position setpoints    |
| TX MCU → Laser driver    | TTL 3.3V GPIO          | Header    | OOK modulation           |
| RX MCU → Back-channel PC | USB CDC Serial         | USB Micro | RSSI + decoded data      |
| RX Detector → TIA        | Analog current         | PCB trace | Photodiode anode/cathode |
| TIA → Comparator         | Analog voltage 0–3.3 V | PCB trace | Level detect             |
| Comparator → RX MCU      | TTL digital            | GPIO      | OOK bit stream           |

---

## 8. Architecture Decision Records (ADR)

### ADR-001: Use Galvo Rather Than Gimbal or OPA

- **Context:** Must demonstrate dynamic beam steering for the MVP
- **Options:** Gimbal (<100 Hz), Galvo (1–10 kHz), MEMS (10–100 kHz), OPA (MHz)
- **Decision:** 2-axis galvo head
- **Rationale:** Best balance of bandwidth, aperture, cost, and driver simplicity for benchtop scale. Compatible with f-theta lens ecosystem.
- **Consequences:** Requires scan card; aperture limited to galvo clear aperture (~10 mm typical)

### ADR-002: Red Pilot Laser for Safety-Oriented Alignment

- **Context:** IR laser (1060 nm) is invisible; alignment is hazardous without visible marker
- **Decision:** Co-axial red 650 nm pilot laser
- **Rationale:** IEC 60825-1 compliance; enables safe, naked-eye alignment checks; co-propagates with IR through same optics
- **Consequences:** RX must detect both wavelengths or switch between pilot (alignment) and IR (comms)

### ADR-003: Out-of-Band USB Serial Back-Channel for MVP

- **Context:** Full reverse-optical APT doubles hardware; MVP scope is proof-of-concept
- **Decision:** USB serial (or BLE) back-channel for RX→TX feedback
- **Rationale:** Dramatically reduces HW complexity; proves closed-loop control concept; optical back-channel is Phase 2 upgrade
- **Consequences:** Not a fully optical link in MVP; acceptable for lab demonstration

### ADR-004: OOK NRZ at Low Rate (10–100 kbps)

- **Context:** Modulation must be simple enough for a single MCU with no FPGA
- **Decision:** OOK NRZ with UART framing
- **Rationale:** Zero additional RF/optical complexity; standard UART peripheral on any MCU; adequate for payload proof
- **Consequences:** Low throughput; no FEC; acceptable for MVP scope

### ADR-005: Single-Stage Feedback (No Coarse/Fine Split)

- **Context:** Full APT uses coarse gimbal + fine FSM; adds cost and complexity
- **Decision:** Single galvo for both coarse acquisition and fine tracking
- **Rationale:** At benchtop range (1–5 m) and low dynamics, galvo angular resolution is sufficient for both roles
- **Consequences:** Performance degrades at longer range or with vibration; coarse/fine split is Phase 2 upgrade

## 6. Work Breakdown Structure

_Generated: June 06, 2026 | Revised: project-specific_

---

## WBS Overview

| WBS ID | Work Package                                 | Description                                                      | PERT Estimate (weeks) |
| ------ | -------------------------------------------- | ---------------------------------------------------------------- | --------------------- |
| **1**  | **Concept & Requirements**                   |                                                                  | **2.1 w**             |
| 1.1    | System Requirements Specification            | Functional + non-functional reqs; laser safety constraints       | 0.5 w                 |
| 1.2    | Trade Study: Hardware Selection              | Galvo vendor, scan card, detector, MCU selection; BoM draft      | 1.0 w                 |
| 1.3    | Laser Safety Plan                            | IEC 60825-1 classification, PPE, interlocks, alignment SOP       | 0.5 w                 |
| 1.4    | Concept of Operations (ConOps)               | Define TX/RX bench layout, alignment workflow, test scenarios    | 0.5 w                 |
| **2**  | **TX Hardware Bring-up (WP-1)**              | Galvo steering + red-laser OOK TX integration                    | **4.2 w**             |
| 2.1    | Procurement & Incoming Inspection            | Galvo head + f-theta lens, scan card, laser; verify specs        | 1.0 w                 |
| 2.2    | Scan Card / Galvo Driver Integration         | Wire scan card, verify ±10V servo, confirm XY sweep              | 1.0 w                 |
| 2.3    | Laser Source & OOK Modulator Build           | Direct-drive TTL modulation; verify extinction ratio             | 1.0 w                 |
| 2.4    | Red Pilot Alignment SOP Validation           | Co-axial align red pilot and IR beam; document procedure         | 0.5 w                 |
| 2.5    | TX Software — OOK Data Generator             | UART framer, OOK GPIO drive; loopback test                       | 1.0 w                 |
| 2.6    | TX Software — Galvo Position Control         | XY setpoint API; ramp + step-response characterisation           | 1.0 w                 |
| 2.7    | TX Subsystem Test                            | Beam path verify; OOK eye diagram; red pilot co-alignment        | 0.5 w                 |
| **3**  | **RX Hardware Bring-up (WP-2)**              | RX optics + detector + detection chain integration               | **3.2 w**             |
| 3.1    | RX Optics Selection & Mount                  | Choose collection lens aperture; mount on optical rail           | 0.5 w                 |
| 3.2    | Photodetector + TIA Assembly                 | Si PIN (650 nm) or InGaAs (1060 nm); TIA build + test            | 1.0 w                 |
| 3.3    | Comparator + UART Decode Circuit             | Threshold comparator; noise margin characterisation              | 0.5 w                 |
| 3.4    | RX Firmware — OOK Decoder & RSSI             | UART RX firmware; RSSI peak-detector readout                     | 1.0 w                 |
| 3.5    | RX Subsystem Test                            | Bench sensitivity test; BER vs. optical power                    | 0.5 w                 |
| **4**  | **Feedback & Alignment Control Loop (WP-3)** | Closed-loop acquisition + tracking                               | **4.2 w**             |
| 4.1    | Back-Channel Implementation                  | USB serial (or BLE) link RX MCU → TX control PC                  | 0.5 w                 |
| 4.2    | Acquisition Algorithm — Raster Scan          | Galvo scan pattern; RSSI sampling; peak-finding                  | 1.0 w                 |
| 4.3    | Lock-On & Beam Hold Logic                    | RSSI threshold latch; scan → hold mode transition                | 0.5 w                 |
| 4.4    | Closed-Loop Tracking (Delta Correction)      | RSSI drift detection; micro-correction to galvo setpoint         | 1.0 w                 |
| 4.5    | Control Loop Characterisation                | Measure acquisition time, hold accuracy, correction range        | 1.0 w                 |
| 4.6    | Alignment SOP Integration Test               | Red-laser pre-align → IR hand-over; document procedure           | 0.5 w                 |
| **5**  | **End-to-End OOK Demo (WP-4)**               | Full one-way OOK over steered beam                               | **2.7 w**             |
| 5.1    | System Integration Bring-up                  | TX + RX + control loop running simultaneously                    | 0.5 w                 |
| 5.2    | BER vs. Range Characterisation               | BER at 0.5, 1, 2, 5 m; record at each distance                   | 1.0 w                 |
| 5.3    | Dynamic Steering Demo                        | Move RX; verify beam re-acquisition via feedback loop            | 1.0 w                 |
| 5.4    | Payload Data Test                            | Send known pattern; verify decode; log results                   | 0.5 w                 |
| 5.5    | Success Criteria Review                      | Verify against three success criteria; document pass/fail        | 0.5 w                 |
| **6**  | **Documentation & Closeout**                 |                                                                  | **1.6 w**             |
| 6.1    | Test Report                                  | BER, acquisition time, tracking accuracy measurements            | 0.5 w                 |
| 6.2    | Hardware Design Package                      | Schematics, BoM, mounts, wiring diagrams                         | 0.5 w                 |
| 6.3    | Software Package                             | Firmware source, Python control scripts, README                  | 0.5 w                 |
| 6.4    | Lessons Learned & Phase 2 Roadmap            | Issues captured; Phase 2 upgrade path (IR, optical back-channel) | 0.5 w                 |

---

## WBS Tree

```
Galvo Optical Beam Steering Comms Demonstrator
├── 1  Concept & Requirements (2.1 w PERT)
│   ├── 1.1  System Requirements Specification
│   ├── 1.2  Trade Study: Hardware Selection + BoM
│   ├── 1.3  Laser Safety Plan (IEC 60825-1)
│   └── 1.4  Concept of Operations (ConOps)
│
├── 2  TX Hardware Bring-up / WP-1 (4.2 w PERT)
│   ├── 2.1  Procurement & Incoming Inspection
│   ├── 2.2  Scan Card / Galvo Driver Integration
│   ├── 2.3  Laser Source & OOK Modulator Build
│   ├── 2.4  Red Pilot Alignment SOP Validation ★ Safety Gate
│   ├── 2.5  TX Software — OOK Data Generator
│   ├── 2.6  TX Software — Galvo Position Control
│   └── 2.7  TX Subsystem Test
│
├── 3  RX Hardware Bring-up / WP-2 (3.2 w PERT) [parallel with 2]
│   ├── 3.1  RX Optics Selection & Mount
│   ├── 3.2  Photodetector + TIA Assembly
│   ├── 3.3  Comparator + UART Decode Circuit
│   ├── 3.4  RX Firmware — OOK Decoder & RSSI
│   └── 3.5  RX Subsystem Test
│
├── 4  Feedback & Alignment Control Loop / WP-3 (4.2 w PERT)
│   ├── 4.1  Back-Channel Implementation (USB/BLE)
│   ├── 4.2  Acquisition Algorithm — Raster Scan
│   ├── 4.3  Lock-On & Beam Hold Logic
│   ├── 4.4  Closed-Loop Tracking (Delta Correction)
│   ├── 4.5  Control Loop Characterisation
│   └── 4.6  Alignment SOP Integration Test ★ Safety Gate
│
├── 5  End-to-End OOK Demo / WP-4 (2.7 w PERT)
│   ├── 5.1  System Integration Bring-up
│   ├── 5.2  BER vs. Range Characterisation
│   ├── 5.3  Dynamic Steering Demo
│   ├── 5.4  Payload Data Test
│   └── 5.5  Success Criteria Review ★ Go/No-Go Gate
│
└── 6  Documentation & Closeout (1.6 w PERT)
    ├── 6.1  Test Report
    ├── 6.2  Hardware Design Package
    ├── 6.3  Software Package
    └── 6.4  Lessons Learned & Phase 2 Roadmap
```

---

## Effort Summary

| Phase                           | Optimistic | Most Likely | Pessimistic | PERT       |
| ------------------------------- | ---------- | ----------- | ----------- | ---------- |
| 1. Concept & Requirements       | 1.5 w      | 2.0 w       | 3.0 w       | **2.1 w**  |
| 2. TX Hardware Bring-up (WP-1)  | 3.0 w      | 4.0 w       | 6.0 w       | **4.2 w**  |
| 3. RX Hardware Bring-up (WP-2)  | 2.0 w      | 3.0 w       | 5.0 w       | **3.2 w**  |
| 4. Feedback Control Loop (WP-3) | 3.0 w      | 4.0 w       | 6.0 w       | **4.2 w**  |
| 5. End-to-End OOK Demo (WP-4)   | 2.0 w      | 2.5 w       | 4.0 w       | **2.7 w**  |
| 6. Documentation & Closeout     | 1.0 w      | 1.5 w       | 2.5 w       | **1.6 w**  |
| **Total**                       | **12.5 w** | **17.0 w**  | **26.5 w**  | **18.0 w** |

> WP-1 and WP-2 can run in parallel. Realistic elapsed time (1 engineer): **~14–16 weeks**.

---

## Key Dependencies

| Predecessor                   | Successor                     | Type | Notes                        |
| ----------------------------- | ----------------------------- | ---- | ---------------------------- |
| 1.2 Hardware Selection        | 2.1 Procurement               | FS   | BoM must be approved first   |
| 2.2 Scan Card Integration     | 2.6 Galvo Position Control SW | FS   | HW needed before SW          |
| 2.3 OOK Modulator Build       | 2.5 OOK Data Generator SW     | SS   | Can develop in parallel      |
| 2.7 TX Subsystem Test         | 4.1 Back-Channel              | FS   | TX must work before APT loop |
| 3.5 RX Subsystem Test         | 4.1 Back-Channel              | FS   | RX must work before APT loop |
| 4.3 Lock-On Logic             | 4.4 Closed-Loop Tracking      | FS   | Lock required before track   |
| 4.6 Alignment SOP Integration | 5.1 System Integration        | FS   | Safety gate before full demo |
| 5.5 Success Criteria Review   | 6.1 Test Report               | FS   | Must complete demo first     |

## Notes

- ★ Safety Gate items require laser safety sign-off before proceeding
- WP-1 and WP-2 are independent and can run in parallel, saving ~3 weeks elapsed time
- Phase 4 (feedback loop) depends on both WP-1 and WP-2 being complete
- Phase 2 upgrades (optical back-channel, IR wavelength, coarse/fine APT) are out of MVP scope
- Customize work packages based on your specific project requirements

<!-- COPILOT: Customize this WBS based on the specific project requirements. -->
<!-- Add, remove, or modify work packages as needed. Update duration estimates -->
<!-- based on team capacity and project constraints. -->

## 7. Project Schedule

_Generated: June 06, 2026 | Revised: parallel WP-1/WP-2 structure_  
_Project Start: June 16, 2026 | Target Completion: October 2, 2026 (~15.5 weeks)_

---

## Gantt Chart

```mermaid
gantt
    title Galvo Optical Beam Steering Comms Demonstrator — Project Schedule
    dateFormat  YYYY-MM-DD
    axisFormat  %b %d

    section Phase 1 · Requirements
    System Req Spec           :p1_1, 2026-06-16, 4d
    HW Trade Study + BoM      :p1_2, after p1_1, 7d
    Laser Safety Plan         :p1_3, after p1_1, 5d
    ConOps                    :p1_4, after p1_2, 3d

    section WP-1 · TX Hardware [parallel]
    Procurement (lead time)   :crit, p2_1, 2026-06-23, 7d
    Scan Card / Galvo Driver  :p2_2, after p2_1, 7d
    OOK Modulator Build       :p2_3, after p2_1, 7d
    Red Pilot Alignment SOP   :milestone, p2_4, after p2_2, 1d
    TX SW — OOK Generator     :p2_5, after p2_3, 5d
    TX SW — Galvo Position Ctrl:p2_6, after p2_2, 7d
    TX Subsystem Test         :p2_7, after p2_6, 3d

    section WP-2 · RX Hardware [parallel]
    RX Optics Selection/Mount :p3_1, 2026-06-23, 4d
    Detector + TIA Assembly   :p3_2, after p3_1, 7d
    Comparator + UART Circuit :p3_3, after p3_2, 4d
    RX Firmware — Decoder/RSSI:p3_4, after p3_3, 5d
    RX Subsystem Test         :p3_5, after p3_4, 3d

    section WP-3 · Feedback Loop
    Back-Channel (USB/BLE)    :p4_1, 2026-08-04, 4d
    Acquisition Raster Scan   :p4_2, after p4_1, 7d
    Lock-On & Hold Logic      :p4_3, after p4_2, 4d
    Closed-Loop Tracking      :p4_4, after p4_3, 7d
    Control Loop Characterise :p4_5, after p4_4, 5d
    Alignment SOP Int Test    :milestone, p4_6, after p4_5, 1d

    section WP-4 · End-to-End Demo
    System Integration Bring-up:p5_1, after p4_6, 4d
    BER vs Range              :p5_2, after p5_1, 5d
    Dynamic Steering Demo     :p5_3, after p5_2, 5d
    Payload Data Test         :p5_4, after p5_3, 3d
    Success Criteria Review   :milestone, p5_5, after p5_4, 1d

    section Closeout
    Test Report               :p6_1, after p5_5, 4d
    HW Design Package         :p6_2, after p5_5, 3d
    Software Package          :p6_3, after p5_5, 3d
    Lessons Learned + Phase 2 :p6_4, after p6_1, 3d
```

---

## Milestones

| #   | Milestone                        | Target Date | Gate Criteria                                      |
| --- | -------------------------------- | ----------- | -------------------------------------------------- |
| M1  | Requirements Baseline            | 2026-06-26  | SRS signed off; Safety Plan approved               |
| M2  | Procurement Released             | 2026-06-30  | BoM approved; POs placed                           |
| M3  | ★ Red Pilot Safety Gate          | 2026-07-17  | Alignment SOP validated; laser safety sign-off     |
| M4  | TX Subsystem Ready               | 2026-07-24  | OOK eye diagram OK; galvo XY sweep confirmed       |
| M5  | RX Subsystem Ready               | 2026-07-24  | BER < 1×10⁻³ at direct illumination                |
| M6  | Feedback Loop Characterised      | 2026-08-28  | Acquisition time measured; tracking hold confirmed |
| M7  | ★ Alignment SOP Integration Gate | 2026-08-29  | Full IR hand-over from red pilot documented        |
| M8  | ★ End-to-End Demo Complete       | 2026-09-25  | All 3 success criteria met                         |
| M9  | Project Closeout                 | 2026-10-02  | All deliverables delivered                         |

---

## Timeline Summary

| Phase                  | Start          | End            | Duration          |
| ---------------------- | -------------- | -------------- | ----------------- |
| Phase 1 — Requirements | 2026-06-16     | 2026-06-26     | ~2 w              |
| WP-1 — TX Hardware     | 2026-06-23     | 2026-07-24     | ~4.5 w (parallel) |
| WP-2 — RX Hardware     | 2026-06-23     | 2026-07-24     | ~4.5 w (parallel) |
| WP-3 — Feedback Loop   | 2026-08-04     | 2026-08-29     | ~3.5 w            |
| WP-4 — End-to-End Demo | 2026-08-31     | 2026-09-25     | ~3.5 w            |
| Closeout               | 2026-09-25     | 2026-10-02     | ~1 w              |
| **Total (calendar)**   | **2026-06-16** | **2026-10-02** | **~15.5 weeks**   |

> ⚠️ **Procurement lead time (WP-1 task 2.1) is the critical path driver.** Galvo scanners from SCANLAB/II-VI may have 2–4 week lead time. Place POs on Day 1.

---

## Critical Path

```
[Requirements] → [Procurement (lead time)] → [Scan Card / Galvo Integration]
  → [Galvo Position Control SW] → [TX Subsystem Test]
    → [Back-Channel Implementation] → [Acquisition Algorithm]
      → [Lock-On Logic] → [Closed-Loop Tracking] → [Control Loop Characterise]
        → [System Integration] → [BER Test] → [Dynamic Demo]
          → [Success Criteria Review] → [Closeout]
```

RX hardware (WP-2) is **off the critical path** if run in parallel — it has ~0.5 week float relative to WP-1.

---

## Resource Plan (1 Engineer)

| Week  | Focus                                                  |
| ----- | ------------------------------------------------------ |
| 1–2   | Requirements, safety plan, BoM, place orders           |
| 3–6   | TX + RX hardware bring-up in parallel (alternate days) |
| 7–10  | Feedback loop implementation and characterisation      |
| 11–14 | End-to-end integration, BER tests, demo                |
| 15    | Documentation, test report, phase 2 roadmap            |

<!-- COPILOT: Adjust dates if procurement lead time changes -->

---

## Gantt Chart

`mermaid
gantt
title Galvo Optical Beam Steering Comms Demonstrator — Project Schedule
dateFormat YYYY-MM-DD
axisFormat %b %Y

    section Concept & Requirements
    System Requirements Specification  :t1_1, 2026-06-16, 14d
    Trade Study: Hardware Selection  :t1_2, 2026-06-30, 14d
    Laser Safety Plan  :t1_3, 2026-07-14, 14d
    Concept of Operations (ConOps)  :t1_4, 2026-07-28, 14d
    section System Architecture & Design
    Procurement & Incoming Inspection  :t2_1, 2026-08-11, 14d
    Scan Card / Galvo Driver Integration  :t2_2, 2026-08-25, 14d
    Laser Source & OOK Modulator Build  :t2_3, 2026-09-08, 14d
    Red Pilot Alignment SOP Validation  :t2_4, 2026-09-22, 14d
    TX Software — OOK Data Generator  :t2_5, 2026-10-06, 14d
    TX Software — Galvo Position Control  :t2_6, 2026-10-20, 14d
    TX Subsystem Test  :t2_7, 2026-11-03, 14d
    section Hardware Development
    RX Optics Selection & Mount  :t3_1, 2026-11-17, 14d
    Photodetector + TIA Assembly  :t3_2, 2026-12-01, 14d
    Comparator + UART Decode Circuit  :t3_3, 2026-12-15, 14d
    RX Firmware — OOK Decoder & RSSI  :t3_4, 2026-12-29, 14d
    RX Subsystem Test  :t3_5, 2027-01-12, 14d
    section Software Development
    Back-Channel Implementation  :t4_1, 2027-01-26, 14d
    Acquisition Algorithm — Raster Scan  :t4_2, 2027-02-09, 14d
    Lock-On & Beam Hold Logic  :t4_3, 2027-02-23, 14d
    Closed-Loop Tracking (Delta Correction)  :t4_4, 2027-03-09, 14d
    Control Loop Characterisation  :t4_5, 2027-03-23, 14d
    Alignment SOP Integration Test  :t4_6, 2027-04-06, 14d
    section Integration & Test
    System Integration Bring-up  :t5_1, 2027-04-20, 14d
    BER vs. Range Characterisation  :t5_2, 2027-05-04, 14d
    Dynamic Steering Demo  :t5_3, 2027-05-18, 14d
    Payload Data Test  :t5_4, 2027-06-01, 14d
    Success Criteria Review  :t5_5, 2027-06-15, 14d
    section Verification & Validation
    Test Report  :t6_1, 2027-06-29, 14d
    Hardware Design Package  :t6_2, 2027-07-13, 14d
    Software Package  :t6_3, 2027-07-27, 14d
    Lessons Learned & Phase 2 Roadmap  :t6_4, 2027-08-10, 14d

`

## Milestones

| Milestone                  | Target Date | Dependencies                        | Status  |
| -------------------------- | ----------- | ----------------------------------- | ------- |
| Requirements Baseline      | 2026-07-14  | Requirements Specification complete | Planned |
| System Design Review (SDR) | 2026-10-20  | Architecture approved               | Planned |
| HW Prototype Ready         | 2027-01-12  | First hardware available            | Planned |
| SW Alpha Release           | 2027-03-09  | Core software functional            | Planned |
| Integration Complete       | 2027-06-01  | System integrated                   | Planned |
| Verification Complete      | 2027-07-13  | All requirements verified           | Planned |
| Production Release         | TBD         | Ready for deployment                | Planned |

## Timeline Summary

- **Start Date:** 2026-06-16
- **End Date:** 2027-08-24
- **Total Duration:** 434 days (~62.0 weeks)

## Critical Path Notes

- Hardware (Phase 3) and Software (Phase 4) run **in parallel**
- Integration (Phase 5) is the convergence point — delays in either HW or SW cascade here
- Budget buffer time before major milestones (typically 1-2 weeks)
- External dependencies (component procurement, regulatory review) are not shown — add these

<!-- COPILOT: Customize task durations, dependencies, and milestones based on -->
<!-- the specific project requirements and team capacity. Add resource assignments. -->

## 8. Risk Register

_Generated: June 06, 2026_
_Domain: photonics, free-space optical, electro-optics_

---

## Risk Matrix

|                            | **Low Impact (1)** | **Medium Impact (2)** | **High Impact (3)** | **Critical Impact (4)** |
| -------------------------- | ------------------ | --------------------- | ------------------- | ----------------------- |
| **High Probability (3)**   | 3 — Medium         | 6 — High              | 9 — Critical        | 12 — Critical           |
| **Medium Probability (2)** | 2 — Low            | 4 — Medium            | 6 — High            | 8 — High                |
| **Low Probability (1)**    | 1 — Low            | 2 — Low               | 3 — Medium          | 4 — Medium              |

## Risk Register

### Technical Risks

| ID  | Risk                       | Description                                             | Prob | Impact | Score        | Strategy | Mitigation / Contingency                                                                                    |
| --- | -------------------------- | ------------------------------------------------------- | ---- | ------ | ------------ | -------- | ----------------------------------------------------------------------------------------------------------- |
| T1  | Technology Maturity        | Selected technology/components may not be mature enough | 2    | 3      | 6 (High)     | Mitigate | Conduct early prototyping and proof-of-concept; have fallback technology identified                         |
| T2  | Integration Complexity     | HW-SW integration more complex than anticipated         | 3    | 3      | 9 (Critical) | Mitigate | Plan dedicated integration sprints; create integration test plan early; use hardware-in-the-loop simulation |
| T3  | Performance Shortfall      | System fails to meet performance requirements           | 2    | 3      | 6 (High)     | Mitigate | Define performance budgets early; conduct incremental performance testing; have optimization plan           |
| T4  | Interface Incompatibility  | Subsystem interfaces don't work as specified            | 2    | 2      | 4 (Medium)   | Mitigate | Formal ICD reviews; interface testing with stubs/mocks early in development                                 |
| T5  | Algorithm / Model Accuracy | ML/control algorithms don't achieve target accuracy     | 2    | 3      | 6 (High)     | Mitigate | Use simulation environment; define minimum acceptable metrics; plan multiple algorithm iterations           |

### Schedule Risks

| ID  | Risk                  | Description                                               | Prob | Impact | Score        | Strategy | Mitigation / Contingency                                                               |
| --- | --------------------- | --------------------------------------------------------- | ---- | ------ | ------------ | -------- | -------------------------------------------------------------------------------------- |
| S1  | Component Lead Times  | Critical components have long or unpredictable lead times | 3    | 3      | 9 (Critical) | Mitigate | Order long-lead items immediately; identify alternate suppliers; maintain buffer stock |
| S2  | Scope Creep           | Requirements grow beyond original scope                   | 3    | 2      | 6 (High)     | Avoid    | Baseline requirements; formal change control process; regular scope reviews            |
| S3  | Resource Availability | Key team members unavailable when needed                  | 2    | 2      | 4 (Medium)   | Mitigate | Cross-training; document knowledge; identify backup resources                          |
| S4  | Testing Delays        | Testing takes longer than planned due to defects          | 3    | 2      | 6 (High)     | Mitigate | Incremental testing; automated test suites; allocate 20-30% buffer for test phase      |

### Cost Risks

| ID  | Risk                  | Description                                                   | Prob | Impact | Score      | Strategy | Mitigation / Contingency                                                         |
| --- | --------------------- | ------------------------------------------------------------- | ---- | ------ | ---------- | -------- | -------------------------------------------------------------------------------- |
| C1  | Hardware Cost Overrun | Component costs exceed budget (price increases, redesigns)    | 2    | 2      | 4 (Medium) | Mitigate | Get firm quotes early; design for cost; have value-engineering plan              |
| C2  | Tooling & Licensing   | Unexpected tooling, software licenses, or certification costs | 2    | 2      | 4 (Medium) | Transfer | Assess all tool requirements upfront; prefer open-source where possible          |
| C3  | Rework Costs          | Design flaws require expensive rework                         | 2    | 3      | 6 (High)   | Mitigate | Formal design reviews (PDR, CDR); simulation before fabrication; prototype early |

### External Risks

| ID  | Risk                         | Description                                         | Prob | Impact | Score      | Strategy | Mitigation / Contingency                                                        |
| --- | ---------------------------- | --------------------------------------------------- | ---- | ------ | ---------- | -------- | ------------------------------------------------------------------------------- |
| E1  | Supply Chain Disruption      | Key supplier unable to deliver                      | 2    | 3      | 6 (High)   | Mitigate | Dual-source critical components; maintain safety stock; monitor supplier health |
| E2  | Regulatory Changes           | New regulations impact design requirements          | 1    | 3      | 3 (Medium) | Accept   | Monitor regulatory landscape; design with margin for compliance changes         |
| E3  | Vendor / Subcontractor Delay | Third-party deliverables arrive late or substandard | 2    | 2      | 4 (Medium) | Mitigate | Clear SLAs and milestones; regular vendor check-ins; penalty clauses            |

### Safety Risks

| ID  | Risk                          | Description                                      | Prob | Impact | Score      | Strategy | Mitigation / Contingency                                                                 |
| --- | ----------------------------- | ------------------------------------------------ | ---- | ------ | ---------- | -------- | ---------------------------------------------------------------------------------------- |
| SF1 | Failure Mode Not Identified   | Undiscovered failure mode causes safety incident | 1    | 4      | 4 (Medium) | Mitigate | Conduct FMEA/FMECA; hazard analysis; independent safety review                           |
| SF2 | Insufficient Testing Coverage | Safety-critical function not adequately tested   | 1    | 4      | 4 (Medium) | Mitigate | Requirements traceability matrix; 100% coverage for safety requirements; independent V&V |

### Domain-Specific Risks (Galvo + FSO + Laser)

| ID  | Risk                                              | Description                                                                                       | Prob | Impact | Score        | Strategy     | Mitigation / Contingency                                                                                                             |
| --- | ------------------------------------------------- | ------------------------------------------------------------------------------------------------- | ---- | ------ | ------------ | ------------ | ------------------------------------------------------------------------------------------------------------------------------------ |
| LS1 | Laser Eye Hazard During Alignment                 | Beam in open path before alignment SOP completed; IR 1060 nm invisible                            | 2    | 4      | 8 (High)     | **Avoid**    | Mandatory red pilot pre-alignment before IR enable; interlocked enclosure for IR; IEC 60825-1 signage; laser safety eyewear enforced |
| LS2 | Red ↔ IR Co-axial Misalignment                    | Red pilot and IR beam diverge over distance (temperature, mechanical); false alignment confidence | 2    | 3      | 6 (High)     | Mitigate     | Verify co-axial overlap at target range before each test session; document beam walk                                                 |
| GV1 | Galvo Runaway / Controller Fault                  | Scan card fault causes galvo to slew to mechanical limit; potential mirror damage                 | 1    | 3      | 3 (Medium)   | Mitigate     | Software limits on XY command range; hardware end-stop monitor; emergency laser interlock                                            |
| GV2 | Scan Card Compatibility                           | Purchased scan card may require vendor-specific SDK; incompatible with Python/STM32 control       | 2    | 2      | 4 (Medium)   | Mitigate     | Verify ±10 V analog command mode availability before procurement; use SCANLAB RTC6 or equivalent with open analog interface          |
| GV3 | Galvo Long Lead Time                              | SCANLAB / II-VI galvo units have 4–8 week lead times; critical path risk                          | 3    | 3      | 9 (Critical) | **Mitigate** | Place PO on project day 1; identify backup vendor (Sino-Galvo, Nutfield, Thorlabs GVS002)                                            |
| OP1 | Beam Divergence Too Large                         | If beam diverges excessively at 5 m, SNR at RX drops below threshold; demo range limited          | 2    | 2      | 4 (Medium)   | Mitigate     | Calculate far-field divergence from beam waist; add beam expander if needed; verify at 1 m first                                     |
| OP2 | Detector Bandwidth Insufficient                   | TIA bandwidth limits OOK rate; saturates or rings at target baud rate                             | 2    | 2      | 4 (Medium)   | Mitigate     | Select TIA (OPA657 or similar) with BW ≥ 10× bit rate; verify with signal generator before integration                               |
| AP1 | APT Lock-On Fails Due to Multipath / Scatter      | Ambient light or scatter causes false RSSI peaks; acquisition loop locks on wrong spot            | 2    | 2      | 4 (Medium)   | Mitigate     | Add optical bandpass filter at RX; run tests in low-ambient-light conditions for MVP; add optical chopping in Phase 2                |
| AP2 | Back-Channel Latency Exceeds Tracking Requirement | USB serial latency >100 ms causes tracking correction to lag; beam walks off                      | 1    | 2      | 2 (Low)      | Accept       | USB CDC serial latency is typically <10 ms; acceptable for static bench demo; note as Phase 2 improvement area                       |

## Risk Monitoring Plan

| Review Frequency | Activity                                    |
| ---------------- | ------------------------------------------- |
| Weekly           | Review top-5 risks in standup               |
| Bi-weekly        | Update risk scores and mitigation status    |
| Monthly          | Full risk register review with stakeholders |
| At Phase Gates   | Formal risk assessment before gate approval |

<!-- COPILOT: Customize risks based on the specific project domain, technology -->
<!-- choices, and constraints. Add domain-specific risks and update probabilities -->
<!-- and impacts based on project context. -->

## 9. Resource Plan

<!-- COPILOT: Create resource plan based on WBS and team constraints -->
<!-- Include: team structure, roles, skills needed, allocation percentage -->

### 9.1 Team Structure

| Role             | Responsibility                                        | Allocation | Skills Required              |
| ---------------- | ----------------------------------------------------- | ---------- | ---------------------------- |
| Project Lead     | Overall project management, stakeholder communication | 100%       | Systems engineering, PM      |
| Systems Engineer | Architecture, integration, V&V                        | 100%       | Systems design, multi-domain |
| HW Engineer      | Electronics design, PCB, prototyping                  | 100%       | EE, PCB design, DFM          |
| SW Engineer      | Firmware, application software                        | 100%       | Embedded C/C++, RTOS         |
| Test Engineer    | Test planning, execution, automation                  | 50-100%    | Test automation, HIL         |

## 10. Quality Plan

### 10.1 Verification Approach (V-Model)

`mermaid
graph LR
    A[Requirements] --> B[System Design]
    B --> C[Detailed Design]
    C --> D[Implementation]
    D --> E[Unit Testing]
    E --> F[Integration Testing]
    F --> G[System Testing]
    G --> H[Acceptance Testing]
    A -.-> H
    B -.-> G
    C -.-> F
`

### 10.2 Review Gates

| Gate                              | Purpose                            | Entry Criteria                                   |
| --------------------------------- | ---------------------------------- | ------------------------------------------------ |
| SRR (System Requirements Review)  | Validate requirements completeness | All stakeholder needs captured                   |
| PDR (Preliminary Design Review)   | Review system architecture         | Architecture documented, trade studies complete  |
| CDR (Critical Design Review)      | Review detailed design             | Detailed design complete, all interfaces defined |
| TRR (Test Readiness Review)       | Confirm ready for V&V              | All tests written, test environment ready        |
| PRR (Production Readiness Review) | Ready for production               | All V&V passed, production docs ready            |

## 11. Communication Plan

| Meeting            | Frequency     | Attendees         | Purpose                            |
| ------------------ | ------------- | ----------------- | ---------------------------------- |
| Daily Standup      | Daily         | Core team         | Status, blockers                   |
| Technical Review   | Weekly        | Engineering team  | Design decisions, technical issues |
| Stakeholder Update | Bi-weekly     | PM + stakeholders | Progress, risks, decisions needed  |
| Phase Gate Review  | Per milestone | All + reviewers   | Formal go/no-go decision           |

## 12. References

_See [references.md](references.md) — run generate_project_plan.py --mode references to compile_

---

_End of Technical Project Plan — Galvo Optical Beam Steering Comms Demonstrator_
