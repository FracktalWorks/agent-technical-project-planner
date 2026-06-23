# System Architecture — AI Agent Workflow Orchestration Platform

*Version 1.0 | May 16, 2026*

---

## 1. Architecture Overview

The platform is built on a **cloud-native, microservices architecture** deployed on self-hosted infrastructure (Docker Compose for development, k3s for production). It follows a layered design separating the inbound trigger layer, the platform control plane, the workflow execution engine, and the tool execution runtime. Multi-tenancy is enforced at every layer through tenant-scoped namespaces, Row-Level Security, and secrets isolation. All components are open-source and run without cloud vendor lock-in.

### Design Principles
1. **Trigger → Buffer → Route → Execute**: All external events are buffered before execution to absorb spikes and guarantee delivery
2. **Durable Execution**: Workflow state survives crashes, restarts, and infrastructure events (Temporal handles this)
3. **Tool Isolation**: Tool execution runs in sandboxed containers separate from the orchestration engine
4. **Multi-Tenancy First**: Tenant isolation is not an afterthought — it's built into data models, IAM, and API routing
5. **Observable by Default**: Every step emits structured traces, metrics, and logs via OpenTelemetry

---

## 2. System Context Diagram (C4 Level 1)

```mermaid
C4Context
    title System Context — AI Agent Workflow Orchestration Platform

    Person(admin, "Org Admin", "Configures workflows, tools, agents, and users")
    Person(user, "End User / Reviewer", "Receives HITL approval requests, monitors dashboards")
    Person(dev, "Tool Developer", "Builds and registers custom tools (Python, REST, shell)")

    System(platform, "AI Agent Workflow Platform", "Defines, manages, and executes AI agent workflows across roles and departments")

    System_Ext(whatsapp, "WhatsApp Business API", "Inbound/outbound messages via Meta Cloud API")
    System_Ext(email, "Email Provider", "IMAP / SMTP for inbound emails — self-hosted or any provider")
    System_Ext(webhooks, "Webhook Sources", "Third-party apps, forms, Zapier, HTTP clients")
    System_Ext(slack_teams, "Slack / Teams", "HITL approval notifications and trigger events")
    System_Ext(llm_providers, "LLM Providers", "Ollama self-hosted (Hermes-3, Llama-3, Mistral, Qwen) — optional cloud fallback (OpenAI, Anthropic)")
    System_Ext(external_apis, "External APIs / SaaS Tools", "CRM, ERP, database, internal tools agents call")

    Rel(admin, platform, "Designs workflows, manages agents and tools")
    Rel(user, platform, "Monitors executions, approves HITL steps")
    Rel(dev, platform, "Registers and deploys custom tools")
    Rel(platform, whatsapp, "Receives inbound messages; sends outbound replies")
    Rel(platform, email, "Receives inbound emails; sends notifications")
    Rel(platform, slack_teams, "Sends HITL approval requests")
    Rel(platform, llm_providers, "Agent reasoning calls (per tenant API key)")
    Rel(platform, external_apis, "Tool executions invoke external systems")
    Rel(webhooks, platform, "Trigger workflow executions via POST")
```

---

## 3. Container Diagram (C4 Level 2)

