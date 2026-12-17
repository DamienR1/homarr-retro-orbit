#!/usr/bin/env python3
"""Fill template.css with each palette: python3 build.py  ->  themes/Retro-*.css"""
import re
from pathlib import Path

here = Path(__file__).parent
template = (here / "template.css").read_text()


def fill(palette):
    def value(match):
        key = match[1]
        if key.endswith("_RGBC"):  # "#0E1F3A" -> "14, 31, 58", for rgba()
            color = palette[key.removesuffix("_RGBC")]
            return ", ".join(str(int(color[i:i + 2], 16)) for i in (1, 3, 5))
        return palette[key]
    return re.sub(r"\{\{(\w+)\}\}", value, template)


for file in sorted((here / "palettes").glob("*.palette")):
    palette = dict(re.findall(r'^(\w+)="([^"]*)"', file.read_text(), re.M))
    css = fill(palette)
    assert "{{" not in css and css.count("{") == css.count("}"), file.name
    (here / "themes" / f"{palette['FILE']}.css").write_text(css)
    print(palette["FILE"])
