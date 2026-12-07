"""Produktbilder Velluto Fleece-Sturmhaube (DE + EN), Aufbau wie cards_socks.py, OHNE Velluto-Logo (Wunsch Leopold).
Aufruf: python3 cards_balaclava.py <fotoordner> <ausgabeordner>
Fotos (Higgsfield, logofrei): g0 schwarz Freisteller, g1 navy, g2 rosa, g3 hellgrau, g4 dunkelgrau,
g5 Rennrad Winter, g6 Front Portrait, g7 Rueckansicht Reflexstreifen, g8 Fleece-Detail, g9 als Halswaermer.
"""
import os, sys, math
from PIL import Image, ImageDraw, ImageFont, ImageOps

HERE = os.path.dirname(os.path.abspath(__file__))
SRC, OUT = sys.argv[1], sys.argv[2]
os.makedirs(OUT, exist_ok=True)
F = '/usr/share/fonts/opentype/inter/'
def f(n, s): return ImageFont.truetype(F + n + '.otf', s)
INK = (30, 30, 30); MUT = (91, 86, 86); RED = (240, 24, 24); WHITE = (255, 255, 255)
S = 2048
def src(n): return Image.open(os.path.join(SRC, n)).convert('RGB')

def logo(img, x, y, h, col=INK):
    L = ImageOps.invert(Image.open(os.path.join(HERE, 'logo_black.png')).convert('L'))
    L = L.crop(L.point(lambda p: 255 if p > 60 else 0).getbbox())
    L = L.resize((int(L.width * h / L.height), h), Image.LANCZOS)
    img.paste(Image.new('RGB', L.size, col), (x, y), L)

def cover(im, w, h, fx=0.5, fy=0.5, zoom=1.0):
    r = max(w / im.width, h / im.height) * zoom
    im = im.resize((int(im.width * r + .5), int(im.height * r + .5)), Image.LANCZOS)
    x = int((im.width - w) * fx); y = int((im.height - h) * fy); return im.crop((x, y, x + w, y + h))

def wrap(d, text, font, maxw):
    words = text.split(); lines = []; cur = ''
    for w in words:
        t = (cur + ' ' + w).strip()
        if d.textlength(t, font=font) <= maxw: cur = t
        else: lines.append(cur); cur = w
    lines.append(cur); return lines

