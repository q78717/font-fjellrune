#!/usr/bin/env python3
"""Render the README and article images in documentation/ from the built font (`make images`)."""
import os

from font_tools.grid import grid, printing_chars
from font_tools.palette import DENIM, RED
from font_tools.raster import line as _line
from font_tools.raster import save_rows

F = "fonts/ttf/Fjellrune-Regular.ttf"
OUT = "documentation/images"
ART_OUT = "documentation/article"


def line(font, text, px, **kw):
    return _line(font, text, px, asc=840, desc=260, **kw)


def main():
    save_rows(
        [
            line(F, "FJELLRUNE", 195, pad=36),
            line(F, "Angular Nordic display type with blade-cut strokes & axe-nick staves.", 48, pad=36),
            line(F, "<RV> <TH> <ODN>   ᚠᚢᚦᚨᚱᚲᚷᚹᚺᚾᛁᛃᛇᛈᛉᛊᛏᛒᛖᛗᛚᛜᛞᛟ", 96, color=RED, pad=36),
        ],
        os.path.join(OUT, "fjellrune-banner.png"),
    )
    save_rows(
        [
            line(F, "<RV> <TH> <TYR> <ODN> <Q>", 126, pad=28),
            line(F, "ᚠ ᚢ ᚦ ᚨ ᚱ ᚲ ᚷ ᚹ ᚺ ᚾ ᛁ ᛃ ᛇ ᛈ ᛉ ᛊ ᛏ ᛒ ᛖ ᛗ ᛚ ᛜ ᛞ ᛟ", 76, color=DENIM, pad=28),
        ],
        os.path.join(OUT, "runes.png"),
    )
    save_rows(
        [
            line(F, "Sølvløve fra Tromsø & Ålesund · Þór & Óðinn", 64, pad=28),
            line(F, "Žluťoučký kůň úpěl ďábelské ódy", 64, pad=28),
            line(F, "Zażółć gęślą jaźń · Árvíztűrő tükörfúrógép", 64, pad=28),
            line(F, "«Quotes» “curly” — £12 €34 ¥56 ₹78 © ® ™", 64, pad=28),
        ],
        os.path.join(OUT, "languages.png"),
    )
    save_rows(
        [
            line(F, "Fjellrune", 160, pad=30),
            line(F, "Nordic runic display · Ærøskøbing · Žluťoučký", 56, pad=30),
            line(F, "<RV> <TH> <ODN>   ᚠᚢᚦᚨᚱᚲᚷᚹᚺᚾᛁᛃ", 92, color=RED, pad=30),
        ],
        os.path.join(ART_OUT, "fjellrune-article.png"),
    )
    grid(F, printing_chars(F), os.path.join(OUT, "glyphs.png"), px=88, cols=20, guides=(700, 480))


if __name__ == "__main__":
    main()
