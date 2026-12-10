"""Kurze Produktvideos ohne Stimme (12–13 s): fotorealistische Clips + langsame Kamerafahrt auf Standbildern,
je Szene eine kurze Textzeile, Musik, Endkarte mit Preis. 1080x1920 (9:16) + 1080x1350 (4:5).
Aufruf: python3 pv_assemble.py <arbeitsordner> <ausgabeordner> <gloves|balaclava> <de|en>
Arbeitsordner: clips/*.mp4, stills/*, music.mp3, Packshots (g11.png, velluto-balaclava-black.jpg).
"""
import os, sys, subprocess, json
from PIL import Image, ImageDraw, ImageFont, ImageOps, ImageFilter

HERE = os.path.dirname(os.path.abspath(__file__))
LOGO = os.path.join(HERE, '..', 'theme-apparel', 'design', 'logo_black.png')
WD, OUT, PROD, LANG = sys.argv[1:5]
os.makedirs(OUT, exist_ok=True)
TMP = os.path.join(WD, f'tmp_{PROD}_{LANG}'); os.makedirs(TMP, exist_ok=True)
F = '/usr/share/fonts/opentype/inter/'
def f(n, s): return ImageFont.truetype(F + n + '.otf', s)
W, H = 1080, 1920; RED = (240, 24, 24); WHITE = (255, 255, 255); BG = (14, 15, 19)

# (Art, Quelle, Start im Clip, Dauer, Text-Schlüssel)
SHOTS = {
 'gloves': [('clip', 'clips/pg1.mp4', 0.6, 2.6, 0), ('still', 'stills/g4.png', 0, 2.2, 1),
            ('clip', 'clips/pg2.mp4', 0.8, 2.2, 2), ('clip', 'clips/pg3.mp4', 0.6, 2.6, 3)],
 'balaclava': [('clip', 'clips/pb1.mp4', 0.6, 2.6, 0), ('still', 'stills/velluto-balaclava-hl-fleece.jpg', 0, 2.2, 1),
               ('clip', 'clips/pb2.mp4', 0.6, 2.4, 2), ('still', 'stills/velluto-balaclava-stradapro-pair.jpg', 0, 2.4, 3)],
}
TXT = {
 'gloves': {'pack': 'g11.png',
  'de': (['Kalte Finger\nauf dem Rad?', 'Innen Fleece.', 'Grip am Lenker.', 'Touchscreen an\nDaumen & Zeigefinger.'],
         'Thermo-Radhandschuhe', '1 Paar 39,90 €  ·  2 Paar 49,90 €'),
  'en': (['Cold fingers\non the bike?', 'Fleece inside.', 'Grip on the bars.', 'Touchscreen on\nthumb & index finger.'],
         'Thermal cycling gloves', '1 pair €39.90  ·  2 pairs €49.90')},
 'balaclava': {'pack': 'velluto-balaclava-black.jpg',
  'de': (['Kalter Wind\nim Gesicht?', 'Innen Fleece.', 'Passt unter\nden Helm.', 'Platz für\ndeine Radbrille.'],
         'Fleece-Sturmhaube', '1 Stück 19,90 €  ·  2 Stück 34,90 €'),
  'en': (['Cold wind\nin your face?', 'Fleece inside.', 'Fits under\nyour helmet.', 'Room for your\ncycling glasses.'],
         'Fleece balaclava', '1 piece €19.90  ·  2 pieces €34.90')},
}
END_D = 2.6

