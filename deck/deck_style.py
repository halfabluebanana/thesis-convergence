"""Shared slide style for the thesis decks.

Matches Masters Thesis_Convergence_Attribution_AS20261005.key: black ground,
outlined cards, Georgia display, Calibri body, IBM Plex Mono for labels.
Palette sampled from that file's PDF export.
"""

from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN
from pptx.enum.shapes import MSO_SHAPE

BLACK = RGBColor(0x00, 0x00, 0x00)
BRIGHT = RGBColor(0xFF, 0xFF, 0xFF)
INK = RGBColor(0xEA, 0xE9, 0xEA)
MUTED = RGBColor(0xA6, 0xA6, 0xA6)
STROKE = RGBColor(0xA6, 0xA6, 0xA6)
BAND = RGBColor(0x14, 0x14, 0x14)
PLATE = RGBColor(0xF4, 0xEF, 0xEC)

# Call sites written against the light deck use these names.
GREEN = BRIGHT
CARD = BAND
RULE = STROKE
WHITE = BLACK

SERIF = "Georgia"
SANS = "Calibri"
MONO = "IBM Plex Mono"


def new_deck():
    prs = Presentation()
    prs.slide_width = Inches(13.333)
    prs.slide_height = Inches(7.5)
    return prs


def blank(prs):
    return prs.slides.add_slide(prs.slide_layouts[6])


def bg(slide, color=BLACK):
    slide.background.fill.solid()
    slide.background.fill.fore_color.rgb = color


def text(slide, x, y, w, h, runs, size=15, font=SANS, color=INK,
         bold=False, italic=False, space_after=6, line=None, align=PP_ALIGN.LEFT):
    """runs: a string, or a list of (text, overrides-dict) paragraphs."""
    box = slide.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    tf = box.text_frame
    tf.word_wrap = True
    tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = 0
    items = [runs] if isinstance(runs, str) else runs
    for i, item in enumerate(items):
        body, over = (item, {}) if isinstance(item, str) else item
        para = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        para.alignment = over.get("align", align)
        para.space_after = Pt(over.get("space_after", space_after))
        if over.get("line", line):
            para.line_spacing = over.get("line", line)
        run = para.add_run()
        run.text = body
        run.font.size = Pt(over.get("size", size))
        run.font.name = over.get("font", font)
        run.font.bold = over.get("bold", bold)
        run.font.italic = over.get("italic", italic)
        run.font.color.rgb = over.get("color", color)
    return box


def card(slide, x, y, w, h, color=None):
    """Outlined panel: black fill, hairline grey stroke, rounded corners."""
    shape = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(x), Inches(y),
                                   Inches(w), Inches(h))
    shape.adjustments[0] = min(0.06, 0.4 / max(w, h))
    shape.fill.solid()
    shape.fill.fore_color.rgb = BLACK
    shape.line.color.rgb = STROKE
    shape.line.width = Pt(0.75)
    shape.shadow.inherit = False
    return shape


def band(slide, x, y, w, h, color=BAND):
    """Flat fill, no stroke. Table stripes and rules."""
    shape = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(x), Inches(y),
                                   Inches(w), Inches(h))
    shape.fill.solid()
    shape.fill.fore_color.rgb = color
    shape.line.fill.background()
    shape.shadow.inherit = False
    return shape


def plate(slide, x, y, w, h):
    """Light panel to sit a white-background figure on."""
    return band(slide, x, y, w, h, PLATE)


def chrome(slide, eyebrow, title, page, footer):
    """Eyebrow, title, footer rule and page number."""
    bg(slide)
    text(slide, 0.8, 0.55, 10.0, 0.3, eyebrow, size=11, font=MONO, color=MUTED)
    text(slide, 0.8, 0.9, 11.7, 1.0, title, size=32, font=SERIF, color=BRIGHT)
    band(slide, 0.8, 6.85, 11.73, 0.008, STROKE)
    text(slide, 0.8, 6.98, 9.0, 0.3, footer, size=9, font=MONO, color=MUTED)
    text(slide, 11.5, 6.98, 1.03, 0.3, str(page), size=9, font=MONO, color=MUTED,
         align=PP_ALIGN.RIGHT)


def labelled_card(slide, x, y, w, h, label, body, note=None,
                  label_size=18, body_size=14):
    """Outlined card: serif heading, body text, mono note pinned near the foot."""
    card(slide, x, y, w, h)
    text(slide, x + 0.25, y + 0.2, w - 0.5, 0.4, label,
         size=label_size, font=SERIF, color=BRIGHT)
    text(slide, x + 0.25, y + 0.2 + label_size / 48, w - 0.5, h - 1.0, body,
         size=body_size, color=INK, line=1.15)
    if note:
        text(slide, x + 0.25, y + h - 0.95, w - 0.5, 0.85, note,
             size=body_size - 3, font=MONO, color=MUTED, line=1.2)
