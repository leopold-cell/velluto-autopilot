"""Zwei Test-Reels (9:16, 1080x1920, 30 fps) fuer die Velluto Thermo Socken.
Aufruf: python3 reels_socks.py <bildordner> <ausgabeordner>
Bildordner: sock.jpg, g0.png, g1.png (liegend, Rueckseite), g2.png (am Bein), g3.png (Rad von hinten),
g4.png (zwei Beine), cold.png, heat.png, heel.png, cuff.png. Logo nur hinten (siehe Uebergabe).
Kein Ton: Musik in Instagram/TikTok hinzufuegen.
"""
import os, sys, math, subprocess
from PIL import Image, ImageDraw, ImageFont, ImageOps, ImageFilter, ImageEnhance

HERE = os.path.dirname(os.path.abspath(__file__))
SRC, OUT = (sys.argv[1], sys.argv[2]) if __name__ == '__main__' else (os.environ.get('REEL_SRC', '.'), os.environ.get('REEL_OUT', '.'))
os.makedirs(OUT, exist_ok=True)
W, H, FPS = 1080, 1920, 30
F = '/usr/share/fonts/opentype/inter/'
def f(n, s): return ImageFont.truetype(F + n + '.otf', s)
INK = (30, 30, 30); RED = (240, 24, 24); WHITE = (255, 255, 255); CREAM = (255, 253, 251)

_cache = {}
def img(name):
    if name not in _cache:
        _cache[name] = Image.open(os.path.join(SRC, name)).convert('RGB')
    return _cache[name]

def logo(col, h):
    L = ImageOps.invert(Image.open(os.path.join(HERE, 'logo_black.png')).convert('L'))
    L = L.crop(L.point(lambda p: 255 if p > 60 else 0).getbbox())
    L = L.resize((int(L.width * h / L.height), h), Image.LANCZOS)
    t = Image.new('RGBA', L.size, col + (0,)); t.putalpha(L); return t

def ease(t): return 1 - (1 - min(max(t, 0), 1)) ** 3

def kenburns(im, t, fx=0.5, z0=1.0, z1=1.12, dark=0.0, blur=0):
    r = max(W / im.width, H / im.height) * (z0 + (z1 - z0) * t)
    w, h = int(im.width * r), int(im.height * r)
    big = im.resize((w, h), Image.BILINEAR)
    x = int((w - W) * fx); y = int((h - H) * 0.5)
    fr = big.crop((x, y, x + W, y + H))
    if blur: fr = fr.filter(ImageFilter.GaussianBlur(blur))
    if dark: fr = ImageEnhance.Brightness(fr).enhance(1 - dark)
    return fr

def grad(fr, top=True, strength=170, height=900, col=(0, 0, 0)):
    g = Image.new('L', (1, height))
    for i in range(height):
        v = int(strength * (1 - i / height) ** 1.6)
        g.putpixel((0, i if top else height - 1 - i), v)
    g = g.resize((W, height))
    ov = Image.new('RGB', (W, height), col)
    fr.paste(ov, (0, 0 if top else H - height), g)
    return fr

def text_block(fr, lines, t, x=80, y=200, col=WHITE, anchor_bottom=False):
    """lines: list of (text, font, color or None, kind) kind in 'tag','text'"""
    d = ImageDraw.Draw(fr, 'RGBA')
    hs = []
    for txt, fnt, c, kind in lines:
        hs.append(fnt.size + 62 if kind == 'tag' else int(fnt.size * (1.06 if fnt.size > 80 else 1.35)))
    if anchor_bottom: y = y - sum(hs)
    for i, ((txt, fnt, c, kind), hh) in enumerate(zip(lines, hs)):
        a = ease((t - 0.08 * i) / 0.35)
        if a <= 0: y += hh; continue
        dx = int((1 - a) * 60); alpha = int(255 * a)
        if kind == 'tag':
            tw = d.textlength(txt, font=fnt)
            d.rectangle((x - dx, y + 14, x - dx + tw + 40, y + 14 + fnt.size + 26), fill=RED + (alpha,))
            d.text((x - dx + 20, y + 24), txt, font=fnt, fill=WHITE + (alpha,))
        else:
            d.text((x - dx, y), txt, font=fnt, fill=(c or col) + (alpha,))
        y += hh
    return fr

