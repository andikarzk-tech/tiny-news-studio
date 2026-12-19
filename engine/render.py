import cairocffi as cairo, math, json, random, subprocess, os, sys
import numpy as np, soundfile as sf

W, H, FPS = 1080, 1920, 30
_sc = cairo.Context.scale
cairo.Context.scale = lambda self, a, b=None: _sc(self, max(a, 1e-3), max(a if b is None else b, 1e-3))
durs = json.load(open("durs.json"))
END = 1.4
LINES = [
    "Breaking news! I'm live inside your stomach... and you just ate a chili.",
    "See this? Capsaicin. It's not actually hot. It's hacking your heat sensors into screaming: FIRE!",
    "Your brain panics. Sweat. Tears. And a rush of endorphins. That's why spicy food feels weirdly good.",
    "But relax. Your stomach is fine. It's coated in mucus, built to survive acid stronger than lemon juice.",
    "Field tip: water won't help. Capsaicin hides in fat. Grab some milk.",
    "Back to you in the studio. Wait... what's that? INCOMING COFFEE!",
]
BANNERS = ["LIVE: INSIDE YOUR STOMACH", "CAPSAICIN IS NOT ACTUALLY HOT", "BRAIN STATUS: PANIC",
           "STOMACH STATUS: TOTALLY FINE", "FIELD TIP: DRINK MILK", "ALERT: COFFEE INBOUND", "ALERT: COFFEE INBOUND"]
HOT = {"CHILI", "CAPSAICIN.", "FIRE!", "HOT.", "ENDORPHINS.", "MUCUS,", "MILK.", "FAT.", "COFFEE!", "FINE.", "PANICS."}

# ---------- audio envelope for lip sync ----------
env = []
for i in range(6):
    a, sr = sf.read(f"line{i}.wav")
    n = int(round(durs[i] * FPS))
    hop = len(a) / n
    e = [float(np.sqrt(np.mean(a[int(k*hop):int((k+1)*hop)]**2) + 1e-9)) for k in range(n)]
    env.append(e)
mx = max(max(e) for e in env)
env = [[min(1, v / (mx * 0.6)) for v in e] for e in env]

def rr(c, x, y, w, h, r):
    c.new_sub_path()
    c.arc(x+w-r, y+r, r, -math.pi/2, 0); c.arc(x+w-r, y+h-r, r, 0, math.pi/2)
    c.arc(x+r, y+h-r, r, math.pi/2, math.pi); c.arc(x+r, y+r, r, math.pi, 1.5*math.pi)
    c.close_path()

def rgb(c, h, a=1):
    h = h.lstrip('#'); c.set_source_rgba(int(h[0:2],16)/255, int(h[2:4],16)/255, int(h[4:6],16)/255, a)

def text(c, s, x, y, size, fill="#ffffff", stroke="#000000", sw=10, anchor="c", bold=True):
    c.select_font_face("DejaVu Sans", cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD if bold else cairo.FONT_WEIGHT_NORMAL)
    c.set_font_size(size)
    xb, yb, ew, eh, xa, ya = c.text_extents(s)
    tx = x - ew/2 - xb if anchor == "c" else (x if anchor == "l" else x - ew)
    ty = y - eh/2 - yb
    c.move_to(tx, ty); c.text_path(s)
    if stroke:
        rgb(c, stroke); c.set_line_width(sw); c.set_line_join(cairo.LINE_JOIN_ROUND); c.stroke_preserve()
    rgb(c, fill); c.fill()
    return ew

def twidth(c, s, size):
    c.select_font_face("DejaVu Sans", cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); c.set_font_size(size)
    return c.text_extents(s)[4]

# ---------- static background (stomach wall) ----------
bg = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
b = cairo.Context(bg)
g = cairo.RadialGradient(W/2, H*0.45, 80, W/2, H*0.45, 1250)
g.add_color_stop_rgb(0, 0.98, 0.55, 0.58); g.add_color_stop_rgb(0.55, 0.85, 0.27, 0.36); g.add_color_stop_rgb(1, 0.35, 0.05, 0.12)
b.set_source(g); b.paint()
random.seed(3)
for k in range(15):  # rugae folds
    y0 = -100 + k * 150
    b.move_to(-50, y0)
    for xx in range(0, W + 120, 120):
        b.line_to(xx, y0 + 40*math.sin(xx/170 + k*1.7) + 25*math.sin(xx/63 + k))
    b.set_line_cap(cairo.LINE_CAP_ROUND); b.set_line_join(cairo.LINE_JOIN_ROUND)
    rgb(b, "#7a1028", 0.35); b.set_line_width(34); b.stroke_preserve()
    rgb(b, "#ffb3b8", 0.18); b.set_line_width(10); b.stroke()
