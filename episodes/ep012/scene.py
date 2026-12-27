# Ep 12 - inside a soap bubble - VIEWER QUESTION. Helpers injected by engine/core.py.
EP = {
    "ep": 12, "tag": "YOU ASKED", "next": "A SNOWFLAKE", "seed": 121,
    "palette": ["#ffc4ec", "#8a46c8", "#170838"], "shadow": "#10042a",
    "banners": ["VIEWER QUESTION: WHY ARE BUBBLES ROUND?", "THE WALL: A THIN SKIN OF SOAPY WATER", "SURFACE TENSION SHRINKS THE SKIN",
                "SMALLEST SKIN FOR THE AIR = A SPHERE", "OTHER SHAPES NEED MORE SKIN", "ALERT: DRIFTING INTO THE COLD", "ALERT: DRIFTING INTO THE COLD"],
    "ticker": "BUBBLE WALL: VERY THIN  -  REPORTING FROM 0.001 METERS TALL  -  SOURCE: EXPLORATORIUM",
    "hot": ["QUESTION", "ROUND", "SOAP", "BUBBLE", "THIN", "SKIN", "TIGHT", "SURFACE", "TENSION", "SMALL", "SMALLEST", "SPHERE", "MORE", "SNOWFLAKE"],
    "music": {"bpm": 96, "notes": [61.7, 77.8, 92.5, 69.3], "wave": "sine"},
    "sfx": [(0, 0.3, "ding", 1.0), (0, 2.8, "pop", 0.3), (1, 0.8, "whoosh", 0.9), (1, 2.4, "shimmer", 1.8), (2, 1.0, "boing", 0.7), (2, 2.8, "boing", 0.7),
            (3, 0.6, "pop", 0.2), (3, 2.6, "sting", 0.9), (4, 0.6, "pop", 0.2), (4, 1.6, "pop", 0.2), (4, 2.6, "pop", 0.2), (5, 0.5, "whoosh", 1.4), (5, 2.6, "shimmer", 1.4)],
    "busiest": [3.6, 3.4, 3.6, 3.6, 1.8, 3.6, 0.8],
}

def bg_texture(b, R):
    for k in range(9):  # iridescent swirls on the bubble wall
        cols = ["#7af0ff", "#ffe07a", "#ff7ad8", "#9aff8a"]
        rgb(b, cols[k % 4], 0.13); b.set_line_width(R.uniform(40, 110)); b.set_line_cap(cairo.LINE_CAP_ROUND)
        x, y = R.uniform(-200, W), R.uniform(0, H)
        b.move_to(x, y); b.curve_to(x + 300, y - 200, x + 500, y + 300, x + 900, y + 60); b.stroke()
    rgb(b, "#ffffff", 0.25); b.set_line_width(10); b.arc(W/2, H*0.48, 900, 0, 2*math.pi); b.stroke()

def ambient(c, t, parts):
    for (bx, by, br, sp) in parts[:10]:  # tiny reflections sliding around the wall
        a = t*0.15*(1 if br > 15 else -1) + bx
        x = W/2 + 480*math.cos(a); y = H*0.45 + 760*math.sin(a)
        rgb(c, "#ffffff", 0.35); c.arc(x, y, br*0.5, 0, 2*math.pi); c.fill()

def envelope(c, x, y, s):
    c.save(); c.translate(x, y); c.scale(s, s)
    rgb(c, "#fff4d8"); rr(c, -140, -90, 280, 180, 14); c.fill()
    rgb(c, "#e0c890"); c.set_line_width(6); c.move_to(-140, -90); c.line_to(0, 20); c.line_to(140, -90); c.stroke()
    rgb(c, "#e01b1b"); c.arc(0, 20, 22, 0, 2*math.pi); c.fill()
    c.restore()

