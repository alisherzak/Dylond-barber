"""
Build a single owner-facing PDF for Dylans Moda Barbers.

Pages:
1. Cover
2. Desktop preview
3. Mobile preview
4. Why this website works
5. Investment
6. Next steps
"""
from pathlib import Path

from PIL import Image as PILImage
from reportlab.lib.colors import HexColor
from reportlab.lib.pagesizes import A4
from reportlab.lib.utils import ImageReader
from reportlab.pdfgen import canvas

W, H = A4

# Palette matched to the Dylan site refresh.
BLACK = HexColor("#16110E")
CHARCOAL = HexColor("#221814")
GOLD = HexColor("#C06F3B")
IVORY = HexColor("#F7F1E8")
DIM = HexColor("#AA9A8C")
LINE = HexColor("#3A2D26")
FOREST = HexColor("#4D6554")
OLIVE = HexColor("#7E8D74")
WARM = HexColor("#201613")
WARMHI = HexColor("#2B1E18")

BASE = Path(r"C:\Users\alish\Documents\codex projects\DYLONS BARBER")
SHOTS = BASE / "screenshots"
ASSETS = BASE / "assets"
OUT_PATH = BASE / "Dylans Moda Barbers - Website Demo.pdf"

REQUIRED_IMAGES = [
    SHOTS / "desktop.png",
    SHOTS / "mob_hero.png",
    SHOTS / "mob_services.png",
    SHOTS / "mob_location.png",
    ASSETS / "shop.jpg",
]


def ensure_inputs():
    missing = [str(path) for path in REQUIRED_IMAGES if not path.exists()]
    if missing:
        raise FileNotFoundError(
            "Missing required assets for PDF build:\n- " + "\n- ".join(missing)
        )


c = canvas.Canvas(str(OUT_PATH), pagesize=A4)


def bg(col=None):
    c.setFillColor(col or BLACK)
    c.rect(0, 0, W, H, fill=1, stroke=0)


def frame():
    c.setFillColor(GOLD)
    c.rect(0, H - 4, W, 4, fill=1, stroke=0)
    c.rect(0, 0, 4, H, fill=1, stroke=0)


def rule(y, x1=40, x2=None, col=None, width=0.5):
    c.setStrokeColor(col or LINE)
    c.setLineWidth(width)
    c.line(x1, y, x2 if x2 else W - 40, y)


def section_label(text, x=40, y=None):
    if y is None:
        y = H - 40
    c.setFillColor(GOLD)
    c.setFont("Helvetica", 8)
    c.drawString(x, y, text)
    rule(y - 8, x, x + len(text) * 5.5, GOLD)


def diagonal_texture():
    c.saveState()
    c.setStrokeColor(HexColor("#211915"))
    c.setLineWidth(0.4)
    for i in range(-100, int(W + H), 28):
        c.line(i, 0, i + H, H)
    c.restoreState()


def draw_wrapped(text, x, y, max_width, font_name="Helvetica", font_size=10, leading=14, color=IVORY):
    words = text.split()
    lines = []
    line = ""
    for word in words:
        candidate = word if not line else f"{line} {word}"
        if c.stringWidth(candidate, font_name, font_size) <= max_width:
            line = candidate
        else:
            if line:
                lines.append(line)
            line = word
    if line:
        lines.append(line)

    c.setFillColor(color)
    c.setFont(font_name, font_size)
    current_y = y
    for wrapped in lines:
        c.drawString(x, current_y, wrapped)
        current_y -= leading
    return current_y


def embed_image(path, x, y, max_w, max_h, gold_frame=True):
    img = PILImage.open(path)
    px_w, px_h = img.size
    scale = min(max_w / px_w, max_h / px_h)
    draw_w, draw_h = px_w * scale, px_h * scale
    draw_x = x + (max_w - draw_w) / 2
    draw_y = y + (max_h - draw_h) / 2
    c.drawImage(ImageReader(str(path)), draw_x, draw_y, draw_w, draw_h, preserveAspectRatio=False, mask="auto")
    if gold_frame:
        c.setStrokeColor(GOLD)
        c.setLineWidth(1.5)
        c.rect(draw_x - 1, draw_y - 1, draw_w + 2, draw_h + 2, fill=0, stroke=1)
    return draw_x, draw_y, draw_w, draw_h


