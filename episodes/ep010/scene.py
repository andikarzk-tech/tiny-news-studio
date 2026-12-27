# Ep 10 - on a molar - INTERVIEW with the tooth. Helpers injected by engine/core.py.
EP = {
    "ep": 10, "tag": "INTERVIEW", "next": "A TOOTHBRUSH", "seed": 101,
    "palette": ["#ff9fae", "#c23a58", "#3a0614"], "shadow": "#4a0818",
    "banners": ["LIVE: ON A MOLAR IN YOUR MOUTH", "GUEST: YOUR TOOTH", "ENAMEL: HARDEST SUBSTANCE IN YOUR BODY",
                "BACTERIA + SUGAR = ACID", "LOST ENAMEL DOESN'T GROW BACK", "ALERT: TOOTHBRUSH INCOMING", "ALERT: TOOTHBRUSH INCOMING"],
    "ticker": "MOUTH HUMIDITY: 100%  -  REPORTING FROM 0.001 METERS TALL  -  SOURCE: CLEVELAND CLINIC",
    "hot": ["MOLAR", "SUGAR", "ENAMEL", "HARDEST", "BONE", "BACTERIA", "ACIDS", "BACK", "BRUSH", "TOOTHBRUSH", "BRISTLES"],
    "guest_caption": "#d8f6ff",
    "music": {"bpm": 124, "notes": [73.4, 87.3, 65.4, 98], "wave": "square"},
    "sfx": [(0, 1.0, "pop", 0.2), (1, 0.3, "ding", 0.8), (1, 2.4, "shimmer", 1.4), (2, 0.6, "boing", 0.6), (3, 0.8, "pop", 0.2), (3, 1.4, "pop", 0.2),
            (3, 2.6, "zap", 0.5), (4, 1.0, "crack", 0.2), (4, 2.4, "alarm", 0.8), (5, 0.6, "whoosh", 1.2), (5, 2.4, "rumble", 1.5)],
    "busiest": [3.8, 3.8, 2.4, 4.2, 3.4, 3.6, 0.8],
}

def bg_texture(b, R):
    # gum ridges and soft tongue bumps
    for k in range(7):
        y = 200 + k*260
        rgb(b, "#ffb8c4", 0.18); b.set_line_width(60); b.set_line_cap(cairo.LINE_CAP_ROUND)
        b.move_to(-50, y); b.curve_to(300, y - 80, 700, y + 80, W + 50, y - 20); b.stroke()
    for k in range(60):
        rgb(b, "#ffd0d8", 0.12); b.arc(R.uniform(0, W), R.uniform(0, H), R.uniform(8, 26), 0, 2*math.pi); b.fill()

def ambient(c, t, parts):
    for (bx, by, br, sp) in parts[:12]:  # saliva bubbles
        y = (by - t*sp*0.5) % (H + 80) - 40
        rgb(c, "#ffffff", 0.35); c.set_line_width(3); c.arc(bx + 12*math.sin(t + bx), y, br*0.6, 0, 2*math.pi); c.stroke()

def molar(c, x, y, s, t, talk, mood=0.0, pits=0.0, shine=0.0):
    c.save(); c.translate(x, y); c.scale(s, s)
    c.move_to(-200, -100); c.curve_to(-200, -220, -60, -220, 0, -160); c.curve_to(60, -220, 200, -220, 200, -100)
    c.curve_to(210, 60, 150, 120, 120, 250); c.curve_to(100, 320, 40, 310, 30, 210); c.curve_to(20, 150, -20, 150, -30, 210)
    c.curve_to(-40, 310, -100, 320, -120, 250); c.curve_to(-150, 120, -210, 60, -200, -100); c.close_path()
    rgb(c, "#fffdf4"); c.fill_preserve(); rgb(c, "#cfc2ac"); c.set_line_width(8); c.stroke()
    rgb(c, "#ffffff"); rr(c, -160, -150, 36, 110, 18); c.fill()
    if shine > 0:
        rgb(c, "#bff4ff", 0.7*shine); c.set_line_width(14)
        c.move_to(-200, -100); c.curve_to(-200, -220, -60, -220, 0, -160); c.curve_to(60, -220, 200, -220, 200, -100); c.stroke()
    for k in range(int(6*pits)):  # acid pits
        rgb(c, "#b8a888"); c.arc(-120 + k*48, -120 + 20*math.sin(k*2), 12, 0, 2*math.pi); c.fill()
    c.restore()
    face(c, x, y - 30*s, 1.4*s, talk, t, -0.5, mood)

