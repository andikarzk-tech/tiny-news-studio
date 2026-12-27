# Ep 9 - inside a sugar cube - LIVE REPORT. Helpers injected by engine/core.py.
EP = {
    "ep": 9, "tag": "LIVE REPORT", "next": "A TOOTH", "seed": 91,
    "palette": ["#f6dcc0", "#b0784a", "#2e1608"], "shadow": "#3a1c08",
    "banners": ["LIVE: INSIDE A SUGAR CUBE IN YOUR TEA", "EVERY GRAIN = A SUCROSE CRYSTAL", "SUCROSE = TWO SUGARS JOINED",
                "1 GLUCOSE + 1 FRUCTOSE", "THE CUBE IS DISSOLVING", "ALERT: HEADING FOR A TOOTH", "ALERT: HEADING FOR A TOOTH"],
    "ticker": "CUBE STATUS: MELTING  -  REPORTING FROM 0.001 METERS TALL  -  SOURCE: UCLA ILLUSTRATED GLOSSARY OF ORGANIC CHEMISTRY",
    "hot": ["SUGAR", "CUBE", "MELTING", "CRYSTAL", "SUCROSE", "TABLE", "TWO", "GLUCOSE", "FRUCTOSE", "DISSOLVING", "TOOTH"],
    "music": {"bpm": 116, "notes": [65.4, 82.4, 98, 73.4], "wave": "sine"},
    "sfx": [(0, 0.2, "splash", 0.8), (0, 3.4, "crack", 0.2), (1, 0.6, "whoosh", 0.7), (1, 2.6, "shimmer", 1.6), (2, 1.0, "pop", 0.2), (2, 3.0, "boing", 0.6),
            (3, 0.4, "pop", 0.2), (3, 1.4, "pop", 0.2), (3, 2.6, "ding", 0.7), (4, 0.8, "crack", 0.2), (4, 2.2, "crack", 0.2), (5, 0.5, "whoosh", 1.4), (5, 2.2, "splash", 0.7)],
    "busiest": [4.4, 3.8, 3.8, 3.2, 3.6, 3.2, 0.8],
}

def iso(c, x, y, s, top="#fffaf0", left="#eadcc8", right="#d6c4aa", line="#b89a78"):
    """isometric sugar grain cube centred at x,y"""
    c.save(); c.translate(x, y); c.scale(s, s)
    for pts, col in (([(0, -50), (50, -25), (0, 0), (-50, -25)], top), ([(-50, -25), (0, 0), (0, 55), (-50, 30)], left), ([(0, 0), (50, -25), (50, 30), (0, 55)], right)):
        c.move_to(*pts[0])
        for p in pts[1:]: c.line_to(*p)
        c.close_path(); rgb(c, col); c.fill_preserve(); rgb(c, line); c.set_line_width(3); c.stroke()
    rgb(c, "#ffffff", 0.8); c.arc(-14, -30, 6, 0, 2*math.pi); c.fill()
    c.restore()

def ring(c, x, y, r, n, col, edge, ang=0.0):
    c.move_to(x + r*math.cos(ang), y + r*math.sin(ang))
    for k in range(1, n): c.line_to(x + r*math.cos(ang + 2*math.pi*k/n), y + r*math.sin(ang + 2*math.pi*k/n))
    c.close_path(); rgb(c, col); c.fill_preserve(); rgb(c, edge); c.set_line_width(8); c.stroke()

def bg_texture(b, R):
    for k in range(40):  # stacked crystal walls
        iso(b, R.uniform(0, W), R.uniform(0, H), R.uniform(0.8, 2.2), "#f0dcc4", "#c8a888", "#b09070", "#8a6a4a")
    rgb(b, "#2e1608", 0.35); b.rectangle(0, 0, W, H); b.fill()

def ambient(c, t, parts):
    for (bx, by, br, sp) in parts[:14]:  # sparkles on crystal faces
        a = 0.5 + 0.5*math.sin(t*3 + bx)
        rgb(c, "#ffffff", 0.5*a); c.save(); c.translate(bx, by); c.rotate(math.pi/4)
        c.rectangle(-br*0.15, -br*0.6, br*0.3, br*1.2); c.fill(); c.rectangle(-br*0.6, -br*0.15, br*1.2, br*0.3); c.fill(); c.restore()

