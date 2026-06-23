"""agent-technical-project-planner — MAF Agent definitions.

Research-backed technical project planning agent for hardware-software,
multi-disciplinary systems engineering projects.

Exports:
    build_agents() -> list[GitHubCopilotAgent]   (Dynamic Agent Loader entry point)

Architecture (DOE v2):
  Layer 1 (Skills)        — .github/skills/technical_project_planning/SKILL.md
  Layer 2 (Orchestration) — THIS FILE (GitHubCopilotAgent via MAF)
  Layer 3 (Execution)     — .github/skills/technical_project_planning/scripts/*.py
"""
from __future__ import annotations

import asyncio
import os
import subprocess
import sys
from pathlib import Path
from typing import Any

# ── Paths ─────────────────────────────────────────────────────────────────────
AGENT_DIR   = Path(__file__).parent.resolve()
PROMPTS_DIR = AGENT_DIR / ".github" / "prompts"
SKILLS_DIR  = AGENT_DIR / ".github" / "skills"
SCRIPTS_DIR = AGENT_DIR / ".tmp" / "scripts"          # shared utils (on PYTHONPATH)
PLAN_SCRIPTS = SKILLS_DIR / "technical_project_planning" / "scripts"

if str(SCRIPTS_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPTS_DIR))


# ── Subprocess helpers ────────────────────────────────────────────────────────

def _run_env() -> dict[str, str]:
    env = os.environ.copy()
    existing = env.get("PYTHONPATH", "")
    scripts = str(SCRIPTS_DIR)
    env["PYTHONPATH"] = f"{scripts}{os.pathsep}{existing}" if existing else scripts
    return env


async def _run(args: list[str]) -> str:
    """Run a script as a subprocess. Raises RuntimeError on non-zero exit."""
    result = await asyncio.to_thread(
        subprocess.run, args,
        capture_output=True, text=True,
        cwd=str(AGENT_DIR), env=_run_env(),
    )
    if result.returncode != 0:
        raise RuntimeError(result.stderr or f"Script exited {result.returncode}")
    return result.stdout or "(no output)"


def _script(name: str) -> str:
    return str(PLAN_SCRIPTS / name)


# ── System prompt ─────────────────────────────────────────────────────────────

def _build_system_prompt() -> str:
    """Load system.md + append each skill's SKILL.md as a tool description block."""
    parts: list[str] = []
    system_md = PROMPTS_DIR / "system.md"
    if system_md.exists():
        parts.append(system_md.read_text(encoding="utf-8", errors="replace"))
        if SKILLS_DIR.exists():
            skill_sections: list[str] = []
            for skill_md in sorted(SKILLS_DIR.glob("*/SKILL.md")):
                content = skill_md.read_text(encoding="utf-8", errors="replace")
                skill_sections.append(f"\n### Tool: {skill_md.parent.name}\n\n{content}")
            if skill_sections:
                parts.append("\n\n---\n\n## Registered Skill Tool Descriptions\n")
                parts.extend(skill_sections)
    else:
        agents_md = AGENT_DIR / "AGENTS.md"
        if agents_md.exists():
            parts.append(agents_md.read_text(encoding="utf-8", errors="replace"))
    return "\n".join(parts)


SYSTEM_PROMPT = _build_system_prompt()


# ── Tool functions ────────────────────────────────────────────────────────────
# Each async def is a tool exposed to the LLM. Return str. Raise on failure.

async def search_papers(topic: str, source: str = "all", limit: int = 30,
                        output: str = "", years: str = "") -> str:
    """Search academic databases for prior art and state-of-the-art research.

    Use when the user needs research papers on a technical challenge. Searches
    Semantic Scholar, CrossRef, arXiv, OpenAlex, Europe PMC, DBLP, Hugging Face
    Papers (no key) plus Google Scholar and CORE (if keys are set).

    topic: the research topic / technical challenge.
    source: 'all' (default) or a comma-separated subset, e.g. 'openalex,dblp,huggingface'.
    limit: max papers to return.
    output: JSON output path, e.g. 'outputs/<slug>/research/papers_challenge.json'.
    years: optional year range like '2020-2026'.
    """
    args = [sys.executable, _script("search_papers.py"),
            "--topic", topic, "--source", source, "--limit", str(limit)]
    if years:
        args += ["--years", years]
    if output:
        args += ["--output", output]
    return await _run(args)


async def web_research(mode: str, query: str = "", num_results: int = 15,
                       output: str = "", queries_file: str = "") -> str:
    """Search the web for industry practice, prior art, standards, news, or tech comparisons.

    Requires SERPAPI_API_KEY. (For ad-hoc lookups without a key, use the injected
    web_search / fetch_page tools instead.)

    mode: one of 'search', 'prior-art', 'standards', 'news', 'tech-compare', 'multi'.
    query: the search query (required unless mode='multi').
    num_results: max results.
    output: output file (single mode) or directory (multi mode).
    queries_file: JSON file of queries (required for mode='multi').
    """
    args = [sys.executable, _script("web_research.py"),
            "--mode", mode, "--num-results", str(num_results)]
    if query:
        args += ["--query", query]
    if queries_file:
        args += ["--queries-file", queries_file]
    if output:
        args += ["--output", output]
    return await _run(args)


