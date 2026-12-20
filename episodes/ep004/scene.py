# Ep 4 - inside an egg - VIEWER QUESTION. Helpers injected by engine/core.py.
EP = {
    "ep": 4, "tag": "YOU ASKED", "next": "THE MICROWAVE", "seed": 41,
    "palette": ["#fff7d6", "#f2d98a", "#8a6418"], "shadow": "#6a4a10",
    "banners": ["VIEWER QUESTION: CAN AIR GET IN?", "EGGSHELL: ABOUT 7,000 PORES", "AIR CELL AT THE BIG END",
                "EGG COOLS, AIR GETS PULLED IN", "AIR CELL = SHOCK ABSORBER", "ALERT: HEADING FOR THE MICROWAVE", "ALERT: HEADING FOR THE MICROWAVE"],
    "ticker": "YOU ASKED, WE SHRANK  -  REPORTING FROM 0.001 METERS TALL  -  SOURCE: PENN STATE EXTENSION",
    "hot": ["QUESTION", "AIR", "EGG?", "YES!", "THOUSAND", "PORES.", "AIR.", "CELL.", "COOLS", "SHRINKS,", "PORES.", "ABSORBER.", "MICROWAVE!"],
    "music": {"bpm": 116, "notes": [73.4, 82.4, 61.7, 73.4], "wave": "square"},
    "sfx": [(0, 0.3, "ding", 1.0), (0, 2.6, "pop", 0.3), (1, 1.0, "shimmer", 2.5), (2, 0.6, "pop", 0.3), (3, 1.5, "whoosh", 1.2),
            (4, 1.5, "boing", 0.8), (4, 2.6, "boing", 0.8), (5, 0.5, "whoosh", 0.8), (5, 2.2, "alarm", 1.2)],
    "busiest": [3.5, 4.5, 3.0, 4.0, 3.0, 3.6, 0.8],
}

def bg_texture(b, R):
    # translucent egg white, yolk glow low in frame, membrane curve at the edges
    g = cairo.RadialGradient(800, 1700, 50, 800, 1700, 700)
    g.add_color_stop_rgba(0, 1, 0.7, 0.1, 0.9); g.add_color_stop_rgba(0.6, 1, 0.75, 0.2, 0.35); g.add_color_stop_rgba(1, 1, 0.8, 0.3, 0)
    b.set_source(g); b.paint()
    for k in range(18):
        rgb(b, "#ffffff", R.uniform(0.08, 0.2)); b.set_line_width(R.uniform(3, 8))
        x, y = R.uniform(0, W), R.uniform(0, H)
        b.move_to(x, y); b.curve_to(x + 80, y - 60, x + 160, y + 60, x + 260, y); b.stroke()
    rgb(b, "#ffffff", 0.35); b.set_line_width(40)
    b.save(); b.translate(W/2, H/2); b.scale(1, 1.55); b.arc(0, 0, 720, 0, 2*math.pi); b.restore(); b.stroke()

def ambient(c, t, parts):
    for (bx, by, br, sp) in parts:
        y = (by - t*sp*0.5) % (H + 100) - 50
        rgb(c, "#ffffff", 0.25); c.arc(bx + 8*math.sin(t*0.7 + bx), y, br*0.5, 0, 2*math.pi); c.fill()
        rgb(c, "#ffffff", 0.5); c.arc(bx + 8*math.sin(t*0.7 + bx) - br*0.15, y - br*0.15, br*0.12, 0, 2*math.pi); c.fill()

def egg_path(c, x, y, sx, sy):
    # wide (big) end at the TOP, narrow tip at the bottom
    c.save(); c.translate(x, y); c.scale(sx, sy); c.rotate(math.pi)
    c.move_to(0, -160); c.curve_to(90, -160, 125, -30, 125, 30); c.curve_to(125, 100, 75, 140, 0, 140)
    c.curve_to(-75, 140, -125, 100, -125, 30); c.curve_to(-125, -30, -90, -160, 0, -160); c.close_path()
    c.restore()

def egg_outline(c, x, y, s, fill="#fffaf0"):
    egg_path(c, x, y, s, s)
    rgb(c, fill); c.fill_preserve(); rgb(c, "#c9a86a"); c.set_line_width(8); c.stroke()

