# Ep 8 - inside a cup of tea - VIEWER QUESTION. Helpers injected by engine/core.py.
EP = {
    "ep": 8, "tag": "YOU ASKED", "next": "A SUGAR CUBE", "seed": 81,
    "palette": ["#e8964a", "#9a4416", "#2a0c04"], "shadow": "#3a1204",
    "banners": ["VIEWER QUESTION: GREEN VS BLACK TEA", "ALL TEA: ONE PLANT, CAMELLIA SINENSIS", "THE DIFFERENCE: OXIDATION",
                "HEAT EARLY = GREEN OR WHITE TEA", "HALFWAY = OOLONG, ALL THE WAY = BLACK", "ALERT: SUGAR CUBE INBOUND", "ALERT: SUGAR CUBE INBOUND"],
    "ticker": "WATER TEMPERATURE: HOT  -  REPORTING FROM 0.001 METERS TALL  -  SOURCE: SCIENCE LEARNING HUB",
    "hot": ["QUESTION!", "GREEN", "BLACK", "TEA", "NO!", "SAME", "PLANT.", "CAMELLIA", "SINENSIS.", "OXIDATION.", "ENZYME", "DARK.", "HEAT", "STOPS.", "OOLONG,", "BLACK.", "TIMING!", "SUGAR", "CUBE!"],
    "music": {"bpm": 108, "notes": [58.3, 73.4, 65.4, 49], "wave": "sine"},
    "sfx": [(0, 0.3, "ding", 1.0), (0, 3.0, "pop", 0.3), (1, 0.5, "boing", 0.7), (1, 2.4, "shimmer", 2.0), (2, 1.6, "crack", 0.2), (2, 2.4, "pop", 0.2),
            (3, 0.6, "whoosh", 0.8), (3, 2.4, "ding", 0.6), (4, 0.5, "pop", 0.2), (4, 1.6, "pop", 0.2), (4, 2.7, "pop", 0.2), (5, 0.4, "whoosh", 1.2), (5, 2.0, "splash", 0.7)],
    "busiest": [3.6, 4.2, 3.8, 3.4, 3.4, 2.6, 0.8],
}

def leaf(c, x, y, s, ang, col="#4fae3a", vein="#2a6a1a"):
    c.save(); c.translate(x, y); c.rotate(ang); c.scale(s, s)
    c.move_to(-90, 0); c.curve_to(-40, -55, 50, -55, 90, 0); c.curve_to(50, 55, -40, 55, -90, 0); c.close_path()
    rgb(c, col); c.fill_preserve(); rgb(c, vein); c.set_line_width(5); c.stroke()
    c.move_to(-80, 0); c.line_to(80, 0); c.stroke()
    for k in (-40, 0, 40):
        c.move_to(k, 0); c.line_to(k + 22, -24); c.move_to(k, 0); c.line_to(k + 22, 24); c.stroke()
    c.restore()

def bg_texture(b, R):
    for k in range(14):  # steeping leaves drifting in the tea
        x, y = R.uniform(0, W), R.uniform(0, H)
        b.save(); b.translate(x, y); b.rotate(R.uniform(0, 6.3)); b.scale(R.uniform(0.6, 1.4), R.uniform(0.6, 1.4))
        b.move_to(-60, 0); b.curve_to(-25, -36, 30, -36, 60, 0); b.curve_to(30, 36, -25, 36, -60, 0); b.close_path()
        rgb(b, "#3a1406", 0.25); b.fill(); b.restore()
    for k in range(5):
        rgb(b, "#ffd9a8", 0.08); b.set_line_width(40); b.set_line_cap(cairo.LINE_CAP_ROUND)
        x = 100 + k*220; b.move_to(x, 0); b.curve_to(x + 60, 300, x - 60, 600, x, 900); b.stroke()

