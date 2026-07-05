"""CommandCenter CI gate for agent-technical-project-planner."""
import json
import subprocess
import sys
from pathlib import Path

import pytest

REPO = Path(__file__).resolve().parent.parent
SCRIPTS = REPO / ".github" / "skills" / "technical_project_planning" / "scripts"


def test_build_agents_importable():
    import agents  # noqa: F401


def test_build_agents_returns_list():
    try:
        from agents import build_agents
        result = build_agents()
        assert isinstance(result, list) and len(result) >= 1
    except ImportError:
        pytest.skip("MAF runtime not available")


def test_system_prompt_has_content():
    from agents import SYSTEM_PROMPT
    assert len(SYSTEM_PROMPT) > 100


def test_system_prompt_contains_skill_and_deliverables():
    """The prompt must describe the skill and all three deliverables."""
    from agents import SYSTEM_PROMPT
    text = SYSTEM_PROMPT.lower()
    assert "feasibility" in text
    assert "prd" in text
    assert "project plan" in text


def test_config_json_valid():
    cfg = json.loads((REPO / "config.json").read_text(encoding="utf-8"))
    assert cfg["name"] == "agent-technical-project-planner"
    assert cfg["max_mutation_attempts"] == 1
    assert isinstance(cfg.get("tags"), list) and cfg["tags"]


def test_agent_has_tools():
    """An agent with no tools can only apologise."""
    try:
        from agents import build_agents
        agent = build_agents()[0]
        tools = getattr(agent, "tools", None) or getattr(agent, "_tools", None) or []
        assert len(tools) > 0
    except ImportError:
        pytest.skip("MAF runtime not available")


@pytest.mark.parametrize("script", [
    "search_papers.py",
    "web_research.py",
    "fetch_paper.py",
    "pdf_to_markdown.py",
    "generate_project_plan.py",
    "export_drawio_to_png.py",
])
def test_scripts_help_works(script):
    """Every skill script must exist and respond to --help."""
    path = SCRIPTS / script
    assert path.exists(), f"missing script: {path}"
    r = subprocess.run([sys.executable, str(path), "--help"],
                       capture_output=True, text=True, cwd=str(REPO))
    assert r.returncode == 0, f"{script} --help failed: {r.stderr[:300]}"


def test_generator_modes_present():
    """The plan generator must expose all three deliverable modes."""
    r = subprocess.run([sys.executable, str(SCRIPTS / "generate_project_plan.py"), "--help"],
                       capture_output=True, text=True, cwd=str(REPO))
    for mode in ("feasibility", "prd", "wbs", "gantt", "risks",
                 "references", "plan", "compile"):
        assert mode in r.stdout, f"mode '{mode}' missing from generator CLI"


def test_drawio_mcp_configured():
    """Both Claude Code and VS Code must ship a valid drawio MCP config."""
    claude = json.loads((REPO / ".mcp.json").read_text(encoding="utf-8"))
    assert "drawio" in claude.get("mcpServers", {})
    vscode = json.loads((REPO / ".vscode" / "mcp.json").read_text(encoding="utf-8"))
    assert "drawio" in vscode.get("servers", {})
    assert (REPO / ".github" / "MCP_SETUP.md").exists()


def test_paper_sources_present():
    """search_papers.py must offer the expanded source list."""
    r = subprocess.run([sys.executable, str(SCRIPTS / "search_papers.py"), "--help"],
                       capture_output=True, text=True, cwd=str(REPO))
    for src in ("openalex", "europepmc", "dblp", "huggingface", "core"):
        assert src in r.stdout, f"source '{src}' missing from search_papers CLI"
