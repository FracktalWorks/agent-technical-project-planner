# agent-technical-project-planner — Brief

A technical project planning agent for hardware-software, multi-disciplinary
systems engineering projects. Given a problem statement or set of requirements,
it researches prior art and the state of the art across academic databases
(Semantic Scholar, CrossRef, arXiv, OpenAlex, Europe PMC, DBLP, Hugging Face
Papers, CORE) and the web, then produces one of three research-backed
deliverables: (1) a **technical feasibility report** (SOTA review, technology
readiness, trade study, go/no-go verdict); (2) a **high-level PRD + systems
engineering plan** (requirements, system architecture, key technical decisions,
roadmap); or (3) a **detailed project plan** (WBS, Gantt chart, risk register,
references, compiled master plan). All work is driven by the
`technical_project_planning` skill and its Python scripts under
`.github/skills/technical_project_planning/scripts/`; deliverables and their
supporting research are written to `outputs/{project-slug}/`.
