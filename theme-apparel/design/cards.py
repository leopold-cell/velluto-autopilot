from PIL import Image, ImageDraw, ImageFont, ImageOps
import os
B = '/tmp/claude-0/-home-user-velluto-autopilot/136e196b-ccab-5953-8450-74574ef5622b/scratchpad/kit/ref2/'
OUT = '/tmp/claude-0/-home-user-velluto-autopilot/136e196b-ccab-5953-8450-74574ef5622b/scratchpad/kit/cards/'
os.makedirs(OUT, exist_ok=True)
F = '/usr/share/fonts/opentype/inter/'
def f(n, s): return ImageFont.truetype(F + n + '.otf', s)
INK = (30, 30, 30); MUT = (91, 86, 86); RED = (240, 24, 24); BG = (255, 253, 251); CREAM = (244, 240, 238)
S = 2048

def logo(img, x, y, h):
    L = Image.open(B + 'logo_black.png').convert('L')
    L = ImageOps.invert(L)  # white text on black -> mask
    bbox = L.point(lambda p: 255 if p > 60 else 0).getbbox(); L = L.crop(bbox)
    w = int(L.width * h / L.height); L = L.resize((w, h), Image.LANCZOS)
    img.paste(Image.new('RGB', L.size, INK), (x, y), L)

def check(d, x, y, r=26):
    d.ellipse((x, y, x + 2 * r, y + 2 * r), fill=RED)
    d.line((x + r * 0.55, y + r * 1.05, x + r * 0.9, y + r * 1.4, x + r * 1.5, y + r * 0.65), fill='white', width=7, joint='curve')