```mermaid
C4Container
    title Container Diagram — AI Agent Workflow Orchestration Platform

    Person(admin, "Org Admin / Developer")
    Person(user, "End User / Reviewer")

    Container_Boundary(platform, "AI Agent Workflow Platform") {
        Container(frontend, "Web Dashboard", "React + TypeScript", "Workflow designer (DAG UI), execution monitor, agent management, tool registry")
        Container(api_gw, "Reverse Proxy / Gateway", "Traefik + Fail2ban", "Rate limiting, auth middleware, request routing, TLS termination (Let's Encrypt / self-signed)")
        Container(control_plane, "Control Plane API", "FastAPI / Python", "Workflow CRUD, tool registry, agent management, tenant management, RBAC")
        Container(trigger_router, "Trigger Router", "FastAPI / Python + RabbitMQ", "Normalizes inbound events (email, WA, webhook, cron) into trigger events; routes to correct workflow")
        Container(exec_engine, "Execution Engine", "Temporal.io Worker + Python", "Executes workflow DAGs; manages state, retry, error handling, HITL pause/resume")
        Container(tool_runtime, "Tool Runtime", "Docker containers (k3s / Docker Compose)", "Sandboxed execution of Python scripts, REST API calls, shell commands")
        Container(hitl_svc, "HITL Service", "FastAPI / Python", "Manages approval requests, notifications (Slack/Teams/Email), timeout escalation")
        Container(audit_svc, "Audit & Observability", "Kafka Consumer + ClickHouse", "Append-only audit log, execution traces, metrics aggregation")
        Container(notification_svc, "Notification Service", "FastAPI + SMTP relay + Twilio", "Outbound notifications (email, Slack, WhatsApp) for HITL and alerts")
    }

    ContainerDb(postgres_db, "PostgreSQL (self-hosted)", "Workflow definitions, tool registry, agent configs, tenant data (schema-per-tenant RLS)")
    ContainerDb(temporal_db, "Temporal Server + DB", "Workflow execution state, history, signals")
    ContainerDb(redis_cache, "Redis (self-hosted)", "Session state, rate limiting, pub/sub, caching")
    ContainerDb(s3_store, "MinIO (self-hosted)", "Tool artifacts, execution outputs, file attachments (tenant-isolated buckets — S3-compatible API)")
    ContainerDb(kafka_bus, "Apache Kafka (self-hosted)", "Execution events, audit stream, trigger event bus")
    ContainerDb(secrets_mgr, "HashiCorp Vault (self-hosted)", "Per-tenant LLM API keys, OAuth tokens, tool credentials")

    Rel(admin, frontend, "Designs workflows, manages tools/agents", "HTTPS")
    Rel(user, frontend, "Monitors executions, approves HITL", "HTTPS")
    Rel(frontend, api_gw, "API calls", "HTTPS/REST + WebSocket")
    Rel(api_gw, control_plane, "Routes platform management requests", "HTTP")
    Rel(api_gw, trigger_router, "Routes inbound trigger events", "HTTP")
    Rel(control_plane, postgres_db, "CRUD on workflow/tool/agent data", "SQL/TLS")
    Rel(trigger_router, kafka_bus, "Publishes trigger events", "Kafka")
    Rel(exec_engine, kafka_bus, "Consumes trigger events; publishes execution events", "Kafka")
    Rel(exec_engine, temporal_db, "Workflow state management", "gRPC")
    Rel(exec_engine, tool_runtime, "Dispatches tool execution jobs", "gRPC/HTTP")
    Rel(exec_engine, hitl_svc, "Signals HITL pause; waits for approval signal", "HTTP/Temporal signal")
    Rel(exec_engine, secrets_mgr, "Fetches per-tenant credentials", "Vault HTTP API")
    Rel(tool_runtime, s3_store, "Reads/writes tool artifacts", "S3 API")
    Rel(hitl_svc, notification_svc, "Sends approval notifications", "HTTP")
    Rel(audit_svc, kafka_bus, "Consumes all execution events", "Kafka")
    Rel(audit_svc, postgres_db, "Persists audit records", "SQL")
```

---

## 4. Trigger Ingestion Architecture

All external triggers are normalized into a **unified TriggerEvent** schema before being routed to the workflow engine. This decouples trigger sources from workflow execution.

```mermaid
flowchart TB
    subgraph "External Trigger Sources"
        E1[📧 Inbound Email\nIMAPClient / SMTP webhook]
        E2[💬 WhatsApp\nMeta Cloud API webhook]
        E3[🔗 HTTP Webhook\nGET/POST endpoints]
        E4[⏰ Cron Scheduler\nAPScheduler / Celery Beat]
        E5[💼 Slack / Teams\nEvent subscriptions]
        E6[📋 Form Submission\nEmbedded form widget]
    end

    subgraph "Trigger Router Service"
        TI[Trigger Ingestion API\nFastAPI — public HTTPS endpoint]
        NORM[Normalizer\nConverts to TriggerEvent schema]
        MATCH[Workflow Matcher\nMatches trigger to agent+workflow\nby: tenant, channel, rules, keywords]
        MQ[(RabbitMQ\nTrigger Buffer)]
        DLQ[(Dead Letter Queue\nFailed triggers)]
    end

    subgraph "Execution Engine"
        CONS[Kafka Consumer\nDequeues TriggerEvents]
        TEMP[Temporal Starter\nStarts WorkflowRun]
    end

    E1 & E2 & E3 & E4 & E5 & E6 --> TI
    TI --> NORM --> MATCH --> MQ
    MQ --> CONS --> TEMP
    MQ -- "retry exhausted" --> DLQ
    MQ -- "retry exhausted" --> DLQ

    style MQ fill:#ff6600,color:#fff
    style DLQ fill:#cc3300,color:#fff
```