def callout_box(x, y, w, h, text, font_size=11):
    c.setFillColor(WARMHI)
    c.rect(x, y, w, h, fill=1, stroke=0)
    c.setStrokeColor(GOLD)
    c.setLineWidth(1)
    c.rect(x, y, w, h, fill=0, stroke=1)
    c.setFillColor(IVORY)
    c.setFont("Helvetica", font_size)
    c.drawCentredString(x + w / 2, y + h / 2 - font_size * 0.35, text)


def bullet_row(x, y, title, body):
    c.setFillColor(GOLD)
    c.circle(x + 4, y + 4, 3, fill=1, stroke=0)
    c.setFillColor(IVORY)
    c.setFont("Times-Bold", 13)
    c.drawString(x + 16, y, title)
    return draw_wrapped(body, x + 16, y - 14, 245, font_name="Helvetica", font_size=9, leading=12, color=DIM)


def price_feature(x, y, text):
    c.setFillColor(GOLD)
    c.setFont("Helvetica-Bold", 10)
    c.drawString(x, y, "-")
    c.setFillColor(IVORY)
    c.setFont("Helvetica", 9.5)
    c.drawString(x + 14, y, text)


def footer_business_line(y=40):
    c.setFillColor(DIM)
    c.setFont("Helvetica", 7.5)
    c.drawCentredString(
        W / 2,
        y,
        "Dylans Moda Barbers - 3-4 The Corridor, Bath BA1 5AP - 01225 287219",
    )


def page_cover():
    bg()
    frame()
    diagonal_texture()

    c.setFillColor(HexColor("#110D0B"))
    c.rect(0, 0, W, 82, fill=1, stroke=0)

    c.setFillColor(GOLD)
    c.setFont("Helvetica", 8)
    c.drawCentredString(W / 2, H - 65, "WEBSITE DEMO  -  2026")
    rule(H - 76, W / 2 - 55, W / 2 + 55, GOLD)

    c.setFillColor(IVORY)
    c.setFont("Times-Bold", 47)
    c.drawCentredString(W / 2, H - 148, "This Is Your")
    c.drawCentredString(W / 2, H - 198, "Website.")

    c.setFillColor(GOLD)
    c.setFont("Times-BoldItalic", 22)
    c.drawCentredString(W / 2, H - 245, "Dylans Moda Barbers  -  Bath")

    c.setFillColor(DIM)
    c.setFont("Helvetica", 11)
    c.drawCentredString(W / 2, H - 278, "A polished, mobile-first website built around your shop.")
    c.drawCentredString(W / 2, H - 294, "Warm first impression. Clear services. Easy call and directions.")

    callout_box(W / 2 - 118, H - 345, 236, 28, "Custom website ready to show the owner", font_size=10.5)

    embed_image(SHOTS / "mob_hero.png", W / 2 - 66, H - 650, 132, 265, gold_frame=True)

    c.setFillColor(GOLD)
    c.setFont("Helvetica", 8)
    c.drawCentredString(W / 2, 52, "Traditional Turkish barbering in central Bath")
    c.setFillColor(DIM)
    c.setFont("Helvetica", 7)
    c.drawCentredString(W / 2, 36, "Complimentary cay and apple tea, free WiFi, 5 stations with TVs")

    c.showPage()