def air_cell(c, x, y, s, k=1.0):
    # crescent pocket just under the shell at the big end (top)
    c.save(); c.translate(x, y); c.scale(s, s)
    c.move_to(-85, -108); c.curve_to(-40, -118 + 32*k, 40, -118 + 32*k, 85, -108)
    c.curve_to(55, -142, -55, -142, -85, -108); c.close_path(); c.restore()
    rgb(c, "#9fdcff"); c.fill()

def scene(c, si, lt, t, dur, g):
    st = {"look": 0.5}
    if si == 0:
        q = pop((lt - 0.3) / 0.35)
        c.save(); c.translate(540, 460); c.scale(q, q)
        rgb(c, "#ffffff"); rr(c, -420, -170, 840, 300, 40); c.fill()
        c.move_to(-300, 128); c.line_to(-250, 200); c.line_to(-220, 128); c.close_path(); c.fill()
        rgb(c, "#7a8a99"); c.arc(-330, -80, 50, 0, 2*math.pi); c.fill()
        rgb(c, "#ffffff"); c.arc(-330, -95, 18, 0, 2*math.pi); c.fill(); c.arc(-330, -50, 30, math.pi, 2*math.pi); c.fill()
        text(c, "VIEWER QUESTION", -250, -90, 40, "#e01b1b", None, anchor="l")
        text(c, "Can air get", 0, -5, 66, "#1a1a1a", None)
        text(c, "inside an egg?", 0, 75, 66, "#1a1a1a", None)
        c.restore()
        if lt > 2.6:
            p = pop((lt - 2.6) / 0.3)
            c.save(); c.translate(930, 650 + 10*math.sin(t*4)); c.scale(p, p); text(c, "?", 0, 0, 200, "#ffe100", "#8a6418", 14); c.restore()
    elif si == 1:
        # cross-section of shell, pores lighting up, counter
        rgb(c, "#f6ead2"); c.move_to(80, 640); c.curve_to(300, 420, 780, 420, 1000, 640); c.line_to(1000, 720); c.curve_to(780, 500, 300, 500, 80, 720); c.close_path(); c.fill_preserve()
        rgb(c, "#c9a86a"); c.set_line_width(6); c.stroke()
        lit = ease((lt - 0.4) / 2.6)
        for k in range(16):
            u = (k + 0.5)/16
            x = 80 + 920*u; y = 640 - 4*190*u*(1 - u) + 40
            rgb(c, "#5a3a10"); rr(c, x - 6, y - 38, 12, 76, 6); c.fill()
            if u < lit:
                rgb(c, "#9fdcff", 0.8); c.arc(x, y - 60 - 10*math.sin(t*5 + k), 9, 0, 2*math.pi); c.fill()
        n = int(7000*ease((lt - 0.8) / 3.0))
        q = pop((lt - 0.8) / 0.3)
        c.save(); c.translate(540, 300); c.scale(q, q)
        rgb(c, "#8a6418", 0.9); rr(c, -330, -70, 660, 140, 30); c.fill()
        text(c, f"~{n:,} PORES", 0, 0, 74, "#ffffff", None); c.restore()
        st["look"] = 0.8
    elif si == 2:
        q = pop(lt / 0.35)
        egg_outline(c, 560, 520, 1.45*q)
        air_cell(c, 560, 520, 1.45*q)
        if lt > 1.4:
            text(c, "AIR CELL", 880, 330, 54, "#2a7ab0", "#ffffff", 8)
            rgb(c, "#2a7ab0"); c.set_line_width(8); c.set_line_cap(cairo.LINE_CAP_ROUND)
            c.move_to(780, 345); c.line_to(650, 330); c.stroke()
        if lt > 2.2:
            text(c, "BIG END", 230, 330, 46, "#8a6418", "#ffffff", 8)
        st["look"] = 0.9
    elif si == 3:
        k = ease((lt - 0.8) / 2.5)
        egg_outline(c, 540, 500, 1.4)
        # contents shrinking from the shell
        egg_path(c, 540, 500 + 18*k, 1.33*(1 - 0.05*k), 1.33*(1 - 0.09*k)); rgb(c, "#ffe9a8"); c.fill()
        rgb(c, "#ffb020"); c.arc(540, 560 + 30*k, 85, 0, 2*math.pi); c.fill()
        air_cell(c, 540, 500, 1.4, 0.4 + 0.6*k)
        for j in range(3):  # air arrows through pores at the top
            p = (lt*0.9 + j/3) % 1
            x = 470 + j*70
            rgb(c, "#2a7ab0", 1 - p); c.set_line_width(8); c.set_line_cap(cairo.LINE_CAP_ROUND)
            c.move_to(x, 220 + 70*p); c.line_to(x, 260 + 70*p); c.stroke()
            c.move_to(x - 14, 246 + 70*p); c.line_to(x, 262 + 70*p); c.line_to(x + 14, 246 + 70*p); c.stroke()
        text(c, "COOLS", 170, 320, 46, "#2a7ab0", "#ffffff", 8)
        if lt > 1.8: text(c, "SHRINKS", 170, 520, 46, "#c06a00", "#ffffff", 8)
        if lt > 3.0: text(c, "AIR IN", 900, 320, 52, "#2a7ab0", "#ffffff", 8)
    elif si == 4:
        egg_outline(c, 540, 500, 1.4, "#fff1c8")
        air_cell(c, 540, 500, 1.4)
        b = abs(math.sin(t*4))*18 if lt > 1.5 else 0
        # chick silhouette inside
        rgb(c, "#ffcc33"); c.arc(540, 590 - b*0.3, 95, 0, 2*math.pi); c.fill(); c.arc(590, 480 - b*0.3, 55, 0, 2*math.pi); c.fill()
        rgb(c, "#1a1a1a"); c.arc(605, 470 - b*0.3, 8, 0, 2*math.pi); c.fill()
        rgb(c, "#ff8a00"); c.move_to(640, 480); c.line_to(670, 490); c.line_to(640, 500); c.close_path(); c.fill()
        # spring cushion icon
        c.save(); c.translate(860, 380 + b)
        rgb(c, "#2a7ab0"); c.set_line_width(10)
        c.move_to(-40, -60)
        for k in range(6): c.line_to(40 if k % 2 == 0 else -40, -40 + k*16)
        c.stroke(); c.restore()
        if lt > 1.5: text(c, "SHOCK ABSORBER", 540, 270, 58, "#2a7ab0", "#ffffff", 10)
    else:
        # plate of leftovers slides in + microwave sign
        sl = ease(lt / 1.0)
        px = 1300 - 560*sl
        rgb(c, "#ffffff"); c.save(); c.translate(px, 560); c.scale(1, 0.35); c.arc(0, 0, 260, 0, 2*math.pi); c.restore(); c.fill()
        rgb(c, "#d8d8d8"); c.save(); c.translate(px, 560); c.scale(1, 0.35); c.arc(0, 0, 200, 0, 2*math.pi); c.restore(); c.fill()
        for k in range(14):
            rgb(c, "#f0c040"); c.set_line_width(14); c.set_line_cap(cairo.LINE_CAP_ROUND)
            c.move_to(px - 150 + k*22, 560); c.curve_to(px - 120 + k*20, 470, px - 60 + k*12, 520, px - 40 + k*10, 470 + (k % 3)*10); c.stroke()
        for k in range(5): rgb(c, "#4fbf3a"); c.arc(px - 100 + k*50, 540 - (k % 2)*30, 16, 0, 2*math.pi); c.fill()
        if lt <= dur: text(c, "LEFTOVERS", px, 680, 44, "#ffffff", "#8a6418", 8)
        if lt > 2.0 and lt <= dur:
            q = pop((lt - 2.0) / 0.3)
            c.save(); c.translate(300, 300); c.rotate(-0.08); c.scale(q, q)
            rgb(c, "#2b2b2b"); rr(c, -170, -100, 340, 200, 20); c.fill()
            rgb(c, "#ffb24a", 0.8); rr(c, -145, -75, 210, 150, 12); c.fill()
            rgb(c, "#555555"); rr(c, 85, -75, 60, 150, 8); c.fill()
            rgb(c, "#e01b1b"); c.arc(115, -40, 10, 0, 2*math.pi); c.fill()
            c.restore()
            text(c, "NEXT STOP", 300, 450, 44, "#e01b1b", "#ffffff", 8) if int(t*5) % 2 == 0 else None
        st["rx"] = 330 + 20*math.sin(t*8)*ease(lt / 1.0); st["scared"] = 0.8; st["look"] = 0.9
    return st
