# Work Breakdown Structure — AI Agent Workflow Orchestration Platform

*Generated: May 16, 2026 | Start: June 1, 2026*

---

## WBS Overview

| WBS ID | Work Package | Description | PERT Estimate |
|--------|-------------|-------------|---------------|
| **1** | **Phase 1: Foundation & Architecture** | | |
| 1.1 | Stakeholder Workshops & Requirements Finalization | Validate FR/NFR with stakeholders, resolve ambiguities | 1 week |
| 1.2 | Technical Architecture & ADRs | Finalize tech stack, cloud topology, data model, ADRs | 2 weeks |
| 1.3 | Multi-Tenancy & Security Design | Tenant isolation strategy, auth model, RBAC, SOC 2 readiness | 1 week |
| 1.4 | Infrastructure-as-Code Setup | AWS account setup, EKS, RDS, MSK, Secrets Manager, CI/CD pipelines | 2 weeks |
| 1.5 | Development Environment & Standards | Monorepo/repo structure, linting, testing standards, local dev setup | 1 week |
| **1.M** | **Milestone: Architecture Review (SRR)** | All architecture decisions approved; infra baseline ready | — |
| **2** | **Phase 2: Core Platform — Backend Services** | | |
| 2.1 | Control Plane API | Tenant, agent, workflow, tool CRUD — FastAPI + PostgreSQL + RLS | 4 weeks |
| 2.2 | Auth Service Integration | JWT/OAuth2 (Cognito or Auth0), RBAC middleware, tenant context | 2 weeks |
| 2.3 | Workflow Definition Engine | DAG schema, versioning, validation (cycle detection), fork/override logic | 3 weeks |
| 2.4 | Tool Registry Service | Tool registration, versioning, schema validation, Python/REST/shell types | 3 weeks |
| 2.5 | Audit Log Service | Kafka consumer, append-only log, ClickHouse ingest, query API | 2 weeks |
| 2.6 | Unit & Integration Tests — Backend | 80%+ coverage on all backend services | 2 weeks |
| **2.M** | **Milestone: Backend Alpha (PDR)** | Core CRUD APIs functional; auth + multi-tenancy working | — |
| **3** | **Phase 3: Execution Engine** | | |
| 3.1 | Temporal Server Setup & Namespace Config | Temporal Cloud or self-hosted setup; multi-tenant namespaces | 1 week |
| 3.2 | Workflow DAG Interpreter | Python Temporal worker: executes DAG steps (sequential, parallel, branch, loop) | 4 weeks |
| 3.3 | Tool Dispatcher & Container Runtime | Ephemeral Docker container executor on EKS; input/output marshalling | 3 weeks |
| 3.4 | LLM Activity Worker | LLM call activity (OpenAI/Anthropic/Gemini); per-tenant API key injection | 2 weeks |
| 3.5 | State Management & Retry Logic | Step-level retry config, workflow-level timeouts, error escalation | 2 weeks |
| 3.6 | Human-in-the-Loop (HITL) Service | Temporal signal/wait for approval; multi-channel notifications; timeout policies | 3 weeks |
| 3.7 | Execution Engine Load Testing | 1000+ concurrent workflows; latency benchmarking | 1 week |
| **3.M** | **Milestone: Execution Engine Ready (CDR)** | Workflows execute end-to-end; HITL functional; 1000 concurrency verified | — |
| **4** | **Phase 4: Trigger Ingestion Layer** | | |
| 4.1 | Trigger Router Service | Normalizer, workflow matcher, SQS publisher; unified TriggerEvent schema | 2 weeks |
| 4.2 | Email Trigger (SES / IMAP Webhook) | AWS SES + SNS inbound parsing; IMAP fallback; sender routing rules | 2 weeks |
| 4.3 | WhatsApp Business API Integration | Meta Cloud API webhook receiver; session management; template messaging | 2 weeks |
| 4.4 | HTTP Webhook Trigger | Public HTTPS endpoint; HMAC signature verification; payload parsing | 1 week |
| 4.5 | Cron / Scheduled Trigger | EventBridge rules per tenant; timezone support; cron expression builder | 1 week |
| 4.6 | Slack & Teams Trigger | Slack Event Subscriptions; Teams webhook connector | 1 week |
| 4.7 | Trigger Latency Testing | Verify <2s end-to-end trigger-to-execution-start (NFR1) | 1 week |
| **4.M** | **Milestone: Trigger Layer Complete** | All 6 trigger sources tested; <2s latency verified | — |
| **5** | **Phase 5: Frontend Dashboard** | | |
| 5.1 | Frontend Architecture & Design System | React + TypeScript + Tailwind; component library; routing | 1 week |
| 5.2 | Authentication & Tenant Onboarding UI | Login, SSO, org setup, user invitation flow | 2 weeks |
| 5.3 | Workflow Designer (DAG Canvas) | React Flow canvas; step palette; config panel; save/publish | 4 weeks |
| 5.4 | Tool Registry UI | Tool browser, code editor (Monaco), schema editor, test runner | 2 weeks |
| 5.5 | Agent Management UI | Create/edit agents, workflow assignment (company vs agent level, fork) | 2 weeks |
| 5.6 | Execution Monitor | Real-time workflow run list; step-level trace view; log tail; WebSocket updates | 3 weeks |
| 5.7 | HITL Approval UI | Approval inbox; context display; approve/reject with comment; mobile-responsive | 2 weeks |
| 5.8 | Audit Log & Analytics UI | Searchable audit log; execution stats; error rates; usage dashboards | 2 weeks |
| 5.9 | Frontend Testing | Cypress E2E tests; unit tests; accessibility audit | 2 weeks |
| **5.M** | **Milestone: Frontend Beta** | Full UI functional; E2E tests passing | — |
| **6** | **Phase 6: Integration, Security & Hardening** | | |
| 6.1 | End-to-End Integration Testing | Full scenario tests: trigger → workflow → tool → HITL → audit | 2 weeks |
| 6.2 | Multi-Tenancy Isolation Tests | Verify tenant data isolation; cross-tenant access attempt tests | 1 week |
| 6.3 | Security Audit & Penetration Testing | OWASP Top 10, dependency scanning, auth bypass tests, secrets handling | 2 weeks |
| 6.4 | Performance & Scalability Testing | 1000+ concurrent workflows; API p99 latency; DB query optimization | 2 weeks |
| 6.5 | Disaster Recovery & HA Testing | AZ failover test; RDS failover; Kafka consumer recovery | 1 week |
| 6.6 | SOC 2 Readiness Review | Evidence collection, control mapping, policy documentation | 2 weeks |
| **6.M** | **Milestone: Production Readiness Review (PRR)** | All P0 bugs fixed; security audit passed; 99.9% HA verified | — |
| **7** | **Phase 7: Launch & Operations** | | |
| 7.1 | Production Deployment | Blue/green deploy to production EKS; DNS cutover; monitoring enabled | 1 week |
| 7.2 | Pilot Customer Onboarding | 2-3 design-partner tenants onboarded; support SLA in place | 2 weeks |
| 7.3 | Documentation & Developer Portal | API docs (OpenAPI), user guides, tool development SDK docs | 2 weeks |
| 7.4 | Runbook & Incident Response | Runbooks for common failures; PagerDuty/alerting config | 1 week |
| 7.5 | GA Launch | General availability; billing integration; support tier definition | 1 week |
| **7.M** | **Milestone: General Availability (GA)** | Platform live; paying customers onboarding | — |
| **8** | **Phase 8: Post-Launch Iterations** | | |
| 8.1 | Customer Feedback Loop | Weekly reviews with pilot customers; feature request triage | Ongoing |
| 8.2 | Performance Monitoring & Optimization | SLO dashboards; autoscaling tuning; cost optimization | Ongoing |
| 8.3 | SOC 2 Type I Audit | External auditor engagement; Type I certification | Month 12 |
| 8.4 | Feature Roadmap Execution | Agent Marketplace, advanced analytics, more trigger sources | Ongoing |
| 8.5 | Lessons Learned | Team retrospective; architecture review | Month 7 |

