# Technical Project Planning — Directive

> **Canonical instructions now live in the skill:**
> [`.github/skills/technical_project_planning/SKILL.md`](../.github/skills/technical_project_planning/SKILL.md)
> and the system prompt [`.github/prompts/system.md`](../.github/prompts/system.md).
> This file retains the domain knowledge and an end-to-end example; the SKILL.md
> is the source of truth for scripts, flags, and output paths.

## Three Deliverables

1. **Technical Feasibility Report** (`generate_project_plan.py --mode feasibility`)
   — state-of-the-art review (papers, projects, products), TRL assessment, trade
   study, Go / Conditional-Go / No-Go verdict.
2. **PRD + Systems Engineering Plan** (`--mode prd`) — product vision, high-level
   requirements (FR/NFR/interface/regulatory), high-level system architecture,
   HW/SW partitioning, key technical decisions, roadmap.
3. **Detailed Project Plan** (`--mode wbs/gantt/risks/references` then `--mode
   plan`) — WBS, Gantt chart, risk register, references, and a concise readable
   master plan. (`--mode compile` gives the full bundle with everything inlined.)

Always run the **research phase first** so every deliverable is grounded in real,
cited sources.

## Workflow (all deliverables)

1. **Clarify** the deliverable, problem statement, requirements, constraints
   (budget/timeline/team/regulatory), and domain.
2. **Research prior art + state of the art:**
   - `search_papers.py --topic "<challenge>" --source all` — academic search
     across Semantic Scholar, CrossRef, arXiv, OpenAlex, Europe PMC, DBLP,
     Hugging Face Papers (no key) plus Google Scholar and CORE (key-gated).
   - `web_research.py --mode prior-art|standards|tech-compare|news|search` —
     industry practice, standards, existing projects/products.
   - Save raw JSON to `outputs/{slug}/research/`.
3. **Synthesize** `outputs/{slug}/research_summary.md` with inline citations and
   compile `references.md` (`--mode references --research-dir outputs/{slug}/research/`).
4. **Generate** the chosen deliverable, then replace every `<!-- COPILOT -->`
   placeholder with real, research-grounded content.

## Key Domain Knowledge

- **V-Model** for HW/SW co-development; HW (Phase 3) and SW (Phase 4) run in parallel.
- **Phase gates:** SRR, SDR, PDR, CDR, TRR, PRR.
- **Standards:** ISO 26262, IEC 61508, DO-178C, MIL-STD-810, AUTOSAR, etc. (match to domain).
- **FMEA/FMECA** for safety-critical systems; **TRL** (ISO 16290 / NASA scale) for feasibility.
- Allocate **20–30% of timeline to Integration & Test**; account for component lead times.
- Define **interface ownership** and **ICDs** early for multi-disciplinary teams.

## Research Quality

- Prefer peer-reviewed sources over blogs; include standards documents (ISO, IEC, IEEE).
- Cross-reference multiple sources for key claims; note publication dates.

## Citation Format

```markdown
According to recent research on embedded system architectures (Smith et al., 2024)[^1], the microservice pattern...

[^1]: Smith, J., et al. (2024). Embedded System Architecture Patterns for IoT. *IEEE Transactions on Industrial Informatics*. DOI: [10.1109/TII.2024.xxxxx](https://doi.org/10.1109/TII.2024.xxxxx)
```

Web resources:

```markdown
The AUTOSAR standard defines a layered architecture for automotive ECUs[^2].

[^2]: AUTOSAR Consortium. (2024). AUTOSAR Classic Platform. Retrieved from [https://www.autosar.org/](https://www.autosar.org/) (Accessed: 2026-06-23)
```

## Example (Detailed Project Plan)

**User:** "I need a project plan for an autonomous drone inspection system for
power lines — autonomous flight along transmission lines, CV fault detection,
LiDAR obstacle avoidance, cellular reporting to a ground station. $500K, team of
6, 12-month timeline."

**Agent actions:**
1. Parse requirements → FR (autonomous flight, CV fault detection, LiDAR
   avoidance, cellular comms), NFR (safety, reliability, range), constraints
   ($500K, 6 people, 12 months).
2. Research → "autonomous drone inspection power line architecture", "UAV LiDAR
   obstacle avoidance", "CV power line fault detection", FAA regulations.
3. Design `system_architecture.md` (flight controller, CV module, LiDAR
   processing, comms, ground station).
4. `--mode wbs`, `--mode gantt` (12-month, phase gates), `--mode risks` (FAA,
   weather, CV accuracy, battery), `--mode references`, then `--mode plan` for a
   readable `project_plan.md`.
