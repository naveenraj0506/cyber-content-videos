"""The sound of your key can help copy it: hybrid cartoon + diagram Short for 0xLore.

Usage: python3 render.py <dir with kokoro model files> <output.mp4> <cover.jpg>
Set PREVIEW=<dir> to write one still per overlay instead of the video.

Format: 1080x1920 (9:16), 30 fps, H.264 yuv420p, AAC 48 kHz, loudness -14 LUFS.
Safe zone for Shorts/Reels UI: all text and diagrams stay inside
x 40-1040, y 250-1540. The watermark is at top centre, outside the corner icons.

Built-in QA (the render aborts on failure): text out of the safe zone,
overlay gaps or flicker, empty diagram screens, hook later than 1.5 s,
end tail over 1.8 s. Loudness is normalised and verified after encoding.

Mechanism summary (all scenes must match it), from Ramesh et al. (National University of
Singapore, Oklahoma, Texas at San Antonio), "Acoustics to the Rescue" (USENIX Security 2021):
in a pin tumbler lock, spring-loaded pins drop off the ridges of the key as it slides in, and
each drop clicks. The timing of the clicks depends on where the ridges are, so on the depths of
the cuts (the keycode, five digits). Sound alone ruled out about 75% of candidate keys on
average. Adding what a blurry video of the key shows cut the list to about 60 on average, and
under ten for 6 of 75 keys. Talking and barking barely mattered; other keys on the ring did.
"""
import sys, os, re, math, random, subprocess, json
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import soundfile as sf
import pyloudnorm as pyln
from multiprocessing import Pool

WORK, OUT, COVER = sys.argv[1], sys.argv[2], sys.argv[3]
W, H, FPS, SR, SS = 1080, 1920, 30, 24000, 2
SAFE = (40, 250, 1040, 1540)          # x0, y0, x1, y1 for text/diagrams
CAP_Y, CAP_MAXW = 1405, 960
INK = (22, 20, 38); YEL = (255, 210, 40); WHITE = (245, 247, 252); RED = (255, 90, 90)
GREEN = (90, 225, 130); DIM = (160, 172, 205); PANEL = (14, 24, 52); NAVY = (8, 15, 36); GRID = (22, 36, 70)
F = "/usr/share/fonts/opentype/inter/"; DJ = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
MONOF = "/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf"
def font(n, s): return ImageFont.truetype(F + n, s)
XB = "Inter-ExtraBold.otf" if os.path.exists(F + "Inter-ExtraBold.otf") else "Inter-Bold.otf"
LBL = font("Inter-Bold.otf", 60); LBL_S = font("Inter-SemiBold.otf", 46); TITLE = font(XB, 92); BIGN = font(XB, 170)
QA = []   # list of failure strings

# ------------------------------------------------------------------ script
LINES = [
 ("mina", "C", "The sound of your *key*... could help a stranger copy it."),
 ("rio", "C", "My key makes a sound?"),
 ("mina", "D", "Listen. Click, click, click. Inside the lock are tiny metal *pins*. The bumps on your key push them up. Then they drop. Click."),
 ("mina", "D", "It's like a music box. Put the bumps in different places, and you get a different *tune*."),
 ("mina", "D", "And the cuts in your key are really just a number. On many keys, five digits, called the *keycode*. Know the number, and you can make the key."),
 ("rio", "C", "So the clicks give away the number?"),
 ("mina", "D", "Partly. That's a side channel, a secret that leaks out by accident. A team led from Singapore recorded over three thousand key insertions. On average, the sound alone ruled out three in *four* possible keys."),
 ("rio", "C", "That still leaves thousands!"),
 ("mina", "D", "Right. So here's the twist. They added what a blurry *video* shows of the key in your hand. Together, that cut the list to about sixty. And for six of their keys, to under *ten*."),
 ("rio", "C", "So I have to sing at my own door?"),
 ("mina", "D", "Nope. Talking didn't hide it. Neither did a barking dog. You know what made it much harder? The *jingle* of other keys."),
 ("mina", "D", "This was a lab test. We know of no real burglary done this way. But back in 2008, another team had already worked out keys from *pictures* alone."),
 ("mina", "C", "So keep your keys on a bunch... and out of your *photos*."),
 ("rio", "C", "Follow *0xLore* for more hidden gems."),
]
VOICE = {"rio": "am_michael", "mina": "af_heart"}
SAY = {'0xLore': 'oh-ex Lore', '2008': 'two thousand eight', 'keycode': 'key code'}
def tts_text(s):
    s = s.replace("*", "").replace("...", ",")
    for k, v in sorted(SAY.items(), key=lambda kv: -len(kv[0])):
        s = re.sub(r"(?<![\w-])" + re.escape(k) + r"(?![\w-])", v, s)
    return s
def clean(w): return re.sub(r"[^\w-]", "", w.replace("*", "")).lower()

from kokoro_onnx import Kokoro
kok = Kokoro(os.path.join(WORK, "kokoro-v1.0.onnx"), os.path.join(WORK, "voices-v1.0.bin"))
def trim(x, thr=0.01):
    i = np.where(np.abs(x) > thr)[0]; return x[max(i[0] - 240, 0): i[-1] + 480]

voice, words, turns = [np.zeros(int(SR * 0.15))], [], []
t = 0.15
for li, (spk, mode, text) in enumerate(LINES):
    start = t
    for ph in [p for p in re.split(r"(?<=[.?!])\s+", text) if p.strip()]:
        speed = 1.1 if len(ph.split()) <= 4 else 1.18
        s, _ = kok.create(tts_text(ph), voice=VOICE[spk], speed=speed, lang="en-us")
        s = trim(np.asarray(s, np.float32)); dur = len(s) / SR
        toks = ph.split(); wts = [len(clean(w)) + 2 + (6 if w.endswith("...") else 4 if re.search(r"[.?!,]$", w) else 0) for w in toks]
        acc = t
        for w, wt in zip(toks, wts):
            d = dur * wt / sum(wts)
            words.append(dict(text=w.replace("*", "").replace("...", ""), key=w.startswith("*"), start=acc, end=acc + d,
                              c=clean(w), spk=spk, line=li, pause=w.endswith("..."))); acc += d
        turns.append((spk, t, t + dur, s)); voice.append(s); t += dur
        g = 0.3 if ph.rstrip().endswith("?") else 0.13; voice.append(np.zeros(int(SR * g))); t += g
    g = 0.18; voice.append(np.zeros(int(SR * g))); t += g
    LINES[li] = (spk, mode, text, start, t)
VOICE_END = turns[-1][2]
TOTAL = VOICE_END + 1.4
voice = np.concatenate(voice); NF = int(TOTAL * FPS); print("duration", round(TOTAL, 2))

def W_(li, prefix, nth=1):
    k = 0
    for w in words:
        if w["line"] == li and w["c"].startswith(prefix):
            k += 1
            if k == nth: return w["start"]
    raise SystemExit(f"no word {prefix!r} in line {li}")
def LS(li): return LINES[li][3]
def LE(li): return LINES[li][4]

mouth = {"rio": np.zeros(NF), "mina": np.zeros(NF)}
hop = SR // FPS
for spk, a, b, s in turns:
    for k in range(int((b - a) * FPS)):
        seg = s[k * hop:(k + 1) * hop]
        if len(seg) and int(a * FPS) + k < NF: mouth[spk][int(a * FPS) + k] = min(1, np.sqrt(np.mean(seg ** 2)) * 9)
for m in mouth.values(): m[:] = np.convolve(m, [0.25, 0.5, 0.25], "same")
def speaking(spk, t): return any(s == spk and a <= t < b for s, a, b, _ in turns)
def line_at(t):
    for li, L in enumerate(LINES):
        if t < L[4]: return li
    return len(LINES) - 1

# ------------------------------------------------------------------ audio
n = int(TOTAL * SR); tt = np.arange(n) / SR
chords = [[110, 164.81, 196], [87.31, 130.81, 174.61], [98, 146.83, 196], [82.41, 123.47, 164.81]]
pad = np.zeros(n)
for k in range(int(TOTAL / 4) + 1):
    a = k * 4; m = (tt >= a) & (tt < a + 4.6); x = tt[m] - a
    env = np.clip(np.minimum(x / 0.6, (4.6 - x) / 0.6), 0, 1)
    for f in chords[k % 4]: pad[m] += env * (np.sin(2 * np.pi * f * tt[m]) + 0.4 * np.sin(2 * np.pi * f * 1.004 * tt[m]))
pulse = np.zeros(n); beat = 60 / 100; L = int(0.25 * SR)
for k in range(int(TOTAL / beat)):
    i = int(k * beat * SR); seg = np.sin(2 * np.pi * 55 * np.arange(L) / SR) * np.exp(-np.arange(L) / SR * 14)
    pulse[i:i + L] += seg[:max(0, min(L, n - i))]
sfx = np.zeros(n)
def add(sig, at):
    i = int(at * SR); L_ = min(len(sig), n - i)
    if L_ > 0 and i >= 0: sfx[i:i + L_] += sig[:L_]
x = np.arange(int(1.3 * SR)) / SR
BOOM = np.sin(2 * np.pi * np.cumsum(70 * np.exp(-x * 2.5) + 35) / SR) * np.exp(-x * 3) * 0.6
x2 = np.arange(int(0.12 * SR)) / SR; BLIP = np.sin(2 * np.pi * 880 * x2) * np.exp(-x2 * 30) * 0.12
x3 = np.arange(int(0.4 * SR)) / SR
WHOOSH = np.convolve(np.random.default_rng(2).standard_normal(len(x3)), np.ones(40) / 40, "same") * np.sin(np.pi * x3 / x3[-1]) * 0.3
BOOMS = [W_(0, "key"), W_(8, "video"), W_(8, "ten")]
_x = np.arange(int(0.05 * SR)) / SR      # lock clicks, generated in code
CLICK = np.random.default_rng(5).standard_normal(len(_x)) * np.exp(-_x * 160) * 0.25 + np.sin(2 * np.pi * 3100 * _x) * np.exp(-_x * 120) * 0.18
for k in range(1, 5): add(CLICK, W_(2, "click", k) - 0.03)
for b in BOOMS: add(BOOM, b)
prev = "C"
for L_ in LINES:
    if L_[1] != prev: add(WHOOSH, L_[3] - 0.2)
    prev = L_[1]
BLIPS = []