# ---------- Icons (Linien, rot, im Kreis) ----------
def icon(d, kind, cx, cy, r=62):
    d.ellipse((cx - r, cy - r, cx + r, cy + r), outline=INK, width=4)
    w = 7; c = RED; s = r * 0.5
    if kind == 'snow':
        for a in range(0, 180, 60):
            dx, dy = s * math.cos(math.radians(a)), s * math.sin(math.radians(a))
            d.line((cx - dx, cy - dy, cx + dx, cy + dy), fill=c, width=w)
            for sg in (1, -1):
                ex, ey = cx + sg * dx * 0.65, cy + sg * dy * 0.65
                for b in (40, -40):
                    t = math.radians(a + (0 if sg == 1 else 180) + 180 + b)
                    d.line((ex, ey, ex + 14 * math.cos(t), ey + 14 * math.sin(t)), fill=c, width=5)
    elif kind == 'wool':
        d.ellipse((cx - s, cy - s, cx + s, cy + s), outline=c, width=w)
        for k in (-0.45, 0, 0.45):
            d.arc((cx - s + k * s * 1.6 - s, cy - s * 1.6, cx + s + k * s * 1.6 - s, cy + s * 1.6), 290, 70, fill=c, width=5)
    elif kind == 'crew':  # Socke mit Massstab
        d.line((cx - 10, cy - s, cx - 10, cy + s * 0.35), fill=c, width=w)
        d.line((cx - 10, cy + s * 0.35, cx + s * 0.75, cy + s * 0.35), fill=c, width=w)
        d.line((cx + 14, cy - s, cx + 14, cy + s * 0.05), fill=c, width=w)
        d.line((cx - 10, cy - s, cx + 14, cy - s), fill=c, width=w)
        for k in range(3): d.line((cx - s, cy - s + k * 18, cx - s + 14, cy - s + k * 18), fill=c, width=4)
    elif kind == 'heel':
        d.line((cx - s * 0.6, cy - s, cx - s * 0.6, cy + s * 0.2), fill=c, width=w)
        d.arc((cx - s * 0.6, cy - s * 0.2, cx + s * 0.2, cy + s * 0.75), 90, 180, fill=c, width=w)
        d.line((cx - s * 0.2, cy + s * 0.75, cx + s, cy + s * 0.75), fill=c, width=w)
        d.pieslice((cx - s * 0.75, cy + s * 0.05, cx - s * 0.05, cy + s * 0.9), 90, 180, fill=c)
        d.pieslice((cx + s * 0.55, cy + s * 0.25, cx + s * 1.1, cy + s * 0.95), 270, 90, fill=c)
    elif kind == 'rib':
        for k in range(-2, 3): d.line((cx + k * 15, cy - s, cx + k * 15, cy + s), fill=c, width=5)
    elif kind == 'logo':
        d.rounded_rectangle((cx - s * 0.5, cy - s, cx + s * 0.5, cy + s), 10, outline=c, width=5)
        d.line((cx, cy - s * 0.6, cx, cy + s * 0.6), fill=c, width=7)
    elif kind == 'bike':
        rr = s * 0.48
        d.ellipse((cx - s - rr * 0.1, cy, cx - s + rr * 1.9, cy + rr * 2 - 20), outline=c, width=5)
        d.ellipse((cx + s - rr * 1.9, cy, cx + s + rr * 0.1, cy + rr * 2 - 20), outline=c, width=5)
        d.line((cx - s * 0.55, cy + rr - 10, cx - 5, cy - s * 0.45, cx + s * 0.55, cy + rr - 10), fill=c, width=5)
        d.line((cx - 5, cy - s * 0.45, cx + s * 0.35, cy - s * 0.55), fill=c, width=5)
    elif kind == 'gravel':
        d.line((cx - s, cy + s * 0.6, cx - s * 0.2, cy - s * 0.5, cx + s * 0.25, cy + s * 0.05, cx + s * 0.5, cy - s * 0.2, cx + s, cy + s * 0.6), fill=c, width=w, joint='curve')
    elif kind == 'leaf':
        d.ellipse((cx - s * 0.55, cy - s, cx + s * 0.55, cy + s * 0.7), outline=c, width=w)
        d.line((cx, cy - s * 0.6, cx, cy + s), fill=c, width=5)
    elif kind == 'size':
        d.line((cx - s * 0.7, cy + s * 0.7, cx + s * 0.7, cy - s * 0.7), fill=c, width=w)
        for (x, y, sx, sy) in ((cx + s * 0.7, cy - s * 0.7, -1, 1), (cx - s * 0.7, cy + s * 0.7, 1, -1)):
            d.line((x, y, x + sx * 26, y), fill=c, width=w); d.line((x, y, x, y + sy * 26), fill=c, width=w)
    elif kind == 'pack':
        for k in range(3): d.rounded_rectangle((cx - s + k * 16, cy - s * 0.7 + k * 14, cx + s * 0.4 + k * 16, cy + s * 0.5 + k * 14), 6, outline=c, width=4)

# ---------- Bausteine ----------
X0 = 110
def header(img, d, head, sub=None, tag=None, maxw=980, y=120):
    hf = f('InterDisplay-ExtraBold', 124)
    for ln in wrap(d, head, hf, maxw): d.text((X0, y), ln, font=hf, fill=INK); y += 136
    y += 18
    if tag:
        tf = f('Inter-SemiBold', 46); tw = d.textlength(tag, font=tf)
        d.rectangle((X0, y, X0 + tw + 44, y + 76), fill=RED); d.text((X0 + 22, y + 12), tag, font=tf, fill=WHITE); y += 100
    if sub:
        sf = f('Inter-SemiBold', 50)
        for ln in wrap(d, sub, sf, maxw): d.text((X0, y), ln, font=sf, fill=RED); y += 62
    return y

def items(d, lst, y, gap=190, maxw=640, small=False):
    tf = f('Inter-Medium', 40)
    for kind, text in lst:
        icon(d, kind, X0 + 62, y + 62)
        lines = wrap(d, text, tf, maxw)
        ty = y + 62 - len(lines) * 25
        for ln in lines: d.text((X0 + 160, ty), ln, font=tf, fill=INK); ty += 50
        y += gap
    return y

def zoom_circle(img, crop_src, box, cx, cy, r, label=None, lx=None, ly=None):
    d = ImageDraw.Draw(img)
    z = crop_src.crop(box).resize((2 * r, 2 * r), Image.LANCZOS)
    m = Image.new('L', (2 * r, 2 * r), 0); ImageDraw.Draw(m).ellipse((0, 0, 2 * r, 2 * r), fill=255)
    img.paste(z, (cx - r, cy - r), m)
    d.ellipse((cx - r, cy - r, cx + r, cy + r), outline=WHITE, width=10)
    d.ellipse((cx - r - 5, cy - r - 5, cx + r + 5, cy + r + 5), outline=INK, width=3)
    if label:
        lf = f('Inter-Medium', 38)
        d.text((lx, ly), label, font=lf, fill=INK)