vg = cairo.RadialGradient(W/2, H/2, 500, W/2, H/2, 1150)
vg.add_color_stop_rgba(0, 0, 0, 0, 0); vg.add_color_stop_rgba(1, 0.1, 0, 0.02, 0.75)
b.set_source(vg); b.paint()

bubbles = [(random.uniform(0, W), random.uniform(0, H), random.uniform(8, 26), random.uniform(20, 60)) for _ in range(28)]

# ---------- characters & props ----------
def reporter(c, x, y, t, talk, look=0.0, scared=0.0):
    bob = math.sin(t*6)*6
    c.save(); c.translate(x, y + bob)
    # shadow
    rgb(c, "#3a0010", 0.35); c.save(); c.scale(1, 0.25); c.arc(0, 1180, 110, 0, 2*math.pi); c.fill(); c.restore()
    # boots
    for dx in (-45, 45):
        rgb(c, "#222222"); rr(c, dx-32, 250, 64, 50, 18); c.fill()
    # coat
    c.move_to(-85, 40); c.line_to(85, 40); c.line_to(120, 260); c.line_to(-120, 260); c.close_path()
    rgb(c, "#ffd21f"); c.fill_preserve(); rgb(c, "#b8900a"); c.set_line_width(6); c.stroke()
    rgb(c, "#b8900a"); c.set_line_width(5)
    for yy in (100, 160, 215): c.arc(0, yy, 6, 0, 2*math.pi); c.fill()
    # arm with mic
    mic_y = -10 - 10*talk
    c.set_line_width(26); c.set_line_cap(cairo.LINE_CAP_ROUND); rgb(c, "#e6b800")
    c.move_to(70, 80); c.line_to(130, mic_y + 40); c.stroke()
    rgb(c, "#444444"); c.set_line_width(14); c.move_to(135, mic_y + 40); c.line_to(150, mic_y - 30); c.stroke()
    rgb(c, "#cc0000"); rr(c, 128, mic_y - 22, 44, 34, 6); c.fill()
    rgb(c, "#111111"); c.arc(152, mic_y - 55, 30, 0, 2*math.pi); c.fill()
    rgb(c, "#555555"); c.arc(144, mic_y - 63, 9, 0, 2*math.pi); c.fill()
    # other arm
    rgb(c, "#e6b800"); c.set_line_width(26)
    c.move_to(-70, 80); c.line_to(-115 - 30*scared, 170 - 140*scared); c.stroke()
    # hood + head
    rgb(c, "#ffd21f"); c.arc(0, -40, 112, 0, 2*math.pi); c.fill_preserve(); rgb(c, "#b8900a"); c.set_line_width(6); c.stroke()
    rgb(c, "#ffcfa3"); c.arc(0, -30, 88, 0, 2*math.pi); c.fill()
    # eyes
    blink = 0.12 if (t % 3.1) < 0.12 else 1.0
    er = 20 + 8*scared
    for dx in (-32, 32):
        rgb(c, "#ffffff"); c.save(); c.translate(dx, -45); c.scale(1, blink); c.arc(0, 0, er, 0, 2*math.pi); c.restore(); c.fill()
        if blink > 0.5:
            rgb(c, "#1a1a1a"); c.arc(dx + 6*look, -45 - 4*abs(look), 10, 0, 2*math.pi); c.fill()
    # cheeks
    rgb(c, "#ff8a8a", 0.6)
    for dx in (-55, 55): c.arc(dx, -5, 13, 0, 2*math.pi); c.fill()
    # mouth
    mo = 6 + 34*talk + 20*scared
    rgb(c, "#7a1020"); c.save(); c.translate(0, 8); c.scale(1, max(0.2, mo/26)); c.arc(0, 0, 20, 0, 2*math.pi); c.restore(); c.fill()
    # press badge
    rgb(c, "#ffffff"); rr(c, -60, 120, 70, 40, 6); c.fill()
    text(c, "PRESS", -25, 140, 18, "#cc0000", None)
    c.restore()

