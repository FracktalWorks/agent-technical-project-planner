# Project Schedule — Galvo Optical Beam Steering Comms Demonstrator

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
