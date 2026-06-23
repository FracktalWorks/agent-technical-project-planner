# Project Plan — Dynamic Beam Steering Optical Communication Demonstrator

**Document Type:** Stakeholder Overview  
**Date:** June 2026  
**Version:** 1.0

---

## Objective

Demonstrate a one-way free-space optical (FSO) communication link using galvanometer (galvo) beam steering, a visible red laser for safe alignment, On-Off Keying (OOK) data transmission, and a closed-loop feedback mechanism for automatic beam correction.

This demonstrator validates the foundational hardware and software capabilities needed for future constellation-class optical communication systems.

---

## Success Criteria

| # | Criterion |
|---|---|
| 1 | Beam can be steered toward the receiver using galvo mirrors |
| 2 | Beam alignment can be automatically corrected using feedback |
| 3 | One-way OOK data payload is correctly received and decoded |

---

## System Overview

The system comprises four integrated subsystems:

```
  TX NODE                          RX NODE
  ┌─────────────────────────┐      ┌──────────────────────────┐
  │  Laser Source            │      │  Compound / Fresnel Lens   │
  │  (650 nm red + 1060 nm) │      │  Photodetector Array       │
  │  OOK Modulator           │ ──▶  │  Multi-Channel TIA         │
  │  2-Axis Galvo Head       │      │  Centroid (ΔX,ΔY) Readout  │
  │  Scan Card               │      │  OOK Decoder (sum channel) │
  └───────────┴───────────┘      └──────────┴───────────────┘
               │                               │ back-channel
               │                               │ (ΔX, ΔY + decoded data)
        ┌──────▼──────────────────────────────────▼──────┐
        │         CONTROL SYSTEM (PC / MCU)            │
        │  Coarse scan · Array centroid lock · PID loop  │
        └──────────────────────────────────────────────┘
```

---

## Work Plan

### WP-1 — TX Galvo Steering & OOK Transmission

**Goal:** Build and validate the transmit node — galvo steering with red pilot laser and OOK data transmission.

| Task | Description |
|---|---|
| Hardware procurement | Source galvo head, f-theta lens, scan card, laser source |
| Galvo driver integration | Connect scan card; verify 2-axis sweep over full angular range |
| Laser & OOK modulator | Wire direct-drive TTL modulation; verify on/off switching |
| Red pilot alignment | Validate co-axial alignment of red 650 nm and IR beam; document safety SOP |
| TX control software | Implement galvo position control (XY setpoints) and OOK data framer |
| TX subsystem test | Verify beam path, steering range, and OOK eye diagram |

---

### WP-2 — RX Optics & Detection Chain

**Goal:** Build and validate the receive node — a compound/Fresnel focusing lens over a photodetector array, multi-channel TIA electronics, and OOK decode.

The focusing lens images the incoming beam to a spot on the array. The spot's position on the array directly encodes the 2D beam-pointing error (no scan required during tracking). The sum of all array elements provides the OOK data signal.

| Task | Description |
|---|---|
| Focusing lens selection | Choose compound/Fresnel lens; match focal length to detector array pitch and desired angular capture range |
| Detector array procurement | Source quadrant or NxM Si PIN (650 nm) / InGaAs (1060 nm) array |
| Multi-channel TIA board | Build 4+ channel transimpedance amplifier board (one TIA per detector element) |
| Sum-channel OOK decoder | Sum all TIA outputs for OOK signal; threshold comparator + UART decoder firmware |
| Centroid readout firmware | MCU firmware: read N ADC channels; compute centroid (\u0394X, \u0394Y) or differential position error |
| RX subsystem test | Sweep a known spot across the array; verify centroid tracks correctly; verify OOK decode |

---

### WP-3 — Feedback & Alignment Control Loop

**Goal:** Implement and characterise the closed-loop acquisition and array-centroid tracking system.

Once the beam lands anywhere on the detector array, the centroid readout gives an immediate (ΔX, ΔY) error signal. The control loop drives this error to zero using the galvo, achieving continuous closed-loop tracking without periodic re-scanning.

