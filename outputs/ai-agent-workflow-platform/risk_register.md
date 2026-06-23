# Risk Register — AI Agent Workflow Orchestration Platform

*Generated: May 16, 2026 | Domain: Enterprise SaaS / AI Automation / Workflow Orchestration*

---

## Risk Matrix

| | **Low Impact (1)** | **Medium Impact (2)** | **High Impact (3)** | **Critical Impact (4)** |
|---|---|---|---|---|
| **High Probability (3)** | 3 — Medium | 6 — High | 9 — Critical | 12 — Critical |
| **Medium Probability (2)** | 2 — Low | 4 — Medium | 6 — High | 8 — High |
| **Low Probability (1)** | 1 — Low | 2 — Low | 3 — Medium | 4 — Medium |

---

## Technical Risks

| ID | Risk | Description | Prob | Impact | Score | Strategy | Mitigation / Contingency |
|----|------|-------------|------|--------|-------|----------|--------------------------|
| T1 | **Temporal.io Operational Complexity** | Self-hosted Temporal requires significant DevOps expertise; misconfiguration leads to workflow state corruption | 2 | 4 | 8 (High) | Mitigate | Use **Temporal Cloud** (managed SaaS) for production; reduces ops burden; SLA-backed; still need operator expertise for tuning |
| T2 | **Tool Sandbox Escape** | User-submitted Python tools bypass sandboxing, execute malicious code on host, access cross-tenant data | 1 | 4 | 4 (Medium) | Mitigate | Ephemeral containers with seccomp/AppArmor; no network egress except allowlist; read-only filesystem except /tmp; OPA policy enforcement; code scanning on upload |
| T3 | **Multi-Tenancy Data Leak** | Bug in RLS policies or middleware exposes one tenant's data to another | 1 | 4 | 4 (Medium) | Mitigate | Automated cross-tenant access tests in CI; strict Row-Level Security on all tables; tenant_id validation in every DB query; penetration testing |
| T4 | **Workflow DAG Complexity Ceiling** | Very large/complex DAGs (100+ steps, deep nesting) cause performance issues in the interpreter or UI | 2 | 2 | 4 (Medium) | Mitigate | Enforce DAG depth/breadth limits; lazy loading in React Flow canvas; profiling in load tests; sub-workflow composition pattern for large flows |
| T5 | **LLM API Reliability & Cost Spikes** | LLM provider outages or unexpected cost spikes (token usage) halt agent workflows; enterprise customers face runaway bills | 3 | 3 | 9 (Critical) | Mitigate | Per-tenant LLM spend limits with hard caps; circuit breaker on LLM steps; multi-provider fallback (OpenAI → Anthropic); real-time spend monitoring; webhook alert on threshold |
| T6 | **WhatsApp Business API Approval Delay** | Meta Business verification takes 2-6 weeks; blocks WhatsApp trigger feature launch | 3 | 2 | 6 (High) | Mitigate | Initiate Meta Business verification in Week 1 of project; have email and webhook triggers as GA-ready fallback; communicate timeline risk to stakeholders early |
| T7 | **<2s Trigger Latency (NFR1) Infeasible** | SQS + Kafka pipeline adds inherent latency; cold-start of containers exceeds target | 2 | 3 | 6 (High) | Mitigate | Benchmark trigger-to-execution in Phase 4; pre-warm SQS consumers; keep execution workers warm (min replicas > 0); use direct Temporal signal for low-latency paths; adjust SLA if email trigger can't meet 2s (IMAP polling is 30s by default) |
| T8 | **HITL Approval Notification Delivery Failure** | Slack/Teams/email notifications fail silently; approvals miss; workflows time out | 2 | 3 | 6 (High) | Mitigate | Idempotent notification delivery with at-least-once guarantee; DLQ for failed notifications; escalation chain on timeout; in-platform notification fallback always active |

---

## Schedule Risks

| ID | Risk | Description | Prob | Impact | Score | Strategy | Mitigation / Contingency |
|----|------|-------------|------|--------|-------|----------|--------------------------|
| S1 | **Workflow Designer UI Scope Creep** | React Flow DAG designer is complex UX; stakeholders request more features mid-development (sub-workflow references, version diffs, templates) | 3 | 2 | 6 (High) | Avoid | Lock designer MVP scope at SRR; use formal change control; defer advanced features to post-GA roadmap |
| S2 | **Hiring/Onboarding Delays** | Platform requires rare skill combination (Temporal + multi-tenant SaaS + AI); engineers not available by June 2026 | 2 | 3 | 6 (High) | Mitigate | Begin hiring immediately; use contractors for Phase 1-2; document architecture thoroughly for faster onboarding |
| S3 | **Integration Testing Phase Underestimated** | Cross-service integration bugs (trigger → execution → tool → HITL) take longer than 2 weeks | 3 | 2 | 6 (High) | Mitigate | Run integration tests continuously from Phase 2 onward; maintain staging environment with production-like data; allocate 20% schedule buffer in Phase 6 |
| S4 | **Temporal Learning Curve** | Python Temporal SDK has a steep learning curve; workflow determinism constraints cause bugs and rewrites | 3 | 2 | 6 (High) | Mitigate | Run internal Temporal training in Week 1; build a simple POC workflow before Phase 3 begins; hire at least one engineer with Temporal experience |
| S5 | **External API Integration Delays** | WhatsApp, Slack, Teams APIs have approval queues, rate limits, and undocumented behaviors | 2 | 2 | 4 (Medium) | Mitigate | Start API registration in parallel with Phase 1; build mock servers for parallel development; document API quirks as discovered |