### TriggerEvent Schema
```json
{
  "trigger_id": "uuid",
  "tenant_id": "string",
  "source": "email|whatsapp|webhook|cron|slack|teams|form",
  "received_at": "ISO8601",
  "agent_id": "string",
  "workflow_id": "string",
  "payload": {
    "raw": "string",
    "structured": {},
    "attachments": ["s3://..."]
  },
  "routing_metadata": {
    "matched_rule_id": "string",
    "confidence": 0.95
  }
}
```

---

## 5. Workflow Execution Engine

The execution engine is built on **Temporal.io** with a Python SDK worker layer that implements the platform's DAG-based workflow semantics.

```mermaid
flowchart LR
    subgraph "Temporal Server (managed)"
        TS[Temporal Service\nWorkflow + Activity queues]
        TDB[(PostgreSQL\nWorkflow state + history)]
    end

    subgraph "Platform Execution Workers (k3s pods)"
        WW[Workflow Worker\nInterprets DAG steps\nHandles branching + loops]
        AW[Activity Worker\nExecutes individual steps\nTool calls, LLM calls, HITL]
        SR[State Resolver\nResolves conditional branches\nEvaluates step outputs]
    end

    subgraph "Step Types"
        ST1[🔧 Tool Step\nInvokes registered tool]
        ST2[🧠 LLM Step\nCalls LLM with context]
        ST3[⏸️ HITL Step\nPauses for human approval]
        ST4[🔀 Branch Step\nConditional routing]
        ST5[🔄 Loop Step\nIteration with exit condition]
        ST6[📡 Trigger Step\nFires sub-workflow or webhook]
    end

    TS <-->|gRPC| WW
    WW --> AW
    WW --> SR
    AW --> ST1 & ST2 & ST3 & ST4 & ST5 & ST6
    TS <--> TDB

    style ST3 fill:#f0ad00,color:#000
    style ST2 fill:#7c3aed,color:#fff
```

### Execution Guarantees
| Property | Mechanism |
|----------|-----------|
| At-least-once delivery | Temporal activity retry + idempotency keys |
| Exactly-once tool side effects | Idempotency key passed to all tool invocations |
| Durable state | Temporal event history (survives worker crashes) |
| HITL pause/resume | Temporal signals (async, non-blocking) |
| Timeout handling | Activity + workflow timeout configs per step |
| Dead letter | DLQ after N retries; alert sent to Org Admin |

---

## 6. Multi-Tenancy Data Model

```mermaid
erDiagram
    TENANT {
        uuid id PK
        string slug
        string name
        string plan
        string status
        jsonb settings
        timestamp created_at
    }
    AGENT {
        uuid id PK
        uuid tenant_id FK
        string name
        string role
        jsonb config
        int version
    }
    WORKFLOW_DEFINITION {
        uuid id PK
        uuid tenant_id FK
        string name
        string scope "company|agent"
        jsonb dag
        int version
        string status "draft|active|archived"
    }
    TOOL_DEFINITION {
        uuid id PK
        uuid tenant_id FK
        string name
        string type "python|rest_api|shell"
        text code_or_config
        jsonb schema
        int version
    }
    AGENT_WORKFLOW_ASSIGNMENT {
        uuid id PK
        uuid agent_id FK
        uuid workflow_id FK
        string override_type "shared|forked"
        jsonb overrides
    }
    WORKFLOW_RUN {
        uuid id PK
        uuid tenant_id FK
        uuid agent_id FK
        uuid workflow_id FK
        string temporal_run_id
        string status
        jsonb trigger_event
        timestamp started_at
        timestamp completed_at
    }
    HITL_REQUEST {
        uuid id PK
        uuid workflow_run_id FK
        uuid reviewer_id FK
        string decision "pending|approved|rejected"
        text context
        timestamp expires_at
        timestamp decided_at
    }
    AUDIT_LOG {
        uuid id PK
        uuid tenant_id FK
        uuid workflow_run_id FK
        string event_type
        jsonb data
        timestamp occurred_at
    }

    TENANT ||--o{ AGENT : "has"
    TENANT ||--o{ WORKFLOW_DEFINITION : "owns"
    TENANT ||--o{ TOOL_DEFINITION : "owns"
    AGENT ||--o{ AGENT_WORKFLOW_ASSIGNMENT : "assigned"
    WORKFLOW_DEFINITION ||--o{ AGENT_WORKFLOW_ASSIGNMENT : "used by"
    AGENT ||--o{ WORKFLOW_RUN : "executes"
    WORKFLOW_DEFINITION ||--o{ WORKFLOW_RUN : "defines"
    WORKFLOW_RUN ||--o{ HITL_REQUEST : "generates"
    WORKFLOW_RUN ||--o{ AUDIT_LOG : "produces"
```