def panel(img, box, alpha=215):
    ov = Image.new('RGBA', img.size, (0, 0, 0, 0))
    ImageDraw.Draw(ov).rounded_rectangle(box, 36, fill=(255, 253, 251, alpha))
    return Image.alpha_composite(img.convert('RGBA'), ov).convert('RGB')

def save(img, name): img.save(os.path.join(OUT, name + '.jpg'), quality=90)


def num_icon(d, n, cx, cy, r=62):
    d.ellipse((cx - r, cy - r, cx + r, cy + r), outline=INK, width=4)
    nf = f('InterDisplay-ExtraBold', 64); w = d.textlength(n, font=nf)
    d.text((cx - w / 2, cy - 40), n, font=nf, fill=RED)

T = {
 'de': dict(
  a=('Warm unterm Helm', 'FLEECE-STURMHAUBE', [('wool', 'Fleece-Futter innen'), ('bike', 'Passt unter den Radhelm'), ('snow', 'Für Herbst & Winter')]),
  b=('Außen glatt, innen Fleece', 'STRETCH-VELOURS', [('rib', 'DEHNBARER STRETCH-VELOURS'), ('wool', 'WEICHES FLEECE-FUTTER'), ('size', 'LANGER NACKENSCHUTZ')], 'FLEECE-FUTTER'),
  c=('Zu oder offen, wie du willst', 'ZWEI TRAGEARTEN', ['GESICHT BEDECKT', 'GESICHT FREI, HALS WARM']),
  d=('Bis in den Kragen', 'NACKEN BLEIBT BEDECKT', [('size', 'LANGER NACKENSCHUTZ'), ('rib', '3 REFLEXSTREIFEN IM NACKEN')]),
  e=('5 Farben', 'EINE GRÖSSE FÜR (FAST) ALLE', ['Schwarz', 'Navy', 'Rosa', 'Hellgrau', 'Dunkelgrau']),
  f=('Einheitsgröße', 'MASSE & GEWICHT', [('KOPFUMFANG', '55–65 cm'), ('FLACH GEMESSEN', 'ca. 36 × 31 cm'), ('GEWICHT', 'ca. 88 g')]),
 ),
 'en': dict(
  a=('Warm under the helmet', 'FLEECE BALACLAVA', [('wool', 'Fleece lining inside'), ('bike', 'Fits under a cycling helmet'), ('snow', 'For autumn & winter')]),
  b=('Smooth outside, fleece inside', 'STRETCH VELVET', [('rib', 'STRETCHY VELVET OUTER'), ('wool', 'SOFT FLEECE LINING'), ('size', 'LONG NECK GUARD')], 'FLEECE LINING'),
  c=('Closed or open, your call', 'TWO WAYS TO WEAR', ['FACE COVERED', 'FACE OPEN, NECK WARM']),
  d=('Down into the collar', 'KEEPS THE NECK COVERED', [('size', 'LONG NECK GUARD'), ('rib', '3 REFLECTIVE STRIPS ON THE NECK')]),
  e=('5 colours', 'ONE SIZE', ['Black', 'Navy', 'Pink', 'Light grey', 'Dark grey']),
  f=('One size', 'MEASUREMENTS & WEIGHT', [('HEAD CIRCUMFERENCE', '55–65 cm'), ('LAID FLAT, APPROX.', '36 × 31 cm'), ('WEIGHT, APPROX.', '88 g')]),
 ),
}
for k in T: T[k]['e_'] = T[k].pop('e')

