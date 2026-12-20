# Ep 3 - inside the fridge - WEATHER FORECAST. Helpers injected by engine/core.py.
EP = {
    "ep": 3, "tag": "WEATHER", "next": "INSIDE AN EGG", "seed": 31,
    "palette": ["#dff4ff", "#7fb8e0", "#1d4466"], "shadow": "#0d2a44",
    "banners": ["WEATHER: LIVE FROM YOUR FRIDGE", "FORECAST: 40°F / 4°C OR COLDER", "COLD SLOWS BACTERIA GROWTH",
                "WARNING: LISTERIA STILL GROWS", "PRO TIP: USE A FRIDGE THERMOMETER", "ALERT: EGG TRAY ACTIVITY", "ALERT: EGG TRAY ACTIVITY"],
    "ticker": "FRIDGE WEATHER  -  REPORTING FROM 0.001 METERS TALL  -  BUTTER CONDITIONS: FIRM  -  SOURCE: FDA",
    "hot": ["FRIDGE,", "BUTTER.", "COLD.", "FDA", "FORTY", "FAHRENHEIT,", "CELSIUS,", "BACTERIA.", "LISTERIA,", "RUDE.", "THERMOMETER", "EGG!"],
    "music": {"bpm": 112, "notes": [65.4, 49, 58.3, 65.4], "wave": "sine"},
    "sfx": [(0, 0.15, "whoosh", 0.7), (0, 0.85, "splash", 0.4), (1, 1.0, "shimmer", 2.0), (2, 1.0, "boing", 0.8),
            (3, 0.4, "alarm", 1.0), (3, 3.0, "pop", 0.3), (4, 0.8, "ding", 1.0), (5, 1.2, "crack", 0.25), (5, 2.6, "crack", 0.3), (5, 3.6, "crack", 0.35)],
    "busiest": [3.5, 4.5, 3.5, 4.0, 2.5, 3.8, 0.8],
}

def bg_texture(b, R):
    # glass shelves with light edge, frost speckle, back-wall ribs
    for x in range(60, W, 120):
        rgb(b, "#ffffff", 0.07); b.rectangle(x, 0, 30, H); b.fill()
    for y in (230, 1000):
        rgb(b, "#ffffff", 0.25); b.rectangle(0, y, W, 26); b.fill()
        rgb(b, "#ffffff", 0.6); b.rectangle(0, y, W, 5); b.fill()
    for k in range(260):
        rgb(b, "#ffffff", R.uniform(0.15, 0.5)); b.arc(R.uniform(0, W), R.uniform(0, H), R.uniform(1, 4), 0, 2*math.pi); b.fill()

def ambient(c, t, parts):
    for (bx, by, br, sp) in parts:
        y = (by + t*sp) % (H + 100) - 50
        x = bx + 20*math.sin(t + by)
        c.save(); c.translate(x, y); c.rotate(t*0.5 + bx)
        rgb(c, "#ffffff", 0.55); c.set_line_width(3)
        for a in range(3):
            c.save(); c.rotate(a*math.pi/3); c.move_to(-br*0.6, 0); c.line_to(br*0.6, 0); c.stroke(); c.restore()
        c.restore()

def butter(c, x, y, s):
    c.save(); c.translate(x, y); c.scale(s, s)
    rgb(c, "#fff0a0"); c.move_to(-160, 0); c.line_to(140, 0); c.line_to(170, -30); c.line_to(-130, -30); c.close_path(); c.fill()
    rgb(c, "#ffe36a"); c.rectangle(-160, 0, 300, 70); c.fill()
    rgb(c, "#e0bf3a"); c.move_to(140, 0); c.line_to(170, -30); c.line_to(170, 40); c.line_to(140, 70); c.close_path(); c.fill()
    c.restore()

