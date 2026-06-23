# Project Schedule — AI Agent Workflow Orchestration Platform

*Generated: May 16, 2026 | Start: June 1, 2026 | Target GA: June 2027*

---

## Gantt Chart

```mermaid
gantt
    title AI Agent Workflow Orchestration Platform — Project Schedule
    dateFormat  YYYY-MM-DD
    axisFormat  %b %Y

    section Phase 1: Foundation
    Stakeholder Workshops & Requirements        :t1_1, 2026-06-01, 7d
    Architecture Design & ADRs                 :t1_2, 2026-06-08, 14d
    Multi-Tenancy & Security Design            :t1_3, 2026-06-08, 14d
    Infrastructure-as-Code Setup               :t1_4, 2026-06-15, 14d
    Dev Environment & Standards                :t1_5, 2026-06-08, 7d
    milestone SRR — Architecture Review        :m1, 2026-06-29, 0d

    section Phase 2: Core Backend (Squad A)
    Control Plane API                          :t2_1, 2026-06-29, 28d
    Auth Service Integration                   :t2_2, 2026-06-29, 14d
    Workflow Definition Engine                 :t2_3, 2026-07-13, 21d
    Tool Registry Service                      :t2_4, 2026-07-13, 21d
    Audit Log Service                          :t2_5, 2026-08-03, 14d
    Backend Unit & Integration Tests           :t2_6, 2026-08-17, 14d
    milestone PDR — Backend Alpha              :m2, 2026-08-31, 0d

    section Phase 3: Execution Engine (Squad B)
    Temporal Server Setup                      :t3_1, 2026-06-29, 7d
    Workflow DAG Interpreter                   :t3_2, 2026-07-06, 28d
    Tool Dispatcher & Container Runtime        :t3_3, 2026-07-27, 21d
    LLM Activity Worker                        :t3_4, 2026-08-17, 14d
    State Management & Retry Logic             :t3_5, 2026-08-31, 14d
    HITL Service                               :t3_6, 2026-08-31, 21d
    Execution Engine Load Testing              :t3_7, 2026-09-21, 7d
    milestone CDR — Execution Engine Ready     :m3, 2026-09-28, 0d

    section Phase 4: Trigger Layer (Squad B)
    Trigger Router Service                     :t4_1, 2026-08-03, 14d
    Email Trigger (SES / IMAP)                 :t4_2, 2026-08-17, 14d
    WhatsApp Business API Integration          :t4_3, 2026-08-17, 14d
    HTTP Webhook Trigger                       :t4_4, 2026-08-31, 7d
    Cron / Scheduled Trigger                   :t4_5, 2026-08-31, 7d
    Slack & Teams Trigger                      :t4_6, 2026-09-07, 7d
    Trigger Latency Testing (<2s)              :t4_7, 2026-09-14, 7d
    milestone Trigger Layer Complete           :m4, 2026-09-21, 0d

    section Phase 5: Frontend (Squad C)
    Frontend Architecture & Design System      :t5_1, 2026-06-29, 7d
    Auth & Tenant Onboarding UI                :t5_2, 2026-07-06, 14d
    Workflow Designer (DAG Canvas)             :t5_3, 2026-08-03, 28d
    Tool Registry UI                           :t5_4, 2026-08-31, 14d
    Agent Management UI                        :t5_5, 2026-08-31, 14d
    Execution Monitor (real-time)              :t5_6, 2026-09-14, 21d
    HITL Approval UI                           :t5_7, 2026-10-05, 14d
    Audit Log & Analytics UI                   :t5_8, 2026-10-05, 14d
    Frontend E2E Testing                       :t5_9, 2026-10-19, 14d
    milestone Frontend Beta                    :m5, 2026-11-02, 0d

    section Phase 6: Integration & Hardening
    End-to-End Integration Testing             :t6_1, 2026-11-02, 14d
    Multi-Tenancy Isolation Tests              :t6_2, 2026-11-02, 7d
    Security Audit & Penetration Testing       :t6_3, 2026-11-09, 14d
    Performance & Scalability Testing          :t6_4, 2026-11-16, 14d
    Disaster Recovery & HA Testing             :t6_5, 2026-11-30, 7d
    SOC 2 Readiness Review                     :t6_6, 2026-11-30, 14d
    milestone PRR — Production Readiness       :m6, 2026-12-14, 0d

    section Phase 7: Launch
    Production Deployment                      :t7_1, 2026-12-14, 7d
    Pilot Customer Onboarding                  :t7_2, 2026-12-21, 14d
    Documentation & Developer Portal           :t7_3, 2026-12-14, 14d
    Runbook & Incident Response                :t7_4, 2026-12-28, 7d
    GA Launch                                  :t7_5, 2027-01-04, 7d
    milestone GA — General Availability        :m7, 2027-01-11, 0d

    section Phase 8: Post-Launch
    SOC 2 Type I Audit Engagement              :t8_1, 2027-01-11, 42d
    Performance Optimization                   :t8_2, 2027-01-11, 28d
    Feature Roadmap — Sprint 1                 :t8_3, 2027-02-08, 28d
    Lessons Learned Retrospective              :t8_4, 2027-02-08, 7d
    SOC 2 Type I Milestone                     :m8, 2027-02-22, 0d
```

