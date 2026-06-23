# draw.io MCP — Setup

This agent draws **proper draw.io diagrams** (system architectures, block
diagrams, data-flow / interface diagrams) via the **draw.io MCP server**, then
exports them to PNG/SVG and embeds them in deliverables. Set the MCP up once per
tool below.

> **Prerequisite:** Node.js 18+ (provides `npx`). Check with `node --version`.
> The MCP server is `@drawio/mcp`, run via `npx -y @drawio/mcp` (downloaded on
> first use). The draw.io MCP pairs with the draw.io editor — install the
> **draw.io VS Code extension** (`hediet.vscode-drawio`) or use the draw.io
> desktop app so the MCP has an editor to drive.

## Claude Code (local or cloud)

The repo ships `.mcp.json` at the project root. On first session Claude Code
will detect it and **ask you to approve the `drawio` MCP server** — approve it.

Verify / manage manually:
```bash
claude mcp list                 # should show: drawio
# if missing, add it at user or project scope:
claude mcp add drawio -- npx -y @drawio/mcp
```

## VS Code (Copilot Chat / agent mode)

The repo ships `.vscode/mcp.json` (and an `mcp.servers` block in
`.vscode/settings.json`). When you open the folder VS Code will offer to **start
the `drawio` MCP server** — start it. Also install the recommended
**draw.io extension** when VS Code prompts (`hediet.vscode-drawio`).

Manage: Command Palette → "MCP: List Servers" → start/restart `drawio`.

## GitHub Copilot (chat)

Copilot Chat reads the same `.vscode/mcp.json`. Enable the `drawio` server from
the MCP/tools picker in the chat panel, then select the Technical Project
Planner agent.

## Fallback (no MCP)

If the MCP is unavailable, the agent can still render diagrams it has written as
`.drawio` files:
- **draw.io VS Code extension** — right-click the `.drawio` file → *Export* → PNG.
- **draw.io desktop CLI** — `drawio --export --format png --output out.png in.drawio`.
- **Script** — `python .github/skills/technical_project_planning/scripts/export_drawio_to_png.py --input-dir outputs/<slug>/diagrams --output-dir outputs/<slug>/images`
  (uses the desktop CLI if installed, else a best-effort public web export).

## Where diagrams live

- Editable sources: `outputs/<slug>/diagrams/*.drawio`
- Exported images: `outputs/<slug>/images/*.png`
- Embed the PNGs in the deliverable markdown (feasibility report / PRD / plan).
