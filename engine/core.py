"""Tiny News shared engine: reporter, HUD, captions, background, render loop, mux.

Each episode lives in episodes/epNNN/ with:
  lines.json  [{"text": ..., "speaker": "R"|"G"}]  (6 lines; G = interview guest)
  scene.py    EP dict + scene()/bg_texture()/ambient()/front() functions
Usage (from repo root):
  python engine/voice.py episodes/ep002
  python engine/core.py episodes/ep002 still 3 2.5     -> still_3_2.5.png
  python engine/core.py episodes/ep002 sheet           -> sheet.png (busiest moment per scene)
  python engine/core.py episodes/ep002 render          -> final.mp4
"""
import cairocffi as cairo, math, json, random, subprocess, os, sys, importlib.util
import numpy as np, soundfile as sf

W, H, FPS = 1080, 1920, 30
END = 1.4
CAP_Y = 850
_sc = cairo.Context.scale
cairo.Context.scale = lambda self, a, b=None: _sc(self, max(a, 1e-3), max(a if b is None else b, 1e-3))

# ---------- drawing helpers ----------
def rr(c, x, y, w, h, r):
    c.new_sub_path()
    c.arc(x+w-r, y+r, r, -math.pi/2, 0); c.arc(x+w-r, y+h-r, r, 0, math.pi/2)
    c.arc(x+r, y+h-r, r, math.pi/2, math.pi); c.arc(x+r, y+r, r, math.pi, 1.5*math.pi)
    c.close_path()

def rgb(c, h, a=1):
    h = h.lstrip('#'); c.set_source_rgba(int(h[0:2],16)/255, int(h[2:4],16)/255, int(h[4:6],16)/255, a)

def hexf(h):
    h = h.lstrip('#'); return tuple(int(h[i:i+2], 16)/255 for i in (0, 2, 4))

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

def fit_text(c, s, x, y, size, maxw, *a, **k):
    while twidth(c, s, size) > maxw and size > 20: size -= 2
    return text(c, s, x, y, size, *a, **k)

def label(c, s, x, y, size=40, fill="#ffffff", stroke="#000000"):
    return text(c, s, x, y, size, fill, stroke, 8)

def ease(x): x = max(0, min(1, x)); return 1 - (1 - x)**3
def pop(x): x = max(0, min(1, x)); return 0 if x <= 0 else (1 + 0.25*math.sin(x*math.pi)) * ease(x*1.5) if x < 1 else 1

def star(c, x, y, r, col):
    c.move_to(x, y - r)
    for k in range(1, 10):
        a = -math.pi/2 + k*math.pi/5; r2 = r if k % 2 == 0 else r*0.45
        c.line_to(x + r2*math.cos(a), y + r2*math.sin(a))
    c.close_path(); rgb(c, col); c.fill_preserve(); rgb(c, "#a06a00"); c.set_line_width(4); c.stroke()

def face(c, x, y, s, talk, t, look=0.0, mood=0.0):
    """Generic cartoon face for interview guests / talking props (eyes + mouth)."""
    c.save(); c.translate(x, y); c.scale(s, s)
    blink = 0.12 if (t % 2.7) < 0.1 else 1.0
    for dx in (-28, 28):
        rgb(c, "#ffffff"); c.save(); c.translate(dx, -18); c.scale(1, blink); c.arc(0, 0, 18, 0, 2*math.pi); c.restore(); c.fill()
        if blink > 0.5: rgb(c, "#111111"); c.arc(dx + 6*look, -16, 8, 0, 2*math.pi); c.fill()
    mo = 4 + 26*talk
    rgb(c, "#5a0a14"); c.save(); c.translate(0, 22); c.scale(1, max(0.25, mo/22)); c.arc(0, 0, 16 + 4*mood, 0, 2*math.pi); c.restore(); c.fill()
    c.restore()

