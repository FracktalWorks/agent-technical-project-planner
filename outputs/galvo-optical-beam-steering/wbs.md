# Work Breakdown Structure — Galvo Optical Beam Steering Comms Demonstrator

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
| **3**  | **RX Hardware Bring-up (WP-2)**              | RX optics + detector array + detection chain integration         | **3.8 w**             |
| 3.1    | RX Focusing Lens Selection & Mount           | Select compound/Fresnel lens; match focal length to array pitch and angular capture range | 0.5 w |
| 3.2    | Detector Array Procurement & Assembly        | Source quadrant or NxM Si/InGaAs array; solder to TIA board | 1.0 w |
| 3.3    | Multi-Channel TIA Board Build                | 4+ channel TIA (OPA657 or equiv.); PCB layout or protoboard | 1.0 w |
| 3.4    | Sum-Channel Comparator + UART Decode         | Sum all TIA outputs for OOK; threshold comparator; UART decoder | 0.5 w |
| 3.5    | Array Centroid / Differential Readout FW     | MCU firmware: read N ADC channels; compute (ΔX, ΔY) centroid or differential | 1.0 w |
| 3.6    | RX Subsystem Test                            | Bench test: sweep spot across array; verify centroid tracks; verify OOK decode | 0.5 w |
| **4**  | **Feedback & Alignment Control Loop (WP-3)** | Closed-loop acquisition + array-driven tracking                  | **3.7 w**             |
| 4.1    | Back-Channel Implementation                  | USB serial (or BLE) link RX MCU → TX control PC; send (ΔX, ΔY) + data | 0.5 w |
| 4.2    | Acquisition Algorithm — Coarse Raster Scan   | Galvo scan until any array element fires; hand off to centroid loop | 0.5 w |
| 4.3    | Centroid-Based Lock-On Logic                 | Declare lock when centroid (ΔX, ΔY) within ±1 element pitch for 100 ms | 0.5 w |
| 4.4    | Closed-Loop Tracking (Array Centroid PID)    | Continuous (ΔX, ΔY) correction to galvo setpoint; tune PID gains | 1.0 w |
| 4.5    | Control Loop Characterisation                | Measure acquisition time, centroid accuracy, step-disturbance response | 1.0 w |
| 4.6    | Alignment SOP Integration Test               | Red-laser pre-align → IR hand-over; document procedure | 0.5 w |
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
├── 3  RX Hardware Bring-up / WP-2 (3.8 w PERT) [parallel with 2]
│   ├── 3.1  RX Focusing Lens Selection & Mount
│   ├── 3.2  Detector Array Procurement & Assembly
│   ├── 3.3  Multi-Channel TIA Board Build
│   ├── 3.4  Sum-Channel Comparator + UART Decode
│   ├── 3.5  Array Centroid / Differential Readout FW
│   └── 3.6  RX Subsystem Test
│
├── 4  Feedback & Alignment Control Loop / WP-3 (3.7 w PERT)
│   ├── 4.1  Back-Channel Implementation (USB/BLE, sends ΔX ΔY)
│   ├── 4.2  Acquisition Algorithm — Coarse Raster Scan
│   ├── 4.3  Centroid-Based Lock-On Logic
│   ├── 4.4  Closed-Loop Tracking (Array Centroid PID)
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
| 3. RX Hardware Bring-up (WP-2)  | 2.5 w      | 3.5 w       | 5.5 w       | **3.8 w**  |
| 4. Feedback Control Loop (WP-3) | 2.5 w      | 3.5 w       | 5.0 w       | **3.7 w**  |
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
