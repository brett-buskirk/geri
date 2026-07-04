#!/usr/bin/env python3
# screenshot.py — regenerate the README hero (docs/geri-hunt.png).
#
# Renders a REPRESENTATIVE `geri hunt` (illustrative fake acme-* data, NOT a live
# run — a live sweep would expose the estate's real security alerts) into a clean
# terminal-window PNG matching the rest of the toolkit's shots.
#
# Dev-only.  pip3 install --user rich cairosvg  &&  python3 docs/screenshot.py
import os, tempfile
from rich.console import Console
from rich.text import Text
import cairosvg

LINES = [
    "",
    "  [bold]geri hunt[/]  [dim]· what needs running down · 09:14[/]",
    "  [dim](network — a full alerts + deps + actions sweep)[/]",
    "",
    "  [bold]acme-api[/]",
    "    [red]●[/] 3 open alerts (worst: high)",
    "    [yellow]⚓[/] 2 unpinned action usages",
    "",
    "  [bold]acme-web[/]",
    "    [yellow]●[/] 1 open alert (worst: moderate)",
    "",
    "  [bold]acme-infra[/]",
    "    [yellow]⚓[/] 1 unpinned action usage",
    "",
    "  [bold]acme-mobile[/]",
    "    [dim]∙ unmonitored (manifest, no dependabot.yml)[/]",
    "",
    "  [bold]4 alerts · 6 outdated dep signals · 3 unpinned actions[/]",
    "",
]

texts = [Text.from_markup(l) for l in LINES]
con = Console(record=True, width=max(t.cell_len for t in texts) + 2)
for t in texts:
    con.print(t)
svg = tempfile.mktemp(suffix=".svg")
con.save_svg(svg, title="geri hunt")
out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "geri-hunt.png")
cairosvg.svg2png(url=svg, write_to=out, scale=2)
os.unlink(svg)
print("wrote", out)