# ---------- reporter (shared character) ----------
def reporter(c, x, y, t, talk, look=0.0, scared=0.0, shadow="#000000"):
    bob = math.sin(t*6)*6
    c.save(); c.translate(x, y + bob)
    rgb(c, shadow, 0.3); c.save(); c.scale(1, 0.25); c.arc(0, 1180, 110, 0, 2*math.pi); c.fill(); c.restore()
    for dx in (-45, 45):
        rgb(c, "#222222"); rr(c, dx-32, 250, 64, 50, 18); c.fill()
    c.move_to(-85, 40); c.line_to(85, 40); c.line_to(120, 260); c.line_to(-120, 260); c.close_path()
    rgb(c, "#ffd21f"); c.fill_preserve(); rgb(c, "#b8900a"); c.set_line_width(6); c.stroke()
    rgb(c, "#b8900a")
    for yy in (100, 160, 215): c.arc(0, yy, 6, 0, 2*math.pi); c.fill()
    mic_y = -10 - 10*talk
    c.set_line_width(26); c.set_line_cap(cairo.LINE_CAP_ROUND); rgb(c, "#e6b800")
    c.move_to(70, 80); c.line_to(130, mic_y + 40); c.stroke()
    rgb(c, "#444444"); c.set_line_width(14); c.move_to(135, mic_y + 40); c.line_to(150, mic_y - 30); c.stroke()
    rgb(c, "#cc0000"); rr(c, 128, mic_y - 22, 44, 34, 6); c.fill()
    rgb(c, "#111111"); c.arc(152, mic_y - 55, 30, 0, 2*math.pi); c.fill()
    rgb(c, "#555555"); c.arc(144, mic_y - 63, 9, 0, 2*math.pi); c.fill()
    rgb(c, "#e6b800"); c.set_line_width(26)
    c.move_to(-70, 80); c.line_to(-115 - 30*scared, 170 - 140*scared); c.stroke()
    rgb(c, "#ffd21f"); c.arc(0, -40, 112, 0, 2*math.pi); c.fill_preserve(); rgb(c, "#b8900a"); c.set_line_width(6); c.stroke()
    rgb(c, "#ffcfa3"); c.arc(0, -30, 88, 0, 2*math.pi); c.fill()
    blink = 0.12 if (t % 3.1) < 0.12 else 1.0
    er = 20 + 8*scared
    for dx in (-32, 32):
        rgb(c, "#ffffff"); c.save(); c.translate(dx, -45); c.scale(1, blink); c.arc(0, 0, er, 0, 2*math.pi); c.restore(); c.fill()
        if blink > 0.5:
            rgb(c, "#1a1a1a"); c.arc(dx + 6*look, -45 - 4*abs(look), 10, 0, 2*math.pi); c.fill()
    rgb(c, "#ff8a8a", 0.6)
    for dx in (-55, 55): c.arc(dx, -5, 13, 0, 2*math.pi); c.fill()
    mo = 6 + 34*talk + 20*scared
    rgb(c, "#7a1020"); c.save(); c.translate(0, 8); c.scale(1, max(0.2, mo/26)); c.arc(0, 0, 20, 0, 2*math.pi); c.restore(); c.fill()
    rgb(c, "#ffffff"); rr(c, -60, 120, 70, 40, 6); c.fill()
    text(c, "PRESS", -25, 140, 18, "#cc0000", None)
    c.restore()

# ---------- episode loading ----------
class Episode:
    def __init__(self, d):
        self.dir = os.path.abspath(d)
        spec = importlib.util.spec_from_file_location("scene", os.path.join(self.dir, "scene.py"))
        self.m = importlib.util.module_from_spec(spec)
        # scene files use the shared helpers (rr, rgb, text, label, ease, pop, face, star, fit_text, cairo, math, W, H) injected here
        self.m.__dict__.update({k: v for k, v in globals().items() if not k.startswith("_")})
        spec.loader.exec_module(self.m)
        self.E = self.m.EP
        self.lines = json.load(open(os.path.join(self.dir, "lines.json")))
        self.durs = json.load(open(os.path.join(self.dir, "durs.json")))
        self.starts = [sum(self.durs[:i]) for i in range(7)]
        self.HOT = set(w.upper() for w in self.E["hot"])
        self.CH = [chunks(l["text"], self.durs[i]) for i, l in enumerate(self.lines)]
        env = []
        for i in range(6):
            a, sr = sf.read(os.path.join(self.dir, f"line{i}.wav"))
            n = int(round(self.durs[i] * FPS)); hop = len(a) / n
            env.append([float(np.sqrt(np.mean(a[int(k*hop):int((k+1)*hop)]**2) + 1e-9)) for k in range(n)])
        mx = max(max(e) for e in env)
        self.env = [[min(1, v / (mx * 0.6)) for v in e] for e in env]
        self.bg = self.make_bg()
        random.seed(self.E.get("seed", 7))
        self.parts = [(random.uniform(0, W), random.uniform(0, H), random.uniform(6, 24), random.uniform(15, 60)) for _ in range(26)]

    def make_bg(self):
        bg = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); b = cairo.Context(bg)
        p = self.E["palette"]
        g = cairo.RadialGradient(W/2, H*0.45, 80, W/2, H*0.45, 1250)
        g.add_color_stop_rgb(0, *hexf(p[0])); g.add_color_stop_rgb(0.55, *hexf(p[1])); g.add_color_stop_rgb(1, *hexf(p[2]))
        b.set_source(g); b.paint()
        random.seed(self.E.get("seed", 7))
        self.m.bg_texture(b, random)
        vg = cairo.RadialGradient(W/2, H/2, 500, W/2, H/2, 1150)
        vg.add_color_stop_rgba(0, 0, 0, 0, 0); vg.add_color_stop_rgba(1, *hexf(p[2]), 0.8)
        b.set_source(vg); b.paint()
        return bg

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

