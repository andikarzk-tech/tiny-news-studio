# Ep 15 - inside a sneeze cloud - WEATHER FORECAST. Helpers injected by engine/core.py.
EP = {
    "ep": 15, "tag": "WEATHER", "next": "A TISSUE", "seed": 151,
    "palette": ["#dcecc8", "#7a9a68", "#141f10"], "shadow": "#0c140a",
    "banners": ["FORECAST: WET, WINDY, MOVING FAST", "A SNEEZE = A GAS CLOUD WITH DROPLETS", "THE CLOUD KEEPS SMALL DROPLETS ALOFT",
                "MIT: UP TO 200X FARTHER THAN ESTIMATED", "SOME REACH CEILING VENTS", "ALERT: TISSUE AHEAD", "ALERT: TISSUE AHEAD"],
    "ticker": "HUMIDITY: VERY HIGH  -  REPORTING FROM 0.001 METERS TALL  -  SOURCE: MIT NEWS (BOUROUIBA ET AL., 2014)",
    "hot": ["WEATHER", "SNEEZE", "CLOUD", "WET", "WINDY", "GAS", "DROPLETS", "FLOATING", "FARTHER", "MIT", "TWO", "HUNDRED", "CEILING", "VENTS", "COVER", "TISSUE"],
    "music": {"bpm": 128, "notes": [69.3, 82.4, 61.7, 92.5], "wave": "square"},
    "sfx": [(0, 0.2, "whoosh", 1.2), (0, 2.4, "ding", 0.9), (1, 0.6, "rumble", 1.6), (1, 3.0, "pop", 0.2), (2, 0.8, "shimmer", 1.8), (2, 3.0, "whoosh", 0.8),
            (3, 0.6, "beep", 0.6), (3, 2.4, "sting", 0.9), (4, 0.8, "hum", 2.0), (4, 3.0, "ding", 0.6), (5, 0.5, "whoosh", 1.4), (5, 2.4, "boing", 0.6)],
    "busiest": [3.6, 3.6, 3.6, 4.0, 3.6, 3.4, 0.8],
}

def bg_texture(b, R):
    for k in range(26):  # turbulent swirls
        x, y, r = R.uniform(0, W), R.uniform(0, H), R.uniform(60, 220)
        rgb(b, "#f0ffe0", 0.07); b.set_line_width(R.uniform(14, 40))
        b.arc(x, y, r, R.uniform(0, 3), R.uniform(3, 6)); b.stroke()

def ambient(c, t, parts):
    for (bx, by, br, sp) in parts:  # droplets streaming sideways
        x = (bx + t*sp*6) % (W + 80) - 40
        y = by + 30*math.sin(t*2 + bx)
        rgb(c, "#e8fff0", 0.55); c.arc(x, y, br*0.35, 0, 2*math.pi); c.fill()

def puff(c, x, y, s, col="#eef8e4", a=0.9):
    c.save(); c.translate(x, y); c.scale(s, s); rgb(c, col, a)
    for dx, dy, r in ((-90, 0, 70), (-20, -40, 90), (70, -10, 80), (20, 40, 80), (-70, 50, 60), (130, 40, 55)):
        c.arc(dx, dy, r, 0, 2*math.pi); c.fill()
    c.restore()

def drop(c, x, y, r, col="#5ac8ff"):
    c.move_to(x, y - r*1.6); c.curve_to(x + r, y - r*0.4, x + r, y + r, x, y + r); c.curve_to(x - r, y + r, x - r, y - r*0.4, x, y - r*1.6)
    rgb(c, col); c.fill()

def weather_map(c, p, t):
    c.save(); c.translate(540, 470); c.scale(p, p)
    rgb(c, "#0c2a3a", 0.92); rr(c, -440, -220, 880, 440, 26); c.fill()
    text(c, "SNEEZE WEATHER", 0, -170, 46, "#ffe100", None)
    for k, (s, v) in enumerate([("WET", "100%"), ("WINDY", "GUSTS"), ("SPEED", "FAST")]):
        y = -80 + k*95
        if k == 0: drop(c, -340, y, 22)
        elif k == 1:
            rgb(c, "#ffffff"); c.set_line_width(7)
            for j in range(3): c.move_to(-370, y - 20 + j*20); c.line_to(-310 + 10*math.sin(t*6 + j), y - 20 + j*20); c.stroke()
        else:
            rgb(c, "#ff8a3a"); c.move_to(-370, y + 20); c.line_to(-320, y - 25); c.line_to(-330, y); c.line_to(-300, y - 10); c.line_to(-350, y + 30); c.close_path(); c.fill()
        text(c, s, -260, y, 42, "#ffffff", None, anchor="l"); text(c, v, 400, y, 42, "#8affc8", None, anchor="r")
    c.restore()

