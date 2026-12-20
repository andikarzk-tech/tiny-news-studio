# Ep 2 - coffee flood - INTERVIEW with a caffeine molecule. Helpers injected by engine/core.py.
EP = {
    "ep": 2, "tag": "INTERVIEW", "next": "YOUR FRIDGE", "seed": 21,
    "palette": ["#8a5a32", "#4a2a14", "#160904"],
    "banners": ["LIVE: INSIDE A COFFEE FLOOD", "GUEST: CAFFEINE MOLECULE", "ADENOSINE = SLEEPY SIGNAL",
                "CAFFEINE BLOCKS THE RECEPTORS", "SLEEPY SIGNAL: BLOCKED", "ALERT: BURP INCOMING", "ALERT: BURP INCOMING"],
    "ticker": "COFFEE LEVELS RISING  -  REPORTING FROM 0.001 METERS TALL  -  EXCLUSIVE: CAFFEINE SPEAKS",
    "hot": ["COFFEE", "FLOOD!", "CAFFEINE.", "ADENOSINE.", "ADENOSINE", "TIRED?", "SLEEP.", "BLOCK", "THEM!", "SNEAKY!", "BURP.", "FRIDGE!"],
    "music": {"bpm": 124, "notes": [61.7, 61.7, 73.4, 55], "wave": "saw"},
    "sfx": [(0, 0.2, "splash", 0.6), (0, 2.6, "pop", 0.25), (1, 0.8, "shimmer", 1.5), (3, 3.0, "whoosh", 0.5), (3, 4.4, "crack", 0.2),
            (4, 1.0, "boing", 0.6), (5, 0.3, "rumble", 3.0), (5, 2.8, "burp", 1.4)],
    "busiest": [4.0, 3.8, 2.6, 4.8, 2.8, 3.5, 0.8],
}

def bg_texture(b, R):
    b.set_line_cap(cairo.LINE_CAP_ROUND)
    for k in range(9):  # coffee swirls
        cx, cy, r = R.uniform(0, W), R.uniform(0, H), R.uniform(120, 380)
        rgb(b, "#c08a55", 0.12); b.set_line_width(R.uniform(10, 26))
        b.arc(cx, cy, r, R.uniform(0, 3), R.uniform(3.5, 6)); b.stroke()
    for k in range(40):  # crema foam
        rgb(b, "#e8c79a", R.uniform(0.05, 0.14)); b.arc(R.uniform(0, W), R.uniform(0, H*0.4), R.uniform(10, 40), 0, 2*math.pi); b.fill()

def ambient(c, t, parts):
    for (bx, by, br, sp) in parts:
        y = (by - t*sp*1.5) % (H + 100) - 50
        rgb(c, "#f3e2c7", 0.22); c.arc(bx + 12*math.sin(t*1.3 + bx), y, br*0.7, 0, 2*math.pi); c.fill()

def caffeine(c, x, y, s, talk, t, mood=0.0):
    """Caffeine: fused 6+5 ring (purine), O and N atoms, methyl stubs, cartoon face."""
    c.save(); c.translate(x, y + 8*math.sin(t*4)); c.scale(s, s); c.rotate(0.06*math.sin(t*2))
    hexa = [(-70 + 80*math.cos(a), 80*math.sin(a)) for a in [math.pi/6 + k*math.pi/3 for k in range(6)]]
    pent = [(55 + 62*math.cos(a), 62*math.sin(a)) for a in [math.pi + k*2*math.pi/5 for k in range(5)]]
    c.set_line_width(14); c.set_line_join(cairo.LINE_JOIN_ROUND)
    rgb(c, "#5b3214")
    for poly in (hexa, pent):
        c.move_to(*poly[0])
        for p in poly[1:]: c.line_to(*p)
        c.close_path(); c.stroke()
    for poly in (hexa, pent):
        c.move_to(*poly[0])
        for p in poly[1:]: c.line_to(*p)
        c.close_path(); rgb(c, "#d9a066"); c.fill()
    c.set_line_width(10); rgb(c, "#5b3214")
    for (a, b2) in [((-70, -80), (-70, -130)), ((-140, 40), (-180, 70)), ((-70, 80), (-70, 130)), ((110, -30), (150, -60))]:
        c.move_to(*a); c.line_to(*b2); c.stroke()
    for (px, py, col, lab) in [(-70, -138, "#e23b3b", "O"), (-188, 76, "#e23b3b", "O"), (-70, 140, "#3b6be2", "N"), (160, -66, "#3b6be2", "N")]:
        rgb(c, col); c.arc(px, py, 24, 0, 2*math.pi); c.fill()
        text(c, lab, px, py, 26, "#ffffff", None)
    c.restore()
    face(c, x - 70*s, y + 8*math.sin(t*4), s*1.2, talk, t, -0.4, mood)