def caption(c, ep, si, lt):
    if si >= 6: return
    guest = ep.lines[si].get("speaker") == "G"
    for (a, z, g) in ep.CH[si]:
        if a <= lt < z or (lt >= z and (a, z, g) == ep.CH[si][-1]):
            k = pop((lt - a) / 0.12)
            size = 92
            while sum(twidth(c, w + " ", size) for w in g) > W - 90: size -= 4
            ws = [twidth(c, w + " ", size) for w in g]
            x = W/2 - sum(ws)/2
            c.save(); c.translate(W/2, CAP_Y); c.scale(0.85 + 0.15*k, 0.85 + 0.15*k); c.translate(-W/2, -CAP_Y)
            base = ep.E.get("guest_caption", "#9ff0ff") if guest else "#ffffff"
            for w, ww in zip(g, ws):
                col = "#ffe100" if w.strip(".,!?:;'\"") in {h.strip(".,!?:;'\"") for h in ep.HOT} else base
                text(c, w, x, CAP_Y, size, col, "#000000", 16, anchor="l")
                x += ww
            c.restore()
            return

# ---------- HUD ----------
def hud(c, ep, t, si):
    if int(t*2) % 2 == 0 or si >= 5:
        rgb(c, "#e01b1b"); rr(c, 50, 110, 170, 70, 12); c.fill()
        rgb(c, "#ffffff"); c.arc(85, 145, 12, 0, 2*math.pi); c.fill()
    else:
        rgb(c, "#e01b1b", 0.6); rr(c, 50, 110, 170, 70, 12); c.fill()
    text(c, "LIVE", 150, 145, 40, "#ffffff", None)
    rgb(c, "#0b1d4a", 0.9); rr(c, 700, 110, 330, 70, 12); c.fill()
    text(c, "TINY NEWS", 865, 145, 40, "#ffe100", None)
    tag = ep.E.get("tag", "BREAKING")
    rgb(c, "#e01b1b"); c.rectangle(0, 1490, 300, 90); c.fill()
    fit_text(c, tag, 150, 1535, 42, 270, "#ffffff", None)
    rgb(c, "#0b1d4a", 0.95); c.rectangle(300, 1490, W - 300, 90); c.fill()
    s = ep.E["banners"][min(si, 6)]
    size = 44
    while twidth(c, s, size) > W - 340 and size > 26: size -= 2
    text(c, s, 320, 1535, size, "#ffffff", None, anchor="l")
    rgb(c, "#ffe100"); c.rectangle(0, 1580, W, 46); c.fill()
    tick = ep.E["ticker"] + "  -  "
    c.save(); c.rectangle(0, 1580, W, 46); c.clip()
    off = (t * 160) % twidth(c, tick, 28)
    text(c, tick*4, -off, 1603, 28, "#0b1d4a", None, anchor="l", bold=True)
    c.restore()

def end_card(c, ep, lt):
    rgb(c, "#000000", 0.55); c.rectangle(0, 0, W, H); c.fill()
    p = pop(lt / 0.3)
    c.save(); c.translate(540, 700); c.scale(p, p)
    text(c, f"EPISODE {ep.E['ep'] + 1}", 0, -110, 70, "#ffe100", "#000000", 10)
    text(c, "LIVE FROM", 0, 0, 96, "#ffffff", "#000000", 14)
    fit_text(c, ep.E["next"], 0, 110, 96, 980, "#ffffff", "#000000", 14)
    rgb(c, "#e01b1b"); rr(c, -230, 230, 460, 110, 55); c.fill()
    text(c, "FOLLOW", 0, 285, 64, "#ffffff", None)
    c.restore()

