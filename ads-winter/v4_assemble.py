"""Schnitt V4 (KI-animierte Pendler-Story, Alpensattel-Format) für Handschuhe und Sturmhaube.
Aufruf: python3 v4_assemble.py <arbeitsordner> <ausgabeordner> <produkt gloves|balaclava> <sprache de|en>
Arbeitsordner: clips/<g1..g6|b1,b2,b4,b5,b6>.mp4, audio/<lang>_<scene>.wav, Packshots g11.png / velluto-balaclava-black.jpg.
Pro Szene: Clip (768x1372, ~5,9 s) auf Sprechtext-Länge getrimmt bzw. verlangsamt, Untertitel eingebrannt,
erste Szene mit Hook-Box, am Ende 3 s Endkarte mit Preis. Ausgabe 1080x1920 (9:16) und 1080x1350 (4:5).
"""
import os, sys, subprocess, json
from PIL import Image, ImageDraw, ImageFont, ImageOps

HERE = os.path.dirname(os.path.abspath(__file__))
LOGO = os.path.join(HERE, '..', 'theme-apparel', 'design', 'logo_black.png')
WD, OUT, PROD, LANG = sys.argv[1:5]
os.makedirs(OUT, exist_ok=True)
TMP = os.path.join(WD, f'tmp_{PROD}_{LANG}'); os.makedirs(TMP, exist_ok=True)
F = '/usr/share/fonts/opentype/inter/'
def f(n, s): return ImageFont.truetype(F + n + '.otf', s)
RED = (240, 24, 24); WHITE = (255, 255, 255); BG = (14, 15, 19)
W, H = 1080, 1920

SC = {
 'gloves': {'scenes': ['g1', 'g2', 'g3', 'g4', 'g5', 'g6'], 'pack': 'g11.png',
  'de': {'hook': 'Kalte Finger beim Pendeln?',
         'sub': ['Jeden Morgen dasselbe: Kaum sitzt du auf dem Rad, sind die Finger kalt.',
                 'Kalte Finger machen jede Fahrt zur Qual.',
                 'Deshalb gibt es die Velluto Thermo-Radhandschuhe. Innen weiches Fleece.',
                 'Silikongrip am Lenker, elastisches Bündchen am Handgelenk.',
                 'Und dein Navi bedienst du mit Touchscreen an Daumen und Zeigefinger.',
                 '1 Paar 39,90 €. 2 Paar 49,90 €.'],
         'end_h': 'Thermo-Radhandschuhe', 'end_p': '1 Paar 39,90 €  ·  2 Paar 49,90 €', 'end_s': 'Fleece innen · Touchscreen · Silikongrip'},
  'en': {'hook': 'Cold fingers on your commute?',
         'sub': ['Every morning, the same thing: you get on the bike, and your fingers are cold.',
                 'Cold fingers turn every ride into a struggle.',
                 "That's why we made the Velluto thermal cycling gloves. Soft fleece inside.",
                 'Silicone grip on the bars, an elastic cuff at the wrist.',
                 'And you can use your phone with the touchscreen on thumb and index finger.',
                 '1 pair €39.90. 2 pairs €49.90.'],
         'end_h': 'Thermal cycling gloves', 'end_p': '1 pair €39.90  ·  2 pairs €49.90', 'end_s': 'Fleece inside · touchscreen · silicone grip'}},
 'balaclava': {'scenes': ['b1', 'b2', 'b4', 'b5', 'b6'], 'pack': 'velluto-balaclava-black.jpg',
  'de': {'hook': 'Kalter Wind im Gesicht?',
         'sub': ['Eisiger Wind im Gesicht und kalte Ohren unterm Helm?',
                 'Die Velluto Fleece-Sturmhaube: außen glatter Stretch-Velours, innen weiches Fleece.',
                 'Sie passt unter den Radhelm, und in der Augenöffnung ist Platz für deine Radbrille.',
                 'Der lange Nackenschutz reicht bis in den Kragen.',
                 'Offen trägst du sie als Halswärmer. Ab 19,90 €, 2 Stück für 34,90 €.'],
         'end_h': 'Fleece-Sturmhaube', 'end_p': '1 Stück 19,90 €  ·  2 Stück 34,90 €', 'end_s': 'Fleece innen · passt unter den Helm · 5 Farben'},
  'en': {'hook': 'Cold wind in your face?',
         'sub': ['Icy wind in your face and cold ears under your helmet?',
                 'The Velluto fleece balaclava: smooth stretch velvet outside, soft fleece inside.',
                 'It fits under your helmet, and the eye opening leaves room for your cycling glasses.',
                 'The long neck guard reaches down into your collar.',
                 'Wear it open as a neck warmer. From €19.90, two for €34.90.'],
         'end_h': 'Fleece balaclava', 'end_p': '1 piece €19.90  ·  2 pieces €34.90', 'end_s': 'Fleece inside · fits under your helmet · 5 colours'}},
}