def run(cmd): subprocess.run(cmd, check=True, stdout=subprocess.DEVNULL, stderr=subprocess.PIPE)
def dur(p): return float(subprocess.check_output(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', p]).decode().strip())
def logo(img, x, y, h, col=WHITE):
    L = ImageOps.invert(Image.open(LOGO).convert('L'))
    L = L.crop(L.point(lambda p: 255 if p > 60 else 0).getbbox())
    L = L.resize((int(L.width * h / L.height), h), Image.LANCZOS)
    img.paste(Image.new('RGB', L.size, col), (x - L.width // 2, y), L)

def text_png(text, path):
    """Große weiße Zeile oben (Safe Zone für 9:16 und 4:5), weicher Schatten, kleines Logo."""
    im = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    sh = Image.new('RGBA', (W, H), (0, 0, 0, 0)); ds = ImageDraw.Draw(sh); d = ImageDraw.Draw(im)
    fnt = f('Inter-ExtraBold', 84); y = 380
    ds.multiline_text((W // 2 + 2, y + 4), text, font=fnt, fill=(0, 0, 0, 170), anchor='ma', align='center', spacing=10)
    sh = sh.filter(ImageFilter.GaussianBlur(10)); im = Image.alpha_composite(im, sh); d = ImageDraw.Draw(im)
    d.multiline_text((W // 2, y), text, font=fnt, fill=WHITE, anchor='ma', align='center', spacing=10)
    lg = Image.new('RGB', (W, H), (0, 0, 0)); logo(lg, W // 2, 290, 40)
    mask = lg.convert('L'); im.paste(Image.new('RGBA', (W, H), (255, 255, 255, 230)), (0, 0), mask)
    im.save(path)

def endcard(title, price, pack, path):
    im = Image.new('RGB', (W, H), BG); d = ImageDraw.Draw(im)
    logo(im, W // 2, 300, 56)
    p = Image.open(os.path.join(WD, pack)).convert('RGB'); p.thumbnail((600, 600))
    g = p.convert('L'); thr = 238 if g.getpixel((2, 2)) >= 250 else 150
    mask = g.point(lambda v: 0 if v > thr else 255)
    if thr == 150: mask = mask.filter(ImageFilter.MinFilter(5)).filter(ImageFilter.MaxFilter(5))
    im.paste(Image.new('RGB', (660, 660), (245, 243, 240)), ((W - 660) // 2, 400))
    im.paste(p, ((W - p.width) // 2, 400 + (660 - p.height) // 2), mask)
    d.text((W // 2, 1110), title, font=f('Inter-ExtraBold', 66), fill=WHITE, anchor='ma')
    d.text((W // 2, 1205), price, font=f('Inter-Bold', 44), fill=WHITE, anchor='ma')
    d.rounded_rectangle((W / 2 - 250, 1300, W / 2 + 250, 1396), radius=48, fill=RED)
    d.text((W // 2, 1348), 'velluto-shop.com', font=f('Inter-Bold', 40), fill=WHITE, anchor='mm')
    im.save(path)

def still_video(src, d, out, zoom_in=True):
    im = Image.open(os.path.join(WD, src)).convert('RGB')
    r = max(2 * W / im.width, 2 * H / im.height)
    im = im.resize((int(im.width * r), int(im.height * r)), Image.LANCZOS)
    x = (im.width - 2 * W) // 2; y = (im.height - 2 * H) // 2
    big = os.path.join(TMP, os.path.basename(src) + '.png'); im.crop((x, y, x + 2 * W, y + 2 * H)).save(big)
    n = int(d * 30)
    z = f"'min(1+0.10*on/{n},1.10)'" if zoom_in else f"'max(1.10-0.10*on/{n},1.0)'"
    run(['ffmpeg', '-y', '-loop', '1', '-i', big, '-vf',
         f"zoompan=z={z}:x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d={n}:s={W}x{H}:fps=30,format=yuv420p",
         '-frames:v', str(n), '-c:v', 'libx264', '-crf', '18', out])

texts, title, price = TXT[PROD][LANG]
parts = []
for i, (kind, src, st, d, ti) in enumerate(SHOTS[PROD]):
    base = os.path.join(TMP, f'b{i}.mp4')
    if kind == 'clip':
        run(['ffmpeg', '-y', '-ss', str(st), '-i', os.path.join(WD, src), '-t', str(d), '-vf',
             f'scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H},fps=30,format=yuv420p', '-an', '-c:v', 'libx264', '-crf', '18', base])
    else:
        still_video(src, d, base, zoom_in=(i % 2 == 1))
    ov = os.path.join(TMP, f't{i}.png'); text_png(texts[ti], ov)
    out = os.path.join(TMP, f'p{i}.mp4')
    run(['ffmpeg', '-y', '-i', base, '-loop', '1', '-i', ov, '-filter_complex', '[0:v][1:v]overlay=0:0:shortest=1,format=yuv420p',
         '-t', str(d), '-an', '-c:v', 'libx264', '-crf', '18', out])
    parts.append(out)
ec = os.path.join(TMP, 'end.png'); endcard(title, price, TXT[PROD]['pack'], ec)
eo = os.path.join(TMP, 'pend.mp4'); still_video(os.path.relpath(ec, WD), END_D, eo, zoom_in=False)
parts.append(eo)
lst = os.path.join(TMP, 'list.txt'); open(lst, 'w').write(''.join(f"file '{p}'\n" for p in parts))
silent = os.path.join(TMP, 'silent.mp4')
run(['ffmpeg', '-y', '-f', 'concat', '-safe', '0', '-i', lst, '-c', 'copy', silent])
T = dur(silent)
o916 = os.path.join(OUT, f'velluto-{PROD}-produktvideo-{LANG}-9x16.mp4')
run(['ffmpeg', '-y', '-i', silent, '-i', os.path.join(WD, 'music.mp3'), '-filter_complex',
     f'[1:a]atrim=0:{T:.2f},afade=t=in:d=0.15,afade=t=out:st={T - 0.9:.2f}:d=0.9,volume=0.9[a]',
     '-map', '0:v', '-map', '[a]', '-c:v', 'libx264', '-crf', '19', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '160k',
     '-movflags', '+faststart', '-shortest', o916])
o45 = os.path.join(OUT, f'velluto-{PROD}-produktvideo-{LANG}-4x5.mp4')
run(['ffmpeg', '-y', '-i', o916, '-vf', 'crop=1080:1350:0:200', '-c:v', 'libx264', '-crf', '19', '-c:a', 'copy', '-movflags', '+faststart', o45])
print(json.dumps({'out': [o916, o45], 'dur': round(dur(o916), 1)}))