def render(name, scenes):
    path = os.path.join(OUT, name)
    p = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                          '-c:v', 'libx264', '-pix_fmt', 'yuv420p', '-preset', 'medium', '-crf', '20', '-movflags', '+faststart', path], stdin=subprocess.PIPE)
    prev = None; XF = int(0.25 * FPS)
    for si, sc in enumerate(scenes):
        n = int(sc['dur'] * FPS)
        for k in range(n):
            t = k / n
            fr = sc['draw'](t, sc['dur'] * t)
            if prev is not None and k < XF:
                fr = Image.blend(prev, fr, k / XF)
            p.stdin.write(fr.tobytes())
        prev = fr
    p.stdin.close(); p.wait()
    print('ok', path)

def scene(image, dur, lines, fx=0.5, z=(1.0, 1.12), top=True, dark=0.0, col=WHITE, gcol=(0, 0, 0), gstr=170, y=190):
    def draw(t, sec):
        fr = kenburns(img(image), t, fx=fx, z0=z[0], z1=z[1], dark=dark)
        fr = grad(fr, top=top, strength=gstr, col=gcol)
        return text_block(fr, lines, sec / 1.0, y=y if top else H - 260, col=col, anchor_bottom=not top)
    return dict(dur=dur, draw=draw)

def endcard(image, dur, dark_mode=True, lang='de'):
    L = logo(WHITE if dark_mode else INK, 92)
    def draw(t, sec):
        fr = kenburns(img(image), t, z0=1.08, z1=1.0, dark=0.55 if dark_mode else 0, blur=2)
        if not dark_mode:
            ov = Image.new('RGB', (W, H), CREAM); fr = Image.blend(fr, ov, 0.78)
        d = ImageDraw.Draw(fr, 'RGBA'); c = WHITE if dark_mode else INK
        a = ease(sec / 0.4)
        fr.paste(L, ((W - L.width) // 2, 330), L)
        hf = f('InterDisplay-ExtraBold', 92); sf = f('Inter-SemiBold', 46); pf = f('InterDisplay-Bold', 74)
        def ctext(txt, fnt, y, col):
            w = d.textlength(txt, font=fnt); d.text(((W - w) / 2, y), txt, font=fnt, fill=col + (int(255 * a),))
        ctext('Velluto Thermo Socken', hf, 520, c)
        ctext('Schwarz · Größe M und L', sf, 650, c)
        # Preis-Kacheln
        for i, (lab, pr, strike, badge) in enumerate([('1 Paar', '24,90 €', None, None), ('3 Paar', '49,90 €', '74,70 €', 'Du sparst 24,80 €')]):
            aa = ease((sec - 0.25 - 0.15 * i) / 0.4)
            if aa <= 0: continue
            x0, y0, bw, bh = 110 + i * 450, 820 + int((1 - aa) * 40), 410, 330
            d.rounded_rectangle((x0, y0, x0 + bw, y0 + bh), 26, fill=(255, 255, 255, int(235 * aa)), outline=(RED + (int(255 * aa),)) if badge else None, width=6 if badge else 0)
            d.text((x0 + 36, y0 + 34), lab, font=f('Inter-Bold', 48), fill=INK + (int(255 * aa),))
            d.text((x0 + 36, y0 + 120), pr, font=pf, fill=INK + (int(255 * aa),))
            if strike:
                sx = x0 + 40 + d.textlength(pr, font=pf); sw = d.textlength(strike, font=f('Inter-Regular', 38))
                d.text((x0 + 36, y0 + 212), strike, font=f('Inter-Regular', 38), fill=(143, 136, 136, int(255 * aa)))
                d.line((x0 + 34, y0 + 236, x0 + 38 + sw, y0 + 236), fill=(143, 136, 136, int(255 * aa)), width=3)
            if badge:
                bfnt = f('Inter-Bold', 32); bw2 = d.textlength(badge, font=bfnt)
                d.rounded_rectangle((x0 + bw - bw2 - 60, y0 - 26, x0 + bw - 20, y0 + 30), 28, fill=RED + (int(255 * aa),))
                d.text((x0 + bw - bw2 - 40, y0 - 18), badge, font=bfnt, fill=WHITE + (int(255 * aa),))
        a2 = ease((sec - 0.7) / 0.4)
        if a2 > 0:
            bfnt = f('Inter-Bold', 50); txt = 'velluto-shop.com'; w = d.textlength(txt, font=bfnt)
            d.rounded_rectangle(((W - w) / 2 - 50, 1300, (W + w) / 2 + 50, 1410), 55, fill=RED + (int(255 * a2),))
            d.text(((W - w) / 2, 1326), txt, font=bfnt, fill=WHITE + (int(255 * a2),))
            sm = f('Inter-Medium', 36); t2 = 'Lieferung in 4 bis 7 Tagen'; w2 = d.textlength(t2, font=sm)
            d.text(((W - w2) / 2, 1450), t2, font=sm, fill=c + (int(220 * a2),))
        return fr
    return dict(dur=dur, draw=draw)

H1 = f('InterDisplay-ExtraBold', 132); H2 = f('InterDisplay-ExtraBold', 104); SUB = f('Inter-SemiBold', 54); TAG = f('Inter-Bold', 40)
NUM = f('InterDisplay-ExtraBold', 150)

# Reel A: Problem -> Loesung (dunkel)
A = [
    scene('cold.png', 2.3, [('Kalte Füße', H1, None, 'text'), ('auf der Wintertour?', SUB, None, 'text')], dark=0.1),
    scene('heat.png', 2.3, [('Nicht mit', H1, None, 'text'), ('diesen Socken.', H1, None, 'text'), ('VELLUTO THERMO SOCKEN', TAG, None, 'tag')], dark=0.05),
    scene('sock.jpg', 2.0, [('12 % WOLLE', TAG, None, 'tag'), ('Thermo-Mix', H2, None, 'text'), ('für Herbst und Winter', SUB, None, 'text')], top=False, z=(1.15, 1.0)),
    scene('heel.png', 2.0, [('Ferse & Spitze', H2, None, 'text'), ('verstärkt', H2, RED, 'text')], top=False),
    scene('g3.png', 2.3, [('Unter langen', H2, None, 'text'), ('Trägerhosen.', H2, None, 'text')], fx=0.62),
    endcard('g0.png', 3.0, dark_mode=True),
]
# Reel B: 5 Details (hell, Liste)
def numscene(image, dur, num, title, sub, fx=0.5):
    return scene(image, dur, [(num, NUM, RED, 'text'), (title, H2, INK, 'text'), (sub, SUB, INK, 'text')], fx=fx, col=INK, gcol=(255, 253, 251), gstr=235, y=170)
B = [
    scene('g4.png', 2.1, [('5 Details', H1, INK, 'text'), ('der Velluto', H2, INK, 'text'), ('Thermo Socken', H2, RED, 'text')], col=INK, gcol=(255, 253, 251), gstr=235, y=170),
    numscene('cuff.png', 1.8, '01', 'Rippbund', 'sitzt am Unterschenkel'),
    numscene('g2.png', 1.8, '02', 'Crew-Länge', 'reicht über den Knöchel', fx=0.62),
    numscene('heel.png', 1.8, '03', 'Ferse & Spitze', 'verstärkt gestrickt'),
    numscene('g1.png', 1.8, '04', 'Logo hinten', 'grau auf Schwarz', fx=0.55),
    numscene('sock.jpg', 1.9, '05', 'Mit Wollanteil', '76 % Polyacryl · 12 % Wolle'),
    endcard('g0.png', 3.0, dark_mode=False),
]
if __name__ == '__main__':
    render('velluto-thermo-socken-reel-A-kalte-fuesse.mp4', A)
    render('velluto-thermo-socken-reel-B-5-details.mp4', B)
