# Ep 13 - on a snowflake - LIVE REPORT. Helpers injected by engine/core.py.
EP = {
    "ep": 13, "tag": "LIVE REPORT", "next": "A DOG'S NOSE", "seed": 131,
    "palette": ["#e4f2ff", "#5a86b8", "#08172c"], "shadow": "#061020",
    "banners": ["LIVE: ON A SNOWFLAKE IN A WINTER CLOUD", "STEP 1: VAPOR CONDENSES ON A PARTICLE", "STEP 2: IT FREEZES INTO AN ICE CRYSTAL",
                "COUNT THE ARMS", "ICE CRYSTALS ARE SIX-SIDED", "ALERT: LANDING ON A DOG'S NOSE", "ALERT: LANDING ON A DOG'S NOSE"],
    "ticker": "CLOUD TEMPERATURE: BELOW FREEZING  -  REPORTING FROM 0.001 METERS TALL  -  SOURCE: NOAA SCIJINKS",
    "hot": ["SNOWFLAKE", "FREEZING", "VAPOR", "PARTICLE", "ICE", "CRYSTAL", "GROW", "SIX", "SIX-SIDED", "NOSE"],
    "music": {"bpm": 92, "notes": [92.5, 116.5, 103.8, 77.8], "wave": "sine"},
    "sfx": [(0, 0.3, "shimmer", 1.6), (0, 3.0, "whoosh", 1.0), (1, 0.8, "pop", 0.2), (1, 2.6, "shimmer", 1.4), (2, 0.6, "crack", 0.2), (2, 1.8, "ding", 0.6),
            (3, 1.0, "pop", 0.15), (3, 1.4, "pop", 0.15), (3, 1.8, "pop", 0.15), (3, 2.2, "pop", 0.15), (3, 2.6, "pop", 0.15), (3, 3.0, "ding", 0.6),
            (4, 1.4, "sting", 0.9), (5, 0.5, "whoosh", 1.6), (5, 2.6, "boing", 0.6)],
    "busiest": [3.6, 4.2, 3.0, 3.6, 3.2, 3.6, 0.8],
}

def bg_texture(b, R):
    for k in range(18):  # soft cloud puffs
        rgb(b, "#cfe4ff", 0.08); b.arc(R.uniform(0, W), R.uniform(0, H), R.uniform(120, 300), 0, 2*math.pi); b.fill()

def ambient(c, t, parts):
    for (bx, by, br, sp) in parts:  # falling flakes
        y = (by + t*sp*1.5) % (H + 60) - 30
        rgb(c, "#ffffff", 0.7); c.arc(bx + 20*math.sin(t + by), y, br*0.3, 0, 2*math.pi); c.fill()

def flake(c, x, y, r, rot, arms=6, col="#ffffff", glow=0.0):
    c.save(); c.translate(x, y); c.rotate(rot)
    c.set_line_cap(cairo.LINE_CAP_ROUND)
    for k in range(arms):
        c.save(); c.rotate(2*math.pi*k/6)
        if glow > 0: rgb(c, "#9ad8ff", 0.5*glow); c.set_line_width(r*0.22); c.move_to(0, 0); c.line_to(0, -r); c.stroke()
        rgb(c, col); c.set_line_width(r*0.09); c.move_to(0, 0); c.line_to(0, -r); c.stroke()
        for f in (0.45, 0.7):
            c.set_line_width(r*0.06)
            c.move_to(0, -r*f); c.line_to(r*0.22, -r*f - r*0.18); c.move_to(0, -r*f); c.line_to(-r*0.22, -r*f - r*0.18); c.stroke()
        c.restore()
    c.restore()

def hexagon(c, x, y, r, col, a=1.0, rot=0.0, fill=True):
    for k in range(6):
        ang = rot + math.pi/6 + 2*math.pi*k/6
        (c.move_to if k == 0 else c.line_to)(x + r*math.cos(ang), y + r*math.sin(ang))
    c.close_path(); rgb(c, col, a)
    if fill: c.fill_preserve(); rgb(c, "#ffffff", a)
    c.set_line_width(5); c.stroke()

def water(c, x, y, s):
    rgb(c, "#e03a3a"); c.arc(x, y, 14*s, 0, 2*math.pi); c.fill()
    rgb(c, "#ffffff")
    for d in (-1, 1): c.arc(x + d*13*s, y + 11*s, 8*s, 0, 2*math.pi); c.fill()

