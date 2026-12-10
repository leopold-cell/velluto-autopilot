"""Static Meta Ads Thermo-Radhandschuhe (P014), 1080x1350 (4:5) und 1080x1920 (9:16), DE + EN.
Aufruf: python3 ads_gloves.py <fotoordner p014> <ausgabeordner>
Ohne KI-Generierung: nutzt die vorhandenen Produktbilder (g2, g4, g10, g11, g12).
Keine Temperatur-, Wind-, Wasser- oder Sicherheitsversprechen, keine Fake-Dringlichkeit.
"""
import os, sys
from PIL import Image, ImageDraw, ImageFont, ImageOps, ImageFilter

HERE = os.path.dirname(os.path.abspath(__file__))
LOGO = os.path.join(HERE, '..', 'theme-apparel', 'design', 'logo_black.png')
SRC, OUT = sys.argv[1], sys.argv[2]
os.makedirs(OUT, exist_ok=True)
F = '/usr/share/fonts/opentype/inter/'
def f(n, s): return ImageFont.truetype(F + n + '.otf', s)
INK = (30, 30, 30); MUT = (95, 90, 90); RED = (240, 24, 24); WHITE = (255, 255, 255)
CREAM = (252, 250, 247); COLD = (59, 130, 246); MID = (139, 92, 246); WARM = (249, 115, 22)

T = {
 'de': {
  'cmp_h': 'Kalte Finger?\nNicht mit Fleece innen.', 'cmp_us': 'Velluto', 'cmp_them': 'Einfache\nStrickhandschuhe',
  'cmp_rows': ['Weiches Fleecefutter', 'Touchscreen an Daumen\nund Zeigefinger', 'Silikongrip', 'Elastisches Bündchen'],
  'price': '1 Paar 39,90 €  ·  2 Paar 49,90 €', 'cta': 'Jetzt ansehen',
  'mat_h': 'Drei Lagen.\nInnen Fleece.', 'cold': 'DRAUSSEN KALT', 'warm': 'INNEN FLEECE',
  'layers': [('Außenlage', 'Glatter Stretchstoff'), ('Mittellage', 'Teil des dreilagigen Materials'), ('Innenlage', 'Weiches Fleece an deiner Hand')],
  'it_h': 'Ma che freddo?', 'it_s': 'Velluto Thermo-Radhandschuhe.\nFleece innen. Touchscreen. Silikongrip.',
  'pk_k': 'ZU ZWEIT GÜNSTIGER', 'pk_h': '2 Paar\n49,90 €', 'pk_was': 'einzeln 79,80 €', 'pk_s': 'Eins für dich. Eins zum Verschenken.',
  'ship': 'Lieferung in 4 bis 7 Tagen', 'pk_cta': 'Zum Angebot',
  'set_h': 'Dein Winter-Set.', 'set_s': 'Thermo-Handschuhe, Fleece-Sturmhaube\nund die StradaPro Radbrille.', 'set_cta': 'Set zusammenstellen',
  'tc_h': 'Handy bedienen.\nHandschuhe anlassen.', 'tc_s': 'Touchscreen an Daumen und Zeigefinger.',
 },
 'en': {
  'cmp_h': 'Cold fingers?\nNot with fleece inside.', 'cmp_us': 'Velluto', 'cmp_them': 'Basic knit\ngloves',
  'cmp_rows': ['Soft fleece lining', 'Touchscreen on thumb\nand index finger', 'Silicone grip', 'Elastic cuff'],
  'price': '1 pair €39.90  ·  2 pairs €49.90', 'cta': 'Shop now',
  'mat_h': 'Three layers.\nFleece inside.', 'cold': 'COLD OUTSIDE', 'warm': 'FLEECE INSIDE',
  'layers': [('Outer layer', 'Smooth stretch fabric'), ('Middle layer', 'Part of the three-layer fabric'), ('Inner layer', 'Soft fleece against your hand')],
  'it_h': 'Ma che freddo?', 'it_s': 'Velluto thermal cycling gloves.\nFleece inside. Touchscreen. Silicone grip.',
  'pk_k': 'BETTER IN PAIRS', 'pk_h': '2 pairs\n€49.90', 'pk_was': '€79.80 separately', 'pk_s': 'One for you. One to give.',
  'ship': 'Delivery in 4 to 7 days', 'pk_cta': 'Get the offer',
  'set_h': 'Your winter set.', 'set_s': 'Thermal gloves, fleece balaclava\nand the StradaPro cycling glasses.', 'set_cta': 'Build your set',
  'tc_h': 'Use your phone.\nKeep your gloves on.', 'tc_s': 'Touchscreen on thumb and index finger.',
 },
}

