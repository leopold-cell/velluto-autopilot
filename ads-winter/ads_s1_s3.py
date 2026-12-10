"""Statics nach Alpensattel-Formaten S1 (Vergleich, dunkel, zwei Spalten) und S3 (Pendler-Lifestyle),
für Thermo-Handschuhe und Fleece-Sturmhaube. 1080x1350 + 1080x1920, DE + EN.
Aufruf: python3 ads_s1_s3.py <bildordner> <ausgabeordner>
Bildordner braucht: g11.png (Handschuhe Packshot), velluto-balaclava-black.jpg, cmp_knit.png, cmp_tube.png,
s3_glv.png, s3_bal.png (Higgsfield, 9:16).
Keine Temperatur-, Wind-, Wasser- oder Sicherheitsversprechen, keine Fake-Verknappung.
"""
import os, sys
from PIL import Image, ImageDraw, ImageFont, ImageOps

HERE = os.path.dirname(os.path.abspath(__file__))
LOGO = os.path.join(HERE, '..', 'theme-apparel', 'design', 'logo_black.png')
SRC, OUT = sys.argv[1], sys.argv[2]
os.makedirs(OUT, exist_ok=True)
F = '/usr/share/fonts/opentype/inter/'
def f(n, s): return ImageFont.truetype(F + n + '.otf', s)
INK = (30, 30, 30); RED = (240, 24, 24); WHITE = (255, 255, 255)
BG = (14, 15, 19); CARD = (28, 30, 37); CARD2 = (22, 23, 28); MUTL = (165, 168, 178); GREY = (110, 112, 120)

P = {
 'gloves': {
  'img_us': 'g11.png', 'img_them': 'cmp_knit.png', 's3': 's3_glv.png',
  'de': {'top': 'THERMO-RADHANDSCHUHE', 'us_pill': 'VELLUTO', 'them_pill': 'STRICKHANDSCHUH',
         'us_h': 'FLEECE\nINNEN.', 'them_h': 'NUR\nSTRICK.',
         'rows': ['Weiches Fleecefutter', 'Touchscreen an Daumen\nund Zeigefinger', 'Silikongrip am Lenker', 'Elastisches Bündchen'],
         'them_ok': [False, False, False, True],
         'cta': '1 Paar 39,90 €  ·  2 Paar 49,90 €', 'btn': 'Warme Finger sichern',
         's3_h': 'Jeden Morgen\nkalte Finger?\nMuss nicht sein.', 's3_s': 'Velluto Thermo-Radhandschuhe · Fleece innen',
         'note': 'Vergleich mit einfachen Strickhandschuhen ohne Fleecefutter'},
  'en': {'top': 'THERMAL CYCLING GLOVES', 'us_pill': 'VELLUTO', 'them_pill': 'KNIT GLOVE',
         'us_h': 'FLEECE\nINSIDE.', 'them_h': 'JUST\nKNIT.',
         'rows': ['Soft fleece lining', 'Touchscreen on thumb\nand index finger', 'Silicone grip on the bars', 'Elastic cuff'],
         'them_ok': [False, False, False, True],
         'cta': '1 pair €39.90  ·  2 pairs €49.90', 'btn': 'Get warm fingers',
         's3_h': 'Cold fingers\nevery morning?\nNot any more.', 's3_s': 'Velluto thermal cycling gloves · fleece inside',
         'note': 'Compared with basic knit gloves without a fleece lining'},
 },
 'balaclava': {
  'img_us': 'velluto-balaclava-black.jpg', 'img_them': 'cmp_tube.png', 's3': 's3_bal.png',
  'de': {'top': 'FLEECE-STURMHAUBE', 'us_pill': 'VELLUTO', 'them_pill': 'SCHLAUCHSCHAL',
         'us_h': 'KOPF BIS\nKRAGEN.', 'them_h': 'NUR\nHALS.',
         'rows': ['Kopf, Ohren und Hals\nin einem', 'Augenöffnung für\ndie Radbrille', 'Weiches Fleecefutter', 'Passt unter den Radhelm'],
         'them_ok': [False, False, False, True],
         'cta': '1 Stück 19,90 €  ·  2 Stück 34,90 €', 'btn': 'Jetzt ansehen',
         's3_h': 'Kalter Wind\nim Gesicht?\nMuss nicht sein.', 's3_s': 'Velluto Fleece-Sturmhaube · passt unter den Helm',
         'note': 'Vergleich mit einem einfachen dünnen Schlauchschal ohne Fleece'},
  'en': {'top': 'FLEECE BALACLAVA', 'us_pill': 'VELLUTO', 'them_pill': 'NECK TUBE',
         'us_h': 'HEAD TO\nCOLLAR.', 'them_h': 'JUST\nNECK.',
         'rows': ['Head, ears and neck\nin one', 'Eye opening for\nyour cycling glasses', 'Soft fleece lining', 'Fits under your helmet'],
         'them_ok': [False, False, False, True],
         'cta': '1 piece €19.90  ·  2 pieces €34.90', 'btn': 'Shop now',
         's3_h': 'Cold wind\nin your face?\nNot any more.', 's3_s': 'Velluto fleece balaclava · fits under your helmet',
         'note': 'Compared with a basic thin neck tube without fleece'},
 },
}

