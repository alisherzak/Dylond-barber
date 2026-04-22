from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas
from reportlab.lib.colors import HexColor

W, H = A4  # 595.27 x 841.89

# ── Palette ──────────────────────────────────────────────────────────────────
BLACK   = HexColor('#191917')
CHARCOAL= HexColor('#1E1E1C')
DARK2   = HexColor('#111110')
GOLD    = HexColor('#C5A059')
IVORY   = HexColor('#F6F1E8')
DIM     = HexColor('#8A8680')
FOREST  = HexColor('#1C2B22')
LINE    = HexColor('#363634')
WARM    = HexColor('#1E1A10')
WARMHI  = HexColor('#2A200E')

OUT = r"C:\Users\alish\Documents\codex projects\DYLONS BARBER\Dylans Moda Barbers - Website Proposal.pdf"
c = canvas.Canvas(OUT, pagesize=A4)

# ── Helpers ───────────────────────────────────────────────────────────────────
def bg(col=None):
    c.setFillColor(col or BLACK)
    c.rect(0, 0, W, H, fill=1, stroke=0)

def frame():
    c.setFillColor(GOLD)
    c.rect(0, H-4, W, 4, fill=1, stroke=0)
    c.rect(0, 0, 4, H, fill=1, stroke=0)

def rule(y, x1=40, x2=None, col=None):
    c.setStrokeColor(col or LINE)
    c.setLineWidth(0.5)
    c.line(x1, y, x2 if x2 else W-40, y)

def section_label(txt, x=40, y=None):
    if y is None:
        y = H - 40
    c.setFillColor(GOLD)
    c.setFont('Helvetica', 8)
    c.drawString(x, y, txt)
    rule(y-8, x, x + len(txt)*5.5, GOLD)

def wrap(text, max_chars):
    words = text.split()
    lines, line = [], ''
    for w in words:
        if len(line) + len(w) <= max_chars:
            line += w + ' '
        else:
            if line:
                lines.append(line.rstrip())
            line = w + ' '
    if line.strip():
        lines.append(line.rstrip())
    return lines

def phone_mockup(px, py, pw, ph, scale=1.0):
    """Draw a phone wireframe with barbershop content."""
    pr = int(12 * scale)
    screen_x = px + 6
    screen_y = py + 18
    screen_w = pw - 12
    screen_h = ph - 36

    # Shadow
    c.setFillColor(HexColor('#0A0A08'))
    c.roundRect(px+4, py-4, pw, ph, pr, fill=1, stroke=0)
    # Body
    c.setFillColor(CHARCOAL)
    c.setStrokeColor(GOLD)
    c.setLineWidth(1.5)
    c.roundRect(px, py, pw, ph, pr, fill=1, stroke=1)
    # Screen
    c.setFillColor(BLACK)
    c.rect(screen_x, screen_y, screen_w, screen_h, fill=1, stroke=0)

    # Hero section
    hero_h = int(90 * scale)
    c.setFillColor(FOREST)
    c.rect(screen_x, screen_y + screen_h - hero_h, screen_w, hero_h, fill=1, stroke=0)

    cx = px + pw/2
    c.setFillColor(GOLD)
    c.setFont('Times-Bold', max(5, int(9*scale)))
    c.drawCentredString(cx, screen_y + screen_h - int(22*scale), 'DYLANS MODA BARBERS')
    c.setFillColor(IVORY)
    c.setFont('Times-Bold', max(5, int(11*scale)))
    c.drawCentredString(cx, screen_y + screen_h - int(40*scale), 'Sharp Cuts.')
    c.drawCentredString(cx, screen_y + screen_h - int(53*scale), 'Central Bath.')

    btn_h = int(15*scale)
    btn_w = int(pw * 0.65)
    c.setFillColor(GOLD)
    c.roundRect(cx - btn_w/2, screen_y + screen_h - int(76*scale), btn_w, btn_h, 3, fill=1, stroke=0)
    c.setFillColor(BLACK)
    c.setFont('Helvetica-Bold', max(4, int(6*scale)))
    c.drawCentredString(cx, screen_y + screen_h - int(71*scale), 'CALL  01225 287219')

    # Service rows
    svcs = [('Hair Cut', '£18'), ('Skin Fade', '£20'), ('Beard Trim', '£5'),
            ('Turkish Shave', '£18'), ('Moda Special', '£48')]
    row_h = int(18*scale)
    for i, (nm, pr2) in enumerate(svcs):
        ry = screen_y + screen_h - hero_h - int(6*scale) - i * (row_h + 2)
        c.setFillColor(HexColor('#222220'))
        c.rect(screen_x, ry - row_h + 4, screen_w, row_h, fill=1, stroke=0)
        c.setFillColor(IVORY)
        c.setFont('Helvetica', max(4, int(6*scale)))
        c.drawString(screen_x + int(6*scale), ry - int(8*scale) + 4, nm)
        c.setFillColor(GOLD)
        c.setFont('Times-Bold', max(4, int(7*scale)))
        c.drawRightString(screen_x + screen_w - int(6*scale), ry - int(7*scale) + 4, pr2)

    # Sticky bottom bar
    bar_h = int(18*scale)
    c.setFillColor(HexColor('#0D0D0B'))
    c.rect(screen_x, screen_y, screen_w, bar_h, fill=1, stroke=0)
    c.setFillColor(GOLD)
    c.setFont('Helvetica-Bold', max(4, int(6*scale)))
    c.drawCentredString(cx, screen_y + int(5*scale), 'Call Us   |   Find Us')

    # Notch
    c.setFillColor(HexColor('#1A1A18'))
    c.roundRect(cx - int(13*scale), py + ph - int(13*scale), int(26*scale), int(8*scale), 4, fill=1, stroke=0)