def ambient(c, t, parts):
    for (bx, by, br, sp) in parts[:16]:
        y = (by + t*sp*0.4) % (H + 100) - 50
        c.save(); c.translate(bx + 30*math.sin(t*0.6 + by), y); c.rotate(t*0.4 + bx)
        rgb(c, "#5a2a0a", 0.45); c.save(); c.scale(1, 0.4); c.arc(0, 0, br*0.7, 0, 2*math.pi); c.restore(); c.fill(); c.restore()

def cup(c, x, y, s, tea, label=None):
    c.save(); c.translate(x, y); c.scale(s, s)
    rgb(c, "#ffffff"); c.move_to(-80, -50); c.line_to(80, -50); c.curve_to(75, 50, -75, 50, -80, -50); c.close_path(); c.fill()
    rgb(c, "#ffffff"); c.set_line_width(14); c.arc(88, -15, 26, -1.4, 1.4); c.stroke()
    rgb(c, tea); c.save(); c.scale(1, 0.25); c.arc(0, -200, 76, 0, 2*math.pi); c.restore(); c.fill()
    c.restore()
    if label: label_ = fit_text(c, label, x, y + 85*s, 34, 220, "#ffffff", "#000000", 6)

def enzyme(c, x, y, s, t, chomp=True, asleep=False):
    m = 0.5*abs(math.sin(t*10)) if chomp and not asleep else 0.05
    c.save(); c.translate(x, y); c.scale(s, s)
    c.move_to(0, 0); c.arc(0, 0, 50, m, 2*math.pi - m); c.close_path()
    rgb(c, "#ff7ad0"); c.fill_preserve(); rgb(c, "#8a1a6a"); c.set_line_width(5); c.stroke()
    rgb(c, "#1a1a1a")
    if asleep:
        c.set_line_width(5); c.move_to(-4, -26); c.line_to(16, -26); c.stroke()
    else:
        c.arc(6, -24, 8, 0, 2*math.pi); c.fill()
    c.restore()

def mix(a, b, k):
    a, b = hexf(a), hexf(b)
    return "#" + "".join(f"{int(255*(x + (y - x)*k)):02x}" for x, y in zip(a, b))