| Task | Description |
|---|---|
| Back-channel link | Establish USB serial link from RX MCU to TX controller; transmit (ΔX, ΔY) and decoded data |
| Coarse acquisition scan | Galvo raster scan until any array element detects signal; hand off to centroid loop |
| Centroid lock-on logic | Declare link acquired when centroid is within ±1 element pitch for 100 ms |
| Closed-loop PID tracking | Continuous galvo correction driven by array centroid error; tune PID gains |
| Loop characterisation | Measure acquisition time, centroid accuracy, and step-disturbance recovery |

---

### WP-4 — End-to-End OOK Demonstration

**Goal:** Integrate all subsystems and demonstrate the complete one-way optical link.

| Task | Description |
|---|---|
| System integration | Bring up TX, RX, and control loop simultaneously |
| Range testing | Measure bit-error rate at 0.5 m, 1 m, 2 m, and 5 m |
| Dynamic steering demo | Displace receiver; confirm automatic beam re-acquisition |
| Payload verification | Transmit known data pattern; verify correct decode end-to-end |
| Success criteria review | Document pass/fail against all three success criteria |

---

## Subsystem Summary

| Subsystem | Key Components | Notes |
|---|---|---|
| Galvo Head | 2-axis galvo mirrors + motor drivers | Mandatory; drives beam steering |
| Scan Card | ±10 V analog/digital controller | Controls galvo XY position |
| Laser Source | 650 nm red pilot + 1060 nm IR | Co-axial; red for safe alignment |
| OOK Modulator | TTL direct-drive to laser enable | Simple, no RF hardware needed |
| Compound / Fresnel Lens | Focusing optic above detector array | Maps incoming beam angle to spot position on array |
| Photodetector Array | Quadrant or NxM Si PIN / InGaAs | Provides 2D position error (ΔX, ΔY) + OOK data via sum channel |
| Multi-Channel TIA Board | 4+ channel transimpedance amplifier | One TIA per array element; sum channel feeds OOK decode |
| RX MCU | STM32 / Arduino | Centroid readout, OOK decode, back-channel reporting |
| Control PC/MCU | Raspberry Pi 4 or equivalent | Runs coarse scan, centroid PID, and OOK data framing |
| Back-Channel | USB serial or Bluetooth LE | Carries (ΔX, ΔY) position error + data from RX to TX |

---

## Key Constraints & Decisions

- **Galvo steering is mandatory** — provides the dynamic beam steering capability central to this demonstrator
- **Red pilot laser first** — all alignment is performed with the visible red laser before the IR source is enabled; this is a laser safety requirement (IEC 60825-1)
- **Detector array + focusing lens for position feedback** — a compound/Fresnel lens focuses the incoming beam to a spot on the detector array; spot position encodes 2D beam error directly, providing faster and more accurate tracking than scalar RSSI
- **OOK data on sum channel** — summing all array elements recovers the modulated signal independently of spot position; data and pointing feedback are separated by design
- **OOK modulation only** — simplest intensity modulation; no RF carrier or complex DSP required
- **Out-of-band feedback for MVP** — alignment feedback uses a separate serial link rather than a reverse optical path, keeping hardware scope manageable
- **One-way link only** — TX to RX; no full optical duplex in this phase

---

## Phase 2 Upgrade Path

The following capabilities are explicitly out of scope for this demonstrator and planned for a future phase:

- Fully optical reverse back-channel (eliminating the serial wire)
- Coarse + fine APT hierarchy (gimbal for coarse, galvo for fine)
- Higher-rate modulation (PPM, coherent BPSK)
- Atmospheric turbulence and extended outdoor range testing
- Space / radiation qualification

---

## Top Risks

| Risk | Likelihood | Impact | Mitigation |
|---|---|---|---|
| Galvo procurement lead time (4–8 weeks) | High | High | Place purchase orders on Day 1 of project |
| Laser eye hazard during IR alignment | Medium | Critical | Red-pilot-first SOP; interlocked enclosure; safety eyewear enforced |
| Red / IR beam co-axial drift | Medium | High | Verify co-axial overlap before each test session |
| Scan card software compatibility | Medium | Medium | Confirm analog ±10 V mode before purchase; use open-interface cards |
| RX detector bandwidth too low | Medium | Medium | Select TIA with BW ≥ 10× bit rate; bench-verify before integration |

---

*For the full technical plan including detailed system architecture, WBS, Gantt chart, and complete risk register, refer to the project technical documentation.*