def thermo(c, x, y, h, level, col="#e02b2b"):
    rgb(c, "#ffffff"); rr(c, x - 24, y - h, 48, h, 24); c.fill(); c.arc(x, y + 10, 44, 0, 2*math.pi); c.fill()
    rgb(c, col); c.arc(x, y + 10, 32, 0, 2*math.pi); c.fill(); rr(c, x - 11, y - h*level, 22, h*level + 10, 11); c.fill()
    rgb(c, "#335577"); c.set_line_width(4)
    for k in range(6): c.move_to(x + 26, y - 40 - k*(h - 60)/5); c.line_to(x + 46, y - 40 - k*(h - 60)/5); c.stroke()

def germ(c, x, y, s, t, col="#6cd66c", frozen=0.0, rod=False):
    c.save(); c.translate(x, y); c.scale(s, s)
    if rod:
        rgb(c, col); rr(c, -70, -32, 140, 64, 32); c.fill_preserve(); rgb(c, "#2a7a2a"); c.set_line_width(5); c.stroke()
    else:
        c.move_to(50, 0)
        for k in range(1, 25):
            a = k*2*math.pi/24; r = 50 + 6*math.sin(k*3 + t*2*(1 - frozen))
            c.line_to(r*math.cos(a), r*math.sin(a))
        c.close_path(); rgb(c, col); c.fill_preserve(); rgb(c, "#2a7a2a"); c.set_line_width(5); c.stroke()
    if frozen > 0:
        rgb(c, "#cfefff", 0.55*frozen); c.arc(0, 0, 62, 0, 2*math.pi); c.fill()
    c.restore()
    face(c, x, y - 4*s, 0.6*s, 0.15 if frozen else 0.4*abs(math.sin(t*5)), t)

