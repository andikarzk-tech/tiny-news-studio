# Ep 11 - on a toothbrush - WEATHER FORECAST. Helpers injected by engine/core.py.
EP = {
    "ep": 11, "tag": "WEATHER", "next": "A SOAP BUBBLE", "seed": 111,
    "palette": ["#a8f5e4", "#24a090", "#042e2a"], "shadow": "#02201c",
    "banners": ["FORECAST: HEAVY FOAM, BRISTLE STORMS", "MINTY FOAM BLIZZARD, TWICE A DAY", "WARNING: FRAYED BRISTLES",
                "ADA: REPLACE EVERY 3-4 MONTHS", "OR SOONER IF BRISTLES ARE FRAYED", "ALERT: SOAP BUBBLE FORMING", "ALERT: SOAP BUBBLE FORMING"],
    "ticker": "MINT LEVEL: EXTREME  -  REPORTING FROM 0.001 METERS TALL  -  SOURCE: AMERICAN DENTAL ASSOCIATION (MOUTHHEALTHY.ORG)",
    "hot": ["WEATHER", "TOOTHBRUSH", "FOAM", "STORMS", "BLIZZARD", "FRAYED", "BENT", "REPLACE", "THREE", "FOUR", "MONTHS", "SOONER", "SOAP", "BUBBLE"],
    "music": {"bpm": 100, "notes": [87.3, 110, 98, 73.4], "wave": "sine"},
    "sfx": [(0, 0.3, "ding", 0.9), (0, 2.2, "whoosh", 1.0), (1, 0.5, "whoosh", 1.5), (1, 2.6, "shimmer", 1.6), (2, 1.0, "boing", 0.6), (2, 2.8, "alarm", 0.8),
            (3, 0.6, "pop", 0.2), (3, 1.6, "pop", 0.2), (3, 2.8, "ding", 0.7), (4, 1.0, "crack", 0.2), (5, 0.6, "splash", 0.7), (5, 2.4, "pop", 0.3)],
    "busiest": [4.0, 3.2, 3.6, 3.8, 2.8, 3.4, 0.8],
}

def bg_texture(b, R):
    for k in range(70):  # distant bristle forest
        x = R.uniform(0, W); h = R.uniform(300, 900)
        rgb(b, "#d8fff6", 0.08); rr(b, x, H - h, 26, h, 13); b.fill()
    for k in range(30):
        rgb(b, "#ffffff", 0.06); b.arc(R.uniform(0, W), R.uniform(0, H*0.6), R.uniform(30, 90), 0, 2*math.pi); b.fill()

def ambient(c, t, parts):
    for (bx, by, br, sp) in parts:  # drifting mint flakes
        y = (by + t*sp*1.2) % (H + 60) - 30
        x = (bx + t*sp*0.6) % W
        rgb(c, "#ffffff", 0.55); c.save(); c.translate(x, y); c.rotate(t + bx)
        c.set_line_width(3)
        for a in range(3): c.move_to(-br*0.4, 0); c.line_to(br*0.4, 0); c.rotate(math.pi/3)
        c.stroke(); c.restore()

def foam_cloud(c, x, y, s, a=1.0):
    c.save(); c.translate(x, y); c.scale(s, s)
    rgb(c, "#ffffff", a)
    for dx, dy, r in ((-70, 10, 55), (-10, -20, 70), (60, 5, 55), (0, 30, 60), (110, 25, 40), (-120, 30, 38)):
        c.arc(dx, dy, r, 0, 2*math.pi); c.fill()
    rgb(c, "#bdf0e6", a); c.arc(30, 40, 30, 0, 2*math.pi); c.fill()
    c.restore()

def weather_board(c, title, rows, p):
    c.save(); c.translate(540, 450); c.scale(p, p)
    rgb(c, "#06463e", 0.92); rr(c, -430, -210, 860, 420, 30); c.fill()
    rgb(c, "#5affd8"); c.set_line_width(5); rr(c, -430, -210, 860, 420, 30); c.stroke()
    text(c, title, 0, -160, 46, "#ffe100", None)
    for k, (icon, s, v) in enumerate(rows):
        y = -70 + k*95
        icon(c, -330, y)
        text(c, s, -260, y, 40, "#ffffff", None, anchor="l")
        text(c, v, 390, y, 40, "#5affd8", None, anchor="r")
    c.restore()

