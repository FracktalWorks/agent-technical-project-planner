# CLAUDE.md — Technical Project Planner

Claude Code orchestrates this agent the same way VS Code Copilot Chat and
CommandCenter do. The agent definition lives in `.github/` — read these first:

- **`.github/prompts/system.md`** — your runtime system prompt (role + rules).
- **`.github/skills/technical_project_planning/SKILL.md`** — the source of truth
  for scripts, flags, sources, and output paths. Read before running anything.
- **`.github/agents/technical-project-planner.agent.md`** — the agent persona.
- **`AGENTS.md`** — full orientation.

## What this agent does

Research-backed technical planning for hardware-software, systems engineering
projects. Produces **three deliverables** — ask which one the user wants:

1. **Technical Feasibility Report** — `--mode feasibility`
2. **PRD + Systems Engineering Plan** — `--mode prd`
3. **Detailed Project Plan** — `--mode wbs/gantt/risks/references` then
   `--mode plan` (concise, readable master plan; recommended). Use `--mode
   compile` only for the full bundle with every artefact inlined.

## Workflow

1. Clarify the deliverable, problem statement, requirements, constraints, domain.
2. **Research first** (always), saving raw JSON to `outputs/{slug}/research/`:
   ```bash
   python .github/skills/technical_project_planning/scripts/search_papers.py \
       --topic "<challenge>" --source all --limit 30 \
       --output "outputs/{slug}/research/papers.json"
   python .github/skills/technical_project_planning/scripts/web_research.py \
       --mode prior-art --query "<project>" \
       --output "outputs/{slug}/research/web_prior_art.json"
   ```
   Academic sources (no key): Semantic Scholar, CrossRef, arXiv, OpenAlex,
   Europe PMC, DBLP, Hugging Face Papers. Key-gated: Google Scholar, CORE.
3. Synthesize `outputs/{slug}/research_summary.md`, then compile references and
   generate the deliverable with `generate_project_plan.py`.
4. **Replace every `<!-- COPILOT -->` placeholder** with real, cited content.

## Rules

- Always research before asserting — never fabricate SOTA results, numbers,
  standards, or citations. Flag paywalled/missing sources.
- Write all deliverables to `outputs/{project-slug}/`.
- All API keys are optional (`.env`) — no-key sources and `WebSearch`/`WebFetch`
  work without credentials.
- Run `python -m pytest tests/ -v` after changing scripts or `agents.py`.