def sphere(c, x, y, r):
    g2 = cairo.RadialGradient(x - r*0.35, y - r*0.35, r*0.1, x, y, r)
    g2.add_color_stop_rgba(0, 1, 1, 1, 0.9); g2.add_color_stop_rgba(0.6, 0.6, 0.85, 1, 0.45); g2.add_color_stop_rgba(1, 0.9, 0.5, 1, 0.75)
    c.set_source(g2); c.arc(x, y, r, 0, 2*math.pi); c.fill()
    rgb(c, "#ffffff"); c.set_line_width(4); c.arc(x, y, r, 0, 2*math.pi); c.stroke()

def poly(c, x, y, r, n, col, rot=0.0, star_=False):
    m = n*2 if star_ else n
    for k in range(m):
        rr_ = r if not star_ or k % 2 == 0 else r*0.45
        a = rot - math.pi/2 + 2*math.pi*k/m
        (c.move_to if k == 0 else c.line_to)(x + rr_*math.cos(a), y + rr_*math.sin(a))
    c.close_path(); rgb(c, col, 0.6); c.fill_preserve(); rgb(c, "#ffffff"); c.set_line_width(4); c.stroke()

def scene(c, si, lt, t, dur, g):
    st = {"look": 0.5}
    if si == 0:
        e = pop((lt - 0.2) / 0.4)
        envelope(c, 540, 330, 0.9*e)
        if lt > 0.9:
            q = pop((lt - 0.9) / 0.3)
            c.save(); c.translate(540, 560); c.scale(q, q)
            rgb(c, "#ffffff"); rr(c, -400, -90, 800, 180, 30); c.fill()
            text(c, "\"Why are bubbles", 0, -30, 52, "#3a1060", None)
            text(c, "always round?\"", 0, 36, 52, "#3a1060", None)
            c.restore()
        if lt > 2.8:
            for k in range(3): sphere(c, 220 + k*320, 730 + 10*math.sin(t*3 + k), 34)
    elif si == 1:
        # zoom into the wall: soap / water / soap sandwich
        z = ease((lt - 0.3) / 0.9)
        rgb(c, "#000000", 0.4); rr(c, 120, 230, 840, 520, 30); c.fill()
        layers = [("#ffb0e0", "SOAP"), ("#7ad8ff", "WATER"), ("#ffb0e0", "SOAP")]
        for k, (col, lab) in enumerate(layers):
            h = (60, 150, 60)[k]*z; y0 = 330 + (0, 70, 230)[k]*z
            c.move_to(160, y0)
            for x in range(160, 941, 30): c.line_to(x, y0 + 10*math.sin(x/50 + t*3))
            c.line_to(920, y0 + h); c.line_to(160, y0 + h); c.close_path(); rgb(c, col, 0.85); c.fill()
            if z > 0.8: text(c, lab, 540, y0 + h/2, 34, "#2a0a40", None)
        if lt > 2.2:
            q = pop((lt - 2.2) / 0.3)
            c.save(); c.translate(540, 680); c.scale(q, q); text(c, "SUPER THIN", 0, 0, 56, "#ffe100", "#000000", 10); c.restore()
    elif si == 2:
        # arrows all pulling the skin inward
        r = 250 - 70*ease((lt - 0.6) / 2.0)
        sphere(c, 540, 480, r)
        for k in range(12):
            a = 2*math.pi*k/12 + t*0.2
            x1, y1 = 540 + (r + 90)*math.cos(a), 480 + (r + 90)*math.sin(a)
            x2, y2 = 540 + (r + 15)*math.cos(a), 480 + (r + 15)*math.sin(a)
            rgb(c, "#ffe100"); c.set_line_width(10); c.move_to(x1, y1); c.line_to(x2, y2); c.stroke()
            c.move_to(x2, y2); c.line_to(x2 + 22*math.cos(a + 0.5), y2 + 22*math.sin(a + 0.5)); c.line_to(x2 + 22*math.cos(a - 0.5), y2 + 22*math.sin(a - 0.5)); c.close_path(); c.fill()
        if lt > 1.0: text(c, "SURFACE TENSION", 540, 755, 48, "#ffffff", "#2a0a40", 10)
    elif si == 3:
        # same air, three shapes: the sphere wins the smallest-skin trophy
        for k, (x, kind) in enumerate([(220, "cube"), (540, "sphere"), (860, "tetra")]):
            if lt > 0.3 + 0.4*k:
                p = pop((lt - 0.3 - 0.4*k) / 0.3)
                c.save(); c.translate(x, 470); c.scale(p, p)
                if kind == "sphere": sphere(c, 0, 0, 110)
                elif kind == "cube": poly(c, 0, 0, 130, 4, "#7af0ff", math.pi/4)
                else: poly(c, 0, 10, 150, 3, "#ffe07a")
                c.restore()
        if lt > 2.4:
            q = pop((lt - 2.4) / 0.3)
            c.save(); c.translate(540, 300); c.scale(q, q)
            rgb(c, "#ffc21a"); c.move_to(-50, -60); c.line_to(50, -60); c.curve_to(50, 0, 20, 20, 0, 20); c.curve_to(-20, 20, -50, 0, -50, -60); c.fill()
            c.rectangle(-10, 20, 20, 30); c.fill(); rr(c, -40, 46, 80, 18, 6); c.fill()
            c.restore()
            text(c, "SMALLEST SKIN", 540, 680, 50, "#ffe100", "#000000", 8)
    elif si == 4:
        shapes = [(220, 4, False, "#7af0ff"), (540, 5, True, "#ff9ae0"), (860, 3, False, "#ffe07a")]
        for k, (x, n, s_, col) in enumerate(shapes):
            m = ease((lt - 0.6 - 0.6*k) / 0.8)
            if m < 1:
                poly(c, x, 460, 130*(1 - m) + 1, n, col, t*0.5, s_)
            sphere(c, x, 460, 1 + 110*m)
            if 0.3 < m < 1: text(c, "MORE SKIN", x, 640, 32, "#ffffff", "#000000", 6)
            if m >= 1: text(c, "ROUND!", x, 640, 38, "#ffe100", "#000000", 6)
        st["look"] = 0.7
    else:
        # window frame passes by; snow outside
        k = ease((lt - 0.3) / 1.8)
        wx = 1200 - 900*k
        rgb(c, "#e8e0d0"); c.set_line_width(40); c.rectangle(wx - 260, 240, 520, 520); c.stroke()
        c.move_to(wx, 240); c.line_to(wx, 760); c.move_to(wx - 260, 500); c.line_to(wx + 260, 500); c.stroke()
        for j in range(26):
            sx = (j*97 + 40) % W; sy = (j*173 + t*120) % 900 + 200
            if sx > wx - 240 or j % 3 == 0:
                rgb(c, "#ffffff", 0.9); c.arc(sx, sy, 6 + j % 4, 0, 2*math.pi); c.fill()
        if 0.5 < lt <= dur and int(t*6) % 2 == 0:
            rgb(c, "#1a6ad0", 0.92); rr(c, 560, 960, 470, 96, 20); c.fill(); text(c, "COLD FRONT!", 795, 1008, 44, "#ffffff", None)
        st["scared"] = 0.7; st["look"] = 0.9; st["shake"] = 3
        st["ry"] = 1175 - 20*math.sin(t*2)
    return st

def front(c, si, lt, t, dur):
    # curved bottom of the bubble the reporter floats on
    g2 = cairo.LinearGradient(0, 1380, 0, 1490); g2.add_color_stop_rgba(0, 1, 0.8, 1, 0.0); g2.add_color_stop_rgba(1, 0.6, 0.9, 1, 0.6)
    c.set_source(g2); c.move_to(0, 1490); c.curve_to(300, 1400, 780, 1400, W, 1490); c.line_to(W, 1490); c.close_path(); c.fill()
    rgb(c, "#ffffff", 0.7); c.set_line_width(6); c.move_to(0, 1488); c.curve_to(300, 1398, 780, 1398, W, 1488); c.stroke()