def fit(im, w, h, bg=(242, 242, 242)):
    im = im.convert('RGB'); r = min(w / im.width, h / im.height)
    im = im.resize((int(im.width * r), int(im.height * r)), Image.LANCZOS)
    c = Image.new('RGB', (w, h), bg); c.paste(im, ((w - im.width) // 2, (h - im.height) // 2)); return c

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

def features_card(photo, head, sub, items, foot, name, fx=0.5):
    img = Image.new('RGB', (S, S), BG); d = ImageDraw.Draw(img)
    pw = 1080
    img.paste(cover(Image.open(photo), pw, S, fx=fx), (0, 0))
    x0 = pw + 96; maxw = S - x0 - 96
    hf = f('InterDisplay-ExtraBold', 104); sf = f('Inter-Regular', 44); itf = f('Inter-SemiBold', 50)
    hl = wrap(d, head, hf, maxw); sl = wrap(d, sub, sf, maxw); il = [wrap(d, it, itf, maxw - 90) for it in items]
    H = 70 + 110 + len(hl) * 118 + 24 + len(sl) * 60 + 70 + sum(len(x) * 64 + 44 for x in il)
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
    if foot: d.text((x0, S - 170), foot, font=f('Inter-Regular', 34), fill=MUT)
    img.save(OUT + name + '.jpg', quality=90)

def colors_card(tiles, head, sub, name, tile_src_cover=True):
    img = Image.new('RGB', (S, S), BG); d = ImageDraw.Draw(img)
    logo(img, 96, 120, 64)
    hf = f('InterDisplay-ExtraBold', 112)
    d.text((96, 250), head, font=hf, fill=INK)
    d.text((96, 395), sub, font=f('Inter-Regular', 48), fill=MUT)
    n = len(tiles); gap = 32; tw = (S - 192 - gap * (n - 1)) // n; th = 1300; y0 = 560
    lf = f('Inter-SemiBold', 52)
    for i, (src, label, fx) in enumerate(tiles):
        x = 96 + i * (tw + gap)
        t = cover(Image.open(src), tw, th, fx=fx, fy=0.35) if tile_src_cover else fit(Image.open(src), tw, th)
        mask = Image.new('L', (tw, th), 0); ImageDraw.Draw(mask).rounded_rectangle((0, 0, tw, th), 28, fill=255)
        img.paste(t, (x, y0), mask)
        w = d.textlength(label, font=lf); d.text((x + (tw - w) / 2, y0 + th + 40), label, font=lf, fill=INK)
    img.save(OUT + name + '.jpg', quality=90)

def kit_card(L, R, head, sub, price_line, name):
    img = Image.new('RGB', (S, S), BG); d = ImageDraw.Draw(img)
    logo(img, 96, 120, 64)
    d.text((96, 250), head, font=f('InterDisplay-ExtraBold', 112), fill=INK)
    d.text((96, 395), sub, font=f('Inter-Regular', 48), fill=MUT)
    gap = 40; tw = (S - 192 - gap) // 2; th = 1180; y0 = 540
    for i, (src, fx) in enumerate([L, R]):
        t = cover(Image.open(src), tw, th, fx=fx, fy=0.3)
        mask = Image.new('L', (tw, th), 0); ImageDraw.Draw(mask).rounded_rectangle((0, 0, tw, th), 28, fill=255)
        img.paste(t, (96 + i * (tw + gap), y0), mask)
    pf = f('InterDisplay-Bold', 64)
    w = d.textlength(price_line, font=pf) + 80
    d.rounded_rectangle((96, 1800, 96 + w, 1910), 55, fill=RED)
    d.text((136, 1818), price_line, font=pf, fill='white')
    img.save(OUT + name + '.jpg', quality=90)

O2 = B + 'out2/'; O3 = B + 'out3/'
T = {
 'de': dict(
   j_head='Warm durch kalte Ausfahrten.', j_sub='Langarm-Wintertrikot aus Thermofleece.',
   j_items=['Thermofleece, 240 g/m²', 'Vier-Wege-Stretch', 'Atmungsaktiv und schnell trocknend', 'Für etwa 8 bis 18 °C'],
   j_foot=None, j_col='4 Farben. XS bis 3XL.', j_colsub='Wähle deine Farbe, die Größe direkt darunter.',
   jc=['Gelb', 'Lila', 'Grau', 'Braun'],
   b_head='Lang, warm, mit Sitzpolster.', b_sub='Winter-Trägerhose aus Thermofleece.',
   b_items=['Thermofleece', 'Sitzpolster', 'Lange Beine', 'Atmungsaktiv und schnell trocknend'],
   b_col='3 Farben. XS bis XXL.', b_colsub='Passend zu jeder Trikotfarbe.', bc=['Grau', 'Braun', 'Schwarz'],
   k_head='Das Winter-Set.', k_sub='Trikot und Hose, Farbe und Größe je Teil frei wählbar.',
   k_price='299,90 € statt 319,80 € einzeln'),
 'en': dict(
   j_head='Warm on cold rides.', j_sub='Long-sleeve winter jersey in thermal fleece.',
   j_items=['Thermal fleece, 240 g/m²', 'Four-way stretch', 'Breathable and quick-drying', 'For around 8 to 18 °C'],
   j_foot=None, j_col='4 colours. XS to 3XL.', j_colsub='Pick your colour, then your size right below.',
   jc=['Yellow', 'Purple', 'Grey', 'Brown'],
   b_head='Long, warm, with seat pad.', b_sub='Winter bib tights in thermal fleece.',
   b_items=['Thermal fleece', 'Seat pad', 'Full-length legs', 'Breathable and quick-drying'],
   b_col='3 colours. XS to XXL.', b_colsub='Matches every jersey colour.', bc=['Grey', 'Brown', 'Black'],
   k_head='The winter kit.', k_sub='Jersey and bib tights, colour and size chosen per piece.',
   k_price='€299.90 instead of €319.80 separately'),
}
for lang, t in T.items():
    features_card(O3 + '03.png', t['j_head'], t['j_sub'], t['j_items'], t['j_foot'], f'jersey-features-{lang}', fx=0.42)
    colors_card([(O3 + '03.png', t['jc'][1], .55), (O3 + '13b.png', t['jc'][2], .5), (O3 + '05.png', t['jc'][3], .5), (O3 + '01.png', t['jc'][0], .45)],
                t['j_col'], t['j_colsub'], f'jersey-colours-{lang}')
    features_card(O2 + '12.png', t['b_head'], t['b_sub'], t['b_items'], None, f'bib-features-{lang}', fx=0.5)
    colors_card([(O2 + '10.png', t['bc'][0], .5), (O2 + '08.png', t['bc'][1], .5), (O2 + '12.png', t['bc'][2], .5)],
                t['b_col'], t['b_colsub'], f'bib-colours-{lang}')
    kit_card((O3 + '13b.png', .5), (O2 + '12.png', .5), t['k_head'], t['k_sub'], t['k_price'], f'kit-{lang}')
print(sorted(os.listdir(OUT)))