# ---------- frame ----------
def frame(ep, si, lt, t, dur):
    m = ep.m
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
    c = cairo.Context(surf)
    c.set_source_surface(ep.bg, 0, 0); c.paint()
    if hasattr(m, "ambient"): m.ambient(c, t, ep.parts)
    ssi, slt, sdur = (5, ep.durs[5] + lt, ep.durs[5]) if si == 6 else (si, lt, dur)
    e = ep.env[si][min(len(ep.env[si]) - 1, int(lt*FPS))] if si < 6 else 0
    guest = si < 6 and ep.lines[si].get("speaker") == "G"
    rtalk, gtalk = (0, e) if guest else (e, 0)
    layer = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); lc = cairo.Context(layer)
    st = m.scene(lc, ssi, slt, t, sdur, gtalk) or {}
    if not st.get("hide"):
        reporter(lc, st.get("rx", 330), st.get("ry", 1175), t, rtalk, st.get("look", 0.3), st.get("scared", 0.0), ep.E.get("shadow", "#000000"))
    if hasattr(m, "front"): m.front(lc, ssi, slt, t, sdur)
    shake = st.get("shake", 0)
    c.set_source_surface(layer, shake*math.sin(t*70), shake*math.cos(t*53)); c.paint()
    caption(c, ep, si, lt)
    hud(c, ep, t, si)
    if si == 6: end_card(c, ep, lt)
    return surf

def still(ep, si, lt):
    dur = ep.durs[si] if si < 6 else END
    return frame(ep, si, lt, ep.starts[si] + lt, dur)

def render_scene(ep, si):
    dur = ep.durs[si] if si < 6 else END
    n = int(round(dur * FPS))
    tmp = os.path.join(ep.dir, f"scene{si}.mp4")
    p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "bgra", "-s", f"{W}x{H}", "-r", str(FPS),
                          "-i", "-", "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p", tmp], stdin=subprocess.PIPE)
    for k in range(n):
        lt = k / FPS
        p.stdin.write(bytes(frame(ep, si, lt, ep.starts[si] + lt, dur).get_data()))
    p.stdin.close(); p.wait()
    return tmp

def mux(ep):
    d = ep.dir
    voice = np.concatenate([sf.read(os.path.join(d, f"line{i}.wav"))[0] for i in range(6)])
    sr = sf.info(os.path.join(d, "line0.wav")).samplerate
    voice = np.concatenate([voice, np.zeros(int(END*sr))])
    sf.write(os.path.join(d, "voice.wav"), voice.astype(np.float32), sr)
    with open(os.path.join(d, "concat.txt"), "w") as f:
        for i in range(7): f.write(f"file 'scene{i}.mp4'\n")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", "concat.txt", "-i", "voice.wav", "-i", "music.wav",
                    "-filter_complex", "[1:a]aresample=48000,volume=1.0[v];[2:a]volume=0.55[m];[v][m]amix=inputs=2:duration=first:normalize=0,alimiter=limit=0.95[a]",
                    "-map", "0:v", "-map", "[a]", "-c:v", "copy", "-c:a", "aac", "-b:a", "160k", "-r", str(FPS), "-movflags", "+faststart", "final.mp4"],
                   cwd=d, check=True)
    for i in range(7): os.remove(os.path.join(d, f"scene{i}.mp4"))
    os.remove(os.path.join(d, "concat.txt"))

def sheet(ep, out):
    moments = ep.E["busiest"]  # 7 local times, one per scene (scene 6 = end card)
    th_w, th_h = 360, 640
    big = cairo.ImageSurface(cairo.FORMAT_ARGB32, th_w*4, th_h*2); bc = cairo.Context(big)
    rgb(bc, "#202020"); bc.paint()
    for i, lt in enumerate(moments):
        s = still(ep, i, lt)
        bc.save(); bc.translate((i % 4)*th_w, (i // 4)*th_h); bc.scale(th_w/W, th_h/H)
        bc.set_source_surface(s, 0, 0); bc.paint(); bc.restore()
        text(bc, f"S{i} t={lt}", (i % 4)*th_w + 60, (i // 4)*th_h + 20, 18, "#00ff88", "#000000", 4)
    big.write_to_png(out)

if __name__ == "__main__":
    ep = Episode(sys.argv[1]); cmd = sys.argv[2]
    if cmd == "still":
        still(ep, int(sys.argv[3]), float(sys.argv[4])).write_to_png(os.path.join(ep.dir, f"still_{sys.argv[3]}_{sys.argv[4]}.png"))
    elif cmd == "sheet":
        sheet(ep, sys.argv[3] if len(sys.argv) > 3 else os.path.join(ep.dir, "sheet.png"))
    elif cmd == "render":
        for si in range(7): render_scene(ep, si)
        mux(ep)
