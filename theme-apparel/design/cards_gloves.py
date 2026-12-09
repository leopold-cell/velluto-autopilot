"""Produktbilder Velluto Thermo-Radhandschuhe P014 (DE + EN), Aufbau wie cards_balaclava.py.
Aufruf: python3 cards_balaclava.py <fotoordner> <ausgabeordner>
Fotos (Higgsfield, nach Mockup Leopold, Logo grau): g0 Packshot, g1 Haende am Lenker, g2 Touchscreen Handy,
g3 Grip-Detail Handflaeche, g4 Fleece-Futter, g5 Fahrer Winter, g6 Flatlay Winter-Set.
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
    elif kind == 'touch':
        d.rounded_rectangle((cx - s * 0.55, cy - s, cx + s * 0.55, cy + s), 12, outline=c, width=5)
        d.ellipse((cx - 14, cy - 14, cx + 14, cy + 14), fill=c)
        d.arc((cx - 34, cy - 34, cx + 34, cy + 34), 200, 340, fill=c, width=5)
    elif kind == 'grip':
        for gx in range(-2, 3):
            for gy in range(-2, 3):
                if (gx + gy) % 2 == 0:
                    x0 = cx + gx * 17; y0 = cy + gy * 17
                    d.line((x0 - 6, y0 + 6, x0 + 6, y0 - 6), fill=c, width=6)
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
  a=('Warme Hände am Lenker', 'THERMO-RADHANDSCHUHE', [('wool', 'Fleece-Futter innen'), ('touch', 'Touchscreen-Fingerspitzen'), ('grip', 'Rutschfeste Silikon-Noppen')]),
  b=('Fester Griff am Lenker', 'SILIKON-NOPPEN', [('grip', 'NOPPEN AN HANDFLÄCHE UND FINGERN'), ('bike', 'FÜR RENNRAD, GRAVEL UND ALLTAG')], 'SILIKON-NOPPEN'),
  c=('Handy & Navi ohne Ausziehen', 'TOUCHSCREEN', [('touch', 'TOUCH AN DAUMEN UND ZEIGEFINGER')]),
  d=('Innen weiches Fleece', 'FLEECE-FUTTER', [('wool', 'WEICHES FLEECE-FUTTER'), ('rib', 'ELASTISCHER BUND AM HANDGELENK')]),
 ),
 'en': dict(
  a=('Warm hands on the bars', 'THERMAL CYCLING GLOVES', [('wool', 'Fleece lining inside'), ('touch', 'Touchscreen fingertips'), ('grip', 'Non-slip silicone grip')]),
  b=('A firm grip on the bars', 'SILICONE GRIP', [('grip', 'GRIP ON PALM AND FINGERS'), ('bike', 'FOR ROAD, GRAVEL AND EVERYDAY')], 'SILICONE GRIP'),
  c=('Phone & GPS, gloves on', 'TOUCHSCREEN', [('touch', 'TOUCH ON THUMB AND INDEX FINGER')]),
  d=('Soft fleece inside', 'FLEECE LINING', [('wool', 'SOFT FLEECE LINING'), ('rib', 'ELASTIC WRIST CUFF')]),
 ),
}
grip = src('g3.png')
for lang, t in T.items():
    # A Held: Haende am Lenker
    img = cover(src('g1.png'), S, S, fy=0.55); img = panel(img, (60, 70, 1060, 1300)); d = ImageDraw.Draw(img)
    h, tag, lst = t['a']; y = header(img, d, h, tag=tag, maxw=880)
    items(d, lst, y + 70, gap=200, maxw=560); save(img, f'gloves-01-hero-{lang}')
    # B Grip + Zoom
    img = cover(src('g3.png'), S, S); img = panel(img, (60, 70, 1060, 1000)); d = ImageDraw.Draw(img)
    h, sub, lst, zl = t['b']; y = header(img, d, h, sub=sub, maxw=880)
    items(d, lst, y + 60, gap=190, maxw=640)
    zoom_circle(img, grip, (330, 360, 650, 680), 1600, 1560, 300)
    d = ImageDraw.Draw(img); zf = f('Inter-SemiBold', 36); w = d.textlength(zl, font=zf)
    d.rounded_rectangle((1600 - w / 2 - 28, 1888, 1600 + w / 2 + 28, 1950), 31, fill=WHITE); d.text((1600 - w / 2, 1900), zl, font=zf, fill=INK)
    save(img, f'gloves-02-grip-{lang}')
    # C Touchscreen
    img = cover(src('g2.png'), S, S, fy=0.35); img = panel(img, (60, 70, 1100, 820)); d = ImageDraw.Draw(img)
    h, sub, lst = t['c']; y = header(img, d, h, sub=sub, maxw=920)
    items(d, lst, y + 60, gap=190, maxw=680); save(img, f'gloves-03-touch-{lang}')
    # D Fleece
    img = cover(src('g4.png'), S, S); img = panel(img, (60, 70, 1060, 860)); d = ImageDraw.Draw(img)
    h, sub, lst = t['d']; y = header(img, d, h, sub=sub, maxw=880)
    items(d, lst, y + 60, gap=190, maxw=640); save(img, f'gloves-04-fleece-{lang}')
print('ok')