---

## 7. Workflow Designer — DAG UI

The frontend Workflow Designer renders the DAG as an interactive node-based canvas using **React Flow**. 

```mermaid
flowchart LR
    subgraph "Workflow Designer UI (React)"
        CANVAS[DAG Canvas\nReact Flow — drag-drop nodes]
        PALETTE[Step Palette\nTool / LLM / HITL / Branch / Loop]
        CONFIG[Step Config Panel\nJSON schema-driven forms]
        TEST[Test Runner\nSandbox execution with mock inputs]
        VER[Version History\nDiff view, rollback]
    end

    subgraph "Backend"
        WAPI[Workflow API\n/workflows/{id}/versions]
        VALID[DAG Validator\nCycle detection, schema validation]
    end

    CANVAS <--> PALETTE
    CANVAS --> CONFIG
    CANVAS --> TEST
    CANVAS --> VER
    CONFIG --> WAPI --> VALID
```

---

## 8. Tool Registry & Execution

```mermaid
flowchart TB
    subgraph "Tool Registry"
        TR[Tool Registry API]
        TS[(Tool Store\nPostgreSQL — code, schema, versions)]
        TG[Tool Sandbox\nEphemeral Docker containers\nnetwork-restricted]
    end

    subgraph "Tool Types"
        T1[Python Script\n.py file, pip deps declared]
        T2[REST API Connector\nOpenAPI spec or manual config]
        T3[Shell Command\nwhitelisted commands only]
        T4[Webhook Emitter\nSend HTTP POST to external URL]
        T5[DB Query\nRead-only SQL on tenant DB]
    end

    subgraph "Execution Flow"
        STEP[Workflow Step\nTool Invocation]
        DISP[Tool Dispatcher\nResolves tool version + tenant overrides]
        RUNNER[Container Runner\nSpins up ephemeral container\npasses input JSON]
        OUTPUT[Output Capture\nstdout/stderr + return value]
        AUDIT2[Audit Event\nInput, output, duration, status]
    end

    TR --> TS
    TR --> TG
    T1 & T2 & T3 & T4 & T5 --> TS
    STEP --> DISP --> RUNNER --> OUTPUT --> AUDIT2
    RUNNER --> TG
```

---

## 9. Security Architecture

```mermaid
flowchart TB
    subgraph "Network Perimeter"
        WAF[Traefik + Fail2ban\nOWASP rules, rate limiting, IP blocking]
        AGW[Traefik Reverse Proxy\nTLS 1.3 (Let's Encrypt), mutual TLS option]
    end

    subgraph "Identity & Access"
        AUTH[Auth Service\nJWT / OAuth2 — Keycloak (self-hosted)]
        RBAC[RBAC Engine\nRole: admin, designer, viewer, reviewer]
        TENANT_CTX[Tenant Context Middleware\nInjects tenant_id into every request]
    end

    subgraph "Data Security"
        RLS[PostgreSQL Row-Level Security\nTenant isolation at DB level]
        ENCAT[Encryption at Rest\nAES-256 — PostgreSQL, MinIO, disk volumes]
        TRANSIT[Encryption in Transit\nTLS 1.3 all internal + external]
        SECRETS[HashiCorp Vault\nPer-tenant API keys — never in DB plaintext]
    end

    subgraph "Runtime Security"
        SANDBOX[Tool Sandbox\nNo network egress except allowlisted\nNo filesystem access outside /tmp]
        AUDIT_SEC[Audit Log\nImmutable, append-only\nKafka + ClickHouse]
    end

    WAF --> AGW --> AUTH --> RBAC --> TENANT_CTX
    TENANT_CTX --> RLS
    TENANT_CTX --> SECRETS
    SANDBOX --> AUDIT_SEC
```