def src(n): return Image.open(os.path.join(SRC, n)).convert('RGB')
def cover(im, w, h, fx=0.5, fy=0.5):
    r = max(w / im.width, h / im.height)
    im = im.resize((int(im.width * r + .5), int(im.height * r + .5)), Image.LANCZOS)
    x = int((im.width - w) * fx); y = int((im.height - h) * fy); return im.crop((x, y, x + w, y + h))
def logo(img, x, y, h, col=WHITE, anchor='l'):
    L = ImageOps.invert(Image.open(LOGO).convert('L'))
    L = L.crop(L.point(lambda p: 255 if p > 60 else 0).getbbox())
    L = L.resize((int(L.width * h / L.height), h), Image.LANCZOS)
    if anchor == 'c': x -= L.width // 2
    img.paste(Image.new('RGB', L.size, col), (x, y), L)
def mtext(d, xy, s, font, fill, anchor='la', sp=1.08, align='left'):
    d.multiline_text(xy, s, font=font, fill=fill, anchor=anchor, spacing=int(font.size * (sp - 1)), align=align)
def pill(d, cx, y, label, font, bg, fg=WHITE, padx=18, h=40):
    w = d.textlength(label, font=font) + 2 * padx
    d.rounded_rectangle((cx - w / 2, y, cx + w / 2, y + h), radius=h // 2, fill=bg)
    d.text((cx, y + h / 2), label, font=font, fill=fg, anchor='mm')
def btn(d, cx, y, label, font, bg=RED, fg=WHITE, padx=48, h=84):
    pill(d, cx, y, label, font, bg, fg, padx, h)
def check(d, x, y, s, col):
    d.line((x, y, x + s * .38, y + s * .38, x + s, y - s * .45), fill=col, width=5, joint='curve')
def cross(d, x, y, s, col):
    d.line((x, y - s / 2, x + s, y + s / 2), fill=col, width=4); d.line((x, y + s / 2, x + s, y - s / 2), fill=col, width=4)
def product_on_card(im, w, h):
    """Packshot (weißer Grund) freistellen auf Karte: einfache Helligkeitsmaske."""
    im = im.copy(); im.thumbnail((w, h), Image.LANCZOS)
    g = im.convert('L'); bgl = sorted(g.getpixel(c) for c in ((2, 2), (g.width - 3, 2), (2, g.height - 3), (g.width - 3, g.height - 3)))[1]
    thr = 238 if bgl >= 250 else 150   # weißer Studiogrund vs. heller strukturierter Grund (dunkles Produkt)
    mask = g.point(lambda p: 0 if p > thr else 255)
    if thr == 150:
        from PIL import ImageFilter as IF
        mask = mask.filter(IF.MinFilter(5)).filter(IF.MaxFilter(5)).filter(__import__('PIL.ImageFilter', fromlist=['x']).GaussianBlur(1.2))
    return im, mask

def s1(p, t, W, H):
    img = Image.new('RGB', (W, H), BG); d = ImageDraw.Draw(img)
    tall = H > 1500
    y0 = 60 if not tall else 230
    logo(img, W // 2, y0, 38, anchor='c')
    d.text((W // 2, y0 + 62), t['top'], font=f('Inter-Bold', 26), fill=MUTL, anchor='ma')
    cw, gap = 470, 30; x1 = (W - 2 * cw - gap) // 2; x2 = x1 + cw + gap
    cy = y0 + 120; ch = 960 if not tall else 1180
    for i, (x, us) in enumerate(((x1, True), (x2, False))):
        d.rounded_rectangle((x, cy, x + cw, cy + ch), radius=26, fill=CARD if us else CARD2,
                            outline=RED if us else (50, 52, 60), width=3 if us else 2)
        cx = x + cw // 2
        pill(d, cx, cy + 26, t['us_pill'] if us else t['them_pill'], f('Inter-Bold', 22), RED if us else (70, 72, 80))
        mtext(d, (cx, cy + 92), t['us_h'] if us else t['them_h'], f('Inter-ExtraBold', 62), WHITE if us else MUTL, 'ma', 1.0, 'center')
        ih = 290 if not tall else 470
        im, mask = product_on_card(src(p['img_us'] if us else p['img_them']), cw - 70, ih)
        if not us: im = ImageOps.grayscale(im).convert('RGB')
        img.paste(im, (cx - im.width // 2, cy + 250 + (ih - im.height) // 2), mask)
        ry = cy + 280 + ih
        for k, row in enumerate(t['rows']):
            ok = True if us else t['them_ok'][k]
            yy = ry + k * (80 if not tall else 96)
            if ok: check(d, x + 34, yy + 4, 26, RED if us else MUTL)
            else: cross(d, x + 36, yy + 4, 20, GREY)
            mtext(d, (x + 82, yy + 4), row, f('Inter-Medium', 25 if '\n' not in row else 22), WHITE if us else (GREY if not ok else MUTL), 'lm', 1.05)
    by = cy + ch + 34
    d.text((W // 2, by), t['cta'], font=f('Inter-Bold', 32), fill=WHITE, anchor='ma')
    btn(d, W // 2, by + 54, t['btn'], f('Inter-Bold', 32), h=80)
    if tall: d.text((W // 2, by + 160), t['note'], font=f('Inter-Regular', 22), fill=GREY, anchor='ma')
    return img

def shade(img, top=0, bottom=0, strength=.8):
    W, H = img.size; ov = Image.new('L', (1, H))
    for y in range(H):
        a = 0
        if top and y < top: a = max(a, 1 - y / top)
        if bottom and y > H - bottom: a = max(a, (y - (H - bottom)) / bottom)
        ov.putpixel((0, y), int(255 * strength * a ** 1.2))
    img.paste(Image.new('RGB', (W, H), (0, 0, 0)), (0, 0), ov.resize((W, H)))

def s3(p, t, W, H):
    img = cover(src(p['s3']), W, H, 0.5, 0.35 if H == 1350 else 0.5)
    shade(img, top=int(H * .55), bottom=int(H * .22), strength=.85)
    d = ImageDraw.Draw(img)
    y0 = 60 if H == 1350 else 220
    d.text((64, y0), 'VELLUTO', font=f('Inter-Bold', 26), fill=WHITE, anchor='la')
    mtext(d, (64, y0 + 52), t['s3_h'], f('Inter-ExtraBold', 74 if H == 1350 else 80), WHITE, 'la', 1.06)
    d.text((64, y0 + 52 + 3 * 84 + 24), t['s3_s'], font=f('Inter-SemiBold', 30), fill=(225, 225, 230), anchor='la')
    btn(d, W // 2, H - (140 if H == 1350 else 330), t['btn'], f('Inter-Bold', 32))
    return img

for prod, p in P.items():
    for lang in ('de', 'en'):
        t = p[lang]
        for W, H, tag in ((1080, 1350, '4x5'), (1080, 1920, '9x16')):
            s1(p, t, W, H).save(os.path.join(OUT, f'velluto-{prod}-S1-vergleich-{lang}-{tag}.jpg'), quality=90)
            s3(p, t, W, H).save(os.path.join(OUT, f'velluto-{prod}-S3-pendler-{lang}-{tag}.jpg'), quality=90)
print('ok')
