"""Renders the editable Mermaid maps in docs/maps/*.mmd to PNG with mermaid-cli.
Usage: python scripts/build_figures.py [path-to-mmdc] [puppeteer-config.json]"""
import pathlib, subprocess, sys
ROOT = pathlib.Path(__file__).resolve().parents[1]
mmdc = sys.argv[1] if len(sys.argv) > 1 else "mmdc"
extra = ["-p", sys.argv[2]] if len(sys.argv) > 2 else []
for f in sorted((ROOT / "docs" / "maps").glob("*.mmd")):
    subprocess.run([mmdc, "-i", str(f), "-o", str(f.with_suffix(".png")), "-b", "white", "-s", "2", *extra], check=True)
    print("rendered", f.with_suffix(".png").name)