def scene(c, si, lt, t, dur, g):
    st = {"look": 0.4}
    if si == 0:
        flake(c, 540, 470, 230, t*0.25, glow=0.6)
        if lt > 1.6:
            p = pop((lt - 1.6) / 0.3)
            c.save(); c.translate(850, 720); c.scale(p, p)
            rgb(c, "#0b1d4a", 0.9); rr(c, -170, -50, 340, 100, 20); c.fill()
            text(c, "BELOW 0\u00b0C", 0, 0, 50, "#9ad8ff", None)
            c.restore()
        st["look"] = -0.2
    elif si == 1:
        # vapor dots converge on a dust particle
        rgb(c, "#8a6a4a"); c.save(); c.translate(540, 470); c.rotate(t)
        c.move_to(-30, -10); c.line_to(-8, -34); c.line_to(28, -20); c.line_to(32, 16); c.line_to(0, 34); c.line_to(-28, 20); c.close_path(); c.fill(); c.restore()
        if lt > 0.5: text(c, "PARTICLE", 540, 600, 40, "#ffe100", "#000000", 8)
        for k in range(16):
            a = 2*math.pi*k/16 + t*0.3
            d = 330 - 270*ease((lt - 0.8 - 0.05*k) / 2.0)
            rgb(c, "#cfeaff", 0.85); c.arc(540 + d*math.cos(a), 470 + d*math.sin(a)*0.8, 14, 0, 2*math.pi); c.fill()
        if lt > 3.0:
            rgb(c, "#9ad8ff", 0.6); c.arc(540, 470, 70, 0, 2*math.pi); c.fill()
            text(c, "VAPOR CONDENSES", 540, 270, 48, "#ffffff", "#0b1d4a", 10)
    elif si == 2:
        # droplet -> hexagonal crystal -> growing
        f = ease((lt - 0.4) / 0.6)
        if f < 1:
            rgb(c, "#9ad8ff", 0.8); c.arc(540, 470, 70, 0, 2*math.pi); c.fill()
        hexagon(c, 540, 470, 70*f + 1, "#bfe6ff", 0.9*f)
        if lt > 1.4:
            gr = ease((lt - 1.4) / 2.0)
            flake(c, 540, 470, 80 + 200*gr, 0.0, col="#e8f6ff")
            hexagon(c, 540, 470, 70, "#bfe6ff", 0.9)
            text(c, "GROWING", 540, 730, 44, "#ffe100", "#000000", 8)
        if 0.5 < lt < 1.4: text(c, "FREEZE!", 540, 300, 60, "#ffffff", "#0b1d4a", 10)
    elif si == 3:
        # count the arms: each lights up with a number
        flake(c, 540, 470, 250, 0.0)
        for k in range(6):
            tk = 0.9 + 0.4*k
            if lt > tk:
                a = -math.pi/2 + 2*math.pi*k/6
                x, y = 540 + 300*math.cos(a), 470 + 290*math.sin(a)*0.95
                p = pop((lt - tk) / 0.25)
                c.save(); c.translate(x, max(250, min(720, y))); c.scale(p, p)
                rgb(c, "#ffe100"); c.arc(0, 0, 40, 0, 2*math.pi); c.fill()
                text(c, str(k + 1), 0, 0, 50, "#0b1d4a", None)
                c.restore()
        st["look"] = 0.6
    elif si == 4:
        # molecules settle into a hexagonal ring, then the hexagon becomes the flake core
        for k in range(6):
            a = -math.pi/2 + 2*math.pi*k/6
            m = ease((lt - 0.2 - 0.12*k) / 0.8)
            x = 540 + (160 + 300*(1 - m))*math.cos(a + (1 - m)*2); y = 470 + (160 + 300*(1 - m))*math.sin(a + (1 - m)*2)
            water(c, x, y, 1.4)
        if lt > 1.3:
            hexagon(c, 540, 470, 160, "#bfe6ff", 0.0, fill=False)
            rgb(c, "#ffffff"); c.set_line_width(6); hexagon(c, 540, 470, 160, "#ffffff", 0.9, fill=False)
            text(c, "6 SIDES", 540, 470, 50, "#ffe100", "#000000", 10)
        if lt > 2.4:
            for k, x in enumerate((180, 900)):
                flake(c, x, 330 + 300*k, 70, t*0.5, col="#ffffff")
    else:
        # falling toward a giant black dog nose rising from below
        k = ease((lt - 0.3) / 2.0)
        ny = 1400 - 760*k
        c.save(); c.translate(780, ny)
        rgb(c, "#1e1a1a"); c.move_to(-260, -40); c.curve_to(-260, -200, 260, -200, 260, -40); c.curve_to(260, 120, 80, 160, 0, 200); c.curve_to(-80, 160, -260, 120, -260, -40); c.fill()
        rgb(c, "#3a3434"); c.arc(-90, -60, 50, 0, 2*math.pi); c.fill(); c.arc(90, -60, 50, 0, 2*math.pi); c.fill()
        rgb(c, "#000000"); c.arc(-95, -45, 40, 0, 2*math.pi); c.fill(); c.arc(95, -45, 40, 0, 2*math.pi); c.fill()
        rgb(c, "#ffffff", 0.5); c.arc(-140, -130, 26, 0, 2*math.pi); c.fill()
        c.restore()
        for j in range(5):  # speed lines (falling)
            x = 120 + j*200; y = (t*900 + j*170) % 700 + 230
            rgb(c, "#ffffff", 0.5); c.set_line_width(6); c.move_to(x, y); c.line_to(x, y + 90); c.stroke()
        if 0.5 < lt <= dur and int(t*6) % 2 == 0:
            rgb(c, "#e01b1b", 0.92); rr(c, 120, 230, 520, 96, 20); c.fill(); text(c, "NOSE BELOW!", 380, 278, 46, "#ffffff", None)
        st["scared"] = 0.9; st["look"] = 0.8; st["shake"] = 5*ease((lt - 2.0) / 0.3)
    return st

def front(c, si, lt, t, dur):
    # the icy arm the reporter stands on
    c.save(); c.translate(330, 1460); c.rotate(-0.05)
    rgb(c, "#dff2ff", 0.95); rr(c, -420, -24, 1100, 48, 24); c.fill()
    rgb(c, "#ffffff"); c.set_line_width(5); rr(c, -420, -24, 1100, 48, 24); c.stroke()
    for x in (500, 640):
        c.set_line_width(22); rgb(c, "#dff2ff"); c.move_to(x, 0); c.line_to(x + 80, -110); c.stroke()
    c.restore()