# ═══════════════════════════════════════════════════════════════════════════════
# PAGE 1 — COVER
# ═══════════════════════════════════════════════════════════════════════════════
bg()
frame()

# Dark bottom strip
c.setFillColor(HexColor('#111110'))
c.rect(0, 0, W, 80, fill=1, stroke=0)

# Subtle diagonal texture
c.saveState()
c.setStrokeColor(HexColor('#1E1E1C'))
c.setLineWidth(0.4)
for i in range(-100, int(W+H), 28):
    c.line(i, 0, i+H, H)
c.restoreState()

# Pre-label centred
c.setFillColor(GOLD)
c.setFont('Helvetica', 8)
c.drawCentredString(W/2, H-65, 'WEBSITE PROPOSAL  \u00b7  2026')
rule(H-76, W/2-65, W/2+65, GOLD)

# Title
c.setFillColor(IVORY)
c.setFont('Times-Bold', 50)
c.drawCentredString(W/2, H-148, 'Premium Website')
c.drawCentredString(W/2, H-202, 'Proposal')

# Ornament
c.setFillColor(GOLD)
c.setFont('Times-Roman', 16)
c.drawCentredString(W/2, H-230, '\u2014  \u2726  \u2014')

# Subtitle
c.setFillColor(GOLD)
c.setFont('Times-BoldItalic', 22)
c.drawCentredString(W/2, H-268, 'Dylans Moda Barbers  \u00b7  Bath')

# Tagline
c.setFillColor(DIM)
c.setFont('Helvetica', 11)
c.drawCentredString(W/2, H-305, 'A modern mobile-first website designed to help customers')
c.drawCentredString(W/2, H-321, 'call, visit, and trust your business faster.')

# Phone mockup — centred
phone_mockup(W/2 - 55, H-615, 110, 220, scale=1.0)

# Footer info
c.setFillColor(GOLD)
c.setFont('Helvetica', 8)
c.drawCentredString(W/2, 52, 'Walk-In Only  \u00b7  30 The Corridor, Bath BA1 5AP')
c.setFillColor(DIM)
c.setFont('Helvetica', 7)
c.drawCentredString(W/2, 36, '01225 287219')

c.showPage()


# ═══════════════════════════════════════════════════════════════════════════════
# PAGE 2 — WEBSITE PREVIEW
# ═══════════════════════════════════════════════════════════════════════════════
bg()
frame()
section_label('WEBSITE PREVIEW', 40, H-40)

c.setFillColor(IVORY)
c.setFont('Times-Bold', 33)
c.drawString(40, H-88, 'Designed for Mobile.')
c.setFillColor(GOLD)
c.setFont('Times-Bold', 33)
c.drawString(40, H-124, 'Built for Your Customers.')

c.setFillColor(DIM)
c.setFont('Helvetica', 10)
c.drawString(40, H-152, 'A clean, professional website that works perfectly on any phone or screen.')
rule(H-166)

