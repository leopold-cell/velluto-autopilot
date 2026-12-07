"""Feature-Karten fuer Velluto Thermo Socken (DE + EN).
Aufruf: python3 cards_socks.py <foto.jpg> <ausgabeordner>
Basis: Leopolds Produktfoto (schwarz, Logo hinten). Gleicher Look wie cards_jf.py.
"""
import os, sys
from PIL import Image, ImageDraw, ImageFont, ImageOps

HERE = os.path.dirname(os.path.abspath(__file__))
PHOTO, OUT = sys.argv[1], sys.argv[2]
os.makedirs(OUT, exist_ok=True)
F = '/usr/share/fonts/opentype/inter/'
def f(n, s): return ImageFont.truetype(F + n + '.otf', s)
INK = (30, 30, 30); MUT = (91, 86, 86); RED = (240, 24, 24); BG = (255, 253, 251); CREAM = (244, 240, 238)
S = 2048

def logo(img, x, y, h):
    L = ImageOps.invert(Image.open(os.path.join(HERE, 'logo_black.png')).convert('L'))
    L = L.crop(L.point(lambda p: 255 if p > 60 else 0).getbbox())
    L = L.resize((int(L.width * h / L.height), h), Image.LANCZOS)
    img.paste(Image.new('RGB', L.size, INK), (x, y), L)

def check(d, x, y, r=26):
    d.ellipse((x, y, x + 2 * r, y + 2 * r), fill=RED)
    d.line((x + r * 0.55, y + r * 1.05, x + r * 0.9, y + r * 1.4, x + r * 1.5, y + r * 0.65), fill='white', width=7, joint='curve')

def cover(im, w, h, fx=0.5, fy=0.5):
    im = im.convert('RGB'); r = max(w / im.width, h / im.height)
    im = im.resize((int(im.width * r + .5), int(im.height * r + .5)), Image.LANCZOS)
    x = int((im.width - w) * fx); y = int((im.height - h) * fy); return im.crop((x, y, x + w, y + h))

def wrap(d, text, font, maxw):
    words = text.split(); lines = []; cur = ''
    for w in words:
        t = (cur + ' ' + w).strip()
        if d.textlength(t, font=font) <= maxw: cur = t
        else: lines.append(cur); cur = w
    lines.append(cur); return lines

def features_card(head, sub, items, name):
    img = Image.new('RGB', (S, S), BG); d = ImageDraw.Draw(img)
    pw = 1080
    img.paste(cover(Image.open(PHOTO), pw, S), (0, 0))
    x0 = pw + 96; maxw = S - x0 - 96
    hf = f('InterDisplay-ExtraBold', 104); sf = f('Inter-Regular', 44); itf = f('Inter-SemiBold', 50)
    hl = wrap(d, head, hf, maxw); sl = wrap(d, sub, sf, maxw); il = [wrap(d, it, itf, maxw - 90) for it in items]
    H = 180 + len(hl) * 118 + 24 + len(sl) * 60 + 70 + sum(len(x) * 64 + 44 for x in il)
    y = max(120, (S - H) // 2)
    logo(img, x0, y, 70); y += 180
    for ln in hl: d.text((x0, y), ln, font=hf, fill=INK); y += 118
    y += 24
    for ln in sl: d.text((x0, y), ln, font=sf, fill=MUT); y += 60
    y += 70
    for lines in il:
        check(d, x0, y + 4)
        for ln in lines: d.text((x0 + 86, y), ln, font=itf, fill=INK); y += 64
        y += 44
    img.save(os.path.join(OUT, name + '.jpg'), quality=90)

def size_card(head, sub, sizes, pack_line, name):
    img = Image.new('RGB', (S, S), BG); d = ImageDraw.Draw(img)
    logo(img, 96, 120, 64)
    d.text((96, 250), head, font=f('InterDisplay-ExtraBold', 112), fill=INK)
    d.text((96, 395), sub, font=f('Inter-Regular', 48), fill=MUT)
    # Foto rechts, Groessen-Kacheln links
    pw, ph, py = 900, 1180, 540
    t = cover(Image.open(PHOTO), pw, ph, fy=0.4)
    m = Image.new('L', (pw, ph), 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, pw, ph), 28, fill=255)
    img.paste(t, (S - 96 - pw, py), m)
    tw = S - 192 - pw - 48; th = 560; gap = 60
    big = f('InterDisplay-ExtraBold', 200); lab = f('Inter-SemiBold', 52); mut = f('Inter-Regular', 44)
    for i, (sz, eu, foot) in enumerate(sizes):
        y = py + i * (th + gap)
        d.rounded_rectangle((96, y, 96 + tw, y + th), 28, fill=CREAM)
        d.text((150, y + 60), sz, font=big, fill=INK)
        d.text((150, y + 330), eu, font=lab, fill=INK)
        d.text((150, y + 410), foot, font=mut, fill=MUT)
    pf = f('InterDisplay-Bold', 64)
    w = d.textlength(pack_line, font=pf) + 80
    d.rounded_rectangle((96, 1820, 96 + w, 1930), 55, fill=RED)
    d.text((136, 1838), pack_line, font=pf, fill='white')
    img.save(os.path.join(OUT, name + '.jpg'), quality=90)

T = {
 'de': dict(head='Für kalte Ausfahrten.', sub='Radsocken in Crew-Länge mit Wollanteil.',
            items=['76 % Polyacryl, 12 % Wolle', 'Ferse und Spitze verstärkt', 'Elastischer Rippbund', 'Crew-Länge über dem Knöchel'],
            s_head='2 Größen. 1 oder 3 Paar.', s_sub='Wähle nach deiner EU-Schuhgröße.',
            sizes=[('M', 'EU 42–44', 'Fußlänge 25–27 cm'), ('L', 'EU 44,5–46,5', 'Fußlänge 27–29 cm')],
            pack='3 Paar 49,90 € statt 74,70 €'),
 'en': dict(head='Made for cold rides.', sub='Crew-length cycling socks with a wool blend.',
            items=['76% acrylic, 12% wool', 'Reinforced heel and toe', 'Elastic ribbed cuff', 'Crew length above the ankle'],
            s_head='2 sizes. 1 or 3 pairs.', s_sub='Choose by your EU shoe size.',
            sizes=[('M', 'EU 42–44', 'Foot length 25–27 cm'), ('L', 'EU 44.5–46.5', 'Foot length 27–29 cm')],
            pack='3 pairs €49.90 instead of €74.70'),
}
for lang, t in T.items():
    features_card(t['head'], t['sub'], t['items'], f'socks-features-{lang}')
    size_card(t['s_head'], t['s_sub'], t['sizes'], t['pack'], f'socks-sizes-{lang}')