def page_desktop():
    bg()
    frame()
    section_label("DESKTOP PREVIEW", 40, H - 40)

    c.setFillColor(IVORY)
    c.setFont("Times-Bold", 29)
    c.drawString(40, H - 84, "How It Looks on a Desktop")
    c.setFillColor(DIM)
    c.setFont("Helvetica", 10)
    c.drawString(40, H - 106, "A strong first impression with the shop image, Dylan branding, and a clear path to call or visit.")
    rule(H - 120)

    embed_image(SHOTS / "desktop.png", 28, 58, W - 56, H - 178, gold_frame=True)

    c.setFillColor(DIM)
    c.setFont("Helvetica", 8)
    c.drawCentredString(W / 2, 42, "Real screenshot from the finished Dylan website")

    c.showPage()


def page_mobile():
    bg()
    frame()
    section_label("MOBILE PREVIEW", 40, H - 40)

    c.setFillColor(IVORY)
    c.setFont("Times-Bold", 29)
    c.drawString(40, H - 84, "Built for Phones First")
    c.setFillColor(DIM)
    c.setFont("Helvetica", 10)
    c.drawString(40, H - 106, "Most customers will find the shop on mobile, so the key sections are quick to scan and act on.")
    rule(H - 120)

    shot_w, shot_h = 148, 300
    gap = 12
    total_w = shot_w * 3 + gap * 2
    start_x = (W - total_w) / 2
    start_y = H - 155 - shot_h
    shots = [
        ("mob_hero.png", "Hero"),
        ("mob_services.png", "Services"),
        ("mob_location.png", "Location"),
    ]
    for index, (filename, label) in enumerate(shots):
        x = start_x + index * (shot_w + gap)
        embed_image(SHOTS / filename, x, start_y, shot_w, shot_h, gold_frame=True)
        c.setFillColor(DIM)
        c.setFont("Helvetica", 7.5)
        c.drawCentredString(x + shot_w / 2, start_y - 14, label.upper())

    callout_box(40, 38, W - 80, 34, "One tap to call. One tap for directions. Clean on every screen.", font_size=11)

    c.showPage()


def page_value():
    bg()
    frame()
    section_label("WHY THIS WORKS", 40, H - 40)

    c.setFillColor(IVORY)
    c.setFont("Times-Bold", 29)
    c.drawString(40, H - 84, "Why This Website Fits Dylan")
    c.setFillColor(DIM)
    c.setFont("Helvetica", 10)
    c.drawString(40, H - 106, "The copy and layout match the feel of the shop, not just the services list.")
    rule(H - 120)

    left_x = 40
    right_x = 336
    current_y = H - 164

    points = [
        ("Warm welcome", "The site talks about the greeting customers get in the shop, including complimentary cay and apple tea."),
        ("Traditional identity", "It presents Dylan as a traditional Turkish barber with a more premium, trustworthy first impression."),
        ("Comfort in the details", "Free WiFi and the 5 stations with TVs help sell the in-shop experience, not just the haircut."),
        ("Fast decisions", "Services, pricing, phone, and directions are all easy to find so new customers can act quickly."),
        ("Better visibility", "A proper website gives the business something stronger than social media alone when people search in Bath."),
    ]

    for title, body in points:
        current_y = bullet_row(left_x, current_y, title, body) - 14

    embed_image(ASSETS / "shop.jpg", right_x, 360, 220, 188, gold_frame=True)
    embed_image(SHOTS / "mob_location.png", right_x + 22, 90, 176, 248, gold_frame=True)

    c.setFillColor(OLIVE)
    c.setFont("Helvetica-Bold", 8.5)
    c.drawCentredString(right_x + 110, 72, "READY TO CALL, VISIT, AND TRUST")

    c.showPage()