def chili(c, x, y, s, ang):
    c.save(); c.translate(x, y); c.rotate(ang); c.scale(s, s)
    c.move_to(-120, -10); c.curve_to(-60, -70, 90, -50, 140, 60); c.curve_to(60, 10, -40, 50, -120, 20); c.close_path()
    g = cairo.LinearGradient(0, -60, 0, 60); g.add_color_stop_rgb(0, 1, 0.25, 0.15); g.add_color_stop_rgb(1, 0.65, 0.02, 0.02)
    c.set_source(g); c.fill_preserve(); rgb(c, "#5a0000"); c.set_line_width(5); c.stroke()
    rgb(c, "#ffffff", 0.45); c.set_line_width(8); c.set_line_cap(cairo.LINE_CAP_ROUND)
    c.move_to(-70, -22); c.curve_to(-30, -45, 30, -40, 70, -10); c.stroke()
    rgb(c, "#2e8b2e"); c.set_line_width(18); c.move_to(-118, 5); c.curve_to(-150, 0, -165, -30, -150, -60); c.stroke()
    c.restore()

def receptor(c, x, y, heat, t):
    c.save(); c.translate(x, y)
    rgb(c, "#ffc0c8"); c.set_line_width(12); c.set_line_cap(cairo.LINE_CAP_ROUND)
    c.move_to(0, 60); c.line_to(0, -10); c.stroke()
    col = (1, 0.85 - 0.6*heat, 0.85 - 0.8*heat)
    if heat > 0.3:
        c.set_source_rgba(1, 0.4, 0, 0.35*heat); c.arc(0, -30, 60 + 10*math.sin(t*20), 0, 2*math.pi); c.fill()
    c.set_source_rgb(*col); c.arc(0, -30, 32, 0, 2*math.pi); c.fill_preserve(); rgb(c, "#7a1028"); c.set_line_width(5); c.stroke()
    rgb(c, "#1a1a1a")
    for dx in (-11, 11): c.arc(dx, -36, 5 + 3*heat, 0, 2*math.pi); c.fill()
    c.arc(0, -18, 4 + 8*heat, 0, 2*math.pi); c.fill()
    c.restore()

def flame(c, x, y, s, t):
    c.save(); c.translate(x, y); c.scale(s, s*(1 + 0.08*math.sin(t*25)))
    for col, k in (("#ff3b00", 1.0), ("#ffb000", 0.65), ("#fff3a0", 0.32)):
        c.save(); c.scale(k, k)
        c.move_to(0, 60); c.curve_to(-60, 50, -55, -10, -20, -40); c.curve_to(-10, -10, 5, -20, 0, -90)
        c.curve_to(50, -40, 60, 40, 0, 60); c.close_path(); rgb(c, col); c.fill(); c.restore()
    c.restore()

def brain(c, x, y, s, t, shake):
    c.save(); c.translate(x + shake*math.sin(t*60)*8, y); c.scale(s, s)
    rgb(c, "#ff9ec4")
    for (dx, dy, r) in [(-60, -20, 70), (0, -50, 75), (60, -20, 70), (-30, 30, 65), (40, 30, 65)]:
        c.arc(dx, dy, r, 0, 2*math.pi); c.fill()
    rgb(c, "#c2457a"); c.set_line_width(7); c.set_line_cap(cairo.LINE_CAP_ROUND)
    for (a1, b1, a2, b2) in [(-90, -40, -40, -70), (10, -100, 20, -30), (50, -60, 100, -40), (-80, 20, -20, 50), (30, 10, 70, 60)]:
        c.move_to(a1, b1); c.curve_to((a1+a2)/2, b1-20, (a1+a2)/2, b2+20, a2, b2); c.stroke()
    for dx in (-30, 30):
        rgb(c, "#ffffff"); c.arc(dx, 5, 22, 0, 2*math.pi); c.fill()
        rgb(c, "#111111"); c.arc(dx, 5, 8, 0, 2*math.pi); c.fill()
    rgb(c, "#7a1020"); c.save(); c.translate(0, 55); c.scale(1, 0.8); c.arc(0, 0, 20, 0, 2*math.pi); c.restore(); c.fill()
    c.restore()

def drop(c, x, y, s, col):
    c.save(); c.translate(x, y); c.scale(s, s)
    c.move_to(0, -50); c.curve_to(30, -10, 35, 10, 35, 20); c.arc(0, 20, 35, 0, math.pi); c.curve_to(-35, 10, -30, -10, 0, -50)
    rgb(c, col); c.fill_preserve(); rgb(c, "#ffffff", 0.8); c.set_line_width(4); c.stroke()
    c.restore()