def ic_foam(c, x, y): foam_cloud(c, x, y, 0.35)
def ic_storm(c, x, y):
    foam_cloud(c, x, y - 10, 0.3); rgb(c, "#ffe100"); c.move_to(x, y); c.line_to(x - 14, y + 30); c.line_to(x + 4, y + 26); c.line_to(x - 6, y + 50); c.line_to(x + 18, y + 18); c.line_to(x + 2, y + 22); c.close_path(); c.fill()
def ic_mint(c, x, y):
    rgb(c, "#4adf8a"); c.save(); c.translate(x, y); c.rotate(0.5); c.scale(1, 0.55); c.arc(0, 0, 34, 0, 2*math.pi); c.restore(); c.fill()

def bristle(c, x, base, h, t, fray=0.0, col="#ffffff"):
    c.set_line_cap(cairo.LINE_CAP_ROUND)
    rgb(c, col); c.set_line_width(30)
    bend = fray*80*math.sin(x)
    c.move_to(x, base); c.curve_to(x, base - h*0.5, x + bend*0.5, base - h*0.8, x + bend, base - h); c.stroke()
    if fray > 0.3:  # split tips
        c.set_line_width(10)
        for d in (-1, 1):
            c.move_to(x + bend, base - h); c.line_to(x + bend + d*40*fray, base - h - 50*fray); c.stroke()

def calendar(c, x, y, s, month, hl):
    c.save(); c.translate(x, y); c.scale(s, s)
    rgb(c, "#ffffff"); rr(c, -90, -80, 180, 170, 16); c.fill()
    rgb(c, "#e01b1b" if hl else "#24a090"); rr(c, -90, -80, 180, 50, 16); c.fill(); c.rectangle(-90, -50, 180, 20); c.fill()
    text(c, month, 0, -54, 30, "#ffffff", None)
    for i in range(4):
        for j in range(3):
            rgb(c, "#c8d8d4"); c.rectangle(-70 + i*38, -10 + j*30, 26, 20); c.fill()
    c.restore()