# ------------------------------------------------------------------ backdrop
def backdrop():
    px = np.zeros((H, W, 3), np.float32); top, bot = np.array([16, 14, 48]), np.array([88, 52, 120])
    for y in range(H): px[y] = top + (bot - top) * min(1, y / 1250)
    im = Image.fromarray(px.astype(np.uint8)); d = ImageDraw.Draw(im); r = random.Random(7)
    for _ in range(140): x_, y_ = r.randrange(W), r.randrange(0, 700); d.ellipse((x_, y_, x_ + 3, y_ + 3), fill=(230, 230, 255))
    g = Image.new("RGBA", (W, H), (0, 0, 0, 0)); ImageDraw.Draw(g).ellipse((70, 40, 230, 200), fill=(255, 244, 200, 255))
    g = g.filter(ImageFilter.GaussianBlur(40)); im.paste(g, (0, 0), g); d.ellipse((80, 50, 220, 190), fill=(255, 246, 215))
    for layer, (col, lo, hi, win) in enumerate([((44, 36, 92), 560, 840, (120, 100, 160)), ((30, 26, 64), 680, 1000, (255, 196, 110))]):
        x_ = -20
        while x_ < W:
            bw = r.randrange(90, 190); ty = r.randrange(lo, hi - 120); glass = layer == 1 and r.random() < 0.25
            d.rectangle((x_, ty, x_ + bw, 1330), fill=(26, 58, 92) if glass else col, outline=INK, width=4)
            if glass:
                for gx in range(x_ + 14, x_ + bw - 6, 22): d.line([(gx, ty + 10), (gx, 1330)], fill=(60, 110, 150), width=3)
            else:
                for wy in range(ty + 24, 1300, 46):
                    for wx in range(x_ + 16, x_ + bw - 24, 34):
                        if r.random() < 0.55: d.rectangle((wx, wy, wx + 16, wy + 22), fill=win)
            if r.random() < 0.3: d.line([(x_ + bw // 2, ty), (x_ + bw // 2, ty - 60)], fill=INK, width=5)
            x_ += bw + r.randrange(-10, 14)
    d.polygon([(0, 1420), (W, 1420), (W, H), (0, H)], fill=(52, 54, 72))
    for y in range(1450, H, 60): d.line([(0, y), (W, y)], fill=(60, 62, 82), width=2)
    d.rectangle((0, 1250, W, 1420), fill=(140, 70, 60), outline=INK, width=5)
    for row, y in enumerate(range(1262, 1410, 34)):
        d.line([(0, y + 30), (W, y + 30)], fill=(110, 52, 48), width=3)
        for bx in range(-40 + (row % 2) * 45, W, 90): d.line([(bx, y), (bx, y + 30)], fill=(110, 52, 48), width=3)
    d.rectangle((0, 1238, W, 1262), fill=(170, 160, 160), outline=INK, width=4)
    for px_, s in ((70, 1.0), (1010, 1.1), (560, 0.7)):
        d.polygon([(px_ - 40 * s, 1250), (px_ + 40 * s, 1250), (px_ + 30 * s, 1180), (px_ - 30 * s, 1180)], fill=(150, 90, 60), outline=INK)
        for a in range(-60, 61, 30):
            ex = px_ + math.sin(math.radians(a)) * 90 * s; ey = 1180 - math.cos(math.radians(a)) * 110 * s
            d.ellipse((ex - 26 * s, ey - 14 * s, ex + 26 * s, ey + 14 * s), fill=(60, 140, 80), outline=INK, width=3)
    lights = Image.new("RGBA", (W, H), (0, 0, 0, 0)); ld = ImageDraw.Draw(lights)
    pts = [(x_, 1205 + 40 * math.sin(math.pi * (x_ % 360) / 360)) for x_ in range(0, W + 1, 8)]
    d.line(pts, fill=INK, width=3)
    for x_, y_ in pts[::5]: ld.ellipse((x_ - 9, y_ - 4, x_ + 9, y_ + 14), fill=(255, 220, 140, 255))
    gl = lights.filter(ImageFilter.GaussianBlur(10)); im.paste(gl, (0, 0), gl); im.paste(lights, (0, 0), lights)
    return im.convert("RGBA")
BG = backdrop()
BG_DIM = Image.alpha_composite(BG, Image.new("RGBA", (W, H), (6, 8, 24, 150)))

# ------------------------------------------------------------------ characters
STYLE = {
 "rio":  dict(x=300, face=1,  skin=(196, 140, 100), hair=(30, 24, 30), top=(255, 190, 40), pants=(56, 90, 150), hairstyle="spiky"),
 "mina": dict(x=790, face=-1, skin=(222, 172, 140), hair=(70, 50, 50), top=(40, 160, 150), pants=(150, 150, 160), hairstyle="bun"),
}
FEET = 1640
SURPRISE = [(LS(1), LE(1) + 0.3), (LS(7), LE(7) + 0.3)]
SHRUG = [(LS(5), LE(5) + 0.3), (LS(9), LE(9) + 0.3)]
SMIRK = [(LS(0), LE(0)), (LS(12), LE(12))]       # Mina's knowing look
def draw_char(d, name, t, fi):
    st = STYLE[name]; S = SS; f = st["face"]; x0 = st["x"]
    talk = speaking(name, t); m = mouth[name][min(fi, NF - 1)]
    fy = FEET + math.sin(t * 2.2 + x0) * 4
    def P(x, y): return (x * S, y * S)
    def circ(c, r): return (c[0] * S - r * S, c[1] * S - r * S, c[0] * S + r * S, c[1] * S + r * S)
    def line(a, b, w, col):
        d.line([P(*a), P(*b)], fill=INK, width=int((w + 10) * S)); d.ellipse(circ(b, (w + 10) / 2), fill=INK)
        d.line([P(*a), P(*b)], fill=col, width=int(w * S)); d.ellipse(circ(b, w / 2), fill=col)
    def ell(c, rx, ry, col, ow=5): d.ellipse(P(c[0] - rx, c[1] - ry) + P(c[0] + rx, c[1] + ry), fill=col, outline=INK, width=int(ow * S))
    surprise = name == "rio" and any(a <= t < b for a, b in SURPRISE)
    shrug = name == "rio" and any(a <= t < b for a, b in SHRUG)
    smirk = name == "mina" and any(a <= t < b for a, b in SMIRK)
    for dx in (-30, 30):
        d.rounded_rectangle(P(x0 + dx - 22, fy - 250) + P(x0 + dx + 22, fy - 20), 14 * S, fill=st["pants"], outline=INK, width=5 * S)
        ell((x0 + dx + 10 * f, fy - 14), 36, 18, (240, 240, 240))
    sh_y = fy - 440
    g = 0.55 + 0.35 * math.sin(t * 5.0) if talk else 0.0
    if shrug:
        line((x0 - 70 * f, sh_y), (x0 - 170 * f, fy - 470), 34, st["top"]); ell((x0 - 170 * f, fy - 470), 20, 20, st["skin"], 4)
    else:
        line((x0 - 70 * f, sh_y), (x0 - 95 * f, fy - 255), 34, st["top"])
    d.rounded_rectangle(P(x0 - 92, fy - 460) + P(x0 + 92, fy - 230), 46 * S, fill=st["top"], outline=INK, width=5 * S)
    d.arc(P(x0 - 45, fy - 330) + P(x0 + 45, fy - 270), 0, 180, fill=INK, width=4 * S)
    if shrug: hx, hy = x0 + 170 * f, fy - 470
    else: hx, hy = x0 + f * (95 + 70 * g), fy - 255 - 220 * g
    line((x0 + 70 * f, sh_y), (hx, hy), 34, st["top"]); ell((hx, hy), 20, 20, st["skin"], 4)
    lean = 14 * f if talk else (-10 * f if surprise else 0)
    cx = x0 + lean; cy = fy - 575 + (math.sin(t * 9) * 4 if talk else 0)
    if st["hairstyle"] == "bun": ell((cx - 8 * f, cy - 120), 44, 40, st["hair"])
    ell((cx - 96 * f, cy + 10), 18, 24, st["skin"]); ell((cx, cy), 112, 118, st["skin"], 6)
    if st["hairstyle"] == "spiky":
        pts = [P(cx - 118, cy - 10)]
        for i in range(9):
            a = math.pi + i * math.pi / 8; r_ = 150 if i % 2 else 112
            pts.append(P(cx + r_ * math.cos(a), cy - 25 + r_ * math.sin(a)))
        pts += [P(cx + 118, cy - 10), P(cx + 60, cy - 60), P(cx - 60, cy - 60)]
        d.polygon(pts, fill=st["hair"], outline=INK, width=5 * S)
    else:
        d.chord(P(cx - 116, cy - 122) + P(cx + 116, cy + 60), 180, 360, fill=st["hair"], outline=INK, width=5 * S)
        d.polygon([P(cx + 100 * f, cy - 40), P(cx + 118 * f, cy + 70), P(cx + 84 * f, cy + 40)], fill=st["hair"], outline=INK)
    blink = (t + x0 / 300) % 3.7 < 0.12
    other = STYLE["mina" if name == "rio" else "rio"]["x"]
    look = 7 * (1 if other > x0 else -1)
    for ex in (-40, 40):
        e = (cx + ex + 10 * f, cy + 6)
        if blink: d.line([P(e[0] - 16, e[1]), P(e[0] + 16, e[1])], fill=INK, width=5 * S)
        else:
            ell(e, 18, 27 if surprise else 22, WHITE, 4); ell((e[0] + look, e[1] + 2), 9, 10, INK, 0)
        # friendly arched brows; surprise = high; smirk = one brow raised
        lift = 46 if surprise else 36
        if smirk and ex * f > 0: lift += 12
        if talk and math.sin(t * 3) > 0.6: lift += 4
        by = e[1] - lift
        d.arc(P(e[0] - 20, by - 8) + P(e[0] + 20, by + 14), 200, 340, fill=INK, width=6 * S)
    mc = (cx + 18 * f, cy + 62)
    if m > 0.12:
        oh = 6 + 30 * m
        d.ellipse(P(mc[0] - 24, mc[1] - oh / 2) + P(mc[0] + 24, mc[1] + oh / 2), fill=(120, 30, 40), outline=INK, width=4 * S)
        if oh > 16: d.chord(P(mc[0] - 14, mc[1]) + P(mc[0] + 14, mc[1] + oh / 2), 180, 360, fill=(230, 100, 110))
    elif surprise: ell(mc, 13, 16, (120, 30, 40), 4)
    elif smirk: d.arc(P(mc[0] - 22, mc[1] - 20) + P(mc[0] + 26, mc[1] + 6), 10, 120, fill=INK, width=5 * S)
    else: d.arc(P(mc[0] - 22, mc[1] - 16) + P(mc[0] + 22, mc[1] + 10), 20, 160, fill=INK, width=5 * S)

def chars_layer(t, fi, scale, feet_y):
    lay = Image.new("RGBA", (W * SS, H * SS), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    for name in ("rio", "mina"): draw_char(d, name, t, fi)
    bb = lay.getbbox(); crop = lay.crop(bb); k = scale / SS
    small = crop.resize((max(1, int(crop.width * k)), max(1, int(crop.height * k))), Image.LANCZOS)
    return small, (int(540 + (bb[0] / SS - 540) * scale), int(feet_y + (bb[1] / SS - FEET) * scale))

# ------------------------------------------------------------------ overlay helpers
SYMS = "✔✘→◆≠✉"
def ctext(d, xy, s, f, fill):
    if not any(c in SYMS for c in s): d.text(xy, s, font=f, fill=fill, anchor="mm"); return
    fb = ImageFont.truetype(DJ, f.size); parts = [(c, fb if c in SYMS else f) for c in s]
    x_ = xy[0] - sum(d.textlength(c, font=q) for c, q in parts) / 2
    for c, q in parts: d.text((x_, xy[1]), c, font=q, fill=fill, anchor="lm"); x_ += d.textlength(c, font=q)
def box(d, xy, col=YEL, fill=PANEL + (240,), w=6, r=24): d.rounded_rectangle(xy, r, fill=fill, outline=col, width=w)
def arrow(d, a, b, col=YEL, w=8):
    d.line([a, b], fill=col, width=w); ang = math.atan2(b[1] - a[1], b[0] - a[0])
    for s in (2.6, -2.6): d.line([b, (b[0] + 30 * math.cos(ang + s), b[1] + 30 * math.sin(ang + s))], fill=col, width=w)
def keyicon(d, x, y, col, s=1.0):
    d.ellipse((x - 11 * s, y - 11 * s, x + 11 * s, y + 11 * s), outline=col, width=max(2, int(5 * s)))
    d.line([(x + 11 * s, y), (x + 44 * s, y)], fill=col, width=max(2, int(6 * s))); d.line([(x + 36 * s, y), (x + 36 * s, y + 10 * s)], fill=col, width=max(2, int(6 * s)))
def server(d, cx, cy, col=DIM, lit=False, s=1.0):
    box(d, (cx - 150 * s, cy - 130 * s, cx + 150 * s, cy + 130 * s), col)
    for k in range(3):
        d.rounded_rectangle((cx - 110 * s, cy + (-95 + k * 62) * s, cx + 110 * s, cy + (-55 + k * 62) * s), 8, outline=col, width=4)
        d.ellipse((cx + 80 * s, cy + (-84 + k * 62) * s, cx + 96 * s, cy + (-68 + k * 62) * s), fill=GREEN if lit else col)
def door(d, cx, cy, open_, col):
    box(d, (cx - 90, cy - 135, cx + 90, cy + 135), col, fill=(30, 24, 20, 255) if open_ else PANEL + (240,))
    if open_:
        d.polygon([(cx - 90, cy - 135), (cx - 10, cy - 108), (cx - 10, cy + 150), (cx - 90, cy + 135)], fill=(120, 90, 60), outline=INK)
        d.polygon([(cx - 10, cy - 108), (cx + 90, cy - 135), (cx + 90, cy + 135), (cx - 10, cy + 150)], fill=(255, 230, 150, 200))
    else: d.ellipse((cx + 45, cy - 9, cx + 63, cy + 9), fill=col)
def keygrid(d, x0, y0, cols, rows, col, step=64, s=0.75, cross=False):
    for r_ in range(rows):
        for c_ in range(cols):
            x_, y_ = x0 + c_ * step, y0 + r_ * 46; keyicon(d, x_, y_, col, s)
            if cross: d.line([(x_ - 12, y_ - 14), (x_ + 40, y_ + 14)], fill=RED, width=5)

EL = []   # (start, end, layer, pos, content_bbox, name)
def at(start, end, fn, name, blip=True):
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0)); fn(ImageDraw.Draw(lay)); bb = lay.getbbox()
    if bb is None: QA.append(f"empty overlay {name}"); return
    if bb[0] < SAFE[0] or bb[1] < SAFE[1] or bb[2] > SAFE[2] or bb[3] > SAFE[3]:
        QA.append(f"overlay '{name}' outside safe zone: bbox {bb}")
    p = 40; pb = (max(bb[0] - p, 0), max(bb[1] - p, 0), min(bb[2] + p, W), min(bb[3] + p, H)); c = lay.crop(pb)
    g = np.array(c.filter(ImageFilter.GaussianBlur(14))); g[..., 3] = (g[..., 3] * 0.85).astype(np.uint8)
    EL.append((start, end, Image.alpha_composite(Image.fromarray(g), c), pb[:2], bb, name))
    if blip: BLIPS.append(start)
def sign(lines, col=YEL, y=420):
    """C-mode sign: 1-2 lines, auto-sized box."""
    if isinstance(lines, str): lines = [lines]
    def fn(d):
        fonts = [LBL] + [LBL_S] * (len(lines) - 1)
        w_ = max(d.textlength(s, font=f) for s, f in zip(lines, fonts)) + 90
        h_ = 110 + 64 * (len(lines) - 1)
        box(d, (540 - w_ / 2, y - h_ / 2, 540 + w_ / 2, y + h_ / 2), col)
        for i, (s, f) in enumerate(zip(lines, fonts)):
            ctext(d, (540, y - (len(lines) - 1) * 32 + i * 64), s, f, col if i == 0 else DIM)
    return fn

# screen for diagram mode (inside the safe zone)
SX0, SY0, SX1, SY1 = 40, 260, 1040, 1180
def screen_bg():
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle((SX0, SY0, SX1, SY1), 36, fill=NAVY + (245,), outline=(70, 90, 140), width=6)
    for x_ in range(SX0 + 30, SX1, 50): d.line([(x_, SY0 + 6), (x_, SY1 - 6)], fill=GRID + (255,))
    for y_ in range(SY0 + 30, SY1, 50): d.line([(SX0 + 6, y_), (SX1 - 6, y_)], fill=GRID + (255,))
    g = im.filter(ImageFilter.GaussianBlur(20)); out = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    out.alpha_composite(g); out.alpha_composite(im); return out
SCREEN = screen_bg()

# ------------------------------------------------------------------ overlay timeline
MONO = ImageFont.truetype(MONOF, 46)
MONO_L = ImageFont.truetype(MONOF, 64)
MID = font(XB, 72)
SEMI = font("Inter-SemiBold.otf", 40)
def mono(d, cx, y, s, col, hi=(), hicol=RED, f=MONO):
    cw = f.getlength("m"); x_ = cx - cw * len(s) / 2
    for k, ch in enumerate(s):
        d.text((x_ + cw * k + cw / 2, y), ch, font=f, fill=hicol if k in hi else col, anchor="mm")
def ghost(y0, y1, x0=70, x1=1010):
    return lambda d: d.rounded_rectangle((x0, y0, x1, y1), 24, fill=PANEL + (160,), outline=(50, 64, 104), width=4)
def laptop(d, cx, cy, col):
    d.rounded_rectangle((cx - 70, cy - 55, cx + 70, cy + 30), 10, fill=PANEL + (255,), outline=col, width=6)
    d.rounded_rectangle((cx - 95, cy + 30, cx + 95, cy + 48), 6, fill=col)
def lock(d, cx, cy, col, s=1.0):
    d.arc((cx - 22 * s, cy - 46 * s, cx + 22 * s, cy), 180, 360, fill=col, width=max(3, int(7 * s)))
    d.line([(cx - 22 * s, cy - 23 * s), (cx - 22 * s, cy - 4 * s)], fill=col, width=max(3, int(7 * s)))
    d.line([(cx + 22 * s, cy - 23 * s), (cx + 22 * s, cy - 4 * s)], fill=col, width=max(3, int(7 * s)))
    d.rounded_rectangle((cx - 34 * s, cy - 6 * s, cx + 34 * s, cy + 40 * s), int(8 * s), fill=col)
def pill(d, cx, cy, label, col, w=150, fill=PANEL + (255,), f=None):
    d.rounded_rectangle((cx - w / 2, cy - 36, cx + w / 2, cy + 36), 36, fill=fill, outline=col, width=5)
    ctext(d, (cx, cy), label, f or LBL_S, col)
def cross(d, cx, cy, r=46): d.line([(cx - r, cy - r * 0.7), (cx + r, cy + r * 0.7)], fill=RED, width=9); d.line([(cx - r, cy + r * 0.7), (cx + r, cy - r * 0.7)], fill=RED, width=9)
def envelope(d, cx, cy, col, w=110, h=72):
    d.rectangle((cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2), fill=PANEL + (255,), outline=col, width=6)
    d.line([(cx - w / 2, cy - h / 2), (cx, cy + 6), (cx + w / 2, cy - h / 2)], fill=col, width=6)
def node(d, cx, cy, label, col, w=230):
    box(d, (cx - w / 2, cy - 50, cx + w / 2, cy + 50), col); ctext(d, (cx, cy), label, LBL_S, col)
def seal(d, cx, cy, col, s=1.0):
    r = 34 * s
    pts = [(cx + (r + (8 * s if k % 2 else 0)) * math.cos(k * math.pi / 8), cy + (r + (8 * s if k % 2 else 0)) * math.sin(k * math.pi / 8)) for k in range(16)]
    d.polygon(pts, fill=col); d.ellipse((cx - r * 0.6, cy - r * 0.6, cx + r * 0.6, cy + r * 0.6), outline=NAVY, width=max(2, int(4 * s)))
def certbox(d, y, col):
    d.rounded_rectangle((110, y - 55, 970, y + 55), 16, fill=(40, 10, 16, 255), outline=col, width=5)
def chip(d, cx, cy, col, label="CPU"):
    box(d, (cx - 90, cy - 70, cx + 90, cy + 70), col, r=14)
    for k in range(-2, 3):
        d.line([(cx + k * 30, cy - 70), (cx + k * 30, cy - 92)], fill=col, width=5); d.line([(cx + k * 30, cy + 70), (cx + k * 30, cy + 92)], fill=col, width=5)
    ctext(d, (cx, cy), label, LBL_S, col)
def shelf(d, cx, cy, col, items=()):
    d.rectangle((cx - 200, cy + 40, cx + 200, cy + 52), fill=col)
    ctext(d, (cx, cy + 92), "fast shelf", SEMI, DIM)
    for k, (lab, c) in enumerate(items): pill(d, cx - 130 + k * 130, cy, lab, c, w=120, f=SEMI)
def speaker(d, cx, cy, col, s=1.0):
    d.rounded_rectangle((cx - 75 * s, cy - 110 * s, cx + 75 * s, cy + 110 * s), int(40 * s), fill=PANEL + (255,), outline=col, width=6)
    for k in range(-2, 3): d.ellipse((cx + k * 22 * s - 6, cy - 80 * s - 6, cx + k * 22 * s + 6, cy - 80 * s + 6), fill=col)
    d.rounded_rectangle((cx - 45 * s, cy + 60 * s, cx + 45 * s, cy + 72 * s), 6, fill=(90, 200, 255, 255))
def micbox(d, x0, y0, x1, y1, col, chip=True, bulge=False):
    d.rounded_rectangle((x0, y0, x1, y1), 18, fill=PANEL + (255,), outline=col, width=6)
    my = y0 + (y1 - y0) * 0.3
    if bulge: d.arc((x0 + 40, my - 30, x1 - 40, my + 30), 0, 180, fill=YEL, width=7)
    else: d.line([(x0 + 40, my), (x1 - 40, my)], fill=col, width=7)
    if chip:
        cx = (x0 + x1) / 2; cy = y0 + (y1 - y0) * 0.72
        d.rounded_rectangle((cx - 80, cy - 34, cx + 80, cy + 34), 8, outline=col, width=5); ctext(d, (cx, cy), "CHIP", SEMI, col)
def laserbox(d, cx, cy, col):
    d.rounded_rectangle((cx - 90, cy - 38, cx + 70, cy + 38), 12, fill=PANEL + (255,), outline=col, width=6)
    d.rectangle((cx + 70, cy - 16, cx + 95, cy + 16), fill=col)
def voicewave(d, x0, x1, y, col, amp=40):
    pts = []
    for x_ in range(int(x0), int(x1), 4):
        u = (x_ - x0) / (x1 - x0); env = 0.25 + 0.75 * abs(math.sin(u * math.pi * 3.2)) * (0.6 + 0.4 * math.sin(u * 17))
        pts.append((x_, y - amp * env * math.sin(u * 60)))
    d.line(pts, fill=col, width=5)
def arcs(d, x, y, col):
    for k, r in enumerate((30, 55, 80)): d.arc((x - r, y - r, x + r, y + r), -40, 40, fill=col, width=6)
def sparkle(d, cx, cy, col, r=26):
    for a in range(0, 360, 45):
        d.line([(cx + 10 * math.cos(math.radians(a)), cy + 10 * math.sin(math.radians(a))), (cx + r * math.cos(math.radians(a)), cy + r * math.sin(math.radians(a)))], fill=col, width=5)
BLUE = (90, 200, 255)
def env_at(u): return 0.25 + 0.75 * abs(math.sin(u * math.pi * 3.2)) * (0.6 + 0.4 * math.sin(u * 17))
def modwave(d, x0, x1, y, amp=70, outline=True):
    pts = []
    for x_ in range(int(x0), int(x1), 2):
        u = (x_ - x0) / (x1 - x0); pts.append((x_, y - amp * env_at(u) * math.sin(x_ * 1.1)))
    d.line(pts, fill=BLUE, width=3)
    if outline:
        for sgn in (1, -1): d.line([(x_, y - sgn * amp * env_at((x_ - x0) / (x1 - x0))) for x_ in range(int(x0), int(x1), 4)], fill=YEL, width=4)
def ear(d, cx, cy, col):
    d.arc((cx - 45, cy - 70, cx + 55, cy + 60), 150, 30 + 360, fill=col, width=8)
    d.line([(cx + 45, cy + 25), (cx + 5, cy + 85)], fill=col, width=8)
    d.arc((cx - 15, cy - 35, cx + 30, cy + 15), 180, 360 + 60, fill=col, width=6)
# --- keyboard helpers
def mic(d, cx, cy, col, s=1.0):
    d.rounded_rectangle((cx - 22 * s, cy - 50 * s, cx + 22 * s, cy + 10 * s), int(22 * s), fill=col)
    d.arc((cx - 38 * s, cy - 30 * s, cx + 38 * s, cy + 30 * s), 0, 180, fill=col, width=max(3, int(6 * s)))
    d.line([(cx, cy + 30 * s), (cx, cy + 52 * s)], fill=col, width=max(3, int(6 * s)))
KROWS = ["1234567890", "QWERTYUIOP", "ASDFGHJKL", "ZXCVBNM"]
def keyboard(d, x0, y0, col, k=56, hi=(), hicol=YEL, f=None):
    f = f or SEMI
    for r_, row in enumerate(KROWS):
        for c_, ch in enumerate(row):
            x_ = x0 + r_ * k * 0.35 + c_ * k; y_ = y0 + r_ * k
            on = ch in hi
            d.rounded_rectangle((x_, y_, x_ + k - 8, y_ + k - 8), 8, fill=(hicol + (255,)) if on else PANEL + (255,), outline=hicol if on else col, width=3)
            d.text((x_ + (k - 8) / 2, y_ + (k - 8) / 2), ch, font=f, fill=NAVY if on else col, anchor="mm")
def click(d, cx, cy, col, seed, w=150, amp=40):
    r = random.Random(seed); f1 = 0.25 + r.random() * 0.35; dec = 0.02 + r.random() * 0.03
    d.line([(cx - w / 2 + u, cy - amp * math.exp(-u * dec) * math.sin(u * f1) * (0.7 + 0.3 * math.sin(u * 0.9 + seed)))
            for u in range(0, int(w), 2)], fill=col, width=4)
def spectro(d, x0, y0, seed, n=10, cell=22, hot=YEL):
    r = random.Random(seed)
    for i in range(n):
        for j in range(n):
            v = max(0.0, min(1.0, 0.15 + (j / n) * 1.1 * math.exp(-i / (3 + seed % 3)) + r.random() * 0.3))
            c = tuple(int(NAVY[q] + (hot[q] - NAVY[q]) * v) for q in range(3))
            d.rectangle((x0 + i * cell, y0 + j * cell, x0 + (i + 1) * cell - 2, y0 + (j + 1) * cell - 2), fill=c + (255,))
def callwin(d, cx, cy, col):
    d.rounded_rectangle((cx - 120, cy - 80, cx + 120, cy + 80), 16, fill=PANEL + (255,), outline=col, width=6)
    d.ellipse((cx - 30, cy - 50, cx + 30, cy + 10), outline=col, width=5); d.arc((cx - 55, cy + 15, cx + 55, cy + 110), 200, 340, fill=col, width=5)
    d.ellipse((cx + 80, cy - 66, cx + 100, cy - 46), fill=RED)
ORANGE = (255, 140, 40)
def heatcol(v):
    """0 = cold navy, 1 = white-hot; through red/orange/yellow like a thermal image."""
    stops = [(0.0, (30, 30, 90)), (0.35, (200, 40, 80)), (0.6, ORANGE), (0.85, YEL), (1.0, (255, 250, 220))]
    for (a, ca), (b, cb) in zip(stops, stops[1:]):
        if v <= b:
            u = (v - a) / (b - a); return tuple(int(ca[q] + (cb[q] - ca[q]) * u) for q in range(3))
    return stops[-1][1]
# --- captcha helpers
PAPER = (236, 232, 220)
def captcha(d, cx, cy, text, seed, w=440, h=130, dim=False):
    d.rounded_rectangle((cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2), 14, fill=(PAPER if not dim else (120, 124, 140)) + (255,), outline=INK, width=5)
    rnd = random.Random(seed); step = (w - 60) / len(text)
    for i, ch in enumerate(text):
        f = font(XB, int(h * rnd.uniform(0.5, 0.66)))
        d.text((cx - w / 2 + 30 + step * (i + 0.5), cy + rnd.uniform(-h * 0.12, h * 0.12)), ch, font=f,
               fill=rnd.choice([(40, 40, 60), (90, 40, 110), (30, 80, 120)]), anchor="mm")
    for k in range(2):
        a, b = rnd.uniform(22, 40), rnd.uniform(0, 6)
        d.line([(x_, cy + h * 0.22 * math.sin(x_ / a + b)) for x_ in range(int(cx - w / 2 + 12), int(cx + w / 2 - 12), 6)], fill=(60, 60, 80), width=4)
def robot(d, cx, cy, col, s=1.0):
    d.line([(cx, cy - 70 * s), (cx, cy - 95 * s)], fill=col, width=6); d.ellipse((cx - 10 * s, cy - 110 * s, cx + 10 * s, cy - 90 * s), fill=col)
    d.rounded_rectangle((cx - 70 * s, cy - 70 * s, cx + 70 * s, cy + 40 * s), int(20 * s), fill=PANEL + (255,), outline=col, width=6)
    for ex in (-28, 28): d.ellipse((cx + (ex - 12) * s, cy - 30 * s, cx + (ex + 12) * s, cy - 6 * s), fill=col)
    d.line([(cx - 28 * s, cy + 16 * s), (cx + 28 * s, cy + 16 * s)], fill=col, width=5)
def person(d, cx, cy, col, s=1.0):
    d.ellipse((cx - 34 * s, cy - 90 * s, cx + 34 * s, cy - 22 * s), fill=PANEL + (255,), outline=col, width=6)
    d.chord((cx - 70 * s, cy - 10 * s, cx + 70 * s, cy + 110 * s), 180, 360, fill=PANEL + (255,), outline=col, width=6)
def eye(d, cx, cy, col, s=1.0):
    d.chord((cx - 70 * s, cy - 60 * s, cx + 70 * s, cy + 30 * s), 200, 340, outline=col, width=6)
    d.chord((cx - 70 * s, cy - 30 * s, cx + 70 * s, cy + 60 * s), 20, 160, outline=col, width=6)
    d.ellipse((cx - 22 * s, cy - 22 * s, cx + 22 * s, cy + 22 * s), fill=col)
def service(d, cx, cy, col):
    box(d, (cx - 120, cy - 80, cx + 120, cy + 80), col, r=18)
    ctext(d, (cx, cy - 20), "SOLVING", SEMI, col); ctext(d, (cx, cy + 25), "SERVICE", SEMI, col)

# --- printer helpers
PAPER = (236, 232, 220)
def printer(d, cx, cy, col, s=1.0, paper=True, lines=3):
    if paper:
        d.rectangle((cx - 130 * s, cy - 190 * s, cx + 130 * s, cy - 60 * s), fill=PAPER + (255,), outline=INK, width=4)
        for k in range(lines):
            y_ = cy - 165 * s + k * 26 * s
            for j in range(int(18 * (1 if k < lines - 1 else 0.6))):
                d.ellipse((cx - 110 * s + j * 12 * s, y_, cx - 104 * s + j * 12 * s, y_ + 6 * s), fill=(40, 40, 60))
    d.rounded_rectangle((cx - 200 * s, cy - 80 * s, cx + 200 * s, cy + 90 * s), int(24 * s), fill=PANEL + (255,), outline=col, width=6)
    d.rounded_rectangle((cx - 150 * s, cy - 70 * s, cx + 150 * s, cy - 50 * s), 6, fill=(30, 36, 60, 255), outline=col, width=3)
    d.ellipse((cx + 140 * s, cy + 30 * s, cx + 168 * s, cy + 58 * s), fill=GREEN)
    for k in range(3): d.line([(cx - 150 * s, cy + (20 + k * 18) * s), (cx + 60 * s, cy + (20 + k * 18) * s)], fill=col, width=3)
def sound(d, x, y, col, side=1, n=3):
    for k in range(n):
        r = 30 + k * 26
        if side > 0: d.arc((x - r, y - r, x + r, y + r), -40, 40, fill=col, width=6)
        else: d.arc((x - r, y - r, x + r, y + r), 140, 220, fill=col, width=6)
def needles(d, cx, y0, col, on=(), n=8, step=34):
    d.rounded_rectangle((cx - 60, y0 - 30, cx + 20, y0 + n * step), 12, fill=PANEL + (255,), outline=col, width=5)
    for k in range(n):
        y_ = y0 + k * step + 4
        hit = k in on
        d.line([(cx + 20, y_), (cx + (70 if hit else 40), y_)], fill=YEL if hit else col, width=6)
def wave(d, x0, x1, y, amp, col, seed=1, w=5):
    r = random.Random(seed); pts = []
    for x_ in range(int(x0), int(x1), 3):
        u = (x_ - x0) / (x1 - x0); env = math.sin(math.pi * u) * (0.6 + 0.4 * math.sin(u * 9 + seed))
        pts.append((x_, y - amp * env * math.sin(x_ * 0.45 + r.random() * 0.3)))
    d.line(pts, fill=col, width=w)
LETTER_A = [" ### ", "#   #", "#   #", "#####", "#   #", "#   #", "#   #"]
def dotletter(d, x0, y0, col, cell=26, upto=99):
    k = 0
    for r_, row in enumerate(LETTER_A):
        for c_, ch in enumerate(row):
            if ch == "#":
                k += 1
                if k <= upto: d.ellipse((x0 + c_ * cell, y0 + r_ * cell, x0 + c_ * cell + cell - 6, y0 + r_ * cell + cell - 6), fill=col)
def bar(d, x0, y, frac, col, label, val, wfull=560, h=56):
    ctext(d, (x0 - 130, y), label, LBL_S, col)
    d.rounded_rectangle((x0, y - h / 2, x0 + wfull, y + h / 2), 12, outline=(70, 80, 120), width=4)
    d.rounded_rectangle((x0, y - h / 2, x0 + max(24, wfull * frac), y + h / 2), 12, fill=col)
    ctext(d, (x0 + wfull * frac + 80 if frac < 0.8 else x0 + wfull * frac - 80, y), val, font(XB, 48), col if frac < 0.8 else NAVY)
def micicon(d, cx, cy, col, s=1.0):
    d.rounded_rectangle((cx - 22 * s, cy - 50 * s, cx + 22 * s, cy + 10 * s), int(22 * s), fill=col)
    d.arc((cx - 38 * s, cy - 30 * s, cx + 38 * s, cy + 30 * s), 0, 180, fill=col, width=max(3, int(6 * s)))
    d.line([(cx, cy + 30 * s), (cx, cy + 52 * s)], fill=col, width=max(3, int(6 * s)))

SEMI_S = font("Inter-SemiBold.otf", 34)
def fit(d, s, name, size, maxw):
    while size > 24 and d.textlength(s, font=font(name, size)) > maxw: size -= 2
    return font(name, size)
def head(title, big, small, col=YEL, sub=WHITE):
    return lambda d: (ctext(d, (540, 340), title, fit(d, title, XB, 72, 900), YEL), box(d, (70, 410, 1010, 600), col),
                      ctext(d, (540, 470), big, fit(d, big, "Inter-Bold.otf", 60, 860), col), ctext(d, (540, 540), small, fit(d, small, "Inter-SemiBold.otf", 40, 860), sub))
# --- powerspy helpers
OFF = (70, 80, 120)
def phone(d, cx, cy, col, s=1.0):
    d.rounded_rectangle((cx - 60 * s, cy - 110 * s, cx + 60 * s, cy + 110 * s), int(20 * s), fill=PANEL + (255,), outline=col, width=6)
    d.rounded_rectangle((cx - 44 * s, cy - 84 * s, cx + 44 * s, cy + 80 * s), int(8 * s), outline=col, width=3)
def battery(d, cx, cy, col, frac=0.6, s=1.0):
    d.rounded_rectangle((cx - 50 * s, cy - 24 * s, cx + 42 * s, cy + 24 * s), int(6 * s), outline=col, width=max(3, int(5 * s)))
    d.rectangle((cx + 42 * s, cy - 10 * s, cx + 52 * s, cy + 10 * s), fill=col)
    d.rectangle((cx - 41 * s, cy - 15 * s, cx - 41 * s + 74 * s * frac, cy + 15 * s), fill=col)
def pin(d, cx, cy, col, s=1.0):     # tip at (cx, cy)
    d.ellipse((cx - 28 * s, cy - 92 * s, cx + 28 * s, cy - 36 * s), fill=col)
    d.polygon([(cx - 24 * s, cy - 54 * s), (cx + 24 * s, cy - 54 * s), (cx, cy)], fill=col)
    d.ellipse((cx - 10 * s, cy - 74 * s, cx + 10 * s, cy - 54 * s), fill=NAVY)
def tower(d, cx, base, col, s=1.0):
    top = base - 210 * s
    d.line([(cx - 44 * s, base), (cx, top), (cx + 44 * s, base)], fill=col, width=6)
    d.line([(cx - 30 * s, base - 70 * s), (cx + 30 * s, base - 70 * s)], fill=col, width=5)
    d.line([(cx - 16 * s, base - 140 * s), (cx + 16 * s, base - 140 * s)], fill=col, width=5)
    for r in (26, 48):
        d.arc((cx - r, top - r, cx + r, top + r), -50, 50, fill=col, width=5); d.arc((cx - r, top - r, cx + r, top + r), 130, 230, fill=col, width=5)
def building(d, x0, y0, x1, y1, col):
    d.rectangle((x0, y0, x1, y1), fill=PANEL + (255,), outline=col, width=5)
    for wy in range(int(y0) + 20, int(y1) - 20, 40):
        for wx in range(int(x0) + 16, int(x1) - 24, 30): d.rectangle((wx, wy, wx + 14, wy + 20), fill=col)
def shout(d, x, y, col, n=3, side=-1):
    for k in range(n):
        r = 26 + k * 22
        if side < 0: d.arc((x - r, y - r, x + r, y + r), 140, 220, fill=col, width=6)
        else: d.arc((x - r, y - r, x + r, y + r), -40, 40, fill=col, width=6)
def road_wave(u, seed):
    return (math.sin(u * 9 + seed) * 0.5 + math.sin(u * 23 + seed * 2.3) * 0.3 + math.sin(u * 4.1 + seed * 0.7) * 0.4)
def trace(d, x0, x1, y, amp, col, seed, noise=0.0, w=4):
    r = random.Random(seed * 31 + 7); pts = []
    for x_ in range(int(x0), int(x1), 3):
        u = (x_ - x0) / (x1 - x0); pts.append((x_, y - amp * (road_wave(u, seed) + noise * (r.random() * 2 - 1))))
    d.line(pts, fill=col, width=w)
def head(title, big, small, col=YEL, sub=WHITE):
    return lambda d: (ctext(d, (540, 340), title, fit(d, title, XB, 72, 900), YEL), box(d, (70, 410, 1010, 600), col),
                      ctext(d, (540, 470), big, fit(d, big, "Inter-Bold.otf", 60, 860), col), ctext(d, (540, 540), small, fit(d, small, "Inter-SemiBold.otf", 40, 860), sub))
def monitor(d, cx, cy, col, screen=PANEL + (255,), w=320, h=200):
    d.rounded_rectangle((cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2), 14, fill=screen, outline=col, width=6)
    d.rectangle((cx - 16, cy + h / 2, cx + 16, cy + h / 2 + 34), fill=col); d.rounded_rectangle((cx - 80, cy + h / 2 + 30, cx + 80, cy + h / 2 + 44), 6, fill=col)
def cam(d, cx, cy, col, s=1.0):
    d.rounded_rectangle((cx - 50 * s, cy - 26 * s, cx + 40 * s, cy + 26 * s), int(10 * s), fill=PANEL + (255,), outline=col, width=5)
    d.polygon([(cx + 40 * s, cy - 14 * s), (cx + 70 * s, cy - 28 * s), (cx + 70 * s, cy + 28 * s), (cx + 40 * s, cy + 14 * s)], outline=col, fill=PANEL + (255,), width=5)
    d.line([(cx - 10 * s, cy + 26 * s), (cx - 10 * s, cy + 56 * s)], fill=col, width=5)
BLUESCR = (30, 90, 200, 255)

# --- glasses helpers
def page(d, x0, y0, x1, y1, cols=(BLUE, YEL, RED), bg=(225, 232, 245), dim=1.0):
    """A small invented web page: header bar, picture block, text lines."""
    c = lambda q: tuple(int(v * dim) for v in q) + (255,)
    w, h = x1 - x0, y1 - y0
    d.rectangle((x0, y0, x1, y1), fill=c(bg))
    d.rectangle((x0, y0, x1, y0 + h * 0.2), fill=c(cols[0]))
    d.rectangle((x0 + w * 0.07, y0 + h * 0.32, x0 + w * 0.48, y0 + h * 0.86), fill=c(cols[1]))
    d.rectangle((x0 + w * 0.56, y0 + h * 0.32, x0 + w * 0.93, y0 + h * 0.52), fill=c(cols[2]))
    for k in range(3): d.rectangle((x0 + w * 0.56, y0 + h * (0.6 + 0.1 * k), x0 + w * (0.93 - 0.08 * k), y0 + h * (0.64 + 0.1 * k)), fill=c((120, 130, 160)))
def specs(d, cx, cy, col, s=1.0, shine=None):
    """Front view of a pair of glasses; shine(d, x0, y0, x1, y1) draws the reflection in each lens."""
    for sg in (-1, 1):
        x_ = cx + sg * 105 * s
        d.line([(x_ + sg * 82 * s, cy - 24 * s), (x_ + sg * 128 * s, cy - 44 * s)], fill=col, width=int(12 * s))
        d.rounded_rectangle((x_ - 84 * s, cy - 60 * s, x_ + 84 * s, cy + 60 * s), int(36 * s), fill=(24, 34, 66, 255), outline=col, width=int(12 * s))
        if shine: shine(d, x_ - 52 * s, cy - 32 * s, x_ + 52 * s, cy + 32 * s)
    d.arc((cx - 28 * s, cy - 32 * s, cx + 28 * s, cy + 16 * s), 190, 350, fill=col, width=int(12 * s))
def face(d, cx, cy, s=1.0, shine=None, col=WHITE):
    d.chord((cx - 190 * s, cy + 120 * s, cx + 190 * s, cy + 420 * s), 180, 360, fill=PANEL + (255,), outline=col, width=6)
    d.ellipse((cx - 130 * s, cy - 150 * s, cx + 130 * s, cy + 160 * s), fill=(196, 140, 100, 255), outline=col, width=6)
    d.chord((cx - 132 * s, cy - 155 * s, cx + 132 * s, cy + 60 * s), 190, 350, fill=(50, 38, 40, 255), outline=col, width=5)
    d.arc((cx - 40 * s, cy + 60 * s, cx + 40 * s, cy + 110 * s), 20, 160, fill=INK, width=int(7 * s))
    specs(d, cx, cy + 8 * s, col, 0.62 * s, shine)
def screenpc(d, cx, cy, w=300, h=200, cols=(BLUE, YEL, RED), camcol=RED):
    monitor(d, cx, cy, WHITE, w=w, h=h); page(d, cx - w / 2 + 16, cy - h / 2 + 16, cx + w / 2 - 16, cy + h / 2 - 16, cols)
    d.ellipse((cx - 13, cy - h / 2 - 26, cx + 13, cy - h / 2), fill=camcol)
def bigletter(d, cx, cy, size, seed=None, col=YEL, cell=12, miss=0.42):
    """Letter R drawn as pixels; with a seed, random pixels drop out like a noisy video frame."""
    im_ = Image.new("L", (size // cell, size // cell), 0)
    ImageDraw.Draw(im_).text((size // cell / 2, size // cell / 2), "R", font=font(XB, int(size / cell * 1.15)), fill=255, anchor="mm")
    r = random.Random(seed); px = im_.load(); n_ = size // cell
    d.rectangle((cx - size / 2 - 8, cy - size / 2 - 8, cx + size / 2 + 8, cy + size / 2 + 8), fill=(24, 34, 66, 255), outline=DIM, width=4)
    for i in range(n_):
        for j in range(n_):
            v = px[i, j] / 255
            if seed is not None:
                if v > 0.4 and r.random() < miss: v = 0.1
                elif v <= 0.4 and r.random() < 0.13: v = 0.45
            if v > 0.08:
                q = tuple(int(24 + (c_ - 24) * v) for c_ in col)
                d.rectangle((cx - size / 2 + i * cell, cy - size / 2 + j * cell, cx - size / 2 + (i + 1) * cell - 1, cy - size / 2 + (j + 1) * cell - 1), fill=q + (255,))
def panel(d): box(d, (70, 650, 1010, 1150), WHITE)

# --- airtag helpers
def tag(d, cx, cy, col, r=70, shoutside=()):
    d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=(34, 46, 84, 255), outline=col, width=8)
    d.ellipse((cx - r * 0.55, cy - r * 0.55, cx + r * 0.55, cy + r * 0.55), outline=col, width=5)
    for sd in shoutside: shout(d, cx + sd * r * 0.95, cy, YEL, 3, sd)
def bigtop(d, cx, cy, col, s=1.0, label=None):
    """Open laptop, front view; label sits on its screen."""
    d.rounded_rectangle((cx - 150 * s, cy - 110 * s, cx + 150 * s, cy + 80 * s), int(16 * s), fill=(24, 34, 66, 255), outline=col, width=int(8 * s))
    d.polygon([(cx - 165 * s, cy + 88 * s), (cx + 165 * s, cy + 88 * s), (cx + 205 * s, cy + 124 * s), (cx - 205 * s, cy + 124 * s)], fill=col)
    if label: label(d, cx, cy - 15 * s)
def dog(d, x, y, s=1.0, num="4821"):
    """Side view facing right; (x, y) = ground under the middle of the body."""
    c = (190, 130, 80, 255)
    for lx in (-120, -78, 62, 104): d.rounded_rectangle((x + lx * s, y - 110 * s, x + (lx + 30) * s, y), int(12 * s), fill=c, outline=INK, width=4)
    d.line([(x - 130 * s, y - 175 * s), (x - 185 * s, y - 240 * s)], fill=c, width=int(24 * s))
    d.rounded_rectangle((x - 145 * s, y - 205 * s, x + 145 * s, y - 85 * s), int(55 * s), fill=c, outline=INK, width=5)
    d.polygon([(x + 85 * s, y - 130 * s), (x + 150 * s, y - 130 * s), (x + 190 * s, y - 250 * s), (x + 110 * s, y - 250 * s)], fill=c)
    d.ellipse((x + 85 * s, y - 330 * s, x + 225 * s, y - 210 * s), fill=c, outline=INK, width=5)
    d.rounded_rectangle((x + 180 * s, y - 275 * s, x + 268 * s, y - 222 * s), int(22 * s), fill=c, outline=INK, width=4)
    d.ellipse((x + 248 * s, y - 280 * s, x + 274 * s, y - 256 * s), fill=INK)
    d.ellipse((x + 165 * s, y - 295 * s, x + 183 * s, y - 277 * s), fill=INK)
    d.ellipse((x + 88 * s, y - 325 * s, x + 132 * s, y - 225 * s), fill=(130, 82, 48, 255), outline=INK, width=4)
    d.line([(x + 98 * s, y - 196 * s), (x + 178 * s, y - 186 * s)], fill=RED, width=int(20 * s))
    d.rounded_rectangle((x + 78 * s, y - 172 * s, x + 206 * s, y - 116 * s), 12, fill=YEL, outline=INK, width=4)
    d.text((x + 142 * s, y - 144 * s), num, font=ImageFont.truetype(MONOF, int(42 * s)), fill=NAVY, anchor="mm")
def codebox(d, cx, cy, s, col, w=360, h=84, f=None):
    d.rounded_rectangle((cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2), 16, fill=NAVY + (255,), outline=col, width=5)
    d.text((cx, cy), s, font=f or MONO, fill=col, anchor="mm")
def plane(d, cx, cy, col, s=1.0):
    d.polygon([(cx - 150 * s, cy - 22 * s), (cx - 195 * s, cy - 92 * s), (cx - 150 * s, cy - 92 * s), (cx - 95 * s, cy - 26 * s)], fill=col, outline=INK)
    d.rounded_rectangle((cx - 170 * s, cy - 34 * s, cx + 170 * s, cy + 34 * s), int(34 * s), fill=col, outline=INK, width=4)
    for k in range(7): d.ellipse((cx + (-95 + k * 32) * s, cy - 18 * s, cx + (-79 + k * 32) * s, cy - 2 * s), fill=NAVY)
    d.polygon([(cx - 25 * s, cy + 8 * s), (cx + 50 * s, cy + 8 * s), (cx - 45 * s, cy + 105 * s), (cx - 85 * s, cy + 105 * s)], fill=(190, 200, 225, 255), outline=INK)
def panel(d, col=WHITE): box(d, (70, 650, 1010, 1150), col)

# --- charger helpers
def charger(d, cx, cy, col, s=1.0, bad=False, prongs=True):
    if prongs:
        for k in (-1, 1): d.rectangle((cx + k * 32 * s - 9 * s, cy - 128 * s, cx + k * 32 * s + 9 * s, cy - 80 * s), fill=DIM)
    d.rounded_rectangle((cx - 85 * s, cy - 85 * s, cx + 85 * s, cy + 85 * s), int(24 * s), fill=(34, 46, 84, 255), outline=col, width=int(8 * s))
    if bad:
        for ex in (-1, 1):
            d.polygon([(cx + ex * 52 * s, cy - 32 * s), (cx + ex * 12 * s, cy - 8 * s), (cx + ex * 46 * s, cy + 6 * s)], fill=col)
        d.arc((cx - 40 * s, cy + 4 * s, cx + 40 * s, cy + 52 * s), 10, 170, fill=col, width=int(8 * s))
    else:
        d.polygon([(cx + 12 * s, cy - 52 * s), (cx - 34 * s, cy + 10 * s), (cx - 4 * s, cy + 10 * s), (cx - 14 * s, cy + 54 * s), (cx + 34 * s, cy - 12 * s), (cx + 4 * s, cy - 12 * s)], fill=YEL)
def cable(d, x0, x1, y, col, w=12): d.line([(x0, y), (x1, y)], fill=col, width=w); d.rounded_rectangle((x1 - 34, y - 17, x1, y + 17), 6, fill=col)
def asker(d, cx, cy, s=1.0, pressed=None, title="Allow access?"):
    """Phone with a permission pop-up; pressed='yes' lights the Yes button. Drawn wide so the text is readable."""
    d.rounded_rectangle((cx - 150 * s, cy - 215 * s, cx + 150 * s, cy + 215 * s), int(36 * s), fill=(24, 34, 66, 255), outline=WHITE, width=int(8 * s))
    d.rounded_rectangle((cx - 40 * s, cy - 196 * s, cx + 40 * s, cy - 182 * s), 6, fill=WHITE)
    d.rounded_rectangle((cx - 128 * s, cy - 90 * s, cx + 128 * s, cy + 95 * s), int(18 * s), fill=(225, 232, 245, 255))
    f1 = fit(d, title, "Inter-Bold.otf", int(38 * s), 236 * s); d.text((cx, cy - 45 * s), title, font=f1, fill=NAVY, anchor="mm")
    for k, (lab, on) in enumerate((("No", False), ("Yes", pressed == "yes"))):
        bx = cx + (-62 + 124 * k) * s
        d.rounded_rectangle((bx - 54 * s, cy + 8 * s, bx + 54 * s, cy + 74 * s), int(14 * s), fill=(RED if on else (170, 180, 205)) + (255,))
        d.text((bx, cy + 41 * s), lab, font=font("Inter-Bold.otf", int(36 * s)), fill=WHITE if on else NAVY, anchor="mm")
def keycap(d, cx, cy, lab, col, w=150, h=100):
    d.rounded_rectangle((cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2), 16, fill=(34, 46, 84, 255), outline=col, width=6)
    d.rounded_rectangle((cx - w / 2 + 12, cy - h / 2 + 8, cx + w / 2 - 12, cy + h / 2 - 20), 10, outline=col, width=3); d.text((cx, cy - 6), lab, font=SEMI, fill=col, anchor="mm")
def kbd(d, cx, cy, col, s=1.0, hot=False):
    d.rounded_rectangle((cx - 150 * s, cy - 62 * s, cx + 150 * s, cy + 62 * s), int(16 * s), fill=(34, 46, 84, 255), outline=col, width=int(7 * s))
    for r_ in range(3):
        for c_ in range(8 if r_ < 2 else 1):
            if r_ < 2: x_ = cx + (-126 + c_ * 32) * s; d.rounded_rectangle((x_, cy + (-44 + r_ * 32) * s, x_ + 24 * s, cy + (-20 + r_ * 32) * s), 4, fill=col)
            else: d.rounded_rectangle((cx - 70 * s, cy + 22 * s, cx + 70 * s, cy + 44 * s), 4, fill=RED if hot else col)
def files(d, cx, cy, col, s=1.0):
    d.rounded_rectangle((cx - 48 * s, cy - 40 * s, cx - 4 * s, cy), 8, fill=col); d.rounded_rectangle((cx - 48 * s, cy - 28 * s, cx + 48 * s, cy + 40 * s), int(8 * s), fill=col, outline=INK, width=3)
def panel(d, col=WHITE): box(d, (70, 650, 1010, 1150), col)

# --- rental helpers
def bike(d, cx, cy, col, s=1.0, wheel=None, rider=False):
    """Side view facing right; (cx, cy) = middle, wheels touch cy + 90*s."""
    wc = wheel or col; w_ = max(4, int(9 * s)); P_ = lambda x, y: (cx + x * s, cy + y * s)
    for wx in (-105, 105):
        a, b = P_(wx - 58, -26), P_(wx + 58, 90); d.ellipse(a + b, outline=wc, width=w_)
        for k in range(3):
            q = math.radians(60 * k + 15); d.line([P_(wx - 54 * math.cos(q), 32 - 54 * math.sin(q)), P_(wx + 54 * math.cos(q), 32 + 54 * math.sin(q))], fill=wc, width=max(2, int(3 * s)))
    for a, b in (((-105, 32), (-5, 40)), ((-5, 40), (-45, -50)), ((-105, 32), (-45, -50)), ((-45, -50), (72, -50)), ((-5, 40), (72, -50)), ((105, 32), (62, -92)), ((62, -92), (96, -100)), ((-45, -50), (-52, -76))):
        d.line([P_(*a), P_(*b)], fill=col, width=w_)
    d.line([P_(-78, -78), P_(-28, -78)], fill=col, width=int(14 * s)); d.ellipse(P_(-19, 26) + P_(9, 54), fill=col)
    if rider:
        c = WHITE
        d.line([P_(-52, -84), P_(-10, -170)], fill=c, width=int(20 * s)); d.line([P_(-10, -160), P_(76, -104)], fill=c, width=int(13 * s))
        d.line([P_(-50, -84), P_(24, -36)], fill=c, width=int(17 * s)); d.line([P_(24, -36), P_(-2, 38)], fill=c, width=int(15 * s))
        d.ellipse(P_(-28, -250) + P_(36, -186), fill=PANEL + (255,), outline=c, width=int(8 * s)); d.chord(P_(-34, -258) + P_(42, -190), 180, 360, fill=YEL)
def scooter(d, cx, cy, col, s=1.0):
    P_ = lambda x, y: (cx + x * s, cy + y * s); w_ = max(4, int(11 * s))
    for wx in (-85, 85): d.ellipse(P_(wx - 24, 42) + P_(wx + 24, 90), outline=col, width=w_)
    d.line([P_(-85, 50), P_(60, 50)], fill=col, width=int(16 * s)); d.line([P_(85, 62), P_(52, -110)], fill=col, width=w_); d.line([P_(22, -106), P_(78, -118)], fill=col, width=int(14 * s))
def qr(d, cx, cy, size, seed=3):
    """A made-up square code (not scannable)."""
    n_ = 11; c = size / (n_ + 2); x0, y0 = cx - size / 2, cy - size / 2; r = random.Random(seed)
    d.rounded_rectangle((x0, y0, x0 + size, y0 + size), 12, fill=WHITE + (255,)); x0 += c; y0 += c
    for i in range(n_):
        for j in range(n_):
            if (i < 4 and j < 4) or (i > 6 and j < 4) or (i < 4 and j > 6): continue
            if r.random() < 0.5: d.rectangle((x0 + i * c, y0 + j * c, x0 + (i + 1) * c, y0 + (j + 1) * c), fill=INK)
    for i, j in ((0, 0), (8, 0), (0, 8)):
        d.rectangle((x0 + i * c, y0 + j * c, x0 + (i + 3) * c, y0 + (j + 3) * c), outline=INK, width=max(3, int(c * 0.8))); d.rectangle((x0 + (i + 1.1) * c, y0 + (j + 1.1) * c, x0 + (i + 1.9) * c, y0 + (j + 1.9) * c), fill=INK)
def handy(d, cx, cy, col, s=1.0):
    d.rounded_rectangle((cx - 80 * s, cy - 140 * s, cx + 80 * s, cy + 140 * s), int(26 * s), fill=(24, 34, 66, 255), outline=col, width=int(8 * s)); d.rounded_rectangle((cx - 24 * s, cy - 126 * s, cx + 24 * s, cy - 116 * s), 5, fill=col)
def numtag(d, cx, cy, s, col, f=None, w=None):
    f = f or MONO; w = w or f.getlength(s) + 50; d.rounded_rectangle((cx - w / 2, cy - 40, cx + w / 2, cy + 40), 14, fill=NAVY + (255,), outline=col, width=5); d.text((cx, cy), s, font=f, fill=col, anchor="mm")
def bubble(d, cx, cy, s, col, w):
    d.rounded_rectangle((cx - w / 2, cy - 42, cx + w / 2, cy + 42), 26, fill=NAVY + (255,), outline=col, width=5); ctext(d, (cx, cy), s, SEMI, col)
def panel(d, col=WHITE): box(d, (70, 650, 1010, 1150), col)
def ground(d, y=1020): d.line([(110, y), (970, y)], fill=DIM, width=5)

# --- satellite helpers
def sat(d, cx, cy, col=WHITE, s=1.0):
    for sg in (-1, 1):
        x0, x1 = sorted((cx + sg * 62 * s, cx + sg * 190 * s)); d.rectangle((x0, cy - 38 * s, x1, cy + 38 * s), fill=(40, 90, 170, 255), outline=col, width=max(3, int(5 * s)))
        for k in (1, 2): d.line([(x0 + k * 43 * s, cy - 38 * s), (x0 + k * 43 * s, cy + 38 * s)], fill=col, width=3)
        d.line([(cx + sg * 42 * s, cy), (cx + sg * 62 * s, cy)], fill=col, width=int(9 * s))
    d.rounded_rectangle((cx - 44 * s, cy - 52 * s, cx + 44 * s, cy + 52 * s), int(12 * s), fill=(34, 46, 84, 255), outline=col, width=max(4, int(7 * s)))
    d.chord((cx - 36 * s, cy + 34 * s, cx + 36 * s, cy + 90 * s), 180, 360, fill=YEL)
def dish(d, cx, cy, col=WHITE, s=1.0):
    """TV dish on a stand, looking up and to the right; (cx, cy) = foot."""
    d.line([(cx, cy), (cx, cy - 80 * s)], fill=col, width=int(12 * s)); d.line([(cx - 45 * s, cy), (cx + 45 * s, cy)], fill=col, width=int(12 * s))
    mx, my = cx, cy - 115 * s; a = math.radians(-45); ux, uy = math.cos(a), math.sin(a); px, py = -uy, ux
    rim = [(mx + px * r * s, my + py * r * s) for r in (-88, 88)]
    bowl = [(mx + px * 88 * math.cos(q) * s - ux * 42 * math.sin(q) * s, my + py * 88 * math.cos(q) * s - uy * 42 * math.sin(q) * s) for q in [math.pi * k / 16 for k in range(17)]]
    d.polygon(bowl, fill=(120, 136, 180, 255), outline=col); d.line(rim, fill=col, width=int(9 * s))
    f_ = (mx + ux * 72 * s, my + uy * 72 * s); d.line([(mx, my), f_], fill=col, width=int(6 * s)); d.ellipse((f_[0] - 12 * s, f_[1] - 12 * s, f_[0] + 12 * s, f_[1] + 12 * s), fill=YEL)
def beam(d, cx, y0, x0, x1, y1, col, a=70): d.polygon([(cx - 14, y0), (cx + 14, y0), (x1, y1), (x0, y1)], fill=col + (a,))
def openlock(d, cx, cy, col, s=1.0):
    d.arc((cx + 6 * s, cy - 46 * s, cx + 50 * s, cy), 180, 360, fill=col, width=max(3, int(7 * s)))
    d.line([(cx + 6 * s, cy - 23 * s), (cx + 6 * s, cy - 2 * s)], fill=col, width=max(3, int(7 * s)))
    d.rounded_rectangle((cx - 34 * s, cy - 6 * s, cx + 34 * s, cy + 40 * s), int(8 * s), fill=col)
def callb(d, cx, cy, s, col, w=200):
    d.rounded_rectangle((cx - w / 2, cy - 34, cx + w / 2, cy + 34), 24, fill=NAVY + (255,), outline=col, width=5); ctext(d, (cx, cy), s, SEMI_S, col)
def handset(d, cx, cy, col, s=1.0):
    phone(d, cx, cy, col, s); d.ellipse((cx - 26 * s, cy - 26 * s, cx + 26 * s, cy + 26 * s), fill=GREEN)

def switch(d, cx, cy, on, s=1.0):
    c = RED if on else GREEN; d.rounded_rectangle((cx - 100 * s, cy - 50 * s, cx + 100 * s, cy + 50 * s), int(50 * s), fill=NAVY + (255,), outline=c, width=8)
    k = cx + (50 if on else -50) * s; d.ellipse((k - 36 * s, cy - 36 * s, k + 36 * s, cy + 36 * s), fill=c)

# --- gear helpers
def gear(d, cx, cy, col, r=50, fill=True):
    pts = []
    for k in range(48):
        a = 2 * math.pi * k / 48; q = r if k % 4 in (0, 1) else r * 0.78; pts.append((cx + q * math.cos(a), cy + q * math.sin(a)))
    d.polygon(pts, fill=col if fill else PANEL + (255,), outline=col); d.ellipse((cx - r * 0.34, cy - r * 0.34, cx + r * 0.34, cy + r * 0.34), fill=NAVY + (255,))
def button(d, cx, cy, col, s=1.0, lab="▲"):
    d.rounded_rectangle((cx - 70 * s, cy - 50 * s, cx + 70 * s, cy + 50 * s), int(20 * s), fill=(34, 46, 84, 255), outline=col, width=6); up = lab == "▲"; q = 24 * s * (1 if up else -1)
    d.polygon([(cx - 26 * s, cy + q * 0.8), (cx + 26 * s, cy + q * 0.8), (cx, cy - q)], fill=col)
def parrot(d, cx, cy, s=1.0):
    d.line([(cx - 90 * s, cy + 92 * s), (cx + 90 * s, cy + 92 * s)], fill=(150, 100, 60, 255), width=int(14 * s))
    d.polygon([(cx - 34 * s, cy + 40 * s), (cx + 6 * s, cy + 60 * s), (cx - 58 * s, cy + 165 * s), (cx - 78 * s, cy + 150 * s)], fill=(60, 120, 230, 255), outline=INK)
    d.ellipse((cx - 56 * s, cy - 50 * s, cx + 46 * s, cy + 92 * s), fill=GREEN, outline=INK, width=4); d.chord((cx - 60 * s, cy - 24 * s, cx + 10 * s, cy + 84 * s), 60, 250, fill=(50, 160, 90, 255), outline=INK)
    d.ellipse((cx - 30 * s, cy - 104 * s, cx + 56 * s, cy - 18 * s), fill=GREEN, outline=INK, width=4)
    d.pieslice((cx + 26 * s, cy - 86 * s, cx + 90 * s, cy - 22 * s), 250, 80, fill=YEL, outline=INK, width=3)
    d.ellipse((cx + 6 * s, cy - 82 * s, cx + 34 * s, cy - 54 * s), fill=WHITE, outline=INK, width=3); d.ellipse((cx + 16 * s, cy - 75 * s, cx + 28 * s, cy - 63 * s), fill=INK)
def recorder(d, cx, cy, col, s=1.0, play=False):
    d.rounded_rectangle((cx - 95 * s, cy - 65 * s, cx + 95 * s, cy + 65 * s), int(16 * s), fill=PANEL + (255,), outline=col, width=6)
    if play: d.polygon([(cx - 26 * s, cy - 36 * s), (cx - 26 * s, cy + 36 * s), (cx + 38 * s, cy)], fill=col)
    else: d.ellipse((cx - 30 * s, cy - 30 * s, cx + 30 * s, cy + 30 * s), fill=col)
def note(d, s, col=DIM): ctext(d, (540, 1100), s, fit(d, s, "Inter-SemiBold.otf", 40, 840), col)

# --- key and lock helpers
BRASS = (214, 170, 70); STEEL = (150, 165, 200)
CUTS = (3, 7, 2, 8, 5)
def prof(u, cuts=CUTS):
    """Depth of the key's top edge at u (units along the blade, 0 = shoulder); None = no key there. Cut k sits at 70 + 62k."""
    if u < 0 or u > 400: return None
    pts = [(0, 0), (36, 0)]
    for k, c in enumerate(cuts):
        x_ = 70 + 62 * k; pts += [(x_ - 9, c * 5.5), (x_ + 9, c * 5.5)]
        n_ = cuts[k + 1] if k + 1 < len(cuts) else 5
        pts.append((x_ + 31, max(0, min(c, n_) * 5.5 - 11)))
    pts += [(372, 26), (400, 52)]
    for (a, ya), (b, yb) in zip(pts, pts[1:]):
        if a <= u <= b: return ya + (yb - ya) * (u - a) / (b - a)
def bkey(d, x, y, s=1.0, col=BRASS, cuts=CUTS, hi=False):
    """House key lying flat, blade to the right; (x, y) = shoulder, middle of the blade."""
    d.rectangle((x - 40 * s, y - 24 * s, x + 6 * s, y + 24 * s), fill=col)
    d.ellipse((x - 190 * s, y - 82 * s, x - 26 * s, y + 82 * s), fill=col, outline=INK, width=4); d.ellipse((x - 168 * s, y - 20 * s, x - 128 * s, y + 20 * s), fill=NAVY + (255,), outline=INK, width=3)
    top = [(x + u * s, y + (-36 + prof(u, cuts)) * s) for u in range(0, 401, 2)]
    d.polygon(top + [(x + 380 * s, y + 36 * s), (x, y + 36 * s)], fill=col, outline=INK)
    d.line([(x + 8 * s, y + 20 * s), (x + 360 * s, y + 20 * s)], fill=(150, 112, 40, 255), width=max(2, int(4 * s)))
    if hi: d.line(top, fill=WHITE, width=5)
def lockview(d, x0, y, ins, s=1.0, hot=()):
    """Cut-away lock. x0 = where the key's shoulder stops, ins = how far the key still has to go. Pins ride on the key's edge."""
    d.rounded_rectangle((x0 + 14 * s, y - 210 * s, x0 + 440 * s, y + 74 * s), int(20 * s), fill=(34, 46, 84, 255), outline=WHITE, width=6)
    d.rectangle((x0 + 14 * s, y - 40 * s, x0 + 420 * s, y + 42 * s), fill=NAVY + (255,))
    bkey(d, x0 - ins, y, s)
    shear = -72
    for k, c in enumerate(CUTS):
        u = 70 + 62 * k; ln = -36 + c * 5.5 - shear; q = prof(u + ins / s); bot = -36 + q if q is not None else 24
        px = x0 + u * s; col = RED if k in hot else YEL; t_ = bot - ln
        d.rectangle((px - 11 * s, y + t_ * s, px + 11 * s, y + (bot - 8) * s), fill=col); d.polygon([(px - 11 * s, y + (bot - 9) * s), (px + 11 * s, y + (bot - 9) * s), (px, y + bot * s)], fill=col)
        d.rectangle((px - 11 * s, y + (t_ - 34) * s, px + 11 * s, y + (t_ - 3) * s), fill=STEEL)
        n_ = 7; a, b = -200, t_ - 36; d.line([(px + (9 if j % 2 else -9) * s, y + (a + (b - a) * j / n_) * s) for j in range(n_ + 1)], fill=DIM, width=3)
def clicktxt(d, x, y, col=YEL, f=None): ctext(d, (x, y), "CLICK!", f or font(XB, 60), col)
def ticks(d, x0, y, pos, col, w=640, h=70):
    d.line([(x0, y), (x0 + w, y)], fill=DIM, width=4)
    for p in pos: d.line([(x0 + p * w, y - h / 2), (x0 + p * w, y + h / 2)], fill=col, width=9)
def musicbox(d, cx, cy, seed, col):
    r = random.Random(seed); d.rounded_rectangle((cx - 170, cy - 75, cx + 100, cy + 75), 26, fill=(150, 112, 40, 255), outline=WHITE, width=5)
    for k in range(5):
        for j in range(2): x_ = cx - 140 + r.randrange(0, 200); y_ = cy - 52 + k * 26; d.ellipse((x_ - 8, y_ - 8, x_ + 8, y_ + 8), fill=col)
    for k in range(5): y_ = cy - 52 + k * 26; d.line([(cx + 104, y_), (cx + 175 - k * 8, y_)], fill=STEEL, width=9)
    d.rectangle((cx + 165, cy - 66, cx + 185, cy + 66), fill=STEEL)
def notes_(d, x, y, hs, col):
    for k, h_ in enumerate(hs):
        a = x + k * 62; b = y - h_; d.ellipse((a - 15, b - 11, a + 13, b + 11), fill=col); d.line([(a + 11, b), (a + 11, b - 58)], fill=col, width=6)
def dogsay(d, cx, cy): dog(d, cx, cy, 0.62, "")

# 0 (C) hook
at(LS(0), LE(0), lambda d: (ctext(d, (540, 335), "THE SOUND", font(XB, 118), WHITE), ctext(d, (540, 450), "OF YOUR KEY", font(XB, 118), RED)), "hook")
def hookpic(d): bkey(d, 390, 690, 1.15); shout(d, 850, 690, RED, 4, 1)
at(LS(0), LE(0), hookpic, "hook-pic", blip=False)
# 1 (C)
at(LS(1), LE(1), sign(["\"it makes a sound?\"", "every time you use it"], WHITE), "q1", blip=False)
# 2 (D) pins
at(LS(2), W_(2, "inside"), head("LISTEN", "CLICK, CLICK, CLICK", "what makes that noise?"), "ls")
at(W_(2, "inside"), W_(2, "the", 2), head("INSIDE THE LOCK", "TINY METAL PINS", "springs push them down"), "pn")
at(W_(2, "the", 2), W_(2, "then"), head("INSIDE THE LOCK", "BUMPS PUSH THEM UP", "as the key slides in"), "up")
at(W_(2, "then"), LE(2), head("INSIDE THE LOCK", "THEN THEY DROP: CLICK", "one click for every drop", RED), "dr")
def lisp(d): panel(d); d.rounded_rectangle((640, 690, 900, 1040), 22, fill=(110, 74, 48, 255), outline=WHITE, width=6); d.ellipse((690, 800, 790, 900), fill=STEEL, outline=INK, width=4); bkey(d, 330, 850, 0.72); clicktxt(d, 330, 735); clicktxt(d, 500, 965, RED); note(d, "a key going into a front door")
at(LS(2), W_(2, "inside"), lisp, "lisp", blip=False)
def lk(ins, txt, hot=(), clk=False):
    def fn(d):
        panel(d); lockview(d, 500, 935, ins, 1.05, hot)
        if clk: clicktxt(d, 270, 745, RED)
        note(d, txt, WHITE)
    return fn
at(W_(2, "inside"), W_(2, "the", 2), lk(218, "a lock, cut open so you can see in"), "lk0", blip=False)
at(W_(2, "the", 2), W_(2, "then"), lk(98, "yellow pins ride along the key's edge"), "lk1", blip=False)
at(W_(2, "then"), LE(2), lk(0, "each drop off a bump makes a tiny noise", (1, 3), True), "lk2", blip=False)
# 3 (D) music box
at(LS(3), W_(3, "put"), head("THINK OF THIS", "A MUSIC BOX", "bumps on a drum play the notes"), "mb")
at(W_(3, "put"), LE(3), head("MOVE THE BUMPS", "DIFFERENT TUNE", "same with the bumps on a key"), "mb2")
def mb1(d): panel(d); musicbox(d, 340, 850, 3, YEL); notes_(d, 640, 890, (0, 40, 10, 70, 30), YEL); note(d, "one pattern of bumps, one tune", WHITE)
def mb2(d): panel(d); musicbox(d, 300, 770, 3, YEL); notes_(d, 620, 800, (0, 40, 10, 70, 30), YEL); musicbox(d, 300, 960, 8, BLUE); notes_(d, 620, 990, (60, 20, 50, 0, 40), BLUE); note(d, "two patterns, two tunes", WHITE)
at(LS(3), W_(3, "put"), mb1, "mb1", blip=False)
at(W_(3, "put"), LE(3), mb2, "mb2p")
# 4 (D) keycode (term 1)
at(LS(4), W_(4, "on"), head("YOUR KEY IS REALLY", "JUST A NUMBER", "how deep is each cut?"), "nu")
at(W_(4, "on"), W_(4, "know"), head("THIS NUMBER IS THE", "KEYCODE", "one digit for the depth of each cut"), "kc")
at(W_(4, "know"), LE(4), head("KNOW THE KEYCODE", "MAKE THE KEY", "the number is the real secret", RED), "mk")
def numk(show):
    def fn(d):
        panel(d); bkey(d, 370, 860, 1.3, hi=True)
        for k, c in enumerate(CUTS):
            x_ = 370 + (70 + 62 * k) * 1.3
            if show: numtag(d, x_, 725, str(c), YEL, MONO, 72); d.line([(x_, 770), (x_, 860 + (-40 + c * 5.5) * 1.3)], fill=YEL, width=4)
            else: arrow(d, (x_, 725), (x_, 860 + (-46 + c * 5.5) * 1.3), YEL, 6)
        note(d, "made-up key: deeper cut, bigger digit" if show else "five cuts, five depths", WHITE)
    return fn
at(LS(4), W_(4, "on"), numk(False), "nk0", blip=False)
at(W_(4, "on"), W_(4, "know"), numk(True), "nk1")
def mkp(d): panel(d); numtag(d, 235, 850, "37285", YEL, MONO, 230); arrow(d, (375, 850), (455, 850), RED, 9); bkey(d, 640, 850, 0.8, RED); note(d, "a cutting machine or 3D printer does the rest", WHITE)
at(W_(4, "know"), LE(4), mkp, "mkp")
# 5 (C)
at(LS(5), LE(5), sign(["CLICKS = NUMBER?", "well, partly"], WHITE), "q5", blip=False)
# 6 (D) side channel (term 2), the study
at(LS(6), W_(6, "team"), head("THIS LEAK IS CALLED A", "SIDE CHANNEL", "a secret that leaks out by accident"), "sc")
at(W_(6, "team"), W_(6, "on"), head("THE STUDY, 2021", "3,600+ KEY INSERTIONS", "National University of Singapore and others"), "st")
at(W_(6, "on"), LE(6), head("SOUND ALONE", "RULED OUT 3 IN 4 KEYS", "on average, for one common lock type", RED), "rl")
def scp(d):
    panel(d); bkey(d, 250, 745, 0.55); d.text((520, 745), "bumps here", font=LBL_S, fill=YEL, anchor="lm")
    ticks(d, 220, 890, (0.05, 0.2, 0.29, 0.5, 0.58, 0.7, 0.93), RED); ctext(d, (540, 985), "clicks at these moments", LBL_S, RED); note(d, "the gaps between clicks hint at the bumps", WHITE)
at(LS(6), W_(6, "team"), scp, "scp", blip=False)
def stp(d): panel(d); d.rounded_rectangle((620, 700, 880, 1040), 22, fill=(110, 74, 48, 255), outline=WHITE, width=6); d.ellipse((670, 810, 770, 910), fill=STEEL, outline=INK, width=4); bkey(d, 560, 860, 0.5); shout(d, 390, 860, RED, 3, -1); handset(d, 215, 850, WHITE, 0.95); micicon(d, 215, 1000, YEL, 0.6); note(d, "phones and special mics, up to 25 feet away", WHITE)
at(W_(6, "team"), W_(6, "on"), stp, "stp")
def minik(d, x_, y_, col, s=0.21): bkey(d, x_, y_, s, col)
def rlp(d):
    panel(d)
    for r_ in range(4):
        for c_ in range(6):
            on = (r_ * 6 + c_) % 4 == 1; minik(d, 185 + c_ * 140, 720 + r_ * 88, YEL if on else OFF)
            if not on: cross(d, 200 + c_ * 140, 720 + r_ * 88, 24)
    note(d, "about 75% crossed off, without seeing the key", WHITE)
at(W_(6, "on"), LE(6), rlp, "rlp")
# 7 (C)
at(LS(7), LE(7), sign(["\"still thousands!\"", "sound isn't enough"], WHITE), "q7", blip=False)
# 8 (D) twist: video
at(LS(8), W_(8, "together"), head("THE TWIST", "ADD A BLURRY VIDEO", "of the key in someone's hand", RED), "vd")
at(W_(8, "together"), W_(8, "and"), head("SOUND + VIDEO", "ABOUT 60 KEYS LEFT", "on average, from tens of thousands", RED), "sx")
at(W_(8, "and"), LE(8), head("6 OF THE 75 KEYS", "UNDER 10 GUESSES LEFT", "few enough to make and try", RED), "tn")
def vdp(d):
    lay = Image.new("RGBA", (520, 260), (0, 0, 0, 0)); bkey(ImageDraw.Draw(lay), 200, 130, 0.62); lay = lay.rotate(12, Image.BICUBIC).filter(ImageFilter.GaussianBlur(7))
    panel(d); d.rounded_rectangle((90 + 60, 700, 660, 1030), 20, fill=(24, 34, 66, 255), outline=WHITE, width=6); d._image.alpha_composite(lay, (150, 735)); d.ellipse((175, 722, 203, 750), fill=RED); d.text((215, 736), "REC", font=SEMI_S, fill=RED, anchor="lm")
    ctext(d, (735, 865), "+", LBL, YEL); micicon(d, 870, 850, YEL, 1.4); ctext(d, (870, 985), "clicks", LBL_S, YEL); note(d, "neither one is enough by itself", WHITE)
at(LS(8), W_(8, "together"), vdp, "vdp", blip=False)
def funnel(rows):
    def fn(d):
        panel(d)
        for k, (a, v, w_, c) in enumerate(rows):
            y_ = 735 + k * 125; d.text((130, y_), a, font=LBL_S, fill=WHITE, anchor="lm"); d.rounded_rectangle((520, y_ - 38, 520 + w_, y_ + 38), 12, fill=c)
            if w_ > 300: d.text((520 + w_ / 2, y_), v, font=LBL_S, fill=NAVY, anchor="mm")
            else: d.text((545 + w_, y_), v, font=LBL_S, fill=c, anchor="lm")
        note(d, "bars not to scale; right key on the list 92% of the time", WHITE)
    return fn
at(W_(8, "together"), W_(8, "and"), funnel((("at the start", "59,207 keys", 430, DIM), ("video only", "about 166", 110, BLUE), ("video + sound", "about 63", 50, RED))), "fn")
def tnp(d):
    panel(d)
    for k in range(9): minik(d, 265 + (k % 3) * 260, 740 + (k // 3) * 110, RED if k == 4 else YEL, 0.38)
    note(d, "one of these could be the one", WHITE)
at(W_(8, "and"), LE(8), tnp, "tnp")
# 9 (C)
at(LS(9), LE(9), sign(["\"do I have to sing?\"", "please don't"], WHITE), "q9", blip=False)
# 10 (D) noise
at(LS(10), W_(10, "neither"), head("DOES NOISE HELP?", "TALKING: NOT REALLY", "the clicks are higher-pitched than voices", RED), "n1")
at(W_(10, "neither"), W_(10, "you"), head("DOES NOISE HELP?", "BARKING: NOT REALLY", "same problem", RED), "n2")
at(W_(10, "you"), LE(10), head("WHAT DOES HELP?", "OTHER KEYS JINGLING", "they sound just like the clicks", GREEN), "n3")
def tkp(d): panel(d); person(d, 270, 860, WHITE, 1.2); bubble(d, 590, 780, "la la la!", WHITE, 280); ticks(d, 430, 930, (0.05, 0.25, 0.38, 0.65, 0.9), YEL, 480); note(d, "the clicks still stand out", WHITE)
at(LS(10), W_(10, "neither"), tkp, "tkp", blip=False)
def dgp(d): panel(d); dog(d, 300, 1020, 0.85, "REX"); bubble(d, 690, 760, "woof! woof!", WHITE, 300); ticks(d, 540, 920, (0.05, 0.25, 0.38, 0.65, 0.9), YEL, 400); note(d, "the clicks still stand out", WHITE)
at(W_(10, "neither"), W_(10, "you"), dgp, "dgp")
def ring(d, cx, cy, s=1.0):
    for a, c in ((62, STEEL), (90, BRASS), (118, (200, 120, 90))):
        z = int(620 * s); lay = Image.new("RGBA", (z, z), (0, 0, 0, 0)); bkey(ImageDraw.Draw(lay), z / 2 + 215 * s * 0.75, z / 2, 0.62 * s * 0.75, c, (4, 1, 6, 3, 7) if c == STEEL else CUTS)
        lay = lay.rotate(-a, Image.BICUBIC); d._image.alpha_composite(lay, (int(cx - z / 2), int(cy - z / 2)))
    d.ellipse((cx - 72 * s, cy - 72 * s, cx + 72 * s, cy + 72 * s), outline=WHITE, width=int(12 * s))
def jgp(d): panel(d); ring(d, 290, 765, 1.0); ticks(d, 510, 870, (0.03, 0.08, 0.13, 0.2, 0.26, 0.31, 0.4, 0.45, 0.52, 0.58, 0.66, 0.71, 0.8, 0.86, 0.93), RED, 440); ctext(d, (730, 965), "which click is which?", SEMI, RED); note(d, "harder, but not impossible", WHITE)
at(W_(10, "you"), LE(10), jgp, "jgp")
# 11 (D) reality check, 2008
at(LS(11), W_(11, "but"), head("REALITY CHECK", "A LAB TEST", "with keys the team bought itself", GREEN), "rc")
at(W_(11, "but"), LE(11), head("ALREADY IN 2008", "KEYS FROM PHOTOS", "another team needed only a picture", RED), "ph")
def rcp(d): panel(d); d.rounded_rectangle((420, 690, 660, 1010), 20, fill=(110, 74, 48, 255), outline=GREEN, width=7); lock(d, 540, 850, GREEN, 1.7); note(d, "we found no real break-in that used this", WHITE)
at(LS(11), W_(11, "but"), rcp, "rcp", blip=False)
def php(d): panel(d); d.rectangle((150, 710, 560, 1010), fill=PAPER + (255,), outline=INK, width=4); d.rectangle((172, 732, 538, 960), fill=(60, 90, 120, 255)); bkey(d, 305, 848, 0.5); arrow(d, (590, 860), (680, 860), RED, 9); numtag(d, 830, 860, "37285", RED, MONO, 230); note(d, "best with a sharp photo of a key lying flat", WHITE)
at(W_(11, "but"), LE(11), php, "php")
# 12 (C) fix
at(LS(12), LE(12), sign(["NO KEYS IN PHOTOS", "a bunch beats a single key"], GREEN, 400), "fix")
def fixpic(d): ring(d, 330, 590, 0.85); d.rounded_rectangle((590, 590, 850, 780), 24, fill=PANEL + (255,), outline=WHITE, width=7); d.ellipse((660, 625, 780, 745), outline=WHITE, width=9); cross(d, 720, 685, 95)
at(LS(12), LE(12), fixpic, "fixpic", blip=False)
# 13 (C) end card
at(LS(13), TOTAL + 1, lambda d: (ctext(d, (540, 420), "FOLLOW", font(XB, 130), YEL), ctext(d, (540, 545), "◆ 0xLore", ImageFont.truetype(MONOF, 64), WHITE)), "follow")
# ------------------------------------------------------------------ captions (auto-fit)
chunks, cur = [], []
for i, w in enumerate(words):
    cur.append(w)
    if len(cur) == 3 or w["pause"] or re.search(r"[.?!,]$", w["text"]) or i == len(words) - 1 or words[i + 1]["line"] != w["line"]:
        chunks.append(cur); cur = []
_m = ImageDraw.Draw(Image.new("RGB", (10, 10)))
def cap_text(w): return w["text"] if "0xLore" in w["text"] else w["text"].upper()
CAPFONT = {}
for ci, c in enumerate(chunks):
    size = 78
    while size > 50:
        f = font(XB, size)
        if sum(_m.textlength(cap_text(w) + " ", font=f) for w in c) - _m.textlength(" ", font=f) <= CAP_MAXW: break
        size -= 2
    CAPFONT[ci] = font(XB, size)
    wtot = sum(_m.textlength(cap_text(w) + " ", font=CAPFONT[ci]) for w in c)
    if wtot - _m.textlength(" ", font=CAPFONT[ci]) > CAP_MAXW: QA.append(f"caption too wide: {' '.join(cap_text(w) for w in c)}")

# ------------------------------------------------------------------ mode mix
def dmix(t):
    v = 0.0
    for li, L_ in enumerate(LINES):
        if L_[1] == "D":
            a, b = L_[3], L_[4]
            nxt_d = li + 1 < len(LINES) and LINES[li + 1][1] == "D"
            prv_d = li > 0 and LINES[li - 1][1] == "D"
            lo = a if prv_d else a - 0.25; hi = b if nxt_d else b + 0.05
            if lo <= t < hi:
                v = max(v, min(1 if prv_d else ease((t - lo) / 0.3), 1 if nxt_d else ease((hi - t + 0.25) / 0.3)))
    return v
def ease(x): x = min(max(x, 0), 1); return 1 - (1 - x) ** 3

# ------------------------------------------------------------------ QA (before render)
def qa_timeline():
    step = 1 / FPS; t = 0; empty = 0
    while t < TOTAL:
        active = [e for e in EL if e[0] <= t < e[1]]
        if dmix(t) > 0.5 and not active:
            empty += step
            if empty > 0.25: QA.append(f"diagram screen empty around {t:.2f}s"); empty = -1e9
        else: empty = 0 if empty >= 0 else empty
        t += step
    # flicker: an overlay ends and the next one in the same slot starts > 1 frame later within the same line
    ends = sorted(EL, key=lambda e: e[1])
    for e in EL:
        for o in EL:
            if o is e: continue
            ov = not (o[4][2] < e[4][0] or o[4][0] > e[4][2] or o[4][3] < e[4][1] or o[4][1] > e[4][3])
            gap = o[0] - e[1]
            if ov and 0 < gap < 0.6 and line_at(e[1] - 0.01) == line_at(o[0]):
                QA.append(f"flicker: '{e[5]}' ends {gap:.2f}s before '{o[5]}' starts in the same place")
    first_visual = min(e[0] for e in EL)
    first_word = words[0]["start"]
    hook_word = W_(0, "key")
    if hook_word > 1.5: QA.append(f"hook number lands at {hook_word:.2f}s (> 1.5s)")
    if first_word > 0.5: QA.append(f"first word at {first_word:.2f}s")
    if TOTAL - VOICE_END > 1.8: QA.append(f"end tail {TOTAL - VOICE_END:.2f}s")
    if TOTAL > 90: QA.append(f"too long: {TOTAL:.1f}s")
qa_timeline()

# ------------------------------------------------------------------ audio mix + loudness
for b in BLIPS: add(BLIP, b)
music = pad / np.max(np.abs(pad)) * 0.07 + pulse * 0.06
fade = np.clip(np.minimum(tt / 0.6, (TOTAL - tt) / 1.0), 0, 1)
mix = (music + sfx) * fade; mix[:len(voice)] += voice
meter = pyln.Meter(SR); lufs = meter.integrated_loudness(mix)
mix = pyln.normalize.loudness(mix, lufs, -13.0)
peak = np.max(np.abs(mix))
if peak > 0.89: mix = np.tanh(mix / 0.89 * 1.0) * 0.89      # soft limit to ~ -1 dBTP
WAV = os.path.join(WORK, "2026-12-31-sound-of-your-key.wav"); sf.write(WAV, mix, SR)

# ------------------------------------------------------------------ frame render
def wm():
    f = ImageFont.truetype(MONOF, 38); im = Image.new("RGBA", (240, 56), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.polygon([(12, 28), (28, 12), (44, 28), (28, 44)], fill=YEL + (180,)); d.text((58, 28), "0xLore", font=f, fill=WHITE + (180,), anchor="lm"); return im
WM = wm()

def render(fi):
    t = fi / FPS; k = dmix(t)
    im = BG.copy() if k < 0.01 else Image.blend(BG, BG_DIM, k)
    ch, pos = chars_layer(t, fi, 1 - 0.40 * k, FEET + 120 * k); im.alpha_composite(ch, pos)
    if k > 0.01:
        im.alpha_composite(SCREEN if k >= 1 else Image.fromarray((np.array(SCREEN) * np.array([1, 1, 1, k])).astype(np.uint8)))
    for a, b, lay, p, bb, name in EL:
        if a <= t < b:
            e = ease((t - a) / 0.25); l2 = lay
            if e < 1:
                s_ = 0.88 + 0.12 * e; l2 = lay.resize((max(1, int(lay.width * s_)), max(1, int(lay.height * s_))))
                al = np.array(l2); al[..., 3] = (al[..., 3] * e).astype(np.uint8); l2 = Image.fromarray(al)
            im.alpha_composite(l2, (p[0] + (lay.width - l2.width) // 2, p[1] + (lay.height - l2.height) // 2))
    spk = next((s for s, a, b, _ in turns if a - 0.2 <= t < b + 0.3), None)
    z = 1 + (0.05 if spk else 0.02) * (1 - k)
    tx = STYLE[spk]["x"] if spk else 540
    cx = 540 + (tx - 540) * 0.3 * (1 - k)
    if z > 1.001:
        cw, chh = int(W / z), int(H / z); x0 = int(min(max(cx - cw / 2, 0), W - cw)); y0 = int((H - chh) * 0.6)
        im = im.crop((x0, y0, x0 + cw, y0 + chh)).resize((W, H), Image.BILINEAR)
    for bt in BOOMS:
        if 0 <= t - bt < 0.3:
            amp = 10 * (1 - (t - bt) / 0.3); im = Image.fromarray(np.roll(np.array(im), int(amp * math.sin(t * 80)), 1))
    im.alpha_composite(WM, ((W - WM.width) // 2, 150))
    d = ImageDraw.Draw(im); d.rectangle((0, 0, int(W * t / TOTAL), 10), fill=YEL)
    ci = next((i for i, c in enumerate(chunks) if c[0]["start"] - 0.05 <= t < c[-1]["end"] + 0.2), None)
    if ci is not None:
        c = chunks[ci]; f = CAPFONT[ci]; texts = [cap_text(w) for w in c]; widths = [d.textlength(s + " ", font=f) for s in texts]
        x_ = (W - (sum(widths) - d.textlength(" ", font=f))) / 2
        for w, s, wd in zip(c, texts, widths):
            if t >= w["start"] - 0.05:
                pop = ease((t - w["start"] + 0.05) / 0.12)
                d.text((x_, CAP_Y - int(205 * k) + int(10 * (1 - pop))), s, font=f, fill=YEL if w["key"] else WHITE, stroke_width=8, stroke_fill=INK)
            x_ += wd
    return im.convert("RGB").tobytes()


def make_cover(path):
    im = BG.copy()
    band = Image.new("RGBA", (W, H), (0, 0, 0, 0)); ImageDraw.Draw(band).rectangle((0, 250, W, 1150), fill=(8, 10, 30, 215))
    im.alpha_composite(band.filter(ImageFilter.GaussianBlur(30)))
    lay = Image.new("RGBA", (W * SS, H * SS), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    tsur = (SURPRISE[0][0] + SURPRISE[0][1]) / 2
    while (tsur + 540 / 300) % 3.7 < 0.2: tsur += 0.25
    old = dict(STYLE["rio"]); STYLE["rio"]["x"] = 540; draw_char(d, "rio", tsur, int(tsur * FPS)); STYLE["rio"].update(old)
    bb = lay.getbbox(); cr = lay.crop(bb); sc = 1.0
    cr = cr.resize((int(cr.width * sc / SS), int(cr.height * sc / SS)), Image.LANCZOS)
    im.alpha_composite(cr, (540 - cr.width // 2 + 40, H - cr.height + 60))

    lay2 = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d2 = ImageDraw.Draw(lay2)
    ctext(d2, (540, 385), "THE SOUND", font(XB, 134), WHITE)
    ctext(d2, (540, 515), "OF YOUR KEY", font(XB, 128), RED)
    bkey(d2, 360, 780, 1.25); shout(d2, 865, 780, RED, 4, 1); ctext(d2, (590, 660), "CLICK!", font(XB, 74), YEL)
    ctext(d2, (540, 1115), "◆ 0xLore", ImageFont.truetype(MONOF, 50), WHITE)
    bb2 = lay2.getbbox()
    if bb2[1] < 285 or bb2[3] > 1635: QA.append(f"cover text outside 4:5 centre crop: {bb2}")
    if bb2[0] < 60 or bb2[2] > 1020: QA.append(f"cover text too close to the sides: {bb2}")
    g = lay2.filter(ImageFilter.GaussianBlur(16)); im.alpha_composite(g); im.alpha_composite(lay2)
    im.convert("RGB").save(path, quality=92)
if __name__ == "__main__":
    make_cover(COVER)
    if os.environ.get("PREVIEW"):      # one still per overlay, no video
        print("\n".join(QA) or "QA ok"); ts = sorted({round((e[0] + min(e[1], TOTAL)) / 2, 2) for e in EL})
        for q in ts: Image.frombytes("RGB", (W, H), render(int(q * FPS))).resize((360, 640)).save(os.path.join(os.environ["PREVIEW"], f"{q:06.2f}.png"))
        sys.exit()
    if QA:
        print("QA FAILED:"); [print(" -", q) for q in QA]; sys.exit(2)
    print("QA pre-render: PASS")
    ff = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}",
                           "-r", str(FPS), "-i", "-", "-i", WAV, "-c:v", "libx264", "-preset", "medium", "-crf", "18",
                           "-pix_fmt", "yuv420p", "-profile:v", "high", "-vf", "setsar=1", "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-ac", "2",
                           "-shortest", "-movflags", "+faststart", OUT], stdin=subprocess.PIPE)
    with Pool(4) as p:
        for buf in p.imap(render, range(NF), chunksize=8): ff.stdin.write(buf)
    ff.stdin.close(); ff.wait(); print("done", OUT, NF)
