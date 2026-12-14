"""Build the "Bar Moons" font: half-circle shapes exactly one line tall, for
drawing prompt-style segment ends in the noctalia bar.

  U+E0B4  half disc, flat side left, bulging right
  U+E0B6  half disc, flat side right, bulging left
  U+E0C0  block with a half disc cut out of its left side (inverse of U+E0B4)

Usage: uv run --no-project --with fonttools python mkfont.py BarMoons.ttf
"""

import math
import sys

from fontTools.fontBuilder import FontBuilder
from fontTools.pens.ttGlyphPen import TTGlyphPen


# The whole em above the baseline: with a descent the baseline lands on a
# fraction of a pixel at most sizes (22.4px at 28px), and the glyphs then sit
# blurred and off-center in the bar. This way any whole-pixel size is sharp.
UPM, ASC, DESC = 1000, 1000, 0
R = (ASC - DESC) / 2  # the shapes fill the whole line height
CY = DESC + R
ADV = int(R)
INV_ADV = ADV + 200
ARC = [-math.pi / 2 + i * math.pi / 48 for i in range(49)]  # bottom to top


def glyph(points):
    pen = TTGlyphPen(None)
    pen.moveTo(points[0])
    for x, y in points[1:]:
        pen.lineTo((round(x), round(y)))
    pen.closePath()
    return pen.glyph()


right = [(R * math.cos(a), CY + R * math.sin(a)) for a in ARC]
glyphs = {
    ".notdef": TTGlyphPen(None).glyph(),
    "space": TTGlyphPen(None).glyph(),
    "moonright": glyph(right),
    "moonleft": glyph([(ADV - x, y) for x, y in right]),
    # wider than the cutout: the next segment overlaps this glyph's right edge
    "moonrightinverse": glyph([(INV_ADV, DESC)] + right + [(INV_ADV, ASC)]),
}

fb = FontBuilder(UPM, isTTF=True)
fb.setupGlyphOrder(list(glyphs))
fb.setupCharacterMap(
    {0x20: "space", 0xE0B4: "moonright", 0xE0B6: "moonleft", 0xE0C0: "moonrightinverse"}
)
fb.setupGlyf(glyphs)
fb.setupHorizontalMetrics(
    {name: (INV_ADV if name == "moonrightinverse" else ADV, 0) for name in glyphs}
)
fb.setupHorizontalHeader(ascent=ASC, descent=DESC, lineGap=0)
fb.setupNameTable({"familyName": "Bar Moons", "styleName": "Regular"})
fb.setupOS2(
    sTypoAscender=ASC, sTypoDescender=DESC, sTypoLineGap=0, usWinAscent=ASC, usWinDescent=-DESC
)
fb.setupPost()
fb.save(sys.argv[1])
