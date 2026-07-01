"""
Build a presentation deck: a title slide, one stat-callout slide per finding,
and a closing recommendations slide -- each slide gets a real visual element,
not bullets alone.

Requires: python-pptx (pip install python-pptx) - not part of this repo's
default pandas/numpy/stdlib convention, but the minimum needed to produce a
real .pptx rather than a text outline renamed to .pptx.

Usage:
    python deck_builder.py --title "Q3 Revenue Review" --output deck.pptx
    python deck_builder.py --output deck.pptx   # demo content
"""

import argparse
import sys

try:
    from pptx import Presentation
    from pptx.util import Inches, Pt
    from pptx.dml.color import RGBColor
    from pptx.enum.text import PP_ALIGN
except ImportError:
    sys.exit("Missing dependency: run 'pip install python-pptx' before using this script.")

PRIMARY = RGBColor(0x1E, 0x27, 0x61)   # Midnight Executive palette
ACCENT = RGBColor(0xFF, 0xFF, 0xFF)


def add_title_slide(prs, title: str, subtitle: str):
    slide = prs.slides.add_slide(prs.slide_layouts[0])
    slide.shapes.title.text = title
    slide.shapes.title.text_frame.paragraphs[0].font.size = Pt(40)
    slide.placeholders[1].text = subtitle
    return slide


def add_stat_slide(prs, headline: str, stat: str, label: str):
    """One finding = one big number + one headline, not a bullet list."""
    slide = prs.slides.add_slide(prs.slide_layouts[6])  # blank layout

    title_box = slide.shapes.add_textbox(Inches(0.5), Inches(0.4), Inches(9), Inches(1))
    tf = title_box.text_frame
    tf.text = headline
    tf.paragraphs[0].font.size = Pt(28)
    tf.paragraphs[0].font.bold = True
    tf.paragraphs[0].alignment = PP_ALIGN.LEFT

    stat_box = slide.shapes.add_textbox(Inches(0.5), Inches(2), Inches(9), Inches(2))
    stf = stat_box.text_frame
    stf.text = stat
    stf.paragraphs[0].font.size = Pt(72)
    stf.paragraphs[0].font.bold = True
    stf.paragraphs[0].font.color.rgb = PRIMARY
    stf.paragraphs[0].alignment = PP_ALIGN.LEFT

    label_box = slide.shapes.add_textbox(Inches(0.5), Inches(4), Inches(9), Inches(0.8))
    ltf = label_box.text_frame
    ltf.text = label
    ltf.paragraphs[0].font.size = Pt(16)
    ltf.paragraphs[0].alignment = PP_ALIGN.LEFT
    return slide


def add_recommendations_slide(prs, title: str, recommendations: list):
    slide = prs.slides.add_slide(prs.slide_layouts[1])
    slide.shapes.title.text = title
    body = slide.placeholders[1].text_frame
    body.clear()
    for i, rec in enumerate(recommendations):
        p = body.paragraphs[0] if i == 0 else body.add_paragraph()
        p.text = rec
        p.level = 0
    return slide


def build_deck(title: str, subtitle: str, findings: list, recommendations: list) -> Presentation:
    prs = Presentation()
    add_title_slide(prs, title, subtitle)
    for headline, stat, label in findings:
        add_stat_slide(prs, headline, stat, label)
    add_recommendations_slide(prs, "Recommendations", recommendations)
    return prs


def main():
    parser = argparse.ArgumentParser(description="Build a presentation deck with stat-callout slides.")
    parser.add_argument("--title", default="Analysis Readout", help="Deck title")
    parser.add_argument("--output", default="deck.pptx", help="Output .pptx path")
    args = parser.parse_args()

    subtitle, findings, recs = demo_content()
    prs = build_deck(args.title, subtitle, findings, recs)
    prs.save(args.output)
    print(f"Wrote {args.output}: 1 title slide, {len(findings)} stat-callout slides, "
          "1 recommendations slide.")


def demo_content():
    subtitle = "Q3 2026 revenue and retention findings"
    findings = [
        ("EU expansion is outperforming", "+22%", "EU revenue growth, quarter over quarter"),
        ("Enterprise segment is softening", "-5%", "US enterprise revenue, quarter over quarter"),
        ("Acquisition cost is rising in APAC", "+12%", "CAC growth vs. 3% revenue growth in APAC"),
    ]
    recs = [
        "Reallocate Q4 marketing spend toward EU",
        "Investigate US enterprise churn drivers before renewal season",
        "Pause APAC paid acquisition pending a CAC review",
    ]
    return subtitle, findings, recs


if __name__ == "__main__":
    if len(sys.argv) == 1:
        subtitle, findings, recs = demo_content()
        prs = build_deck("Demo Analysis Readout", subtitle, findings, recs)
        prs.save("/tmp/_deck_demo.pptx")
        print("Demo deck written to /tmp/_deck_demo.pptx")
        print(f"1 title slide, {len(findings)} stat-callout slides (one number each, "
              "not bullets), 1 recommendations slide")
    else:
        main()