def scene(c, si, lt, t, dur, g):
    st = {"look": 0.5}
    if si == 0:
        q = pop((lt - 0.3) / 0.35)
        c.save(); c.translate(540, 400); c.scale(q, q)
        rgb(c, "#ffffff"); rr(c, -420, -150, 840, 260, 40); c.fill()
        c.move_to(-300, 108); c.line_to(-250, 180); c.line_to(-220, 108); c.close_path(); c.fill()
        rgb(c, "#7a8a99"); c.arc(-330, -70, 46, 0, 2*math.pi); c.fill()
        rgb(c, "#ffffff"); c.arc(-330, -84, 16, 0, 2*math.pi); c.fill(); c.arc(-330, -42, 28, math.pi, 2*math.pi); c.fill()
        text(c, "VIEWER QUESTION", -250, -80, 40, "#e01b1b", None, anchor="l")
        text(c, "Green vs black tea:", 0, -5, 58, "#1a1a1a", None)
        text(c, "different plants?", 0, 62, 58, "#1a1a1a", None)
        c.restore()
        if lt > 2.8:
            p = pop((lt - 2.8) / 0.3)
            cup(c, 330, 660, 0.9*p, "#9bc84a", "GREEN"); cup(c, 750, 660, 0.9*p, "#4a1a06", "BLACK")
            text(c, "?", 540, 640, 130, "#ffe100", "#000000", 10)
    elif si == 1:
        # one plant grows, then branches out into four cups
        gr = ease((lt - 0.4) / 1.4)
        rgb(c, "#6a4020"); c.set_line_width(26); c.set_line_cap(cairo.LINE_CAP_ROUND)
        c.move_to(540, 620); c.line_to(540, 620 - 220*gr); c.stroke()
        for k, (dx, dy, a) in enumerate([(-90, -120, -0.6), (90, -150, 0.6), (-60, -230, -0.3), (70, -260, 0.4), (0, -300, 0)]):
            if gr > 0.3 + k*0.12: leaf(c, 540 + dx, 620 + dy*gr, 0.75, a - math.pi/2*(1 if dx == 0 else 0), "#4fae3a")
        if lt > 1.8:
            text(c, "CAMELLIA SINENSIS", 540, 690, 50, "#d6ffb0", "#1a3a0a", 8)
        if lt > 3.0:
            for k, (col, lab) in enumerate([("#f2e6b0", "WHITE"), ("#9bc84a", "GREEN"), ("#c8862a", "OOLONG"), ("#4a1a06", "BLACK")]):
                p = pop((lt - 3.0 - 0.25*k) / 0.3)
                x = (150, 330, 750, 930)[k]
                cup(c, x, 300, 0.65*p, col, lab if p > 0.9 else None)
        if 0.4 < lt < 1.8:
            text(c, "NO!", 840, 360, 110, "#ff5a3a", "#ffffff", 12)
        st["look"] = 0.8
    elif si == 2:
        k = ease((lt - 1.4) / 3.0)
        col = mix("#4fae3a", "#5a2a0a", k)
        leaf(c, 540, 470, 2.6, -0.1, col, mix("#2a6a1a", "#2a0c04", k))
        if 1.2 < lt < 2.4:  # bruise roller
            rx = 200 + 640*ease((lt - 1.2) / 1.2)
            rgb(c, "#c8c8c8"); rr(c, rx - 40, 300, 80, 340, 40); c.fill_preserve(); rgb(c, "#6a6a6a"); c.set_line_width(6); c.stroke()
        if lt > 2.2:
            for j in range(3):
                enzyme(c, 300 + j*240 + 20*math.sin(t*3 + j), 650 + 10*math.cos(t*4 + j), 0.8, t + j)
            text(c, "ENZYME", 540, 270, 54, "#ff9ae0", "#000000", 8)
        text(c, "OXIDATION", 540, 740, 50, "#ffffff", "#000000", 8) if lt > 0.6 else None
    elif si == 3:
        leaf(c, 540, 450, 2.4, 0.1, "#4fae3a")
        # heat from below: little flames
        for j in range(5):
            x = 300 + j*120; f = 1 + 0.15*math.sin(t*20 + j)
            c.save(); c.translate(x, 680); c.scale(f*ease(lt / 0.6), f*ease(lt / 0.6))
            for colr, kk in (("#ff5a1a", 1.0), ("#ffd23f", 0.55)):
                c.save(); c.scale(kk, kk); c.move_to(0, 40); c.curve_to(-40, 30, -30, -20, 0, -60); c.curve_to(30, -20, 40, 30, 0, 40); c.close_path(); rgb(c, colr); c.fill(); c.restore()
            c.restore()
        if lt > 1.4:
            enzyme(c, 850, 300, 0.9, t, asleep=True)
            p = pop((lt - 1.4) / 0.3)
            c.save(); c.translate(850, 300); c.scale(p, p)
            rgb(c, "#e01b1b"); c.set_line_width(14); c.arc(0, 0, 75, 0, 2*math.pi); c.stroke(); c.move_to(-53, -53); c.line_to(53, 53); c.stroke(); c.restore()
            text(c, "ENZYME STOPPED", 850, 410, 34, "#ffffff", "#000000", 6)
        if lt > 2.4:
            p = pop((lt - 2.4) / 0.3)
            cup(c, 170, 290, 0.7*p, "#9bc84a", "GREEN" if p > 0.9 else None)
            cup(c, 170, 500, 0.7*p, "#f2e6b0", "WHITE" if p > 0.9 else None)
    elif si == 4:
        # oxidation timeline: same leaf, different timing
        rgb(c, "#000000", 0.4); rr(c, 90, 300, 900, 380, 30); c.fill()
        g2 = cairo.LinearGradient(150, 0, 930, 0)
        for k, col in enumerate(["#4fae3a", "#a8a02a", "#c8862a", "#5a2a0a"]): g2.add_color_stop_rgb(k/3, *hexf(col))
        c.set_source(g2); rr(c, 150, 560, 780, 50, 25); c.fill()
        text(c, "OXIDATION", 540, 650, 34, "#ffffff", None)
        for j, (u, lab) in enumerate([(0.0, "GREEN"), (0.5, "OOLONG"), (1.0, "BLACK")]):
            if lt > 0.5 + 1.1*j:
                p = pop((lt - 0.5 - 1.1*j) / 0.3)
                x = 170 + 740*u
                leaf(c, x, 430, 0.9*p, -0.4, mix("#4fae3a", "#5a2a0a", u), mix("#2a6a1a", "#2a0c04", u))
                text(c, lab, x, 520, 40, "#ffffff", "#000000", 6)
        mk = 150 + 780*ease(lt / 3.4)
        rgb(c, "#ffe100"); c.move_to(mk, 548); c.line_to(mk - 18, 520); c.line_to(mk + 18, 520); c.close_path(); c.fill()
        if lt > 3.4:
            q = pop((lt - 3.4) / 0.3)
            c.save(); c.translate(540, 250); c.scale(q, q); text(c, "SAME LEAF!", 0, 0, 72, "#ffe100", "#000000", 10); c.restore()
    else:
        fall = ease((lt - 0.3) / 1.6)
        cy = -200 + 1450*fall
        if lt <= dur:
            c.save(); c.translate(760, cy); c.rotate(0.3 + lt*1.5)
            rgb(c, "#ffffff"); rr(c, -110, -110, 220, 220, 18); c.fill_preserve(); rgb(c, "#d8d0c0"); c.set_line_width(6); c.stroke()
            rgb(c, "#e8e0d0")
            for k in range(12): c.rectangle(-90 + (k*53) % 170, -90 + (k*37) % 170, 14, 14); c.fill()
            c.restore()
        if lt > 1.9:
            p = (lt - 1.9)
            for k in range(10):
                a = math.pi + k*math.pi/9
                rgb(c, "#c86a2a", max(0, 1 - p)); c.arc(760 + 260*p*math.cos(a), 1330 + 220*p*math.sin(a) + 300*p*p, 18, 0, 2*math.pi); c.fill()
        if 0.5 < lt <= dur and int(t*6) % 2 == 0:
            rgb(c, "#e01b1b", 0.92); rr(c, 140, 270, 520, 100, 20); c.fill(); text(c, "SUGAR CUBE INBOUND!", 400, 320, 40, "#ffffff", None)
        st["scared"] = 0.9; st["look"] = 0.9; st["shake"] = 8*ease((lt - 1.9) / 0.2)*(1 if lt < 3.5 else 0.3)
    return st

def front(c, si, lt, t, dur):
    lvl = 1390
    c.move_to(0, H)
    for x in range(0, W + 40, 40): c.line_to(x, lvl + 12*math.sin(x/90 + t*2.5))
    c.line_to(W, H); c.close_path()
    g2 = cairo.LinearGradient(0, lvl, 0, lvl + 120); g2.add_color_stop_rgba(0, 0.78, 0.4, 0.12, 0.92); g2.add_color_stop_rgba(1, 0.45, 0.16, 0.03, 1)
    c.set_source(g2); c.fill()
    for k in range(3):  # steam above the surface
        rgb(c, "#ffffff", 0.18); c.set_line_width(14); c.set_line_cap(cairo.LINE_CAP_ROUND)
        x = 700 + k*120; ph = t*2 + k
        c.move_to(x, lvl - 20); c.curve_to(x - 30 + 20*math.sin(ph), lvl - 90, x + 30, lvl - 140, x + 10*math.sin(ph), lvl - 220); c.stroke()