def scene(c, si, lt, t, dur, g):
    st = {"look": 0.5}
    if si == 0:
        # melting crystal ceiling: drips + one grain breaking loose
        for k in range(6):
            x = 120 + k*170
            iso(c, x, 300 + 20*math.sin(k), 1.3)
            d = (lt*0.6 + k*0.37) % 1.0
            rgb(c, "#c8803a", 0.85); c.arc(x, 360 + 380*d, 14, 0, 2*math.pi); c.fill()
        if lt > 3.2:
            f = ease((lt - 3.2) / 1.0)
            c.save(); c.translate(820, 460 + 260*f); c.rotate(f*2.5); iso(c, 0, 0, 1.7*pop((lt - 3.2)/0.2)); c.restore()
            text(c, "CRACK!", 820, 420, 64, "#ffe100", "#000000", 10)
        text(c, "MELTING", 540, 600, 70, "#ffd9a0", "#3a1c08", 10) if lt > 1.4 else None
        st["look"] = -0.4
    elif si == 1:
        # magnifying glass over one grain -> crystal lattice inside the lens
        z = ease((lt - 0.4) / 1.0)
        cx, cy, r = 560, 490, 60 + 150*z
        rgb(c, "#6a4a2a"); c.set_line_width(36); c.set_line_cap(cairo.LINE_CAP_ROUND)
        c.move_to(cx + r*0.72, cy + r*0.72); c.line_to(cx + r*0.72 + 150, cy + r*0.72 + 150); c.stroke()
        c.save(); c.arc(cx, cy, r, 0, 2*math.pi); c.clip()
        rgb(c, "#fff6e8"); c.paint()
        for i in range(-4, 5):
            for j in range(-4, 5):
                iso(c, cx + i*60 + (j % 2)*30, cy + j*36, 0.55*z, "#ffffff", "#e8e0f0", "#d8cce8", "#a898c0")
        c.restore()
        rgb(c, "#c0c8d0"); c.set_line_width(16); c.arc(cx, cy, r, 0, 2*math.pi); c.stroke()
        if lt > 2.4:
            q = pop((lt - 2.4) / 0.3)
            c.save(); c.translate(540, 228); c.scale(q, q); text(c, "SUCROSE", 0, 0, 66, "#ffffff", "#5a2a0a", 12); c.restore()
            text(c, "= TABLE SUGAR", 860, 740, 40, "#ffe100", "#000000", 8)
    elif si == 2:
        # two ring-sugars walk in and hold hands
        k = ease((lt - 0.3) / 1.2)
        gx, fx = 200 + 160*k, 880 - 160*k
        for x, n, col, edge, ang in ((gx, 6, "#ffffff", "#e0a030", 0.0), (fx, 5, "#ffe0f0", "#d04a8a", -math.pi/2)):
            yy = 470 + 12*math.sin(t*6 + x)
            ring(c, x, yy, 110, n, col, edge, ang)
            face(c, x, yy + 10, 1.1, 0.3*abs(math.sin(t*8 + x)), t, 0.0, 0.2)
        if lt > 1.5:
            rgb(c, "#5a2a0a"); c.set_line_width(14); c.set_line_cap(cairo.LINE_CAP_ROUND)
            c.move_to(gx + 100, 500); c.curve_to(gx + 140, 560, fx - 140, 560, fx - 100, 500); c.stroke()
            rgb(c, "#ff4a7a")
            for hx in (-34, 34):  # tiny hearts over the joined hands
                hx_ = 540 + hx; hy = 620 + 8*math.sin(t*5 + hx)
                c.move_to(hx_, hy); c.curve_to(hx_ - 28, hy - 26, hx_ - 10, hy - 46, hx_, hy - 28); c.curve_to(hx_ + 10, hy - 46, hx_ + 28, hy - 26, hx_, hy); c.fill()
        if lt > 2.6:
            text(c, "1 MOLECULE", 540, 270, 64, "#ffe100", "#000000", 10)
    elif si == 3:
        gx, fx = 360, 720
        ring(c, gx, 470, 120, 6, "#ffffff", "#e0a030", 0.0)
        ring(c, fx, 470, 120, 5, "#ffe0f0", "#d04a8a", -math.pi/2)
        if lt > 0.3: text(c, "GLUCOSE", gx, 650, 46, "#ffffff", "#000000", 8)
        if lt > 1.3: text(c, "FRUCTOSE", fx, 650, 46, "#ffb0d8", "#000000", 8)
        if lt > 2.2:  # padlock link
            p = pop((lt - 2.2) / 0.3)
            c.save(); c.translate(540, 470); c.scale(p, p)
            rgb(c, "#c8c8c8"); c.set_line_width(14); c.arc(0, -40, 34, math.pi, 2*math.pi); c.stroke()
            rgb(c, "#ffc21a"); rr(c, -50, -40, 100, 84, 14); c.fill_preserve(); rgb(c, "#8a6000"); c.set_line_width(5); c.stroke()
            rgb(c, "#3a2a00"); c.arc(0, -8, 10, 0, 2*math.pi); c.fill(); c.rectangle(-5, -6, 10, 26); c.fill()
            c.restore()
            text(c, "LOCKED TOGETHER", 540, 280, 58, "#ffe100", "#000000", 10)
    elif si == 4:
        # grains peel off and drift into the tea; cube meter drains
        for k in range(12):
            d = max(0, lt - 0.25*k) * 0.3
            x = 160 + (k*137) % 780 + 40*math.sin(t*2 + k)
            y = 320 + 80*(k % 3) - 160*d
            a = max(0, 1 - d*1.1)
            if a > 0:
                c.save(); c.translate(x, y); c.rotate(d*2 + k); c.push_group(); iso(c, 0, 0, 1.1 - 0.5*d); c.pop_group_to_source(); c.paint_with_alpha(a); c.restore()
        lvl = max(0.0, 1 - ease(lt / (dur - 0.3)))
        rgb(c, "#000000", 0.5); rr(c, 640, 960, 360, 90, 20); c.fill()
        rgb(c, "#ffffff"); rr(c, 660, 1000, 320*lvl + 1, 34, 12); c.fill()
        text(c, f"CUBE LEFT: {int(lvl*100)}%", 820, 980, 30, "#ffe100", None)
        st["look"] = 0.7
    else:
        # giant molar sweeps in from the top right on a tea wave
        k = ease((lt - 0.3) / 1.5)
        tx, ty = 1300 - 520*k, 380
        c.save(); c.translate(tx, ty); c.rotate(-0.15)
        c.move_to(-200, -120); c.curve_to(-200, -230, -60, -230, 0, -170); c.curve_to(60, -230, 200, -230, 200, -120)
        c.curve_to(210, 40, 150, 120, 120, 260); c.curve_to(100, 330, 40, 320, 30, 220); c.curve_to(20, 160, -20, 160, -30, 220)
        c.curve_to(-40, 320, -100, 330, -120, 260); c.curve_to(-150, 120, -210, 40, -200, -120); c.close_path()
        rgb(c, "#fffdf6"); c.fill_preserve(); rgb(c, "#c8bca8"); c.set_line_width(8); c.stroke()
        rgb(c, "#ffffff", 0.9); rr(c, -150, -150, 40, 120, 20); c.fill()
        c.restore()
        for j in range(8):  # current streaks
            x = (900 - ((lt*900 + j*140) % 1100)); y = 1020 + j*45
            rgb(c, "#ffe8c8", 0.5); c.set_line_width(8); c.move_to(x, y); c.line_to(x + 120, y); c.stroke()
        if 0.5 < lt <= dur and int(t*6) % 2 == 0:
            rgb(c, "#e01b1b", 0.92); rr(c, 100, 660, 520, 96, 20); c.fill(); text(c, "TOOTH AHEAD!", 360, 708, 48, "#ffffff", None)
        st["scared"] = 0.9; st["look"] = 0.9; st["shake"] = 6*ease((lt - 1.6) / 0.3)
        st["rx"] = 330 - 60*ease((lt - 1.8) / 1.2)
    return st

def front(c, si, lt, t, dur):
    lvl = 1400 - (60 if si >= 4 else 0)  # tea rising inside the cube
    c.move_to(0, H)
    for x in range(0, W + 40, 40): c.line_to(x, lvl + 14*math.sin(x/80 + t*3))
    c.line_to(W, H); c.close_path()
    g2 = cairo.LinearGradient(0, lvl, 0, lvl + 140); g2.add_color_stop_rgba(0, 0.72, 0.36, 0.1, 0.9); g2.add_color_stop_rgba(1, 0.36, 0.14, 0.03, 1)
    c.set_source(g2); c.fill()