features = [
    ('Premium First Impression',
     'Sharp and professional — the moment someone finds you online.'),
    ('Clear Prices & Services',
     'Every cut and shave listed cleanly. No confusion, no guessing.'),
    ('Easy Calling & Directions',
     'One tap to call. One tap for directions. That simple.'),
    ('Trust for New Customers',
     'A real website builds instant credibility for first-timers.'),
    ('Beyond Instagram',
     'Own your online presence. Hours, prices, contact always accurate.'),
]

fy = H - 208
for title, desc in features:
    c.setFillColor(GOLD)
    c.rect(40, fy+4, 3, 11, fill=1, stroke=0)
    c.setFillColor(IVORY)
    c.setFont('Times-Bold', 12)
    c.drawString(52, fy+4, title)
    c.setFillColor(DIM)
    c.setFont('Helvetica', 9)
    c.drawString(52, fy-9, desc)
    fy -= 50

# Phone mockup — right side
phone_mockup(340, 115, 130, 260, scale=1.15)

# Bottom note
c.setFillColor(DIM)
c.setFont('Helvetica', 8.5)
c.drawCentredString(W/2, 38, 'Walk-in only \u2014 the website focuses on presentation, prices, and making it easy to call or visit.')

c.showPage()


# ═══════════════════════════════════════════════════════════════════════════════
# PAGE 3 — WHAT'S INCLUDED
# ═══════════════════════════════════════════════════════════════════════════════
bg()
frame()
section_label("WHAT'S INCLUDED", 40, H-40)

c.setFillColor(IVORY)
c.setFont('Times-Bold', 33)
c.drawString(40, H-88, 'Everything You Need.')
c.setFillColor(GOLD)
c.setFont('Times-Bold', 33)
c.drawString(40, H-124, "Nothing You Don't.")

c.setFillColor(DIM)
c.setFont('Helvetica', 10)
c.drawString(40, H-152, 'A complete website built for your shop \u2014 clean, focused, and easy to manage.')
rule(H-166)

items = [
    ('Home / Hero Section',   'A strong opening that represents your brand.'),
    ('Services & Prices',     'All your cuts and services, clearly listed.'),
    ('Call Button',           'Prominent one-tap calling from any device.'),
    ('Contact Details',       'Phone, address, and social links in one place.'),
    ('Opening Hours',         'Walk-in hours shown clearly \u2014 today highlighted.'),
    ('Location & Map',        'Google Maps embed plus one-tap directions.'),
    ('Mobile-Friendly Layout','Designed first for phones. Looks sharp everywhere.'),
    ('1 Round of Edits',      'Review the site and give feedback. We refine it.'),
]

cols  = [40, 315]
cw    = 240
row_h = 76
sy    = H - 208

for idx, (title, desc) in enumerate(items):
    col = idx % 2
    row = idx // 2
    cx  = cols[col]
    cy  = sy - row * row_h

    # Card
    c.setFillColor(CHARCOAL)
    c.roundRect(cx, cy - 58, cw, 64, 5, fill=1, stroke=0)
    # Gold left accent
    c.setFillColor(GOLD)
    c.rect(cx, cy - 58, 3, 64, fill=1, stroke=0)
    # Title
    c.setFillColor(IVORY)
    c.setFont('Times-Bold', 12)
    c.drawString(cx + 14, cy - 22, title)
    # Desc
    c.setFillColor(DIM)
    c.setFont('Helvetica', 8.5)
    dlines = wrap(desc, 36)
    for j, dl in enumerate(dlines):
        c.drawString(cx + 14, cy - 36 - j * 11, dl)

# Bottom callout
c.setFillColor(WARM)
c.setStrokeColor(GOLD)
c.setLineWidth(1)
c.roundRect(40, 50, W - 80, 56, 7, fill=1, stroke=1)
c.setFillColor(GOLD)
c.setFont('Times-BoldItalic', 11)
c.drawCentredString(W/2, 90, 'Walk-in only \u2014 no booking system needed.')
c.setFillColor(DIM)
c.setFont('Helvetica', 9)
c.drawCentredString(W/2, 72, 'The site is built to show your prices, opening hours, and make it easy to call or find you.')

c.showPage()


# ═══════════════════════════════════════════════════════════════════════════════
# PAGE 4 — WHY IT HELPS
# ═══════════════════════════════════════════════════════════════════════════════
bg()
frame()
section_label('WHY IT HELPS YOUR BUSINESS', 40, H-40)

c.setFillColor(IVORY)
c.setFont('Times-Bold', 33)
c.drawString(40, H-88, 'A Website That Works')
c.setFillColor(GOLD)
c.setFont('Times-Bold', 33)
c.drawString(40, H-124, 'While You Cut Hair.')

