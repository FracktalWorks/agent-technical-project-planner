# agent-technical-project-planner — Copilot Instructions

Research-backed technical project planning agent for hardware-software, systems
engineering projects. CommandCenter-compatible (DOE v2).

Produces **three deliverables**: (1) technical feasibility reports (state-of-the-art
review + TRL + trade study + go/no-go verdict), (2) high-level PRD + systems
engineering plans, and (3) detailed project plans (WBS, Gantt, risk register).

- Skill & scripts: `.github/skills/technical_project_planning/`
- System prompt: `.github/prompts/system.md`
- Always research prior art / SOTA first (`search_papers.py`, `web_research.py`),
  then generate the deliverable with `generate_project_plan.py`.
- Write all deliverables to `outputs/{project-slug}/`; never fabricate citations.
- Draw architecture diagrams with the **draw.io MCP** (`.vscode/mcp.json`); if the
  `drawio` server isn't running, prompt the user to set it up — see
  [`.github/MCP_SETUP.md`](MCP_SETUP.md). Save `.drawio` sources + embed PNGs.