---

## Security & Compliance Risks

| ID | Risk | Description | Prob | Impact | Score | Strategy | Mitigation / Contingency |
|----|------|-------------|------|--------|-------|----------|--------------------------|
| SC1 | **SOC 2 Delays** | SOC 2 Type I audit delayed due to missing controls or evidence; blocks enterprise customer contracts | 2 | 3 | 6 (High) | Mitigate | Implement SOC 2 controls from Day 1; use compliance automation tooling (Vanta/Drata); engage auditor by Month 6 |
| SC2 | **Prompt Injection via Workflow Inputs** | Malicious workflow inputs contain prompt injection payloads that manipulate LLM steps into unauthorized actions | 2 | 3 | 6 (High) | Mitigate | Input sanitization on all LLM prompts; system prompt pinning; LLM output validation layer; human review recommended for high-risk agent actions |
| SC3 | **GDPR / Data Residency Compliance** | Enterprise customers in EU require data residency guarantees; platform stores EU PII in US region by default | 2 | 3 | 6 (High) | Mitigate | Design multi-region from architecture (EU-west-1 as secondary region); implement data residency config per tenant; consult GDPR legal counsel before EU launch |
| SC4 | **Secrets Leakage in Audit Logs** | Workflow steps log LLM API keys or sensitive tool outputs to audit trail; keys rotated but logs are immutable | 2 | 3 | 6 (High) | Mitigate | Automated PII/secret scrubbing before Kafka publish; tool outputs marked sensitive by type; audit log encryption at rest |
| SC5 | **DDoS on Trigger Endpoints** | Public webhook/email endpoints hit with high-volume traffic; exhausts SQS quota or blocks legitimate triggers | 2 | 2 | 4 (Medium) | Mitigate | AWS WAF rate limiting; per-IP and per-tenant throttling; HMAC signature verification on all webhooks; SQS dead-letter queue |

---

## Business & External Risks

| ID | Risk | Description | Prob | Impact | Score | Strategy | Mitigation / Contingency |
|----|------|-------------|------|--------|-------|----------|--------------------------|
| B1 | **Competitive Market Entry** | Major players (Salesforce Agentforce, Microsoft Copilot Studio, Google CCAI) launch directly competing multi-tenant agent orchestration features | 3 | 2 | 6 (High) | Accept + Differentiate | Focus on developer-first experience, open tool ecosystem, and per-agent workflow customization as differentiators; maintain 6-month roadmap lead |
| B2 | **LLM Provider Policy Changes** | OpenAI/Anthropic terms of service change restrict commercial use cases in the platform's target verticals | 1 | 3 | 3 (Medium) | Mitigate | Multi-provider architecture (never vendor-locked to one LLM); maintain relationship with 3+ providers; monitor AUP changes |
| B3 | **Enterprise Customer Security Objections** | Enterprise IT security teams reject platform over multi-tenant architecture concerns; require single-tenant deployment | 2 | 2 | 4 (Medium) | Mitigate | Prepare single-tenant (dedicated VPC) deployment option for enterprise tier; white-paper on multi-tenancy security controls; SOC 2 certification as evidence |
| B4 | **AI Regulatory Changes** | EU AI Act or similar regulation introduces new compliance requirements for AI agent platforms | 2 | 3 | 6 (High) | Mitigate | Monitor EU AI Act implementation (2026-2027); implement human oversight audit trail as foundational feature; engage legal counsel for AI Act classification |
| B5 | **Agent Runaway Actions** | AI agent with misconfigured workflow takes unintended real-world actions (sends mass emails, deletes data, makes purchases) | 2 | 4 | 8 (High) | Mitigate | Irreversible action step type (explicit HITL approval required); dry-run mode for new workflows; budget/quota limits on external API calls; kill switch per agent |

---

## Risk Monitoring Plan

| Review Frequency | Activity | Owner |
|-----------------|----------|-------|
| Weekly | Review top-5 risks in engineering standup | Tech Lead |
| Bi-weekly | Update risk scores; track mitigation progress | PM |
| Monthly | Full risk register review with stakeholders | PM + Tech Lead |
| At each Phase Gate | Formal risk sign-off before gate approval | All |
| Post-Incident | Add new risks discovered from incidents | Platform Owner |

---

## Top-5 Risks Summary (Current)

| # | Risk ID | Risk Name | Score | Action This Week |
|---|---------|-----------|-------|-----------------|
| 1 | T5 | LLM API Cost Spikes | 9 — Critical | Design spend limiter architecture in Phase 1 |
| 2 | B5 | Agent Runaway Actions | 8 — High | Define irreversible action policy in SRR |
| 3 | T1 | Temporal Ops Complexity | 8 — High | Evaluate Temporal Cloud pricing vs self-hosted by Week 2 |
| 4 | T6 | WhatsApp API Delay | 6 — High | Start Meta Business verification in Week 1 |
| 5 | S4 | Temporal Learning Curve | 6 — High | Schedule Temporal training workshop for engineering team |