def page_investment():
    bg()
    frame()
    section_label("INVESTMENT", 40, H - 40)

    c.setFillColor(IVORY)
    c.setFont("Times-Bold", 29)
    c.drawString(40, H - 84, "One Simple Price")
    c.setFillColor(DIM)
    c.setFont("Helvetica", 10)
    c.drawString(40, H - 106, "A single owner-facing option with room for extra tweak rounds if needed.")
    rule(H - 120)

    card_w, card_h = 294, 342
    card_x = (W - card_w) / 2
    card_y = (H - card_h) / 2 + 10

    c.setFillColor(WARM)
    c.rect(card_x, card_y, card_w, card_h, fill=1, stroke=0)
    c.setStrokeColor(GOLD)
    c.setLineWidth(2)
    c.rect(card_x, card_y, card_w, card_h, fill=0, stroke=1)

    mid_x = card_x + card_w / 2
    c.setFillColor(DIM)
    c.setFont("Helvetica", 8)
    c.drawCentredString(mid_x, card_y + card_h - 28, "CUSTOM WEBSITE")

    c.setFillColor(IVORY)
    c.setFont("Times-Bold", 52)
    c.drawCentredString(mid_x, card_y + card_h - 84, "\u00a3150")

    c.setFillColor(DIM)
    c.setFont("Helvetica", 9)
    c.drawCentredString(mid_x, card_y + card_h - 104, "one-time build price")
    rule(card_y + card_h - 118, card_x + 20, card_x + card_w - 20, GOLD)

    items = [
        "Dylan-branded design and styling",
        "Hero, about, services, location, and contact sections",
        "Mobile-first layout for real customer use",
        "Call and directions buttons built in",
        "Owner demo PDF and launch-ready site files",
        "Additional edits: \u00a325 per round",
    ]
    bullet_y = card_y + card_h - 146
    for item in items:
        price_feature(card_x + 28, bullet_y, item)
        bullet_y -= 22

    callout_box(card_x + 24, card_y + 30, card_w - 48, 36, "No packages. No retainer. Just a clean fixed price.", font_size=10.5)

    c.setFillColor(DIM)
    c.setFont("Helvetica", 8)
    c.drawCentredString(W / 2, card_y - 18, "Extra edit rounds are there if the owner wants small changes after review.")

    c.showPage()


def page_next_steps():
    bg()
    frame()
    section_label("NEXT STEPS", 40, H - 40)

    c.setFillColor(IVORY)
    c.setFont("Times-Bold", 29)
    c.drawString(40, H - 84, "How To Move Forward")
    c.setFillColor(DIM)
    c.setFont("Helvetica", 10)
    c.drawString(40, H - 106, "A simple path from owner approval to launch.")
    rule(H - 120)

    steps = [
        ("01", "Approve the direction", "Show the owner the site and confirm the overall look, wording, and feel."),
        ("02", "Send any final details", "Add any last photos, service changes, opening hours, or contact updates."),
        ("03", "Review the final tweak round", "If needed, one small revision round can tighten the last details before launch."),
        ("04", "Launch the website", "Publish the finished Dylan site so customers can find it, call it, and visit it."),
    ]

    start_y = H - 178
    step_gap = 122
    for index, (number, title, body) in enumerate(steps):
        y = start_y - index * step_gap
        c.setFillColor(GOLD)
        c.circle(66, y + 14, 18, fill=1, stroke=0)
        c.setFillColor(BLACK)
        c.setFont("Times-Bold", 13)
        c.drawCentredString(66, y + 10, number)

        c.setFillColor(IVORY)
        c.setFont("Times-Bold", 18)
        c.drawString(100, y + 18, title)
        draw_wrapped(body, 100, y, 390, font_name="Helvetica", font_size=10, leading=13, color=DIM)

        if index < len(steps) - 1:
            c.setStrokeColor(LINE)
            c.setLineWidth(0.9)
            c.line(66, y - 16, 66, y - 66)

    callout_box(40, 78, W - 80, 46, "If the owner likes this direction, the website is already in a strong place to finish and present.", font_size=11)
    footer_business_line(y=58)

    c.showPage()


def build():
    ensure_inputs()
    page_cover()
    page_desktop()
    page_mobile()
    page_value()
    page_investment()
    page_next_steps()
    c.save()
    size_kb = OUT_PATH.stat().st_size // 1024
    print(f"Done: {OUT_PATH}")
    print(f"Size: {size_kb} KB  |  Pages: 6")


if __name__ == "__main__":
    build()