async def fetch_papers(json_path: str = "", doi: str = "", arxiv: str = "",
                       output: str = ".tmp/papers/", max_papers: int = 10) -> str:
    """Download open-access papers (PDFs) via Unpaywall / arXiv.

    Use after search_papers to pull full text of the most relevant open-access papers.

    json_path: a papers JSON produced by search_papers (batch mode), OR
    doi / arxiv: a single paper identifier.
    output: directory to save PDFs.
    max_papers: cap for batch mode.
    """
    args = [sys.executable, _script("fetch_paper.py"), "--output", output,
            "--max", str(max_papers)]
    if json_path:
        args += ["--json", json_path]
    if doi:
        args += ["--doi", doi]
    if arxiv:
        args += ["--arxiv", arxiv]
    return await _run(args)


async def pdf_to_markdown(input_path: str, output: str = "", batch: bool = True) -> str:
    """Convert downloaded paper PDFs into readable markdown for analysis.

    input_path: a PDF file or a directory of PDFs.
    output: markdown file or directory.
    batch: True to convert every PDF in a directory.
    """
    args = [sys.executable, _script("pdf_to_markdown.py"), "--input", input_path]
    if output:
        args += ["--output", output]
    if batch:
        args += ["--batch"]
    return await _run(args)


async def generate_plan(mode: str, project_name: str, output: str,
                        domain: str = "", project_dir: str = "",
                        research_dir: str = "", requirements: str = "",
                        wbs: str = "", start_date: str = "") -> str:
    """Generate any of the three deliverables (and their sub-documents).

    mode:
      'feasibility' — technical feasibility report (SOTA, TRL, trade study, verdict)
      'prd'         — high-level PRD + systems engineering plan
      'wbs'         — work breakdown structure (detailed plan)
      'gantt'       — Mermaid Gantt chart (needs --wbs + start_date)
      'risks'       — risk register (uses domain)
      'references'  — compile bibliography (uses research_dir)
      'compile'     — compile the master project_plan.md (uses project_dir)

    output: output markdown path (required).
    domain: project domain (feasibility/prd/risks).
    project_dir: deliverables folder, e.g. 'outputs/<slug>/' (feasibility/prd/compile).
    research_dir: raw research folder, e.g. 'outputs/<slug>/research/' (references).
    requirements: parsed requirements JSON (wbs).
    wbs: path to wbs.md (gantt).
    start_date: project start YYYY-MM-DD (gantt).
    """
    args = [sys.executable, _script("generate_project_plan.py"),
            "--mode", mode, "--project-name", project_name, "--output", output]
    if domain:
        args += ["--domain", domain]
    if project_dir:
        args += ["--project-dir", project_dir]
    if research_dir:
        args += ["--research-dir", research_dir]
    if requirements:
        args += ["--requirements", requirements]
    if wbs:
        args += ["--wbs", wbs]
    if start_date:
        args += ["--start-date", start_date]
    return await _run(args)


async def export_diagrams(input_dir: str = "", output_dir: str = "",
                          input_file: str = "", output_file: str = "",
                          fmt: str = "png") -> str:
    """Export draw.io diagrams (.drawio) to PNG/SVG/PDF for embedding in deliverables.

    Prefer authoring and exporting diagrams via the **draw.io MCP** (see
    .github/MCP_SETUP.md). Use this headless fallback to batch-render .drawio
    files the agent has saved.

    input_dir / output_dir: render every .drawio in a folder, e.g.
        input_dir='outputs/<slug>/diagrams', output_dir='outputs/<slug>/images'.
    input_file / output_file: render a single diagram.
    fmt: png (default), svg, or pdf.
    """
    args = [sys.executable, _script("export_drawio_to_png.py"), "--format", fmt]
    if input_file and output_file:
        args += ["--input", input_file, "--output", output_file]
    elif input_dir and output_dir:
        args += ["--input-dir", input_dir, "--output-dir", output_dir]
    else:
        raise RuntimeError(
            "Provide either input_file+output_file or input_dir+output_dir.")
    return await _run(args)


# ── LiteLLM provider (CommandCenter mode) ────────────────────────────────────

def _llm_provider() -> dict[str, Any]:
    base_url = os.environ.get("LITELLM_BASE_URL", "http://127.0.0.1:8080")
    api_key  = os.environ.get("LITELLM_MASTER_KEY", "sk-local")
    return {"type": "openai", "base_url": f"{base_url}/v1", "api_key": api_key}


# ── Agent factory ─────────────────────────────────────────────────────────────

def build_agent() -> "GitHubCopilotAgent":
    from agent_framework_github_copilot import GitHubCopilotAgent  # type: ignore[import]
    from copilot.types import PermissionHandler                     # type: ignore[import]

    return GitHubCopilotAgent(
        name="technical-project-planner",
        description=(
            "Research-backed technical project planning for hardware-software "
            "systems engineering. Produces feasibility reports, high-level PRD + "
            "systems engineering plans, and detailed project plans."
        ),
        instructions=SYSTEM_PROMPT,
        tools=[
            search_papers,
            web_research,
            fetch_papers,
            pdf_to_markdown,
            generate_plan,
            export_diagrams,
        ],
        default_options={
            "model": "tier-balanced",
            "provider": _llm_provider(),
            "mcp_servers": {},
            "on_permission_request": PermissionHandler.approve_all,
        },
    )


def build_agents() -> list:
    """Dynamic Agent Loader entry point. Synchronous, zero-argument, pure."""
    return [build_agent()]


__all__ = ["build_agents", "build_agent", "SYSTEM_PROMPT"]
