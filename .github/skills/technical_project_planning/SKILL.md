---
name: technical_project_planning
description: >
  Research-backed technical planning for hardware-software, multi-disciplinary
  systems engineering projects. Produces three deliverables — (1) technical
  feasibility reports (state-of-the-art review + TRL + trade study + go/no-go),
  (2) high-level PRD + systems engineering plans (requirements + architecture),
  and (3) detailed project plans (WBS, Gantt, risk register, references). Use
  when the user gives a problem statement or requirements and wants feasibility
  analysis, prior-art / SOTA research, a system architecture, a PRD, or a full
  project plan.
when_to_use: >
  User provides a technical problem statement or requirements and asks: can this
  be built (feasibility / prior art / state of the art), what should we build at
  a high level (PRD / system architecture / requirements), or how/when do we
  build it (project plan / WBS / Gantt / risks).
authority: read
cost_tier: 2
version: 0.2.0
---

# Technical Project Planning

Plans hardware-software, multi-disciplinary systems engineering projects, backed
by research across academic databases and the web.

## Deliverables

| # | Deliverable | Generator mode | Output file |
|---|-------------|----------------|-------------|
| 1 | Technical Feasibility Report | `--mode feasibility` | `technical_feasibility_report.md` |
| 2 | PRD + Systems Engineering Plan | `--mode prd` | `prd_systems_engineering_plan.md` |
| 3 | Detailed Project Plan | `--mode wbs/gantt/risks/references` then `--mode plan` | `project_plan.md` (+ supporting files) |

> The master `project_plan.md` uses **`--mode plan`** — a concise, readable plan
> that links to the detailed artefacts. Use `--mode compile` only when the user
> wants the full bundle with every artefact inlined into one long document.

## Scripts

| Script | Purpose |
|--------|---------|
| `scripts/web_research.py` | Web search: industry practice, prior art, standards, news, tech comparison |
| `scripts/search_papers.py` | Academic search across 9 sources (see below) |
| `scripts/fetch_paper.py` | Download open-access papers |
| `scripts/pdf_to_markdown.py` | Convert paper PDFs to markdown |
| `scripts/generate_project_plan.py` | Generate every deliverable (feasibility, prd, wbs, gantt, risks, references, plan, compile) |
| `scripts/export_drawio_to_png.py` | Export `.drawio` diagrams to PNG/SVG (fallback to the draw.io MCP) |

### Academic sources (`search_papers.py --source`)

No key required: `semantic_scholar`, `crossref`, `arxiv`, `openalex`,
`europepmc`, `dblp`, `huggingface`.
Key required: `google_scholar` (`SERPAPI_API_KEY`), `core` (`CORE_API_KEY`).
`--source all` queries everything; key-gated sources skip gracefully if no key.
Comma-separate to combine, e.g. `--source openalex,huggingface,dblp`.

## Usage

```bash
# 1. RESEARCH (always first) — prior art + state of the art
python .github/skills/technical_project_planning/scripts/search_papers.py \
    --topic "<key technical challenge>" --source all --limit 30 \
    --output "outputs/<slug>/research/papers_challenge.json"

python .github/skills/technical_project_planning/scripts/web_research.py \
    --mode prior-art --query "<project description>" --num-results 15 \
    --output "outputs/<slug>/research/web_prior_art.json"

# Compile references after research
python .github/skills/technical_project_planning/scripts/generate_project_plan.py \
    --mode references --research-dir "outputs/<slug>/research/" \
    --output "outputs/<slug>/references.md"

# 2a. DELIVERABLE 1 — Feasibility report
python .github/skills/technical_project_planning/scripts/generate_project_plan.py \
    --mode feasibility --project-name "<name>" --domain "<domain>" \
    --project-dir "outputs/<slug>/" \
    --output "outputs/<slug>/technical_feasibility_report.md"

# 2b. DELIVERABLE 2 — PRD + systems engineering plan
python .github/skills/technical_project_planning/scripts/generate_project_plan.py \
    --mode prd --project-name "<name>" --domain "<domain>" \
    --project-dir "outputs/<slug>/" \
    --output "outputs/<slug>/prd_systems_engineering_plan.md"

# 2c. DELIVERABLE 3 — Detailed project plan
python .github/skills/technical_project_planning/scripts/generate_project_plan.py \
    --mode wbs   --project-name "<name>" --output "outputs/<slug>/wbs.md"
python .github/skills/technical_project_planning/scripts/generate_project_plan.py \
    --mode gantt --project-name "<name>" --wbs "outputs/<slug>/wbs.md" \
    --start-date 2026-07-01 --output "outputs/<slug>/gantt_chart.md"
python .github/skills/technical_project_planning/scripts/generate_project_plan.py \
    --mode risks --project-name "<name>" --domain "<domain>" \
    --output "outputs/<slug>/risk_register.md"
python .github/skills/technical_project_planning/scripts/generate_project_plan.py \
    --mode references --project-name "<name>" \
    --research-dir "outputs/<slug>/research/" --output "outputs/<slug>/references.md"
# Master plan — readable (recommended). Run AFTER wbs/gantt/risks so it can
# pull the phase plan and top risks from them.
python .github/skills/technical_project_planning/scripts/generate_project_plan.py \
    --mode plan --project-name "<name>" --project-dir "outputs/<slug>/" \
    --output "outputs/<slug>/project_plan.md"
# Optional: full bundle with every artefact inlined into one document.
python .github/skills/technical_project_planning/scripts/generate_project_plan.py \
    --mode compile --project-name "<name>" --project-dir "outputs/<slug>/" \
    --output "outputs/<slug>/project_plan_full.md"
```

After generating any document, **replace every `<!-- COPILOT: ... -->`
placeholder** with real, research-grounded, project-specific content.

## Diagrams (draw.io MCP)

Produce proper draw.io diagrams (architecture, block, data-flow / interface)
with the **draw.io MCP** — see [`../../MCP_SETUP.md`](../../MCP_SETUP.md). If the
`drawio` MCP is not available, **prompt the user to set it up** before drawing.

1. Author the diagram via the MCP and save the source to
   `outputs/<slug>/diagrams/<name>.drawio`.
2. Export to PNG (MCP, or the fallback script):
   ```bash
   python .github/skills/technical_project_planning/scripts/export_drawio_to_png.py \
       --input-dir outputs/<slug>/diagrams --output-dir outputs/<slug>/images
   ```
3. Embed the PNG in the deliverable: `![System Architecture](images/<name>.png)`.

Use draw.io for the main architecture diagrams; reserve Mermaid for quick inline
diagrams (sequence, simple flow, Gantt).

## Required / Optional Environment Variables

- `SERPAPI_API_KEY` — optional; enables `web_research.py` and Google Scholar.
  Without it, use the platform `web_search`/`fetch_page` tools and the no-key
  academic sources.
- `SEMANTIC_SCHOLAR_API_KEY` — optional; higher rate limits.
- `CROSSREF_EMAIL` / `OPENALEX_EMAIL` — optional; polite-pool (faster) access.
- `CORE_API_KEY` — optional; enables the CORE open-access source.
- `UNPAYWALL_EMAIL` — optional; open-access PDF lookup for `fetch_paper.py`.

## Outputs

Deliverables and synthesized research to `outputs/{slug}/`; raw search JSON to
`outputs/{slug}/research/`. API response caches go to `.tmp/search_cache/` and
`.tmp/web_cache/` (regenerable, not durable).