def scene(c, si, lt, t, dur, g):
    st = {"look": 0.4}
    if si == 0:
        fall = ease(lt / 0.8)
        st["ry"] = -300 + fall*1475
        st["scared"] = 1.0 if lt < 0.9 else 0.0
        if lt > 0.8 and lt < 2.0:
            q = pop((lt - 0.8) / 0.2)
            c.save(); c.translate(560, 1290); c.scale(q, q); text(c, "SPLAT!", 0, 0, 70, "#ffe36a", "#7a5a00", 10); c.restore()
        if lt > 2.0:
            q = pop((lt - 2.0) / 0.3)
            c.save(); c.translate(540, 470); c.scale(q, q)
            rgb(c, "#0b1d4a", 0.9); rr(c, -400, -190, 800, 380, 30); c.fill()
            text(c, "FRIDGE WEATHER", 0, -130, 56, "#ffe100", None)
            for k, (lab, ic) in enumerate([("MON", 0), ("TUE", 1), ("WED", 2)]):
                cx = -250 + k*250
                text(c, lab, cx, -55, 38, "#ffffff", None)
                c.save(); c.translate(cx, 40); c.rotate(t*0.6)
                rgb(c, "#bfe8ff"); c.set_line_width(10); c.set_line_cap(cairo.LINE_CAP_ROUND)
                for a in range(3):
                    c.save(); c.rotate(a*math.pi/3); c.move_to(-50, 0); c.line_to(50, 0); c.stroke()
                    c.move_to(30, 0); c.line_to(45, -14); c.move_to(30, 0); c.line_to(45, 14); c.stroke(); c.restore()
                c.restore()
                text(c, "COLD", cx, 140, 34, "#bfe8ff", None)
            c.restore()
    elif si == 1:
        lvl = 0.75 - 0.4*ease((lt - 0.5) / 2.5)
        thermo(c, 880, 1380, 420, lvl, "#2f7de0")
        q = pop((lt - 2.6) / 0.35)
        c.save(); c.translate(540, 470); c.scale(q, q)
        rgb(c, "#ffffff", 0.9); rr(c, -420, -200, 840, 400, 40); c.fill()
        text(c, "40°F", -215, -40, 130, "#1d4ea0", None)
        text(c, "4°C", 235, -40, 130, "#1d4ea0", None)
        text(c, "≈", 30, -40, 100, "#7fb8e0", None)
        rgb(c, "#2f7de0"); rr(c, -230, 85, 460, 80, 40); c.fill()
        text(c, "OR COLDER", 0, 125, 50, "#ffffff", None)
        c.restore()
        if lt > 4.6:
            q = pop((lt - 4.6) / 0.3)
            c.save(); c.translate(860, 270); c.rotate(0.12); c.scale(q, q)
            rgb(c, "#e01b1b"); rr(c, -120, -40, 240, 80, 14); c.fill(); text(c, "SOURCE: FDA", 0, 0, 30, "#ffffff", None); c.restore()
        st["look"] = 0.9
    elif si == 2:
        slow = ease((lt - 0.8) / 2.0)
        for k, (x, y) in enumerate([(220, 420), (420, 560), (640, 420), (860, 560)]):
            sp = 1 - 0.85*slow
            germ(c, x + 40*math.sin(t*3*sp + k), y + 30*math.cos(t*2.5*sp + k), 1.0, t*sp, frozen=slow)
        q = pop((lt - 2.6) / 0.3)
        c.save(); c.translate(540, 290); c.scale(q, q)
        rgb(c, "#0b1d4a", 0.9); rr(c, -260, -50, 520, 100, 50); c.fill()
        text(c, "SLOW MOTION", 0, 0, 52, "#bfe8ff", None); c.restore()
        # gauge on lower right
        c.save(); c.translate(860, 1300)
        rgb(c, "#0b1d4a", 0.85); c.arc(0, 0, 130, math.pi, 2*math.pi); c.close_path(); c.fill()
        for k, col in enumerate(["#3fc46a", "#ffd23f", "#ff4a4a"]):
            rgb(c, col); c.set_line_width(22); c.arc(0, 0, 105, math.pi + k*math.pi/3, math.pi + (k + 1)*math.pi/3); c.stroke()
        a = math.pi + math.pi*(0.85 - 0.7*slow)
        rgb(c, "#ffffff"); c.set_line_width(10); c.set_line_cap(cairo.LINE_CAP_ROUND); c.move_to(0, 0); c.line_to(90*math.cos(a), 90*math.sin(a)); c.stroke()
        text(c, "GROWTH", 0, 40, 34, "#ffffff", "#0b1d4a", 6)
        c.restore()
    elif si == 3:
        # warning triangle + Listeria rod in a beanie, dividing
        q = pop(lt / 0.3)
        c.save(); c.translate(230, 450); c.scale(q, q)
        c.move_to(0, -130); c.line_to(130, 100); c.line_to(-130, 100); c.close_path()
        rgb(c, "#ffd21f"); c.fill_preserve(); rgb(c, "#1a1a1a"); c.set_line_width(12); c.stroke()
        text(c, "!", 0, 20, 140, "#1a1a1a", None); c.restore()
        split = ease((lt - 2.8) / 0.8)
        for sgn in ((-1, 1) if split > 0 else (0,)):
            x = 690 + sgn*120*split
            germ(c, x, 470 + 10*math.sin(t*4 + sgn), 1.6 - 0.3*split, t, "#8ee08e", rod=True)
            rgb(c, "#e0304a"); c.save(); c.translate(x, 470 - 50*(1.6 - 0.3*split)); c.scale(1.6 - 0.3*split, 1.6 - 0.3*split)
            c.arc(0, 0, 45, math.pi, 2*math.pi); c.close_path(); c.fill(); rgb(c, "#ffffff"); c.arc(0, -48, 13, 0, 2*math.pi); c.fill(); c.restore()
        text(c, "LISTERIA", 690, 650, 54, "#d6ffd6", "#1a4a1a", 8)
        if lt > 3.4: text(c, "STILL GROWS", 690, 300, 50, "#ff5a5a", "#ffffff", 8)
        st["scared"] = 0.4
    elif si == 4:
        # appliance thermometer hanging from the shelf
        q = pop(lt / 0.35)
        c.save(); c.translate(540, 500); c.scale(q, q); c.rotate(0.05*math.sin(t*2))
        rgb(c, "#9aa8b8"); c.rectangle(-8, -290, 16, 120); c.fill()
        rgb(c, "#dde5ee"); c.arc(0, 0, 190, 0, 2*math.pi); c.fill_preserve(); rgb(c, "#5a6a7a"); c.set_line_width(14); c.stroke()
        rgb(c, "#ffffff"); c.arc(0, 0, 160, 0, 2*math.pi); c.fill()
        for k in range(11):
            a = math.pi*0.75 + k*math.pi*1.5/10
            rgb(c, "#2f7de0" if k < 5 else "#e02b2b"); c.set_line_width(8)
            c.move_to(130*math.cos(a), 130*math.sin(a)); c.line_to(150*math.cos(a), 150*math.sin(a)); c.stroke()
        a = math.pi*0.75 + math.pi*1.5*(0.42 + 0.03*math.sin(t*3))
        rgb(c, "#1a1a1a"); c.set_line_width(10); c.set_line_cap(cairo.LINE_CAP_ROUND); c.move_to(0, 0); c.line_to(115*math.cos(a), 115*math.sin(a)); c.stroke()
        c.arc(0, 0, 16, 0, 2*math.pi); c.fill()
        text(c, "°F", 0, 70, 40, "#5a6a7a", None)
        c.restore()
        if lt > 1.2:
            p = pop((lt - 1.2) / 0.3)
            c.save(); c.translate(880, 330); c.rotate(0.12); c.scale(p, p)
            rgb(c, "#3fc46a"); c.arc(0, 0, 70, 0, 2*math.pi); c.fill()
            rgb(c, "#ffffff"); c.set_line_width(16); c.set_line_cap(cairo.LINE_CAP_ROUND); c.move_to(-30, 0); c.line_to(-8, 24); c.line_to(32, -24); c.stroke(); c.restore()
        st["look"] = 0.9
    else:
        # egg carton, one egg shaking and cracking
        rgb(c, "#c9b8a0"); rr(c, 100, 470, 880, 170, 30); c.fill()
        for k in range(4):
            x = 210 + k*220
            rgb(c, "#b3a189"); c.arc(x, 520, 95, 0, math.pi); c.fill()
            sh = 6*math.sin(t*40) if (k == 2 and lt > 0.8) else 0
            c.save(); c.translate(x + sh, 450); c.scale(1, 1.3)
            rgb(c, "#fff6e8"); c.arc(0, 0, 85, 0, 2*math.pi); c.fill_preserve(); rgb(c, "#d8c8b0"); c.set_line_width(4); c.stroke(); c.restore()
            if k == 2:
                n = 0 if lt < 1.2 else (1 if lt < 2.6 else (2 if lt < 3.6 else 3))
                rgb(c, "#5a4630"); c.set_line_width(6); c.set_line_join(cairo.LINE_JOIN_ROUND)
                pts = [(-60, -40), (-30, -10), (-5, -45), (20, -5), (45, -40), (70, -10)]
                c.move_to(x + sh + pts[0][0], 450 + pts[0][1])
                for p in pts[1:1 + 2*n]: c.line_to(x + sh + p[0], 450 + p[1])
                c.stroke()
        if lt > 1.2 and int(t*5) % 2 == 0 and lt <= dur:
            text(c, "CRACK!", 650, 280, 90, "#ffffff", "#e01b1b", 12)
        st["look"] = 0.9; st["scared"] = 0.6 if lt > 2.6 else 0.2
    return st

def front(c, si, lt, t, dur):
    land = 1 if si > 0 else ease((lt - 0.6) / 0.25)
    if land > 0:
        butter(c, 330, 1450, 1.3)
