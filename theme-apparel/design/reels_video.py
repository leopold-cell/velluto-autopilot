"""Reels mit Higgsfield-Clips (echte Bewegung) + Text-Overlays + Preis-Endcard.
Aufruf: REEL_SRC=<bildordner> python3 reels_video.py <clipordner> <ausgabeordner>
Clips: pullon.mp4 (Socke anziehen), ride.mp4 (Fahrt von hinten), glow.mp4 (Waerme), show.mp4 (UGC zeigt Socken), leg.mp4 (Bein mit Schuh)."""
import os, sys, subprocess
import numpy as np
from PIL import Image
sys.argv_backup = sys.argv
import reels_socks as R

CLIPS, OUT = sys.argv[1], sys.argv[2]
os.makedirs(OUT, exist_ok=True)
W, H, FPS = R.W, R.H, 30

def frames(clip, start, dur):
    cmd = ['ffmpeg', '-loglevel', 'error', '-ss', str(start), '-t', str(dur), '-i', os.path.join(CLIPS, clip),
           '-vf', f'fps={FPS},scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H}', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-']
    raw = subprocess.run(cmd, capture_output=True).stdout
    n = len(raw) // (W * H * 3)
    return [Image.frombytes('RGB', (W, H), raw[i * W * H * 3:(i + 1) * W * H * 3]) for i in range(n)]

def vscene(clip, start, dur, lines, top=True, col=R.WHITE, gcol=(0, 0, 0), gstr=170, y=190):
    fr = frames(clip, start, dur)
    def draw(t, sec):
        i = min(int(t * len(fr)), len(fr) - 1)
        f = fr[i].copy()
        f = R.grad(f, top=top, strength=gstr, col=gcol)
        return R.text_block(f, lines, sec, y=y if top else H - 260, col=col, anchor_bottom=not top)
    return dict(dur=dur, draw=draw)

def still_from(clip, at, name):
    f = frames(clip, at, 0.1)[0]; p = os.path.join(R.SRC, name); f.save(p); return name

H1, H2, SUB, TAG, NUM = R.H1, R.H2, R.SUB, R.TAG, R.NUM
INK, RED = R.INK, R.RED
LIGHT = dict(col=INK, gcol=(255, 253, 251), gstr=230, y=170)

end_bg_a = still_from('ride.mp4', 4.0, '_end_ride.png')
end_bg_b = still_from('leg.mp4', 4.5, '_end_leg.png')

A = [
    vscene('pullon.mp4', 0.0, 2.0, [('Kalte Füße', H1, None, 'text'), ('vor der Wintertour?', SUB, None, 'text')]),
    vscene('ride.mp4', 0.3, 3.4, [('Nicht mit', H1, None, 'text'), ('diesen Socken.', H1, None, 'text'), ('VELLUTO THERMO SOCKEN', TAG, None, 'tag')]),
    vscene('glow.mp4', 1.6, 3.0, [('12 % WOLLE', TAG, None, 'tag'), ('Thermo-Mix für', H2, None, 'text'), ('Herbst & Winter', H2, None, 'text')], top=False),
    vscene('leg.mp4', 1.0, 2.6, [('Crew-Länge,', H2, None, 'text'), ('Rippbund, Logo hinten', SUB, None, 'text')], top=False),
    R.endcard(end_bg_a, 3.0, dark_mode=True),
]
B = [
    vscene('show.mp4', 0.0, 2.6, [('5 Details', H1, INK, 'text'), ('der Velluto', H2, INK, 'text'), ('Thermo Socken', H2, RED, 'text')], **LIGHT),
    vscene('show.mp4', 2.6, 2.4, [('01', NUM, RED, 'text'), ('Rippbund', H2, INK, 'text'), ('dehnbar, sitzt am Bein', SUB, INK, 'text')], **LIGHT),
    vscene('ride.mp4', 0.0, 2.3, [('02', NUM, RED, 'text'), ('Crew-Länge', H2, R.WHITE, 'text'), ('reicht über den Knöchel', SUB, R.WHITE, 'text')], y=170),
    vscene('leg.mp4', 0.2, 2.2, [('03', NUM, RED, 'text'), ('Ferse & Spitze', H2, INK, 'text'), ('verstärkt gestrickt', SUB, INK, 'text')], **LIGHT),
    vscene('leg.mp4', 2.6, 2.2, [('04', NUM, RED, 'text'), ('Logo hinten', H2, INK, 'text'), ('grau auf Schwarz', SUB, INK, 'text')], **LIGHT),
    vscene('glow.mp4', 1.8, 2.6, [('05', NUM, RED, 'text'), ('Mit Wollanteil', H2, INK, 'text'), ('76 % Polyacryl · 12 % Wolle', SUB, INK, 'text')], **LIGHT),
    R.endcard(end_bg_b, 3.0, dark_mode=False),
]
R.OUT = OUT
R.render('velluto-thermo-socken-reel-A-kalte-fuesse-demo.mp4', A)
R.render('velluto-thermo-socken-reel-B-5-details-demo.mp4', B)