def adenosine(c, x, y, s, t, sleepy=1.0):
    c.save(); c.translate(x, y); c.scale(s, s)
    rgb(c, "#9b7bff"); c.arc(0, 0, 46, 0, 2*math.pi); c.fill_preserve(); rgb(c, "#4b2fb0"); c.set_line_width(5); c.stroke()
    rgb(c, "#2a1466"); c.set_line_width(5); c.set_line_cap(cairo.LINE_CAP_ROUND)
    for dx in (-16, 16):
        c.arc(dx, -6, 9, 0.1*math.pi, 0.9*math.pi); c.stroke()
    c.arc(0, 18, 6 + 4*math.sin(t*3)**2, 0, 2*math.pi); rgb(c, "#2a1466"); c.fill()
    c.restore()

def receptor(c, x, y, glow=None):
    c.save(); c.translate(x, y)
    if glow: rgb(c, glow, 0.35); c.arc(0, -10, 80, 0, 2*math.pi); c.fill()
    rgb(c, "#ffb0c8"); c.set_line_width(30); c.set_line_cap(cairo.LINE_CAP_ROUND)
    c.move_to(-60, -40); c.line_to(-60, 40); c.line_to(60, 40); c.line_to(60, -40); c.stroke()
    rgb(c, "#ffb0c8"); c.set_line_width(18); c.move_to(0, 55); c.line_to(0, 150); c.stroke()
    c.restore()

def zzz(c, x, y, t, k=1.0):
    for j in range(3):
        p = (t*0.8 + j/3) % 1
        text(c, "Z", x + 40*j + 20*p, y - 120*p, (34 + 16*j)*k, "#ffffff", "#2a1466", 6) if p < 0.95 else None