def scene(c, si, lt, t, dur, g):
    st = {"look": 0.4}
    if si == 0:
        weather_map(c, pop((lt - 0.3) / 0.35), t)
        st["shake"] = 3
    elif si == 1:
        # separate droplets (crossed out) vs one gas cloud carrying them
        rgb(c, "#000000", 0.4); rr(c, 90, 250, 420, 480, 26); c.fill(); rr(c, 570, 250, 420, 480, 26); c.fill()
        for k in range(7): drop(c, 160 + k*50, 420 + 50*math.sin(k*1.9), 14)
        text(c, "JUST DROPS?", 300, 310, 38, "#ffffff", None)
        if lt > 1.0:
            rgb(c, "#e01b1b"); c.set_line_width(16); c.move_to(140, 380); c.line_to(460, 620); c.move_to(460, 380); c.line_to(140, 620); c.stroke()
        if lt > 1.8:
            p = pop((lt - 1.8) / 0.3)
            puff(c, 780, 480, 0.95*p)
            for k in range(8): drop(c, 700 + (k*41) % 170 + 10*math.sin(t*3 + k), 430 + (k*29) % 110, 10)
            text(c, "GAS CLOUD", 780, 310, 42, "#ffe100", None)
    elif si == 2:
        # big cloud carries small droplets far; big droplets fall out
        cx = 200 + 120*math.sin(t*0.8)
        puff(c, cx + 340, 470, 1.5)
        for k in range(10):
            x = (cx + 200 + (k*67) + t*160) % 900 + 120; y = 430 + 50*math.sin(t*3 + k)
            drop(c, x, y, 8, "#3aa8e8")
        for k in range(3):
            ph = (lt*0.6 + k*0.33) % 1
            drop(c, 300 + k*200, 560 + 200*ph*ph, 20, "#2a6aa8")
        if lt > 1.2: text(c, "SMALL = FLOATS", 540, 235, 50, "#ffffff", "#0c2a3a", 10)
        if lt > 2.4: text(c, "BIG = FALLS", 540, 720, 40, "#9ad8ff", "#0c2a3a", 8)
    elif si == 3:
        # distance bars: old estimate vs with the cloud
        rgb(c, "#000000", 0.5); rr(c, 90, 240, 900, 500, 26); c.fill()
        text(c, "TINY DROPLETS: HOW FAR?", 540, 290, 42, "#ffffff", None)
        o = ease((lt - 0.4) / 0.6); n = ease((lt - 1.2) / 1.4)
        rgb(c, "#9ab0a0"); rr(c, 140, 380, 6 + 30*o, 80, 16); c.fill()
        text(c, "OLD ESTIMATE", 200, 420, 34, "#ffffff", None, anchor="l") if o > 0.5 else None
        rgb(c, "#ffe100"); rr(c, 140, 520, 6 + 800*n, 80, 16); c.fill()
        if n > 0.6: text(c, "UP TO 200x", 900, 560, 46, "#1a2610", None, anchor="r")
        if lt > 3.0:
            p = pop((lt - 3.0) / 0.3)
            c.save(); c.translate(540, 680); c.scale(p, p); text(c, "MIT STUDY", 0, 0, 40, "#8affc8", "#000000", 6); c.restore()
    elif si == 4:
        # ceiling vent; droplets rising into it; then an elbow covering a sneeze
        rgb(c, "#c8ccd0"); rr(c, 340, 230, 400, 110, 14); c.fill()
        rgb(c, "#6a7078")
        for k in range(6): rr(c, 365 + k*62, 255, 40, 60, 8); c.fill()
        text(c, "CEILING VENT", 540, 380, 34, "#ffffff", "#000000", 6)
        for k in range(8):
            ph = (lt*0.5 + k*0.125) % 1
            drop(c, 380 + k*45 + 20*math.sin(t*3 + k), 720 - 330*ph, 9, "#5ac8ff")
        if lt > 2.4:
            p = pop((lt - 2.4) / 0.3)
            c.save(); c.translate(860, 620); c.scale(p, p)
            rgb(c, "#ffffff"); rr(c, -150, -70, 300, 140, 24); c.fill()
            rgb(c, "#4a7ad0"); c.set_line_width(36); c.set_line_cap(cairo.LINE_CAP_ROUND); c.move_to(-110, 30); c.line_to(0, -10); c.line_to(100, 40); c.stroke()
            c.restore()
            text(c, "COVER IT!", 860, 740, 40, "#ffe100", "#000000", 8)
    else:
        # cloud drifts toward a giant tissue sheet
        k = ease((lt - 0.3) / 1.8)
        tx = 1300 - 600*k
        c.save(); c.translate(tx, 480); c.rotate(-0.08)
        rgb(c, "#ffffff"); c.move_to(-300, -260)
        for j in range(9): c.line_to(-300 + j*75, -260 + (14 if j % 2 else 0))
        c.line_to(300, 260); c.line_to(-300, 260); c.close_path(); c.fill()
        rgb(c, "#d8e4f0"); c.set_line_width(3)
        for j in range(8): c.move_to(-280, -200 + j*55); c.line_to(280, -200 + j*55 + 10*math.sin(j + t)); c.stroke()
        c.restore()
        for j in range(6):
            x = 900 - ((lt*700 + j*160) % 1000); y = 1000 + j*60
            rgb(c, "#f0ffe0", 0.5); c.set_line_width(8); c.move_to(x, y); c.line_to(x + 130, y); c.stroke()
        if 0.5 < lt <= dur and int(t*6) % 2 == 0:
            rgb(c, "#e01b1b", 0.92); rr(c, 100, 640, 480, 96, 20); c.fill(); text(c, "TISSUE AHEAD!", 340, 688, 46, "#ffffff", None)
        st["scared"] = 0.8; st["look"] = 0.9; st["shake"] = 5
    return st

def front(c, si, lt, t, dur):
    # the reporter rides a dense puff of the cloud
    for k, (x, r) in enumerate([(120, 120), (330, 150), (560, 130), (800, 140), (1010, 120)]):
        rgb(c, "#e8f4dc", 0.95); c.arc(x + 10*math.sin(t*2 + k), 1570, r, 0, 2*math.pi); c.fill()
