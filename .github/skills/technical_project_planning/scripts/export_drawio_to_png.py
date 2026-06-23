#!/usr/bin/env python3
"""
export_drawio_to_png.py
-----------------------
Export draw.io diagrams (.drawio / .xml) to PNG/SVG/PDF so they can be embedded
in the agent's deliverables.

Export routes, in order of reliability:
  1. **draw.io MCP** (preferred, interactive) — configured for Claude Code in
     `.mcp.json` and for VS Code / Copilot in `.vscode/mcp.json`. The agent
     authors and exports diagrams through the MCP. See `.github/MCP_SETUP.md`.
  2. **draw.io desktop CLI** (this script, if installed) — reliable headless
     export. Install from https://www.drawio.com/ ; the `drawio` binary must be
     on PATH. On headless Linux, run under `xvfb-run`.
  3. **draw.io VS Code extension** — right-click a `.drawio` file -> Export.
  4. **Public web API** (this script, best-effort) — no install, but depends on
     the public export service and may be unavailable.

Usage:
    python export_drawio_to_png.py \
        --input outputs/<slug>/diagrams/system_architecture.drawio \
        --output outputs/<slug>/images/system_architecture.png

    python export_drawio_to_png.py \
        --input-dir outputs/<slug>/diagrams --output-dir outputs/<slug>/images
"""

import argparse
import shutil
import subprocess
import sys
from pathlib import Path

import requests

# Best-effort public export endpoint (live host; behaviour not guaranteed)
WEB_EXPORT_URL = "https://convert.diagrams.net/node/export"

# Candidate draw.io desktop CLI binary names / locations
CLI_CANDIDATES = [
    "drawio", "draw.io",
    "/Applications/draw.io.app/Contents/MacOS/draw.io",
    r"C:\Program Files\draw.io\draw.io.exe",
]


def _find_cli() -> str | None:
    for name in CLI_CANDIDATES:
        found = shutil.which(name)
        if found:
            return found
        if Path(name).exists():
            return name
    return None


def export_via_cli(cli: str, drawio_path: str, out_path: str,
                   fmt: str, scale: float) -> bool:
    Path(out_path).parent.mkdir(parents=True, exist_ok=True)
    cmd = [cli, "--export", "--format", fmt, "--scale", str(scale),
           "--output", out_path, drawio_path]
    try:
        r = subprocess.run(cmd, capture_output=True, text=True, timeout=120)
        if r.returncode == 0 and Path(out_path).exists():
            kb = Path(out_path).stat().st_size // 1024
            print(f"  ok  (cli) {Path(drawio_path).name} -> {out_path} ({kb} KB)")
            return True
        print(f"  x   (cli) {Path(drawio_path).name} failed: "
              f"{(r.stderr or r.stdout or '').strip()[:160]}")
        return False
    except Exception as e:
        print(f"  x   (cli) {Path(drawio_path).name} error: {e}")
        return False


def export_via_web(drawio_path: str, out_path: str, fmt: str, scale: float) -> bool:
    xml = Path(drawio_path).read_text(encoding="utf-8")
    try:
        resp = requests.post(
            WEB_EXPORT_URL,
            data={"format": fmt, "xml": xml, "scale": str(scale), "bg": "#ffffff"},
            timeout=60,
        )
        resp.raise_for_status()
        if not resp.content or "image" not in resp.headers.get("content-type", ""):
            print(f"  x   (web) {Path(drawio_path).name}: empty/invalid response "
                  f"from public export service.")
            return False
        out = Path(out_path)
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_bytes(resp.content)
        kb = len(resp.content) // 1024
        print(f"  ok  (web) {Path(drawio_path).name} -> {out_path} ({kb} KB)")
        return True
    except Exception as e:
        print(f"  x   (web) {Path(drawio_path).name} failed: {e}")
        return False


def export_drawio(drawio_path: str, out_path: str, fmt: str = "png",
                  scale: float = 2.0, cli: str | None = None) -> bool:
    src = Path(drawio_path)
    if not src.exists():
        print(f"  x   not found: {drawio_path}")
        return False
    if cli and export_via_cli(cli, drawio_path, out_path, fmt, scale):
        return True
    return export_via_web(drawio_path, out_path, fmt, scale)


def main():
    parser = argparse.ArgumentParser(
        description="Export draw.io diagrams to PNG/SVG/PDF.")
    parser.add_argument("--input", help="Single .drawio input file")
    parser.add_argument("--output", help="Single output path")
    parser.add_argument("--input-dir", help="Folder of .drawio files")
    parser.add_argument("--output-dir", help="Folder to write images into")
    parser.add_argument("--format", default="png",
                        choices=["png", "svg", "pdf"], help="Output format")
    parser.add_argument("--scale", type=float, default=2.0,
                        help="Raster scale for PNG (default: 2.0)")
    args = parser.parse_args()

    cli = _find_cli()
    if cli:
        print(f"Using draw.io CLI: {cli}")
    else:
        print("draw.io CLI not found — using best-effort public web export.\n"
              "For reliable export, use the draw.io MCP (see .github/MCP_SETUP.md), "
              "install draw.io desktop, or use the draw.io VS Code extension.")

    if args.input and args.output:
        sys.exit(0 if export_drawio(args.input, args.output, args.format,
                                    args.scale, cli) else 1)

    if args.input_dir and args.output_dir:
        files = sorted(Path(args.input_dir).glob("*.drawio")) + \
            sorted(Path(args.input_dir).glob("*.xml"))
        if not files:
            print(f"No .drawio/.xml files found in {args.input_dir}")
            sys.exit(1)
        ok = sum(export_drawio(str(f), f"{args.output_dir}/{f.stem}.{args.format}",
                               args.format, args.scale, cli) for f in files)
        print(f"\nExported {ok}/{len(files)} diagrams.")
        sys.exit(0 if ok == len(files) else 1)

    parser.print_help()
    sys.exit(1)


if __name__ == "__main__":
    main()