c.setFillColor(DIM)
c.setFont('Helvetica', 10)
c.drawString(40, H-152, "Here's what changes when you have a clean, professional website:")
rule(H-166)

reasons = [
    ('01', 'Stronger First Impression',
     'When someone searches for a barber in Bath, your site is your shopfront. A polished page makes people feel confident before they even walk through the door.'),
    ('02', 'Easier to Call or Find You',
     'Your phone number and address are front and centre \u2014 one tap to call, one tap for directions. No hunting through Instagram bios.'),
    ('03', 'Your Prices Are Clear',
     "Customers want to know what they're paying before they commit. Showing your prices clearly removes hesitation and brings in the right clients."),
    ('04', 'More Trust from New Customers',
     'People who find you through Google or word of mouth will check online first. A credible, clean website gives them the confidence to visit \u2014 especially first-timers.'),
    ('05', 'A More Professional Online Presence',
     "Instagram is great for photos, but it's not a substitute for a website. A dedicated page means your hours, prices, and contact are always easy to find."),
]

ry = H - 204
for num, title, body in reasons:
    c.setFillColor(GOLD)
    c.setFont('Times-Bold', 19)
    c.drawString(40, ry, num)

    c.setFillColor(IVORY)
    c.setFont('Times-Bold', 13)
    c.drawString(76, ry, title)

    c.setFillColor(DIM)
    c.setFont('Helvetica', 9)
    blines = wrap(body, 82)
    for j, bl in enumerate(blines):
        c.drawString(76, ry - 14 - j * 11, bl)

    sep_y = ry - 18 - len(blines) * 11
    rule(sep_y)
    ry = sep_y - 14

c.showPage()


# ═══════════════════════════════════════════════════════════════════════════════
# PAGE 5 — PRICING
# ═══════════════════════════════════════════════════════════════════════════════
bg()
frame()
section_label('INVESTMENT', 40, H-40)

c.setFillColor(IVORY)
c.setFont('Times-Bold', 33)
c.drawString(40, H-88, 'Choose Your Package.')
c.setFillColor(DIM)
c.setFont('Helvetica', 10)
c.drawString(40, H-113, 'Three clear options \u2014 no hidden fees, no surprises.')
rule(H-127)

# Card geometry
cw = 158
gap = 10
total = cw * 3 + gap * 2
sx = (W - total) / 2
ch = 460
cy0 = H - 620

packages = [
    {
        'name': 'BASIC', 'price': '£299', 'sub': None,
        'rec': False,
        'items': ['Simple, polished website', 'Services & prices listed',
                  'Call button', 'Contact details',
                  'Opening hours', 'Mobile-friendly design', '1 round of edits'],
    },
    {
        'name': 'STANDARD', 'price': '£399', 'sub': None,
        'rec': True,
        'items': ['Everything in Basic', 'More polished layout',
                  'Gallery section', 'Location & map section',
                  'Stronger presentation', 'Launch support', '2 rounds of edits'],
    },
    {
        'name': 'MANAGED', 'price': '£99', 'sub': '+ £29 / month',
        'rec': False,
        'items': ['Website setup', 'Launch help',
                  'Ongoing text & photo updates', 'Basic support',
                  'Lower upfront cost', 'Flexible monthly plan', 'Cancel anytime'],
    },
]