---

## Effort Estimates (PERT)

| Phase | Optimistic | Most Likely | Pessimistic | PERT |
|-------|-----------|-------------|-------------|------|
| 1: Foundation & Architecture | 5 weeks | 7 weeks | 10 weeks | **7.2 weeks** |
| 2: Core Platform Backend | 12 weeks | 16 weeks | 22 weeks | **16.3 weeks** |
| 3: Execution Engine | 12 weeks | 16 weeks | 22 weeks | **16.3 weeks** |
| 4: Trigger Ingestion Layer | 8 weeks | 10 weeks | 14 weeks | **10.3 weeks** |
| 5: Frontend Dashboard | 14 weeks | 18 weeks | 24 weeks | **18.3 weeks** |
| 6: Integration, Security & Hardening | 8 weeks | 10 weeks | 14 weeks | **10.3 weeks** |
| 7: Launch & Operations | 5 weeks | 7 weeks | 10 weeks | **7.2 weeks** |
| **Total** | **64 weeks** | **84 weeks** | **116 weeks** | **~86 weeks** |

*Note: Phases 2, 3, 4, and 5 run in parallel across multiple squads. Total calendar time ~52 weeks (12 months) with a team of 8-12 engineers.*

---

## Key Dependencies

| Predecessor | Successor | Type | Notes |
|-------------|-----------|------|-------|
| 1.2 Architecture & ADRs | 2.1 Control Plane API | FS | Data model must be finalized |
| 1.4 Infra Setup | 3.1 Temporal Setup | FS | EKS required for Temporal workers |
| 2.1 Control Plane API | 5.2 Auth & Onboarding UI | FS | API must exist for UI to call |
| 2.3 Workflow Definition Engine | 5.3 Workflow Designer UI | FS | DAG schema must be stable |
| 3.2 DAG Interpreter | 3.3 Tool Dispatcher | FS | Interpreter calls dispatcher |
| 3.2 DAG Interpreter | 3.6 HITL Service | FS | HITL is a workflow step type |
| 4.1 Trigger Router | 4.2-4.6 All Trigger Sources | FS | Router must exist before sources |
| All Phase 2-5 | 6.1 E2E Integration Testing | FS | All services must be functional |
| 6.6 PRR | 7.1 Production Deployment | FS | Must pass PRR before launch |

## Resource Plan

| Role | FTE | Phases |
|------|-----|--------|
| Backend Engineers (Python/FastAPI) | 3 | 1-8 |
| Platform/Infra Engineer (AWS/EKS/Temporal) | 1 | 1-8 |
| Frontend Engineers (React/TypeScript) | 2 | 1, 5-8 |
| AI/ML Engineer (LLM integration) | 1 | 3 |
| QA / Security Engineer | 1 | 6-7 |
| Product Manager | 1 | 1-8 |
| Tech Lead / Architect | 1 | 1-8 |

**Team Size: 10 FTE** | **Budget Buffer: 20% on all estimates**