def run(cmd): subprocess.run(cmd, check=True, stdout=subprocess.DEVNULL, stderr=subprocess.PIPE)
def dur(p): return float(subprocess.check_output(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', p]).decode().strip())
def wrap(d, text, font, maxw):
    words = text.split(); lines = []; cur = ''
    for w_ in words:
        t = (cur + ' ' + w_).strip()
        if d.textlength(t, font=font) <= maxw: cur = t
        else: lines.append(cur); cur = w_
    lines.append(cur); return lines
def logo(img, x, y, h, col=WHITE):
    L = ImageOps.invert(Image.open(LOGO).convert('L'))
    L = L.crop(L.point(lambda p: 255 if p > 60 else 0).getbbox())
    L = L.resize((int(L.width * h / L.height), h), Image.LANCZOS)
    img.paste(Image.new('RGB', L.size, col), (x - L.width // 2, y), L)

def overlay_png(text, hook, path):
    """Transparentes 1080x1920-Overlay: Untertitel (weiß, schwarze Kontur) bei ~63 % Höhe, optional Hook-Box oben."""
    im = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    fnt = f('Inter-ExtraBold', 56); lines = wrap(d, text, fnt, 900)
    y = int(H * 0.60)
    for ln in lines:
        d.text((W // 2, y), ln, font=fnt, fill=WHITE, anchor='ma', stroke_width=6, stroke_fill=(0, 0, 0))
        y += 70
    if hook:
        hf = f('Inter-ExtraBold', 60); tw = d.textlength(hook, font=hf)
        d.rounded_rectangle((W / 2 - tw / 2 - 30, 300, W / 2 + tw / 2 + 30, 396), radius=14, fill=RED)
        d.text((W // 2, 348), hook, font=hf, fill=WHITE, anchor='mm')
    im.save(path)

def endcard(t, pack, path):
    im = Image.new('RGB', (W, H), BG); d = ImageDraw.Draw(im)
    logo(im, W // 2, 300, 56)
    p = Image.open(os.path.join(WD, pack)).convert('RGB'); p.thumbnail((600, 600))
    g = p.convert('L'); bgl = g.getpixel((2, 2))
    thr = 238 if bgl >= 250 else 150
    mask = g.point(lambda v: 0 if v > thr else 255)
    if thr == 150:
        from PIL import ImageFilter as IF
        mask = mask.filter(IF.MinFilter(5)).filter(IF.MaxFilter(5))
    card = Image.new('RGB', (660, 660), (245, 243, 240))
    im.paste(card, ((W - 660) // 2, 400))
    im.paste(p, ((W - p.width) // 2, 400 + (660 - p.height) // 2), mask)
    d.text((W // 2, 1110), t['end_h'], font=f('Inter-ExtraBold', 66), fill=WHITE, anchor='ma')
    d.text((W // 2, 1205), t['end_p'], font=f('Inter-Bold', 44), fill=WHITE, anchor='ma')
    d.text((W // 2, 1280), t['end_s'], font=f('Inter-Medium', 32), fill=(190, 192, 200), anchor='ma')
    d.rounded_rectangle((W / 2 - 250, 1360, W / 2 + 250, 1456), radius=48, fill=RED)
    d.text((W // 2, 1408), 'velluto-shop.com', font=f('Inter-Bold', 40), fill=WHITE, anchor='mm')
    im.save(path)

cfg = SC[PROD]; t = cfg[LANG]
parts = []
for i, sc in enumerate(cfg['scenes']):
    clip = os.path.join(WD, 'clips', sc + '.mp4'); aud = os.path.join(WD, 'audio', f'{LANG}_{sc}.wav')
    cd, ad = dur(clip), dur(aud)
    seg = max(ad + 0.45, 2.8)
    speed = min(1.0, (cd - 0.1) / seg)          # <1 = Clip verlangsamen, falls Sprechtext länger als Clip
    ov = os.path.join(TMP, f'ov{i}.png'); overlay_png(t['sub'][i], t['hook'] if i == 0 else None, ov)
    out = os.path.join(TMP, f'p{i}.mp4')
    vf = (f"[0:v]setpts=PTS/{speed:.4f},scale=1080:-2,crop=1080:1920,fps=30,trim=duration={seg:.3f},setpts=PTS-STARTPTS[v];"
          f"[v][1:v]overlay=0:0[vo]")
    af = f"[2:a]aresample=44100,apad,atrim=duration={seg:.3f},asetpts=PTS-STARTPTS[a]"
    run(['ffmpeg', '-y', '-i', clip, '-loop', '1', '-i', ov, '-i', aud, '-filter_complex', vf + ';' + af,
         '-map', '[vo]', '-map', '[a]', '-t', f'{seg:.3f}', '-c:v', 'libx264', '-preset', 'medium', '-crf', '20',
         '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '160k', '-ar', '44100', '-ac', '2', out])
    parts.append(out)
ec = os.path.join(TMP, 'end.png'); endcard(t, cfg['pack'], ec)
eo = os.path.join(TMP, 'pend.mp4')
run(['ffmpeg', '-y', '-loop', '1', '-i', ec, '-f', 'lavfi', '-i', 'anullsrc=r=44100:cl=stereo', '-t', '3',
     '-vf', 'fps=30,format=yuv420p', '-c:v', 'libx264', '-crf', '20', '-c:a', 'aac', '-b:a', '160k', eo])
parts.append(eo)
lst = os.path.join(TMP, 'list.txt'); open(lst, 'w').write(''.join(f"file '{p}'\n" for p in parts))
o916 = os.path.join(OUT, f'velluto-{PROD}-V4-pendler-{LANG}-9x16.mp4')
run(['ffmpeg', '-y', '-f', 'concat', '-safe', '0', '-i', lst, '-c:v', 'libx264', '-crf', '20', '-preset', 'medium',
     '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '160k', '-movflags', '+faststart', o916])
o45 = os.path.join(OUT, f'velluto-{PROD}-V4-pendler-{LANG}-4x5.mp4')
run(['ffmpeg', '-y', '-i', o916, '-vf', 'crop=1080:1350:0:250', '-c:v', 'libx264', '-crf', '20', '-c:a', 'copy',
     '-movflags', '+faststart', o45])
print(json.dumps({'out': [o916, o45], 'dur': round(dur(o916), 1)}))