def star(c, x, y, r, col):
    c.move_to(x, y - r)
    for k in range(1, 10):
        a = -math.pi/2 + k*math.pi/5; rr_ = r if k % 2 == 0 else r*0.45
        c.line_to(x + rr_*math.cos(a), y + rr_*math.sin(a))
    c.close_path(); rgb(c, col); c.fill_preserve(); rgb(c, "#a06a00"); c.set_line_width(4); c.stroke()

def lemon(c, x, y, s):
    c.save(); c.translate(x, y); c.scale(s, s)
    c.save(); c.scale(1.25, 1); c.arc(0, 0, 70, 0, 2*math.pi); c.restore()
    rgb(c, "#ffe233"); c.fill_preserve(); rgb(c, "#b89b00"); c.set_line_width(6); c.stroke()
    rgb(c, "#ffffff", 0.5); c.save(); c.scale(1.2, 0.6); c.arc(-20, -40, 22, 0, 2*math.pi); c.restore(); c.fill()
    c.restore()

def flask(c, x, y, s, t):
    c.save(); c.translate(x, y); c.scale(s, s)
    c.move_to(-25, -90); c.line_to(25, -90); c.line_to(25, -30); c.line_to(80, 70); c.curve_to(85, 90, 75, 95, 60, 95)
    c.line_to(-60, 95); c.curve_to(-75, 95, -85, 90, -80, 70); c.line_to(-25, -30); c.close_path()
    rgb(c, "#ffffff", 0.35); c.fill_preserve(); rgb(c, "#ffffff"); c.set_line_width(6); c.stroke()
    c.move_to(-55, 20); c.line_to(55, 20); c.line_to(80, 70); c.curve_to(85, 90, 75, 95, 60, 95); c.line_to(-60, 95)
    c.curve_to(-75, 95, -85, 90, -80, 70); c.close_path(); rgb(c, "#9dff3a", 0.9); c.fill()
    for k in range(4):
        yy = 80 - ((t*60 + k*30) % 90); rgb(c, "#ffffff", 0.7); c.arc(-30 + k*20, yy, 6, 0, 2*math.pi); c.fill()
    c.restore()

def glass(c, x, y, s):
    c.save(); c.translate(x, y); c.scale(s, s)
    c.move_to(-60, -90); c.line_to(60, -90); c.line_to(48, 90); c.line_to(-48, 90); c.close_path()
    rgb(c, "#bfe9ff", 0.35); c.fill_preserve(); rgb(c, "#ffffff"); c.set_line_width(6); c.stroke()
    c.move_to(-55, -30); c.line_to(55, -30); c.line_to(48, 90); c.line_to(-48, 90); c.close_path(); rgb(c, "#4fb3ff", 0.8); c.fill()
    c.restore()

def carton(c, x, y, s):
    c.save(); c.translate(x, y); c.scale(s, s)
    rgb(c, "#ffffff"); c.rectangle(-60, -40, 120, 140); c.fill_preserve(); rgb(c, "#2a62c9"); c.set_line_width(6); c.stroke()
    c.move_to(-60, -40); c.line_to(0, -100); c.line_to(60, -40); c.close_path(); rgb(c, "#e8f0ff"); c.fill_preserve(); rgb(c, "#2a62c9"); c.stroke()
    rgb(c, "#2a62c9"); c.rectangle(-60, 20, 120, 40); c.fill()
    text(c, "MILK", 0, 40, 30, "#ffffff", None)
    c.restore()

def mark(c, x, y, ok, p):
    c.save(); c.translate(x, y); c.scale(p, p)
    rgb(c, "#1fbf4a" if ok else "#e01b1b"); c.arc(0, 0, 50, 0, 2*math.pi); c.fill()
    rgb(c, "#ffffff"); c.set_line_width(14); c.set_line_cap(cairo.LINE_CAP_ROUND)
    if ok: c.move_to(-22, 2); c.line_to(-5, 20); c.line_to(25, -18)
    else: c.move_to(-20, -20); c.line_to(20, 20); c.move_to(20, -20); c.line_to(-20, 20)
    c.stroke(); c.restore()

def ease(x): x = max(0, min(1, x)); return 1 - (1 - x)**3
def pop(x): x = max(0, min(1, x)); return 0 if x <= 0 else (1 + 0.25*math.sin(x*math.pi)) * ease(x*1.5) if x < 1 else 1

