# Risk Register — Galvo Optical Beam Steering Comms Demonstrator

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