def src(n): return Image.open(os.path.join(SRC, n)).convert('RGB')
def cover(im, w, h, fx=0.5, fy=0.5):
    r = max(w / im.width, h / im.height)
    im = im.resize((int(im.width * r + .5), int(im.height * r + .5)), Image.LANCZOS)
    x = int((im.width - w) * fx); y = int((im.height - h) * fy); return im.crop((x, y, x + w, y + h))
def logo(img, x, y, h, col=INK, anchor='l'):
    L = ImageOps.invert(Image.open(LOGO).convert('L'))
    L = L.crop(L.point(lambda p: 255 if p > 60 else 0).getbbox())
    L = L.resize((int(L.width * h / L.height), h), Image.LANCZOS)
    if anchor == 'c': x -= L.width // 2
    if anchor == 'r': x -= L.width
    img.paste(Image.new('RGB', L.size, col), (x, y), L)
def text(d, xy, s, font, fill, anchor='la', sp=1.12):
    d.multiline_text(xy, s, font=font, fill=fill, anchor=anchor, spacing=int(font.size * (sp - 1)), align={'l': 'left', 'm': 'center', 'r': 'right'}[anchor[0]])
def shade(img, top=0, bottom=0, strength=0.75):
    """Weicher Verlauf oben/unten für lesbaren Text."""
    W, H = img.size; ov = Image.new('L', (1, H))
    for y in range(H):
        a = 0
        if top and y < top: a = max(a, (1 - y / top))
        if bottom and y > H - bottom: a = max(a, (y - (H - bottom)) / bottom)
        ov.putpixel((0, y), int(255 * strength * a ** 1.3))
    img.paste(Image.new('RGB', (W, H), (0, 0, 0)), (0, 0), ov.resize((W, H)))