# ---------- captions ----------
def chunks(line, dur):
    words = line.upper().split()
    groups, cur = [], []
    for w in words:
        cur.append(w)
        if len(" ".join(cur)) > 14 or w.endswith(('.', '!', '?', ',', ':')):
            groups.append(cur); cur = []
    if cur: groups.append(cur)
    total = sum(len(" ".join(g)) + 4 for g in groups)
    speak = dur - 0.3
    out, t0 = [], 0.0
    for g in groups:
        d = speak * (len(" ".join(g)) + 4) / total
        out.append((t0, t0 + d, g)); t0 += d
    return out

CH = [chunks(LINES[i], durs[i]) for i in range(6)]

def caption(c, si, lt):
    if si >= 6: return
    for (a, z, g) in CH[si]:
        if a <= lt < z or (lt >= z and (a, z, g) == CH[si][-1]):
            k = pop((lt - a) / 0.12)
            size = 92
            while sum(twidth(c, w + " ", size) for w in g) > W - 90: size -= 4
            ws = [twidth(c, w + " ", size) for w in g]
            tot = sum(ws); x = W/2 - tot/2
            c.save(); c.translate(W/2, 850); c.scale(0.85 + 0.15*k, 0.85 + 0.15*k); c.translate(-W/2, -850)
            for w, ww in zip(g, ws):
                col = "#ffe100" if w in HOT else "#ffffff"
                text(c, w, x, 850, size, col, "#000000", 16, anchor="l")
                x += ww
            c.restore()
            return

# ---------- HUD ----------
def hud(c, t, si):
    if int(t*2) % 2 == 0 or si >= 5:
        rgb(c, "#e01b1b"); rr(c, 50, 110, 170, 70, 12); c.fill()
        rgb(c, "#ffffff"); c.arc(85, 145, 12, 0, 2*math.pi); c.fill()
        text(c, "LIVE", 150, 145, 40, "#ffffff", None)
    else:
        rgb(c, "#e01b1b", 0.6); rr(c, 50, 110, 170, 70, 12); c.fill()
        text(c, "LIVE", 150, 145, 40, "#ffffff", None)
    rgb(c, "#0b1d4a", 0.9); rr(c, 700, 110, 330, 70, 12); c.fill()
    text(c, "TINY NEWS", 865, 145, 40, "#ffe100", None)
    # lower third
    rgb(c, "#e01b1b"); c.rectangle(0, 1490, 300, 90); c.fill()
    text(c, "BREAKING", 150, 1535, 42, "#ffffff", None)
    rgb(c, "#0b1d4a", 0.95); c.rectangle(300, 1490, W - 300, 90); c.fill()
    s = BANNERS[min(si, 6)]
    size = 44
    while twidth(c, s, size) > W - 340 and size > 26: size -= 2
    text(c, s, 320, 1535, size, "#ffffff", None, anchor="l")
    rgb(c, "#ffe100"); c.rectangle(0, 1580, W, 46); c.fill()
    tick = "YOUR STOMACH  -  REPORTING FROM 0.001 METERS TALL  -  SPICY CONDITIONS EXPECTED  -  "
    c.save(); c.rectangle(0, 1580, W, 46); c.clip()
    off = (t * 160) % twidth(c, tick, 28)
    text(c, tick*3, -off, 1603, 28, "#0b1d4a", None, anchor="l", bold=True)
    c.restore()