def scene(c, si, lt, t, dur, g):
    st = {"look": 0.4}
    if si == 0:
        p = pop((lt - 0.4) / 0.35)
        weather_board(c, "TOOTHBRUSH FORECAST", [(ic_foam, "FOAM", "HEAVY"), (ic_storm, "STORMS", "SCATTERED"), (ic_mint, "MINT", "100%")], p)
    elif si == 1:
        for k in range(4):  # foam clouds rolling across
            x = (lt*260 + k*330) % 1400 - 200
            foam_cloud(c, x, 330 + 120*(k % 2), 1.1)
        if lt > 1.2:
            rgb(c, "#000000", 0.45); rr(c, 600, 560, 420, 160, 24); c.fill()
            text(c, "2x", 700, 640, 90, "#ffe100", "#000000", 8)
            # sun + moon icons
            rgb(c, "#ffd23f"); c.arc(860, 610, 34, 0, 2*math.pi); c.fill()
            rgb(c, "#dfe8ff"); c.arc(950, 670, 30, 0, 2*math.pi); c.fill(); rgb(c, "#06463e"); c.arc(962, 660, 26, 0, 2*math.pi); c.fill()
    elif si == 2:
        f = ease((lt - 0.6) / 1.6)
        for k in range(8):
            bristle(c, 140 + k*115, 780, 320 + 30*math.sin(k*3), t, f*(0.6 + 0.4*(k % 2)), "#ffffff" if k % 2 else "#7ae8ff")
        if lt > 2.6:
            rgb(c, "#e01b1b", 0.95); rr(c, 250, 230, 580, 100, 20); c.fill()
            text(c, "FRAYED BRISTLES", 540, 280, 48, "#ffffff", None)
        st["look"] = 0.8
    elif si == 3:
        for k, m in enumerate(["MONTH 1", "MONTH 2", "MONTH 3", "MONTH 4"]):
            if lt > 0.3 + 0.5*k:
                p = pop((lt - 0.3 - 0.5*k) / 0.3)
                calendar(c, 180 + k*240, 450, 1.05*p, m, k >= 2)
        if lt > 2.6:
            q = pop((lt - 2.6) / 0.3)
            c.save(); c.translate(540, 680); c.scale(q, q)
            rgb(c, "#ffe100"); rr(c, -300, -50, 600, 100, 50); c.fill()
            text(c, "NEW BRUSH!", 0, 0, 54, "#06463e", None)
            c.restore()
        if lt > 2.0:
            rgb(c, "#ffe100"); c.set_line_width(10); c.move_to(420, 300); c.curve_to(560, 250, 760, 250, 900, 320); c.stroke()
    elif si == 4:
        k = ease((lt - 0.2) / 1.0)
        for j in range(6):
            bristle(c, 160 + j*150, 780, 400, t, 0.9 + 0.1*(j % 2), "#e8f0ee" if j % 2 else "#9ad8e0")
        if lt > 1.0:
            p = pop((lt - 1.0) / 0.3)
            c.save(); c.translate(820, 330); c.rotate(0.15); c.scale(p, p)
            rgb(c, "#ffffff"); rr(c, -200, -60, 400, 120, 16); c.fill()
            rgb(c, "#e01b1b"); c.set_line_width(8); rr(c, -200, -60, 400, 120, 16); c.stroke()
            text(c, "SWAP SOONER", 0, 0, 42, "#e01b1b", None)
            c.restore()
        st["look"] = -0.3
    else:
        # hands washing above; a soap bubble swells around the reporter
        rgb(c, "#f0c49a")
        for d in (-1, 1):
            hx = 540 + d*(160 + 30*math.sin(t*8)); c.save(); c.translate(hx, 300); c.rotate(d*0.4)
            rr(c, -110, -70, 220, 140, 60); c.fill(); c.restore()
        for j in range(10):
            rgb(c, "#ffffff", 0.9); c.arc(400 + (j*53) % 280, 380 + (j*29) % 80, 18 + (j % 3)*8, 0, 2*math.pi); c.fill()
        if lt > 1.2:
            r = 80 + 320*ease((lt - 1.2) / 1.6)
            g2 = cairo.RadialGradient(330, 1150, r*0.6, 330, 1150, r)
            g2.add_color_stop_rgba(0, 1, 1, 1, 0.0); g2.add_color_stop_rgba(0.8, 0.7, 0.5, 1, 0.25); g2.add_color_stop_rgba(1, 0.4, 1, 0.9, 0.6)
            c.set_source(g2); c.arc(330, 1150, r, 0, 2*math.pi); c.fill()
            rgb(c, "#ffffff", 0.8); c.set_line_width(5); c.arc(330, 1150, r, 0, 2*math.pi); c.stroke()
            rgb(c, "#ffffff", 0.7); c.arc(330 - r*0.5, 1150 - r*0.5, r*0.12, 0, 2*math.pi); c.fill()
        if 0.5 < lt <= dur and int(t*6) % 2 == 0:
            rgb(c, "#e01b1b", 0.92); rr(c, 560, 640, 470, 96, 20); c.fill(); text(c, "BUBBLE ALERT!", 795, 688, 44, "#ffffff", None)
        st["scared"] = 0.8; st["look"] = -0.6; st["shake"] = 4*ease((lt - 1.2) / 0.3)
    return st

def front(c, si, lt, t, dur):
    # the toothbrush head the reporter stands on + near bristle tips
    rgb(c, "#2a8ad0"); rr(c, -40, 1430, W + 80, 140, 30); c.fill()
    for k in range(10):
        x = 40 + k*110 + (55 if k % 2 else 0)
        if 220 < x < 440: continue  # keep reporter clear
        rgb(c, "#ffffff" if k % 2 else "#7ae8ff"); rr(c, x - 14, 1300 + 10*math.sin(t*3 + k), 28, 160, 14); c.fill()