def scene(c, si, lt, t, dur, g):
    st = {"look": 0.6}
    if si == 0:
        # coffee stream pouring in from the top, then the guest is caught
        p = ease(lt / 1.2)
        if lt < 2.4:
            w = 120*(1 - max(0, lt - 1.6)/0.8)
            g2 = cairo.LinearGradient(700, 0, 900, 0); g2.add_color_stop_rgb(0, 0.3, 0.15, 0.05); g2.add_color_stop_rgb(0.5, 0.55, 0.32, 0.14); g2.add_color_stop_rgb(1, 0.3, 0.15, 0.05)
            c.set_source(g2); c.rectangle(800 - w/2, 0, w, 1400*p); c.fill()
            for k in range(10):
                a = k*0.6 + lt*3; r = 90 + (lt*400 + k*40) % 260
                rgb(c, "#7a4a22", 0.8); c.arc(800 + r*math.cos(a), 1380 - abs(r*math.sin(a))*0.5, 14, 0, 2*math.pi); c.fill()
            st["scared"] = 0.5
        if lt > 2.5:
            q = pop((lt - 2.5) / 0.3)
            caffeine(c, 820, 1150, 1.05*q, 0, t)
        if lt > 3.4:
            q = pop((lt - 3.4) / 0.3)
            c.save(); c.translate(540, 430); c.rotate(-0.06); c.scale(q, q)
            rgb(c, "#e01b1b"); rr(c, -400, -90, 800, 180, 30); c.fill()
            text(c, "EXCLUSIVE", 0, -30, 90, "#ffffff", None); text(c, "INTERVIEW", 0, 50, 56, "#ffe100", None)
            c.restore()
    elif si == 1:
        caffeine(c, 820, 1150, 1.05, g, t)
        # adenosine meter filling over the day
        rgb(c, "#000000", 0.45); rr(c, 120, 300, 840, 400, 30); c.fill()
        text(c, "YOUR BRAIN TODAY", 540, 350, 44, "#ffe100", None)
        sun = ease(lt / (dur - 1))
        cx = 200 + 680*sun
        rgb(c, "#ffd84a"); c.arc(cx, 440, 34, 0, 2*math.pi); c.fill()
        text(c, "MORNING", 200, 500, 28, "#ffffff", None); text(c, "NIGHT", 880, 500, 28, "#ffffff", None)
        rgb(c, "#3a2a66"); rr(c, 170, 560, 740, 70, 35); c.fill()
        rgb(c, "#9b7bff"); rr(c, 170, 560, max(70, 740*sun), 70, 35); c.fill()
        text(c, "ADENOSINE", 540, 595, 40, "#ffffff", "#2a1466", 6)
        for k in range(int(6*sun)):
            adenosine(c, 220 + k*125, 655 + 6*math.sin(t*3 + k), 0.45, t)
    elif si == 2:
        caffeine(c, 820, 1150, 1.05, 0, t)
        q = pop(lt / 0.35)
        adenosine(c, 540, 500, 3.0*q, t)
        rgb(c, "#ffffff"); c.save(); c.translate(540, 360); c.scale(q, q); c.move_to(-120, 0); c.curve_to(-80, -60, 80, -60, 120, 0); c.close_path(); c.restore()
        rgb(c, "#5b8cff"); c.fill()  # nightcap
        zzz(c, 720, 380, t, 1.4)
        if lt > 1.2: text(c, "ADENOSINE", 540, 700, 50, "#c9b6ff", "#000000", 8)
        st["look"] = 0.9
    elif si == 3:
        caffeine(c, 820, 1150, 1.05, g, t)
        xs = (260, 540, 820)
        block = lt > 2.6
        for k, x in enumerate(xs):
            receptor(c, x, 560, "#ff4a4a" if block else "#9b7bff")
            if not block:
                yy = 300 + 220*ease((lt - 0.3*k) / 0.9)
                adenosine(c, x, yy, 0.8, t)
                if lt > 1.2: text(c, "SLEEP", x, 430, 34, "#c9b6ff", "#000000", 6)
            else:
                p = ease((lt - 2.6 - 0.25*k) / 0.5)
                adenosine(c, x + 160*p*(1 if k != 1 else -1), 520 - 260*p, 0.7, t)  # bounced away
                # mini caffeine plugs the slot
                c.save(); c.translate(x, 260 + 260*p); c.scale(0.45, 0.45)
                hexa = [(55*math.cos(a), 55*math.sin(a)) for a in [math.pi/6 + j*math.pi/3 for j in range(6)]]
                c.move_to(*hexa[0]); [c.line_to(*h) for h in hexa[1:]]; c.close_path()
                rgb(c, "#d9a066"); c.fill_preserve(); rgb(c, "#5b3214"); c.set_line_width(10); c.stroke(); c.restore()
        if lt > 4.4:
            q = pop((lt - 4.4) / 0.25)
            c.save(); c.translate(540, 330); c.rotate(-0.1); c.scale(q, q)
            text(c, "BLOCKED!", 0, 0, 120, "#ff3b3b", "#ffffff", 14); c.restore()
    elif si == 4:
        caffeine(c, 820, 1150, 1.05, 0, t, 0.5)
        # sleepy signal envelope bouncing off a closed gate
        rgb(c, "#6b4a2a"); rr(c, 620, 260, 60, 460, 10); c.fill()
        rgb(c, "#e01b1b"); c.arc(650, 300, 40, 0, 2*math.pi); c.fill(); rgb(c, "#ffffff"); c.rectangle(625, 292, 50, 16); c.fill()
        ph = (lt*1.1) % 1
        ex = 200 + 360*math.sin(ph*math.pi) if ph < 1 else 200
        c.save(); c.translate(ex, 520); c.rotate(0.3*math.sin(t*6))
        rgb(c, "#ffffff"); rr(c, -95, -60, 190, 120, 10); c.fill()
        rgb(c, "#9b7bff"); c.set_line_width(6); c.move_to(-95, -60); c.line_to(0, 10); c.line_to(95, -60); c.stroke()
        c.restore()
        text(c, "SLEEPY SIGNAL", 300, 380, 40, "#c9b6ff", "#000000", 8)
        text(c, "NO ENTRY", 860, 520, 48, "#ff5a5a", "#ffffff", 8)
        if lt > 2.4:
            q = pop((lt - 2.4) / 0.3)
            c.save(); c.translate(540, 660); c.scale(q, q); text(c, "SNEAKY!", 0, 0, 70, "#ffe100", "#000000", 10); c.restore()
    else:
        k = ease(lt / 3.0)
        # giant burp bubble rising from below
        r = 80 + 260*k
        by = 1500 - 700*ease((lt - 1.5) / 2.0)
        g2 = cairo.RadialGradient(720 - r*0.3, by - r*0.3, r*0.1, 720, by, r)
        g2.add_color_stop_rgba(0, 1, 1, 1, 0.5); g2.add_color_stop_rgba(1, 0.9, 0.8, 0.6, 0.18)
        c.set_source(g2); c.arc(720, by, r, 0, 2*math.pi); c.fill()
        rgb(c, "#ffffff", 0.6); c.set_line_width(6); c.arc(720, by, r, 0, 2*math.pi); c.stroke()
        st["shake"] = 6*k; st["scared"] = 0.9; st["look"] = 0.8
        st["ry"] = 1175 - 60*ease((lt - 2.8) / 1.5)
        if int(t*6) % 2 == 0:
            rgb(c, "#e01b1b", 0.92); rr(c, 140, 330, 800, 130, 24); c.fill()
            text(c, "BURP INCOMING!", 540, 395, 76, "#ffffff", None)
        if 3.0 < lt <= dur:
            q = pop((lt - 3.0) / 0.4)
            c.save(); c.translate(540, 600); c.scale(q, q)
            rgb(c, "#dff6ff"); rr(c, -150, -110, 300, 220, 18); c.fill_preserve(); rgb(c, "#7fb8d8"); c.set_line_width(8); c.stroke()
            rgb(c, "#7fb8d8"); c.rectangle(-150, -30, 300, 8); c.fill(); rr(c, 100, -90, 16, 50, 8); c.fill(); rr(c, 100, 10, 16, 70, 8); c.fill()
            text(c, "FRIDGE", 0, 150, 44, "#dff6ff", "#000000", 8)
            c.restore()
    return st

def front(c, si, lt, t, dur):
    # coffee surface the reporter wades in
    lvl = 1400 - (25*ease(lt/3) if si == 5 else 0)
    c.move_to(0, H)
    for x in range(0, W + 40, 40): c.line_to(x, lvl + 14*math.sin(x/80 + t*4))
    c.line_to(W, H); c.close_path()
    g2 = cairo.LinearGradient(0, lvl - 20, 0, lvl + 100); g2.add_color_stop_rgb(0, 0.55, 0.32, 0.14); g2.add_color_stop_rgb(1, 0.25, 0.12, 0.04)
    c.set_source(g2); c.fill()
    for j in range(7):
        rgb(c, "#f3e2c7", 0.85); c.arc((j*170 + t*90) % W, lvl - 4 + 10*math.sin(t*4 + j), 11, 0, 2*math.pi); c.fill()