# ---------- scene drawing ----------
def scene(c, si, lt, t, dur):
    e = env[si][min(len(env[si]) - 1, int(lt*FPS))] if si < 6 else 0
    rx, ry, look, scared = 330, 1175, 0.3, 0.0
    shake = 0
    if si == 0:
        fall = ease(lt / 1.4)
        cy = -200 + fall*(560 + 200)
        if lt > 1.4:
            rp = (lt - 1.4)
            for k in range(3):
                r = 80 + (rp*300 + k*90) % 300
                rgb(c, "#ffffff", max(0, 0.5 - r/700)); c.set_line_width(8); c.save(); c.scale(1, 0.35); c.arc(720, (cy + 100)/0.35, r, 0, 2*math.pi); c.restore(); c.stroke()
        chili(c, 720, cy + 8*math.sin(t*3), 1.3, 0.3 + 0.2*math.sin(t*2))
        look = 0.8 if lt > 1.0 else 0.3
        scared = 0.6 * ease((lt - 1.4) / 0.3) * (1 if lt < 2.6 else max(0, 1 - (lt - 2.6)))
    elif si == 1:
        chili(c, 250, 420, 0.8, 0.3)
        recs = [(640, 650), (800, 520), (930, 680)]
        heat = ease((lt - 1.0) / (dur - 2.2))
        for k in range(10):
            p = ((lt*0.45 + k/10) % 1.0)
            tx, ty = recs[k % 3]
            x = 330 + (tx - 330)*p; y = 440 + (ty - 470 - 440)*p + 40*math.sin(p*9 + k)
            c.set_source_rgba(1, 0.55, 0, 0.9); c.arc(x, y, 14, 0, 2*math.pi); c.fill()
            c.set_source_rgba(1, 0.8, 0.2, 0.4); c.arc(x, y, 26, 0, 2*math.pi); c.fill()
        for (x, y) in recs: receptor(c, x, y, heat, t)
        fire_t = dur - 1.25
        if lt > fire_t:
            p = pop((lt - fire_t)/0.25)
            for (x, y) in recs: flame(c, x, y - 120, 0.9*p, t)
            c.save(); c.translate(780, 330); c.rotate(-0.08); c.scale(p, p)
            text(c, "FIRE!", 0, 0, 150, "#ff3b00", "#ffffff", 14)
            c.restore()
            shake = 8
        look = 0.9
    elif si == 2:
        sh = 1 if lt < 2.2 else 0.4
        brain(c, 540, 470, 1.3, t, sh)
        text(c, "?!", 790, 330, 110, "#ffe100", "#000000", 12) if lt < 2.0 and int(t*6) % 2 == 0 else None
        if lt > 1.3: drop(c, 840, 640, 1.2*pop((lt - 1.3)/0.25), "#6fd3ff"); text(c, "SWEAT", 840, 760, 40, "#ffffff", "#000000", 8)
        if lt > 2.0: drop(c, 240, 640, 1.0*pop((lt - 2.0)/0.25), "#9fe7ff"); text(c, "TEARS", 240, 760, 40, "#ffffff", "#000000", 8)
        if lt > 2.9:
            p = pop((lt - 2.9)/0.3)
            for k in range(7):
                a = k*2*math.pi/7 + t
                star(c, 540 + 300*math.cos(a)*p, 470 + 220*math.sin(a)*p, 30*p, "#ffe100")
            if lt > 3.2: text(c, "ENDORPHINS!", 540, 255, 64, "#ffe100", "#000000", 10)
        scared = 0.5 if lt < 2.5 else 0.0
        look = 0.5
    elif si == 3:
        p = ease(lt / 1.2)
        rgb(c, "#b6ff7a", 0.28*p); c.rectangle(0, 1380, W, 120); c.fill()
        rgb(c, "#d9ffb0", 0.5*p); c.set_line_width(10)
        c.move_to(0, 1385)
        for x in range(0, W + 60, 60): c.line_to(x, 1385 + 12*math.sin(x/70 + t*3))
        c.stroke()
        if lt > 0.6:
            text(c, "MUCUS SHIELD", 860, 1440, 38, "#eaffd2", "#2a5a00", 8)
        if lt > 2.0:
            q = pop((lt - 2.0)/0.3)
            flask(c, 300, 500, 1.4*q, t); lemon(c, 790, 520, 1.3*q)
            text(c, "STOMACH ACID", 300, 690, 40, "#ffffff", "#000000", 8)
            text(c, "LEMON JUICE", 790, 690, 40, "#ffffff", "#000000", 8)
        if lt > 4.2:
            q = pop((lt - 4.2)/0.25)
            c.save(); c.translate(545, 500); c.scale(q, q); text(c, ">", 0, 0, 160, "#ffe100", "#000000", 12); c.restore()
        look = 0.2
    elif si == 4:
        glass(c, 300, 520, 1.5); carton(c, 790, 540, 1.5)
        mark(c, 390, 380, False, pop((lt - 0.7)/0.25))
        if lt > 2.0:
            for k in range(6):
                rgb(c, "#fff2b0", 0.85); c.arc(560 + 70*math.cos(t*2 + k), 600 + 50*math.sin(t*2.5 + k*1.3), 14, 0, 2*math.pi); c.fill()
            text(c, "FAT", 560, 720, 44, "#fff2b0", "#000000", 8)
        mark(c, 880, 380, True, pop((lt - 3.4)/0.25))
        look = 0.6
    elif si >= 5:
        base = lt if si == 5 else dur_tot5 + lt
        start = 2.4
        if base > start:
            k = ease((base - start) / 2.2)
            lvl = -100 + k*900
            c.move_to(0, -10)
            for x in range(0, W + 40, 40): c.line_to(x, lvl + 30*math.sin(x/90 + t*8))
            c.line_to(W, -10); c.close_path()
            g = cairo.LinearGradient(0, 0, 0, lvl + 40); g.add_color_stop_rgb(0, 0.25, 0.13, 0.05); g.add_color_stop_rgb(1, 0.55, 0.32, 0.13)
            c.set_source(g); c.fill()
            for j in range(8):
                rgb(c, "#f3e2c7", 0.8); c.arc((j*150 + t*120) % W, lvl - 20 + 12*math.sin(t*5 + j), 12, 0, 2*math.pi); c.fill()
            shake = 10*k
            scared = 1.0
            look = -0.3
            if int(t*6) % 2 == 0 and si == 5:
                rgb(c, "#e01b1b", 0.9); rr(c, 90, 1240, 900, 120, 20); c.fill()
                text(c, "INCOMING COFFEE!", 540, 1300, 80, "#ffffff", None)
        if si == 6:
            rgb(c, "#000000", 0.55); c.rectangle(0, 0, W, H); c.fill()
            p = pop(lt / 0.3)
            c.save(); c.translate(540, 700); c.scale(p, p)
            text(c, "EPISODE 2", 0, -110, 70, "#ffe100", "#000000", 10)
            text(c, "LIVE FROM", 0, 0, 96, "#ffffff", "#000000", 14)
            text(c, "A COFFEE FLOOD", 0, 110, 96, "#ffffff", "#000000", 14)
            rgb(c, "#e01b1b"); rr(c, -230, 230, 460, 110, 55); c.fill()
            text(c, "FOLLOW", 0, 285, 64, "#ffffff", None)
            c.restore()
            return shake, None
    return shake, (rx, ry, e, look, scared)

