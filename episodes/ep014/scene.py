# Ep 14 - on a dog's nose - INTERVIEW with the nose. Helpers injected by engine/core.py.
EP = {
    "ep": 14, "tag": "INTERVIEW", "next": "A SNEEZE CLOUD", "seed": 141,
    "palette": ["#b8907a", "#5a3a2e", "#140c0a"], "shadow": "#0a0606",
    "banners": ["LIVE: ON A DOG'S NOSE", "GUEST: THE DOG'S NOSE", "DOGS: UP TO 300 MILLION RECEPTORS",
                "SMELL BRAIN: ~40X BIGGER, PROPORTIONALLY", "TO A DOG, EVERYTHING IS A SMELL REPORT", "ALERT: SNEEZE INCOMING", "ALERT: SNEEZE INCOMING"],
    "ticker": "NOSE STATUS: COLD AND WET  -  REPORTING FROM 0.001 METERS TALL  -  SOURCE: PBS NOVA",
    "hot": ["DOG'S", "NOSE", "SNIFFING", "THREE", "HUNDRED", "MILLION", "SMELL", "RECEPTORS", "SIX", "FORTY", "BIGGER", "SNEEZE"],
    "guest_caption": "#ffd9b0",
    "music": {"bpm": 120, "notes": [55, 65.4, 73.4, 61.7], "wave": "saw"},
    "sfx": [(0, 1.6, "whoosh", 0.6), (0, 2.6, "whoosh", 0.6), (1, 0.2, "whoosh", 0.5), (1, 0.8, "whoosh", 0.5), (1, 2.6, "ding", 0.7), (2, 0.6, "pop", 0.2),
            (2, 1.6, "pop", 0.2), (3, 1.4, "boing", 0.6), (3, 3.2, "sting", 0.9), (4, 1.0, "shimmer", 1.6), (5, 0.4, "boing", 0.5), (5, 1.6, "rumble", 1.6), (5, 3.0, "burp", 0.6)],
    "busiest": [3.6, 3.6, 2.6, 4.2, 3.4, 3.8, 0.8],
}

def bg_texture(b, R):
    # cobbled nose-leather texture
    for k in range(260):
        x, y, r = R.uniform(0, W), R.uniform(0, H), R.uniform(18, 40)
        hexs = [(x + r*math.cos(a), y + r*math.sin(a)) for a in [i*math.pi/3 for i in range(6)]]
        b.move_to(*hexs[0])
        for p in hexs[1:]: b.line_to(*p)
        b.close_path(); rgb(b, "#000000", 0.18); b.set_line_width(4); b.stroke()

def ambient(c, t, parts):
    for (bx, by, br, sp) in parts[:14]:  # glistening moisture
        a = 0.5 + 0.5*math.sin(t*2 + bx)
        rgb(c, "#ffffff", 0.25*a); c.arc(bx, by, br*0.35, 0, 2*math.pi); c.fill()

def nose(c, x, y, s, t, talk, mood=0.0, twitch=0.0):
    c.save(); c.translate(x + twitch*8*math.sin(t*40), y); c.scale(s, s)
    rgb(c, "#1c1818"); c.move_to(-230, -40); c.curve_to(-230, -190, 230, -190, 230, -40); c.curve_to(230, 110, 70, 150, 0, 180); c.curve_to(-70, 150, -230, 110, -230, -40); c.fill_preserve(); rgb(c, "#8a6a5a"); c.set_line_width(8); c.stroke()
    rgb(c, "#ffffff", 0.35); c.arc(-120, -110, 26, 0, 2*math.pi); c.fill()
    flare = 1 + 0.25*abs(math.sin(t*9)) if talk > 0.1 else 1
    rgb(c, "#000000")
    for d in (-1, 1):
        c.save(); c.translate(d*85, -20); c.scale(flare, 1); c.arc(0, 0, 38, 0, 2*math.pi); c.restore(); c.fill()
    c.restore()
    # eyes sit above the nose, mouth below (the nose is the face)
    face(c, x, y - 230*s, 1.3*s, talk, t, -0.5, mood)

def sniff_lines(c, x, y, t, k=1.0):
    rgb(c, "#ffe8b0", 0.7*k); c.set_line_width(8); c.set_line_cap(cairo.LINE_CAP_ROUND)
    for j in range(3):
        ph = (t*1.5 + j*0.33) % 1
        xx = x - 300*ph
        c.move_to(xx, y + j*40); c.curve_to(xx + 40, y + j*40 - 30, xx + 80, y + j*40 + 30, xx + 120, y + j*40); c.stroke()