### Security Standards Target
| Standard | Status | Timeline |
|----------|--------|----------|
| SOC 2 Type I | Target | Month 12 |
| SOC 2 Type II | Target | Month 18 |
| OWASP Top 10 | Built-in from Day 1 | Pre-launch |
| GDPR / Data Privacy | Architecture-ready | Pre-launch |
| ISO 27001 | Optional (enterprise tier) | Month 24 |

---

## 10. Deployment Architecture (Self-Hosted — k3s)

All services run on bare-metal or VPS nodes managed with **k3s** (lightweight Kubernetes). For small deployments, the entire stack can start with **Docker Compose** and migrate to k3s as load grows.

```mermaid
flowchart TB
    subgraph "Edge / Ingress"
        CF[Cloudflare / DNS\nDDoS protection, DDNS]
        TR[Traefik Ingress\nTLS termination\nLet's Encrypt + Fail2ban]
    end

    subgraph "k3s Cluster — Node Group 1 (Control Plane)"
        CP[Control Plane API\nFastAPI pods]
        FE[Frontend\nReact + Nginx]
        TRIGR[Trigger Router\nFastAPI pods]
        HITL[HITL Service]
        NOTIF[Notification Service\nSMTP relay + Twilio]
    end

    subgraph "k3s Cluster — Node Group 2 (Execution)"
        TEMP_W[Temporal Workers\nPython workflow + activity]
        TOOL_R[Tool Runtime\nEphemeral Docker containers\nsandboxed, no egress]
    end

    subgraph "Stateful Services (Persistent Volumes)"
        PG[(PostgreSQL\nPrimary + streaming replica)]
        REDIS[(Redis\nMaster + replica)]
        KAFKA[(Apache Kafka\nZookeeper-free — KRaft mode)]
        MQ[(RabbitMQ\nTrigger buffer)]
        MINIO[(MinIO\nObject storage — S3-compatible)]
        VAULT[(HashiCorp Vault\nSecrets)]
        TEMP_SRV[Temporal Server\nWorkflow state DB]
        KC[Keycloak\nOAuth2 / OIDC]
    end

    subgraph "Observability Stack"
        PROM[Prometheus\nMetrics scraping]
        GRAF[Grafana\nDashboards]
        JAEG[Jaeger\nDistributed tracing]
        LOKI[Grafana Loki\nLog aggregation]
    end

    subgraph "Self-Hosted LLM (GPU node — optional)"
        OLLAMA[Ollama Server\nHermes-3 / Llama-3 / Mistral]
        OPENAI_FB[Cloud LLM Fallback\nOpenAI / Anthropic\n(if no GPU available)]
    end

    CF --> TR --> CP & FE & TRIGR
    CP & TRIGR --> PG & REDIS & KAFKA & MQ & VAULT
    TEMP_W --> TEMP_SRV & KAFKA & TOOL_R
    TEMP_W --> OLLAMA
    OLLAMA -.->|fallback| OPENAI_FB
    TOOL_R --> MINIO
    CP --> KC
    PROM --> GRAF
    TEMP_W & CP & TRIGR --> JAEG & LOKI
```

### Deployment Tiers

| Tier | Infrastructure | Use Case |
|------|---------------|----------|
| **Dev / Single Node** | Docker Compose on 1 machine | Local development, demos |
| **Small Production** | 3-node k3s cluster (e.g., 3× Hetzner CX41) | Up to ~100 concurrent workflows |
| **Scale-Out** | k3s + HPA on dedicated nodes per service group | 1000+ concurrent workflows |

### Minimum Hardware (Small Production)
| Node | Spec | Runs |
|------|------|------|
| Node 1 | 8 vCPU / 16 GB RAM | Control Plane, Traefik, Keycloak, Vault |
| Node 2 | 8 vCPU / 32 GB RAM | Kafka, RabbitMQ, PostgreSQL, Redis, MinIO |
| Node 3 | 16 vCPU / 32 GB RAM | Temporal, Execution Workers, Tool Runtime |
| GPU Node (optional) | 8 vCPU / 24 GB RAM + GPU | Ollama (Hermes-3 / Llama-3) |

---