for i, pkg in enumerate(packages):
    cx2 = sx + i * (cw + gap)
    rec = pkg['rec']

    if rec:
        c.setFillColor(WARMHI)
        c.roundRect(cx2-4, cy0-4, cw+8, ch+8, 10, fill=1, stroke=0)
        c.setFillColor(WARM)
        c.setStrokeColor(GOLD)
        c.setLineWidth(2)
        c.roundRect(cx2, cy0, cw, ch, 8, fill=1, stroke=1)
        # Badge
        badge_w = cw - 44
        c.setFillColor(GOLD)
        c.roundRect(cx2 + 22, cy0 + ch - 16, badge_w, 22, 11, fill=1, stroke=0)
        c.setFillColor(BLACK)
        c.setFont('Helvetica-Bold', 7)
        c.drawCentredString(cx2 + cw/2, cy0 + ch - 8, 'RECOMMENDED')
        header_top = cy0 + ch - 28
    else:
        c.setFillColor(CHARCOAL)
        c.setStrokeColor(LINE)
        c.setLineWidth(1)
        c.roundRect(cx2, cy0, cw, ch, 8, fill=1, stroke=1)
        header_top = cy0 + ch - 12

    # Package name
    c.setFillColor(GOLD if rec else DIM)
    c.setFont('Helvetica', 8)
    c.drawCentredString(cx2 + cw/2, header_top - 18, pkg['name'])

    # Price
    c.setFillColor(IVORY)
    c.setFont('Times-Bold', 30 if rec else 26)
    c.drawCentredString(cx2 + cw/2, header_top - 50, pkg['price'])

    if pkg['sub']:
        c.setFillColor(DIM)
        c.setFont('Helvetica', 8)
        c.drawCentredString(cx2 + cw/2, header_top - 65, pkg['sub'])
        div_y = header_top - 78
    else:
        div_y = header_top - 62

    c.setStrokeColor(GOLD if rec else LINE)
    c.setLineWidth(0.5)
    c.line(cx2 + 14, div_y, cx2 + cw - 14, div_y)

    iy = div_y - 16
    for item in pkg['items']:
        c.setFillColor(GOLD)
        c.circle(cx2 + 16, iy + 4, 2.5, fill=1, stroke=0)
        c.setFillColor(IVORY if rec else DIM)
        c.setFont('Helvetica', 8)
        ilines = wrap(item, 19)
        for jj, il in enumerate(ilines):
            c.drawString(cx2 + 26, iy + 4 - jj * 10, il)
        iy -= (22 if len(ilines) == 1 else 32)

c.showPage()


# ═══════════════════════════════════════════════════════════════════════════════
# PAGE 6 — NEXT STEPS
# ═══════════════════════════════════════════════════════════════════════════════
bg()
frame()
section_label('NEXT STEPS', 40, H-40)

c.setFillColor(IVORY)
c.setFont('Times-Bold', 44)
c.drawString(40, H-100, "Let's Get")
c.setFillColor(GOLD)
c.setFont('Times-Bold', 44)
c.drawString(40, H-146, 'Started.')

c.setFillColor(DIM)
c.setFont('Helvetica', 10)
c.drawString(40, H-178, 'Four simple steps from here to a live website.')
rule(H-193)

steps = [
    ('01', 'Choose a Package',
     'Basic, Standard, or Managed \u2014 pick the option that fits your budget and needs.'),
    ('02', 'Send Your Details',
     'Share your services, prices, photos, opening hours, address, and contact info.'),
    ('03', 'Review Your Preview',
     "I'll build a preview of your site. You review it and send any feedback."),
    ('04', 'Launch Your Website',
     'Final edits done \u2014 your site goes live and starts working for the shop.'),
]

sy2 = H - 238
step_gap = 108

for idx, (num, title, desc) in enumerate(steps):
    # Circle
    c.setFillColor(GOLD)
    c.circle(62, sy2, 20, fill=1, stroke=0)
    c.setFillColor(BLACK)
    c.setFont('Times-Bold', 13)
    c.drawCentredString(62, sy2 - 5, num)

    # Dashed connector (not after last)
    if idx < len(steps) - 1:
        c.setStrokeColor(LINE)
        c.setLineWidth(1)
        c.setDash([3, 4])
        c.line(62, sy2 - 22, 62, sy2 - step_gap + 22)
        c.setDash([])

    # Text
    c.setFillColor(IVORY)
    c.setFont('Times-Bold', 15)
    c.drawString(98, sy2 + 5, title)
    c.setFillColor(DIM)
    c.setFont('Helvetica', 9)
    dlines = wrap(desc, 65)
    for j, dl in enumerate(dlines):
        c.drawString(98, sy2 - 10 - j * 12, dl)

    sy2 -= step_gap

# Final callout box
c.setFillColor(WARM)
c.setStrokeColor(GOLD)
c.setLineWidth(1)
c.roundRect(40, 68, W - 80, 68, 8, fill=1, stroke=1)

c.setFillColor(GOLD)
c.setFont('Times-BoldItalic', 12)
c.drawCentredString(W/2, 122, 'If you like the direction, I can tailor this design to your')
c.drawCentredString(W/2, 106, 'shop branding, services, and business details.')

c.setFillColor(DIM)
c.setFont('Helvetica', 9)
c.drawCentredString(W/2, 84, 'Ready to proceed? Get in touch and we can start straight away.')

c.save()
print("Done:", OUT)