lin = src('g8.png')
for lang, t in T.items():
    if t is None: continue
    # A Held: Rennrad
    img = cover(src('g5.png'), S, S); img = panel(img, (60, 70, 1060, 1300)); d = ImageDraw.Draw(img)
    h, tag, lst = t['a']; y = header(img, d, h, tag=tag, maxw=880)
    items(d, lst, y + 70, gap=200, maxw=560); save(img, f'balaclava-01-hero-{lang}')
    # B Material + Zoom Fleece
    img = cover(src('g6.png'), S, S, fx=0.75); img = panel(img, (60, 70, 1000, 1240)); d = ImageDraw.Draw(img)
    h, sub, lst, zl = t['b']; y = header(img, d, h, sub=sub, maxw=840)
    items(d, lst, y + 60, gap=190, maxw=600)
    zoom_circle(img, lin, (150, 150, 874, 874), 1600, 1560, 300)
    d = ImageDraw.Draw(img); zf = f('Inter-SemiBold', 36); w = d.textlength(zl, font=zf)
    d.rounded_rectangle((1600 - w / 2 - 28, 1888, 1600 + w / 2 + 28, 1950), 31, fill=WHITE); d.text((1600 - w / 2, 1900), zl, font=zf, fill=INK)
    save(img, f'balaclava-02-material-{lang}')
    # C Drei Tragearten
    img = Image.new('RGB', (S, S), (244, 240, 238)); d = ImageDraw.Draw(img)
    h, sub, labs = t['c']; y = header(img, d, h, sub=sub, maxw=1800)
    tiles = [cover(src('g6.png'), 880, 1180, fy=0.3), cover(src('g9.png'), 880, 1180, fy=0.3)]
    y0 = max(y + 60, 560); lf = f('Inter-SemiBold', 44)
    for i, (tl, lab) in enumerate(zip(tiles, labs)):
        x = X0 + i * (880 + 68)
        m = Image.new('L', tl.size, 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, 880, 1180), 28, fill=255); img.paste(tl, (x, y0), m)
        num_icon(d, str(i + 1), x + 70, y0 + 1180 + 110, r=50)
        d.text((x + 140, y0 + 1180 + 82), lab, font=lf, fill=INK)
    save(img, f'balaclava-03-ways-{lang}')
    # D Rueckansicht
    img = cover(src('g7.png'), S, S, fx=0.7); img = panel(img, (60, 70, 1000, 1000)); d = ImageDraw.Draw(img)
    h, sub, lst = t['d']; y = header(img, d, h, sub=sub, maxw=840)
    items(d, lst, y + 60, gap=190, maxw=600); save(img, f'balaclava-04-neck-{lang}')
    # E Farben
    img = Image.new('RGB', (S, S), (244, 240, 238)); d = ImageDraw.Draw(img)
    h, sub, labs = t['e_']; y = header(img, d, h, sub=sub, maxw=1800)
    files = ['g0.png', 'g1.png', 'g2.png', 'g3.png', 'g4.png']
    tw = 560; th = 620; gap = 48; pos = [(0, 0), (1, 0), (2, 0), (0.5, 1), (1.5, 1)]
    y0 = max(y + 40, 520); lf = f('Inter-SemiBold', 44)
    for (cx, cy), fn, lab in zip(pos, files, labs):
        x = int(X0 + 40 + cx * (tw + gap)); yy = int(y0 + cy * (th + 130))
        tl = cover(src(fn), tw, th, zoom=1.0)
        m = Image.new('L', (tw, th), 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, tw, th), 28, fill=255); img.paste(tl, (x, yy), m)
        w = d.textlength(lab, font=lf); d.text((x + (tw - w) / 2, yy + th + 28), lab, font=lf, fill=INK)
    save(img, f'balaclava-05-colours-{lang}')
    # F Groesse (grosse Schrift, mobil lesbar)
    p0 = src('g0.png'); img = Image.new('RGB', (S, S), p0.getpixel((5, 5))); img.paste(p0.resize((1150, 1150), Image.LANCZOS), (-40, S - 1150)); d = ImageDraw.Draw(img)
    h, sub, boxes = t['f']
    d.text((X0, 110), h, font=f('InterDisplay-ExtraBold', 150), fill=INK)
    d.text((X0, 290), sub, font=f('Inter-SemiBold', 64), fill=RED)
    bw, bh = 860, 340; hf = f('Inter-Bold', 54); vf = f('InterDisplay-ExtraBold', 128)
    bx = S - bw - 90; yb = 520
    for lab, val in boxes:
        d.rounded_rectangle((bx, yb, bx + bw, yb + bh), 24, fill=WHITE, outline=(225, 220, 216), width=3)
        d.rounded_rectangle((bx, yb, bx + bw, yb + 100), 24, fill=RED); d.rectangle((bx, yb + 60, bx + bw, yb + 100), fill=RED)
        tw = d.textlength(lab, font=hf); d.text((bx + (bw - tw) / 2, yb + 20), lab, font=hf, fill=WHITE)
        vs = 128
        while d.textlength(val, font=f('InterDisplay-ExtraBold', vs)) > bw - 110: vs -= 4
        vf2 = f('InterDisplay-ExtraBold', vs); tw = d.textlength(val, font=vf2); d.text((bx + (bw - tw) / 2, yb + 152 + (128 - vs) * 0.6), val, font=vf2, fill=INK)
        yb += bh + 60
    save(img, f'balaclava-06-size-{lang}')
print('ok')