def bacterium(c, x, y, s, t, k):
    c.save(); c.translate(x, y); c.rotate(0.3*math.sin(t*3 + k)); c.scale(s, s)
    rr(c, -55, -26, 110, 52, 26); rgb(c, "#7ad04a"); c.fill_preserve(); rgb(c, "#2a6a10"); c.set_line_width(4); c.stroke()
    c.set_line_width(4)
    for j in range(5):
        c.move_to(-55 + j*27, 24); c.curve_to(-50 + j*27, 40, -60 + j*27, 46, -55 + j*27 + 6*math.sin(t*10 + j), 58); c.stroke()
    rgb(c, "#ffffff"); c.arc(-14, -6, 9, 0, 2*math.pi); c.arc(14, -6, 9, 0, 2*math.pi); c.fill()
    rgb(c, "#111111"); c.arc(-12, -6, 4, 0, 2*math.pi); c.arc(16, -6, 4, 0, 2*math.pi); c.fill()
    rgb(c, "#3a0a0a"); c.arc(0, 10, 8, 0, math.pi); c.fill()
    c.restore()

def scene(c, si, lt, t, dur, g):
    st = {"look": 0.6}
    if si == 0:
        for k in range(7):  # sugar crystals scattered on the tooth
            x = 120 + k*75; y = 300 + 40*math.sin(k*1.7) + 6*math.sin(t*4 + k)
            rgb(c, "#ffffff"); c.save(); c.translate(x, y); c.rotate(k); c.rectangle(-22, -22, 44, 44); c.fill(); c.restore()
        if lt > 1.8:
            p = pop((lt - 1.8) / 0.3)
            molar(c, 760, 560, 0.8*p, t, 0, 0.0)
            text(c, "GUEST", 760, 330, 40, "#ffe100", "#000000", 8) if p > 0.9 else None
    elif si in (1, 3):
        molar(c, 680, 520, 0.95, t, g, 0.2 if si == 1 else 0.8, 0 if si == 1 else ease((lt - 2.5) / 1.2), 1.0 if si == 1 else 0.0)
        if si == 1 and lt > 2.0:
            q = pop((lt - 2.0) / 0.3)
            c.save(); c.translate(260, 300); c.scale(q, q)
            rgb(c, "#0b1d4a", 0.9); rr(c, -180, -60, 360, 120, 24); c.fill()
            text(c, "ENAMEL", 0, -18, 50, "#bff4ff", None); text(c, "#1 HARDEST", 0, 32, 34, "#ffe100", None)
            c.restore()
        if si == 3:
            for k in range(3):
                bx = 160 + k*150 + 20*math.sin(t*2 + k); by = 330 + 60*k
                bacterium(c, bx, by, 1.0, t, k)
                if lt > 0.6 + 0.4*k:  # munching a sugar cube
                    rgb(c, "#ffffff"); c.rectangle(bx + 60, by - 18, 30*(1 - min(1, (lt - 0.6 - 0.4*k)/1.2)), 30); c.fill()
                if lt > 2.0:
                    for j in range(3):
                        d = ((lt - 2.0)*0.8 + j*0.33) % 1
                        rgb(c, "#c8ff3a", 1 - d); c.arc(bx + 40 + 300*d, by + 20 + 60*d*math.sin(j), 12, 0, 2*math.pi); c.fill()
            if lt > 2.0: text(c, "ACID", 290, 690, 60, "#c8ff3a", "#1a3a00", 10)
    elif si == 2:
        # hardness meter: bone vs enamel
        rgb(c, "#000000", 0.45); rr(c, 110, 250, 860, 480, 30); c.fill()
        text(c, "HARDNESS", 540, 300, 46, "#ffffff", None)
        bb = ease((lt - 0.3) / 0.8); eb = ease((lt - 0.9) / 1.0)
        rgb(c, "#e8dcc0"); rr(c, 300, 380, 520*0.62*bb + 1, 90, 20); c.fill()
        rgb(c, "#bff4ff"); rr(c, 300, 530, 520*eb + 1, 90, 20); c.fill()
        # little bone + tooth icons
        rgb(c, "#f4ecd8"); c.set_line_width(26); c.set_line_cap(cairo.LINE_CAP_ROUND); c.move_to(170, 425); c.line_to(250, 425); c.stroke()
        for dx in (160, 260):
            for dy in (410, 440): c.arc(dx, dy, 16, 0, 2*math.pi); c.fill()
        rgb(c, "#ffffff"); rr(c, 175, 540, 70, 70, 18); c.fill()
        text(c, "BONE", 330, 425, 36, "#3a2a10", None, anchor="l") if bb > 0.3 else None
        text(c, "ENAMEL", 330, 575, 36, "#0b1d4a", None, anchor="l") if eb > 0.3 else None
        if lt > 1.9: text(c, "WINNER!", 700, 680, 48, "#ffe100", "#000000", 8)
        molar(c, 860, 1120, 0.6, t, 0, 0.9)
    elif si == 4:
        # chipped enamel + "no regrowth" sign
        molar(c, 760, 520, 0.85, t, 0, 0.9, 1.0)
        if lt > 0.6:
            p = pop((lt - 0.6) / 0.3)
            c.save(); c.translate(250, 400); c.scale(p, p)
            rgb(c, "#ffffff"); c.arc(0, 0, 110, 0, 2*math.pi); c.fill()
            rgb(c, "#4a9a3a"); c.set_line_width(10); c.move_to(0, 60); c.line_to(0, -40); c.stroke()
            c.move_to(0, -10); c.curve_to(-40, -30, -50, -60, -40, -70); c.stroke()
            rgb(c, "#e01b1b"); c.set_line_width(18); c.arc(0, 0, 110, 0, 2*math.pi); c.stroke(); c.move_to(-78, -78); c.line_to(78, 78); c.stroke()
            c.restore()
            text(c, "NO REGROWTH", 250, 570, 40, "#ffffff", "#000000", 8)
        if lt > 2.2:
            text(c, "BRUSH!", 260, 680, 72, "#ffe100", "#000000", 12)
        st["look"] = -0.2
    else:
        # giant toothbrush head slides in from the right
        k = ease((lt - 0.3) / 1.6)
        bx = 1400 - 760*k
        c.save(); c.translate(bx, 470)
        rgb(c, "#2a8ad0"); rr(c, 140, -40, 700, 80, 40); c.fill()
        rgb(c, "#ffffff"); rr(c, -260, -70, 420, 140, 40); c.fill()
        for i in range(9):
            for j in range(3):
                x = -230 + i*46; col = "#4ad0ff" if (i + j) % 2 else "#ffffff"
                rgb(c, col); rr(c, x, 70 + j*4, 26, 150 + 8*math.sin(t*20 + i), 10); c.fill()
        c.restore()
        if lt > 0.8:
            rgb(c, "#ffffff", 0.9)
            for j in range(6):
                fx = 700 + 60*math.sin(t*3 + j) - 400*k; fy = 760 + 30*math.cos(t*2 + j)
                c.arc(fx, fy, 30 + 6*j % 20, 0, 2*math.pi); c.fill()
        if 0.5 < lt <= dur and int(t*6) % 2 == 0:
            rgb(c, "#e01b1b", 0.92); rr(c, 120, 230, 560, 96, 20); c.fill(); text(c, "TOOTHBRUSH ALERT!", 400, 278, 44, "#ffffff", None)
        st["scared"] = 0.9; st["look"] = 0.9; st["shake"] = 7*ease((lt - 1.8) / 0.3)
    return st

def front(c, si, lt, t, dur):
    # the chewing surface of the molar the reporter stands on
    c.move_to(0, 1420)
    for x in range(0, W + 60, 60): c.line_to(x, 1400 + 22*math.sin(x/70))
    c.line_to(W, H); c.line_to(0, H); c.close_path()
    g2 = cairo.LinearGradient(0, 1380, 0, 1500); g2.add_color_stop_rgb(0, 1, 0.99, 0.95); g2.add_color_stop_rgb(1, 0.85, 0.8, 0.7)
    c.set_source(g2); c.fill()