---

## Phase Gate Milestones

| # | Milestone | Date | Gate Criteria |
|---|-----------|------|---------------|
| M1 | **SRR — System Requirements Review** | 2026-06-29 | Architecture decisions documented; infra provisioned; team aligned |
| M2 | **PDR — Preliminary Design Review** | 2026-08-31 | All CRUD APIs functional; auth + multi-tenancy working; 80% test coverage |
| M3 | **CDR — Critical Design Review** | 2026-09-28 | Workflows execute end-to-end; HITL functional; 1000 concurrent workflows verified |
| M4 | **TRR — Trigger Layer Complete** | 2026-09-21 | All 6 trigger sources functional; <2s latency; DLQ tested |
| M5 | **Frontend Beta** | 2026-11-02 | Full UI functional; E2E tests passing; designer UX validated |
| M6 | **PRR — Production Readiness Review** | 2026-12-14 | All P0 bugs fixed; security audit passed; 99.9% HA verified; perf benchmarks met |
| M7 | **GA — General Availability** | 2027-01-11 | Platform live; pilot customers onboarded; billing active |
| M8 | **SOC 2 Type I** | 2027-02-22 | External audit complete; controls evidenced |

---

## Timeline Summary

| Phase | Start | End | Calendar Duration |
|-------|-------|-----|-------------------|
| Phase 1: Foundation | 2026-06-01 | 2026-06-29 | 4 weeks |
| Phase 2: Core Backend | 2026-06-29 | 2026-08-31 | 9 weeks |
| Phase 3: Execution Engine | 2026-06-29 | 2026-09-28 | 13 weeks |
| Phase 4: Trigger Layer | 2026-08-03 | 2026-09-21 | 7 weeks |
| Phase 5: Frontend | 2026-06-29 | 2026-11-02 | 18 weeks |
| Phase 6: Integration & Hardening | 2026-11-02 | 2026-12-14 | 6 weeks |
| Phase 7: Launch | 2026-12-14 | 2027-01-11 | 4 weeks |
| Phase 8: Post-Launch | 2027-01-11 | ongoing | ongoing |
| **Total (Foundation → GA)** | **2026-06-01** | **2027-01-11** | **~32 weeks (8 months)** |

*Phases 2, 3, 4, and 5 run in parallel across 3 squads — total calendar time is driven by Phase 5 (longest at 18 weeks).*

---

## Critical Path

```
Phase 1 Foundation
  → Phase 5 Frontend [longest critical path: 29 weeks total]
      → Phase 6 Integration & Hardening
          → Phase 7 Launch → GA
```

**Secondary critical path:** Phase 3 Execution Engine (13 weeks) feeds into Phase 6 Integration — any slip here delays M6.

---

## Dependency Map

| Task | Depends On | Dependency Type |
|------|-----------|----------------|
| 2.3 Workflow Definition Engine | 1.2 Architecture | FS |
| 3.1 Temporal Setup | 1.4 Infra Setup | FS |
| 3.2 DAG Interpreter | 3.1 Temporal Setup | FS |
| 3.3 Tool Dispatcher | 3.2 DAG Interpreter | FS |
| 3.6 HITL Service | 3.2 DAG Interpreter | FS |
| 4.1 Trigger Router | 2.1 Control Plane API | FS |
| 5.3 Workflow Designer UI | 2.3 Workflow Definition Engine | FS |
| 5.6 Execution Monitor | 3.2 DAG Interpreter | FS |
| 5.7 HITL Approval UI | 3.6 HITL Service | FS |
| 6.1 E2E Integration | All Phase 2-5 complete | FS |
| 7.1 Production Deployment | 6.6 PRR | FS |

---

## Key Assumptions & Risks to Schedule

1. **Team of 10 FTE available from June 1, 2026** — hiring delays push all phase dates
2. **WhatsApp Business API approval** — Meta business verification takes 2-4 weeks; initiate early
3. **Temporal Cloud vs Self-Hosted** — Temporal Cloud SaaS removes 2 weeks of ops work; recommended
4. **SOC 2 Type I** targeted Month 8 post-launch, not pre-launch (to avoid blocking GA)
5. **20% schedule buffer** built into all phase estimates