dur_tot5 = durs[5]

def frame(si, lt, t, dur):
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
    c = cairo.Context(surf)
    c.set_source_surface(bg, 0, 0); c.paint()
    for (bx, by, br, sp) in bubbles:
        y = (by - t*sp) % (H + 100) - 50
        rgb(c, "#ffffff", 0.18); c.arc(bx + 10*math.sin(t + bx), y, br, 0, 2*math.pi); c.fill()
    # pre-pass: scene props drawn on separate layer so reporter sits on top
    layer = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); lc = cairo.Context(layer)
    shake, rep = scene(lc, si, lt, t, dur)
    if rep:
        rx, ry, e, look, scared = rep
        reporter(lc, rx, ry, t, e, look, scared)
        # redraw coffee over reporter's head when it gets low enough? keep reporter visible
    dx = shake*math.sin(t*70); dy = shake*math.cos(t*53)
    c.set_source_surface(layer, dx, dy); c.paint()
    caption(c, si, lt)
    hud(c, t, si)
    return surf.get_data()

def render(si, dur, t_off):
    n = int(round(dur * FPS))
    tmp = f"scene{si}.tmp.mp4"
    p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "bgra", "-s", f"{W}x{H}", "-r", str(FPS),
                          "-i", "-", "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p", "-f", "mp4", tmp], stdin=subprocess.PIPE)
    for k in range(n):
        lt = k / FPS
        p.stdin.write(bytes(frame(si, lt, t_off + lt, dur)))
    p.stdin.close(); p.wait()
    if p.returncode == 0: os.replace(tmp, f"scene{si}.mp4")

if __name__ == "__main__":
    if sys.argv[1] == "still":
        si, lt = int(sys.argv[2]), float(sys.argv[3])
        dur = durs[si] if si < 6 else END
        t_off = sum(durs[:si])
        f = frame(si, lt, t_off + lt, dur)
        surf = cairo.ImageSurface.create_for_data(bytearray(f), cairo.FORMAT_ARGB32, W, H)
        surf.write_to_png(f"still_{si}_{lt}.png")
    else:
        for si in [int(x) for x in sys.argv[2:]]:
            dur = durs[si] if si < 6 else END
            render(si, dur, sum(durs[:si]) if si < 6 else sum(durs))