def btn(d, cx, y, label, font, fg=WHITE, bg=RED, padx=46, h=86):
    w = d.textlength(label, font=font) + 2 * padx
    d.rounded_rectangle((cx - w / 2, y, cx + w / 2, y + h), radius=h // 2, fill=bg)
    d.text((cx, y + h / 2), label, font=font, fill=fg, anchor='mm')
def grad_bar(img, box, c1, c2, c3):
    x0, y0, x1, y1 = box; w = x1 - x0
    for i in range(w):
        t = i / (w - 1)
        a, b, u = (c1, c2, t * 2) if t < .5 else (c2, c3, (t - .5) * 2)
        col = tuple(int(a[k] + (b[k] - a[k]) * u) for k in range(3))
        ImageDraw.Draw(img).line((x0 + i, y0, x0 + i, y1), fill=col)

def check(d, cx, cy, s, col):
    d.line((cx - s, cy, cx - s * .3, cy + s * .7, cx + s, cy - s * .8), fill=col, width=max(6, s // 3), joint='curve')

# ---------- 1 Vergleich ----------
def ad_compare(t, W, H):
    img = Image.new('RGB', (W, H), CREAM); d = ImageDraw.Draw(img)
    top = 90 if H == 1350 else 240
    logo(img, W // 2, top, 44, anchor='c')
    if H == 1350: top = 60
    text(d, (W // 2, top + 84), t['cmp_h'], f('Inter-ExtraBold', 66), INK, 'ma', 1.06)
    ph = 330 if H == 1350 else 560
    prod = cover(src('g11.png'), 520, ph, 0.5, 0.45)
    img.paste(prod, ((W - 520) // 2, top + 250))
    ty = top + 250 + ph + 24
    cx_us, cx_th, x0 = 700, 920, 70
    d.rounded_rectangle((cx_us - 85, ty - 10, cx_us + 85, ty + 70 + 4 * 74), radius=18, fill=INK)
    d.text((cx_us, ty + 30), t['cmp_us'].upper(), font=f('Inter-Bold', 26), fill=WHITE, anchor='mm')
    text(d, (cx_th, ty + 30), t['cmp_them'].upper(), f('Inter-SemiBold', 20), MUT, 'mm', 1.1)
    for i, row in enumerate(t['cmp_rows']):
        y = ty + 80 + i * 74
        d.line((x0, y - 8, W - x0, y - 8), fill=(225, 220, 214), width=2)
        text(d, (x0, y + 29), row, f('Inter-Medium', 27 if '\n' not in row else 23), INK, 'lm', 1.05)
        check(d, cx_us, y + 29, 18, WHITE)
        if i == 3: check(d, cx_th, y + 29, 18, RED)
        else: d.line((cx_th - 16, y + 29, cx_th + 16, y + 29), fill=(170, 165, 160), width=6)
    by = ty + 80 + 4 * 74 + 26
    d.text((W // 2, by), t['price'], font=f('Inter-Bold', 34), fill=INK, anchor='ma')
    btn(d, W // 2, by + 58, t['cta'], f('Inter-Bold', 32), h=80)
    return img

# ---------- 2 Kälte / Wärme ----------
def ad_material(t, W, H):
    img = cover(src('g4.png'), W, H, 0.5, 0.5)
    tint = Image.new('RGB', (W, H)); grad_bar(tint, (0, 0, W, H), COLD, MID, WARM)
    img = Image.blend(img, tint, 0.28)
    shade(img, top=int(H * .42), bottom=int(H * .48), strength=.82)
    d = ImageDraw.Draw(img)
    top = 80 if H == 1350 else 230
    logo(img, W // 2, top, 44, WHITE, 'c')
    text(d, (W // 2, top + 90), t['mat_h'], f('Inter-ExtraBold', 92), WHITE, 'ma', 1.04)
    by = H - (470 if H == 1350 else 640)
    grad_bar(img, (70, by, W - 70, by + 70), COLD, MID, WARM)
    d.text((100, by + 35), t['cold'], font=f('Inter-Bold', 28), fill=WHITE, anchor='lm')
    d.text((W - 100, by + 35), t['warm'], font=f('Inter-Bold', 28), fill=WHITE, anchor='rm')
    for i, (a, b) in enumerate(t['layers']):
        y = by + 100 + i * 100
        d.rectangle((70, y, W - 70, y + 84), fill=(255, 255, 255))
        d.rectangle((70, y, 82, y + 84), fill=(COLD, MID, WARM)[i])
        d.text((110, y + 26), a, font=f('Inter-Bold', 30), fill=INK, anchor='lm')
        d.text((110, y + 60), b, font=f('Inter-Regular', 25), fill=MUT, anchor='lm')
    return img

# ---------- 3 Italia ----------
def ad_italia(t, W, H):
    img = cover(src('g10.png'), W, H, 0.5, 0.5)
    shade(img, top=int(H * .16), bottom=int(H * .46), strength=.8)
    d = ImageDraw.Draw(img)
    top = 70 if H == 1350 else 230
    logo(img, W // 2, top, 44, WHITE, 'c')
    by = H - (290 if H == 1350 else 450)
    d.text((W // 2, by - 30), t['it_h'], font=f('Inter-ExtraBold', 96), fill=WHITE, anchor='md')
    text(d, (W // 2, by), t['it_s'], f('Inter-SemiBold', 36), WHITE, 'ma', 1.25)
    btn(d, W // 2, by + 120, t['cta'], f('Inter-Bold', 32))
    return img

# ---------- 4 2-Paar-Angebot ----------
def ad_pack(t, W, H):
    img = Image.new('RGB', (W, H), WHITE); d = ImageDraw.Draw(img)
    top = 70 if H == 1350 else 220
    ph = 600 if H == 1350 else 880
    prod = src('g11.png'); prod = prod.resize((ph, ph), Image.LANCZOS); img.paste(prod, ((W - ph) // 2, top + 400))
    logo(img, W // 2, top, 40, anchor='c')
    d.text((W // 2, top + 82), t['pk_k'], font=f('Inter-Bold', 28), fill=RED, anchor='ma')
    text(d, (W // 2, top + 128), t['pk_h'], f('Inter-ExtraBold', 96), INK, 'ma', 1.0)
    d.text((W // 2, top + 335), t['pk_was'], font=f('Inter-Medium', 30), fill=MUT, anchor='ma')
    w = d.textlength(t['pk_was'], font=f('Inter-Medium', 30))
    d.line((W // 2 - w / 2, top + 352, W // 2 + w / 2, top + 352), fill=MUT, width=3)
    by = H - (210 if H == 1350 else 360)
    d.text((W // 2, by), t['pk_s'], font=f('Inter-SemiBold', 34), fill=INK, anchor='ma')
    btn(d, W // 2, by + 58, t['pk_cta'], f('Inter-Bold', 32))
    d.text((W // 2, by + 168), t['ship'], font=f('Inter-Medium', 24), fill=MUT, anchor='ma')
    return img

# ---------- 5 Winter-Set ----------
def ad_set(t, W, H):
    band = 400 if H == 1350 else 560
    img = Image.new('RGB', (W, H), INK)
    ph = cover(src('g12.png'), W, H - band, 0.5, 0.62); shade(ph, top=int(H * .16), strength=.6); img.paste(ph, (0, 0))
    d = ImageDraw.Draw(img)
    top = 70 if H == 1350 else 230
    logo(img, W // 2, top, 44, WHITE, 'c')
    d.text((W // 2, H - band + 40), t['set_h'], font=f('Inter-ExtraBold', 72), fill=WHITE, anchor='ma')
    by = H - band + 140
    text(d, (W // 2, by), t['set_s'], f('Inter-SemiBold', 36), WHITE, 'ma', 1.25)
    btn(d, W // 2, by + 104, t['set_cta'], f('Inter-Bold', 32))
    return img

# ---------- 6 Touchscreen ----------
def ad_touch(t, W, H):
    img = cover(src('g2.png'), W, H, 0.6, 0.4)
    shade(img, top=int(H * .34), bottom=int(H * .36), strength=.88)
    d = ImageDraw.Draw(img)
    top = 80 if H == 1350 else 230
    logo(img, 64, top, 44, WHITE)
    text(d, (64, top + 100), t['tc_h'], f('Inter-ExtraBold', 52), WHITE, 'la', 1.08)
    by = H - (250 if H == 1350 else 410)
    d.text((W // 2, by), t['tc_s'], font=f('Inter-SemiBold', 36), fill=WHITE, anchor='ma')
    btn(d, W // 2, by + 80, t['cta'], f('Inter-Bold', 32))
    return img

ADS = [('1-vergleich', ad_compare), ('2-kaelte-waerme', ad_material), ('3-italia', ad_italia),
       ('4-zwei-paar', ad_pack), ('5-winter-set', ad_set), ('6-touchscreen', ad_touch)]
only = sys.argv[3].split(',') if len(sys.argv) > 3 else None
for lang, t in T.items():
    for name, fn in ADS:
        for W, H, tag in ((1080, 1350, '4x5'), (1080, 1920, '9x16')):
            if only and name.split('-')[0] not in only: continue
            fn(t, W, H).save(os.path.join(OUT, f'velluto-gloves-ad-{name}-{lang}-{tag}.jpg'), quality=90)
print('ok')