## 11. Architecture Decision Records (ADRs)

### ADR-001: Temporal.io as Workflow Execution Engine (Self-Hosted)
- **Context**: Need durable, stateful workflow execution with HITL support and retry semantics
- **Options**: Temporal, Prefect, Airflow, custom FSM
- **Decision**: Temporal.io — strongest durable execution model, native signal/wait for HITL, proven at scale (Uber, Netflix, Stripe)
- **Cost note**: Temporal Server is **open-source (MIT/Apache 2.0) and completely free to self-host**. "Temporal Cloud" is the optional paid managed SaaS — we do not use it. Self-host with Docker Compose (dev) or k3s StatefulSet (prod).
- **Consequences**: Operational responsibility for Temporal server (PostgreSQL backend, 2 services: frontend + history). Well-documented, active community.
- **References**: Research Section 3 — Tech Comparison; https://github.com/temporalio/temporal

### ADR-002: Schema-per-Tenant + RLS for Data Isolation
- **Context**: Multi-tenancy with strong isolation requirements
- **Options**: Database-per-tenant, schema-per-tenant, row-level with tenant_id
- **Decision**: Row-Level Security on shared schema — lower cost, simpler ops, strong isolation via PostgreSQL RLS
- **Consequences**: All queries must include tenant_id context; enforced via middleware, not trust
- **References**: Research Section 4 — Multi-Tenancy Architecture

### ADR-003: React Flow for Workflow DAG Designer
- **Context**: Visual DAG designer needed for non-technical workflow builders
- **Options**: React Flow, GoJS, custom SVG, BPMN.io
- **Decision**: React Flow — open-source, highly customizable, active community, JSON-serializable graph model
- **Consequences**: Custom node types required for HITL, Branch, Loop steps

### ADR-004: RabbitMQ as Trigger Buffer
- **Context**: External triggers (email, WhatsApp, webhooks) can spike; must not overwhelm execution engine
- **Options**: Direct DB write, Redis Streams, AWS SQS, RabbitMQ, Kafka
- **Decision**: RabbitMQ — open-source (MPL 2.0), self-hosted, purpose-built message broker. Supports AMQP, per-tenant virtual hosts for isolation, dead-letter exchanges (DLX) for failed triggers, consumer acknowledgements for at-least-once delivery. Well understood operationally.
- **Why not SQS**: SQS is AWS-managed and introduces cloud vendor dependency.
- **Why not Kafka**: Kafka is used for the high-throughput audit/event stream. Using RabbitMQ for the trigger buffer keeps concerns separate and avoids over-engineering the trigger path.
- **Consequences**: At-least-once delivery; tool steps must be idempotent. RabbitMQ management UI available at `:15672` for monitoring queues.

### ADR-005: Tool Execution in Ephemeral Docker Containers
- **Context**: User-submitted Python code must be sandboxed (security, isolation)
- **Options**: In-process execution, subprocess with timeout, Docker containers, WASM sandbox
- **Decision**: Ephemeral Docker containers on isolated k3s node pool — strong isolation, dependency management, no network egress
- **Consequences**: Cold-start latency ~2-4s for Python containers; mitigate with warm pool for frequently-used tools

### ADR-006: Ollama + Hermes-3 as Default Self-Hosted LLM
- **Context**: Platform needs LLM cognition for agent steps; cloud LLM APIs add per-token cost and send data to third parties
- **Options**: OpenAI API, Anthropic API, Ollama (self-hosted), vLLM, llama.cpp
- **Decision**: **Ollama** as the self-hosted LLM runtime, defaulting to **NousResearch Hermes-3** (Llama-3.1 fine-tune, excellent tool/function calling). Falls back to cloud LLMs (OpenAI/Anthropic) if no GPU node is available or for tasks that exceed local model capability.
- **Model selection per step**: Each workflow step can specify which model to use — `hermes-3:8b`, `hermes-3:70b`, `llama3:8b`, or `openai:gpt-4o`. The LLM adapter layer abstracts the provider.
- **Consequences**: Requires a GPU node for good performance (RTX 3090 / A10 / H100 for larger models). Hermes-3 8B runs on 8 GB VRAM; 70B requires 40+ GB. CPU inference possible but slow.
- **Privacy benefit**: All agent reasoning stays on-premises; no data leaves the network unless cloud fallback is explicitly used.