def scene(c, si, lt, t, dur, g):
    st = {"look": 0.6}
    if si == 0:
        nose(c, 700, 520, 0.9, t, 0, 0.0, 0.3)
        if lt > 1.4: sniff_lines(c, 560, 640, t)
        st["look"] = 0.9
    elif si in (1, 3):
        nose(c, 700, 560, 0.85, t, g, 0.1 if si == 1 else 0.5)
        if si == 1 and lt > 1.8:
            q = pop((lt - 1.8) / 0.3)
            c.save(); c.translate(250, 330); c.scale(q, q)
            rgb(c, "#0b1d4a", 0.92); rr(c, -200, -70, 400, 140, 24); c.fill()
            text(c, "UP TO", 0, -32, 34, "#ffd9b0", None); text(c, "300,000,000", 0, 22, 44, "#ffe100", None)
            c.restore()
            text(c, "SMELL RECEPTORS", 250, 450, 32, "#ffffff", "#000000", 6)
        if si == 3:
            # two brains: dog smell area vs human smell area
            if lt > 0.6:
                for k, (bx, lab, area) in enumerate([(200, "DOG", 1.0), (200, "YOU", 0.16)]):
                    by = 300 + k*250
                    p = pop((lt - 0.6 - 0.6*k) / 0.3)
                    c.save(); c.translate(bx, by); c.scale(p, p)
                    rgb(c, "#ff9ab8"); c.save(); c.scale(1.3, 1); c.arc(0, 0, 70, 0, 2*math.pi); c.restore(); c.fill()
                    rgb(c, "#c8507a"); c.set_line_width(5)
                    for j in range(3): c.move_to(-60, -30 + j*30); c.curve_to(-20, -50 + j*30, 20, -10 + j*30, 60, -30 + j*30); c.stroke()
                    rgb(c, "#ffe100", 0.9); c.arc(-50, 30, 46*math.sqrt(area), 0, 2*math.pi); c.fill()
                    c.restore()
                    text(c, lab, bx + 150, by, 38, "#ffffff", "#000000", 6)
            if lt > 2.6:
                q = pop((lt - 2.6) / 0.3)
                c.save(); c.translate(250, 720); c.scale(q, q); text(c, "40x", 0, 0, 80, "#ffe100", "#000000", 12); c.restore()
    elif si == 2:
        # bar race: dog vs human receptors
        rgb(c, "#000000", 0.5); rr(c, 100, 260, 880, 460, 30); c.fill()
        d = ease((lt - 0.3) / 1.2); h = ease((lt - 1.2) / 0.6)
        rgb(c, "#ffb04a"); rr(c, 300, 340, 620*d + 1, 110, 20); c.fill()
        rgb(c, "#9ad8ff"); rr(c, 300, 520, 620*0.02*h + 4, 110, 20); c.fill()
        text(c, "DOG", 200, 395, 44, "#ffb04a", None); text(c, "HUMAN", 200, 575, 40, "#9ad8ff", None)
        if d > 0.5: text(c, "300M", 880, 395, 46, "#1c1010", None, anchor="r")
        if h > 0.5: text(c, "6M", 340, 575, 46, "#ffffff", None, anchor="l")
        st["look"] = 0.4
        st["scared"] = 0.3
    elif si == 4:
        # the reporter turns into a cloud of smell icons, sniffed by the nose
        nose(c, 820, 450, 0.6, t, 0, 0.3, 0.2)
        icons = ["RAINCOAT", "MIC", "TEA", "SUGAR", "SNOW"]
        for k, s in enumerate(icons):
            if lt > 0.5 + 0.4*k:
                ph = (t*0.6 + k*0.2) % 1
                x = 200 + k*90 + 40*math.sin(t*2 + k); y = 720 - k*95
                rgb(c, "#ffe8b0", 0.25); c.arc(x, y, 60, 0, 2*math.pi); c.fill()
                text(c, s, x, y, 30, "#ffe8b0", "#000000", 6)
        if lt > 2.6:
            text(c, "SMELL REPORT", 760, 720, 46, "#ffe100", "#000000", 8)
        sniff_lines(c, 700, 560, t, 0.8)
    else:
        # nose twitches, swells, then AH-CHOO
        k = ease((lt - 0.3) / 2.2)
        nose(c, 640, 560, 0.85 + 0.15*k, t, 0, 0.9, k)
        for j, s in enumerate(["AH...", "AH...", "AH..."]):
            if lt > 0.8 + 0.6*j:
                text(c, s, 200 + j*25, 300 + j*120, 50 + 10*j, "#ffe100", "#000000", 8)
        if lt > 3.0:
            rgb(c, "#e8f4d8", 0.8)
            for j in range(8):
                a = math.pi/2 + (j - 3.5)*0.22
                d = 120 + 400*ease((lt - 3.0) / 0.6)
                c.arc(640 + d*math.cos(a)*0.6, 700 + d*math.sin(a)*0.6, 40, 0, 2*math.pi); c.fill()
        st["scared"] = 1.0; st["look"] = 0.8; st["shake"] = 4 + 6*ease((lt - 2.8) / 0.3)
    return st

def front(c, si, lt, t, dur):
    # the top of the snout the reporter stands on
    rgb(c, "#2a2222"); c.move_to(0, 1490); c.curve_to(250, 1390, 830, 1390, W, 1490); c.line_to(W, H); c.line_to(0, H); c.close_path(); c.fill()
    rgb(c, "#ffffff", 0.18)
    for x in range(40, W, 90): c.arc(x, 1450 + 10*math.sin(x), 10, 0, 2*math.pi); c.fill()
