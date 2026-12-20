# Ep 5 - inside a microwave - LIVE REPORT. Helpers injected by engine/core.py.
EP = {
    "ep": 5, "tag": "BREAKING", "next": "YOUR PHONE SCREEN", "seed": 51,
    "palette": ["#ffcf7a", "#a8642a", "#1e1410"], "shadow": "#2a1a10",
    "banners": ["LIVE: INSIDE YOUR MICROWAVE", "WAVES GRAB WATER MOLECULES", "VIBRATING WATER = HEAT",
                "FDA: FOOD DOES NOT TURN RADIOACTIVE", "WIGGLE WATER, GET WARM PASTA", "ALERT: DOOR OPEN", "ALERT: DOOR OPEN"],
    "ticker": "TURNTABLE SPEED: STEADY  -  REPORTING FROM 0.001 METERS TALL  -  SOURCE: U.S. FDA",
    "hot": ["MICROWAVE,", "SPINNING!", "WAVES", "WATER", "MOLECULES", "VIBRATE.", "FAST.", "HEAT,", "RADIOACTIVE.", "FDA", "PASTA.", "SCIENCE!", "SCREEN!", "BEEP!"],
    "music": {"bpm": 128, "notes": [55, 65.4, 73.4, 49], "wave": "square"},
    "sfx": [(0, 0.1, "hum", 5.8), (1, 0.2, "hum", 5.3), (1, 1.2, "zap", 0.5), (2, 0.2, "hum", 5.6), (2, 1.0, "shimmer", 2.0),
            (3, 2.0, "crack", 0.2), (3, 2.4, "pop", 0.3), (4, 1.0, "ding", 0.8), (5, 0.1, "beep", 0.9), (5, 1.4, "whoosh", 0.6)],
    "busiest": [3.5, 3.6, 4.0, 4.5, 2.8, 3.5, 0.8],
}

def bg_texture(b, R):
    # interior walls in perspective + door mesh dots
    rgb(b, "#000000", 0.18)
    b.move_to(0, 0); b.line_to(180, 260); b.line_to(180, 1380); b.line_to(0, 1700); b.close_path(); b.fill()
    b.move_to(W, 0); b.line_to(W - 180, 260); b.line_to(W - 180, 1380); b.line_to(W, 1700); b.close_path(); b.fill()
    rgb(b, "#ffffff", 0.08); b.move_to(0, 0); b.line_to(W, 0); b.line_to(W - 180, 260); b.line_to(180, 260); b.close_path(); b.fill()
    for y in range(20, H, 34):
        for x in range(20 + (y // 34 % 2)*17, W, 34):
            rgb(b, "#000000", 0.13); b.arc(x, y, 6, 0, 2*math.pi); b.fill()
    g = cairo.RadialGradient(540, 200, 20, 540, 200, 600)
    g.add_color_stop_rgba(0, 1, 0.95, 0.7, 0.55); g.add_color_stop_rgba(1, 1, 0.9, 0.6, 0)
    b.set_source(g); b.paint()

def ambient(c, t, parts):
    for (bx, by, br, sp) in parts[:12]:  # drifting warm dust
        y = (by - t*sp*0.4) % (H + 100) - 50
        rgb(c, "#ffe2a0", 0.3); c.arc(bx + 10*math.sin(t + by), y, br*0.25, 0, 2*math.pi); c.fill()

def water(c, x, y, s, jig=0.0, t=0.0):
    x += jig*math.sin(t*90 + y); y += jig*math.cos(t*77 + x)
    c.save(); c.translate(x, y); c.scale(s, s); c.rotate(jig*0.05*math.sin(t*60))
    for dx in (-48, 48):
        rgb(c, "#f4f4f4"); c.arc(dx, 34, 26, 0, 2*math.pi); c.fill_preserve(); rgb(c, "#99aaaa"); c.set_line_width(3); c.stroke()
    rgb(c, "#e8443a"); c.arc(0, 0, 44, 0, 2*math.pi); c.fill_preserve(); rgb(c, "#8a1a14"); c.set_line_width(4); c.stroke()
    text(c, "O", 0, 0, 40, "#ffffff", None); text(c, "H", -48, 34, 24, "#555566", None); text(c, "H", 48, 34, 24, "#555566", None)
    c.restore()

def wave(c, y, t, amp=40, col="#7ff3ff", a=0.9):
    rgb(c, col, a); c.set_line_width(10); c.set_line_cap(cairo.LINE_CAP_ROUND)
    c.move_to(-20, y)
    for x in range(-20, W + 40, 20):
        c.line_to(x, y + amp*math.sin(x/45 - t*9))
    c.stroke()

def bowl(c, x, y, s, t, happy=False, steam=0.0):
    c.save(); c.translate(x, y); c.scale(s, s)
    for k in range(3):
        if steam > 0:
            rgb(c, "#ffffff", 0.55*steam); c.set_line_width(10); c.set_line_cap(cairo.LINE_CAP_ROUND)
            ph = t*3 + k*2; c.move_to(-60 + k*60, -90)
            c.curve_to(-80 + k*60 + 20*math.sin(ph), -140, -40 + k*60 - 20*math.sin(ph), -180, -60 + k*60, -230); c.stroke()
    for k in range(16):
        rgb(c, "#f2c14a"); c.set_line_width(14); c.set_line_cap(cairo.LINE_CAP_ROUND)
        c.move_to(-120 + k*15, -20); c.curve_to(-90 + k*12, -90, -40 + k*8, -40, -20 + k*9, -95 + (k % 3)*8); c.stroke()
    rgb(c, "#d63a2a"); c.arc(-40, -55, 16, 0, 2*math.pi); c.fill(); c.arc(50, -60, 14, 0, 2*math.pi); c.fill()
    rgb(c, "#3a8fd6"); c.move_to(-160, -20); c.line_to(160, -20); c.curve_to(150, 90, -150, 90, -160, -20); c.close_path(); c.fill()
    rgb(c, "#ffffff", 0.35); c.rectangle(-150, -12, 300, 10); c.fill()
    c.restore()
    if happy: face(c, x, y + 30*s, 0.8*s, 0.2, t)

def trefoil(c, x, y, r):
    rgb(c, "#ffd21f"); c.arc(x, y, r, 0, 2*math.pi); c.fill()
    rgb(c, "#1a1a1a")
    for k in range(3):
        a0 = -math.pi/2 + k*2*math.pi/3 - math.pi/6
        c.move_to(x, y); c.arc(x, y, r*0.8, a0, a0 + math.pi/3); c.close_path(); c.fill()
    rgb(c, "#ffd21f"); c.arc(x, y, r*0.22, 0, 2*math.pi); c.fill()
    rgb(c, "#1a1a1a"); c.arc(x, y, r*0.15, 0, 2*math.pi); c.fill()

def scene(c, si, lt, t, dur, g):
    st = {"look": 0.6}
    spin = t*1.2
    if si == 0:
        bowl(c, 820, 1330, 0.9, t)
        q = pop((lt - 1.8) / 0.35)
        c.save(); c.translate(540, 480); c.scale(q, q); c.rotate(spin)
        rgb(c, "#ffffff", 0.85); c.set_line_width(22); c.set_line_cap(cairo.LINE_CAP_ROUND)
        for k in range(2):
            c.arc(0, 0, 170, k*math.pi + 0.2, k*math.pi + 2.6); c.stroke()
            a = k*math.pi + 2.6; c.move_to(170*math.cos(a) - 30, 170*math.sin(a)); c.line_to(170*math.cos(a), 170*math.sin(a)); c.line_to(170*math.cos(a) + 5, 170*math.sin(a) - 35); c.stroke()
        c.restore()
        if lt > 3.4: text(c, "SPINNING!", 540, 480, 76, "#ffe100", "#000000", 10)
        st["look"] = 0.3*math.sin(t*2)
    elif si == 1:
        bowl(c, 820, 1330, 0.9, t)
        for k, y in enumerate((320, 470)): wave(c, y, t + k, 30)
        # air molecules ignored (grey, drifting) vs water grabbed
        for k in range(4):
            rgb(c, "#cfd6dd", 0.8); c.arc(180 + k*90 + 10*math.sin(t + k), 640 + 15*math.cos(t*1.3 + k), 20, 0, 2*math.pi); c.fill()
        text(c, "AIR: IGNORED", 300, 720, 38, "#e0e6ec", "#000000", 6)
        grab = ease((lt - 1.2) / 0.6)
        water(c, 790, 640, 0.9, 8*grab, t)
        if lt > 1.2:
            rgb(c, "#7ff3ff", 0.4*grab); c.arc(790, 650, 110, 0, 2*math.pi); c.fill()
            text(c, "WATER: GRABBED", 790, 740, 38, "#7ff3ff", "#000000", 6)
        st["look"] = 0.8
    elif si == 2:
        bowl(c, 820, 1330, 0.9, t, steam=ease((lt - 3.0) / 1.0))
        wave(c, 270, t, 25, a=0.5)
        jig = 4 + 14*ease((lt - 0.4) / 1.2)
        for k, (x, y) in enumerate([(230, 470), (430, 600), (650, 460), (860, 600)]):
            water(c, x, y, 0.75, jig, t + k)
        if 1.0 < lt < 3.2: text(c, "VIBRATE!", 540, 330, 80, "#7ff3ff", "#000000", 10)
        if lt > 3.2:
            q = pop((lt - 3.2) / 0.3)
            c.save(); c.translate(540, 330); c.scale(q, q); text(c, "= HEAT", 0, 0, 92, "#ff7a2a", "#ffffff", 12); c.restore()
            st["shake"] = 2
    elif si == 3:
        bowl(c, 820, 1330, 0.9, t, steam=0.6)
        trefoil(c, 540, 480, 170*pop(lt / 0.35))
        if lt > 2.0:
            q = pop((lt - 2.0) / 0.25)
            c.save(); c.translate(540, 480); c.scale(q, q)
            rgb(c, "#e01b1b"); c.set_line_width(36); c.set_line_cap(cairo.LINE_CAP_ROUND)
            c.arc(0, 0, 200, 0, 2*math.pi); c.stroke(); c.move_to(-140, -140); c.line_to(140, 140); c.stroke()
            c.restore()
        if lt > 3.2:
            q = pop((lt - 3.2) / 0.3)
            c.save(); c.translate(540, 730); c.scale(q, q)
            rgb(c, "#0b1d4a"); rr(c, -300, -40, 600, 80, 16); c.fill(); text(c, "SOURCE: U.S. FDA", 0, 0, 40, "#ffffff", None); c.restore()
        st["look"] = 0.4
    elif si == 4:
        # equation: water + waves = warm pasta
        water(c, 220, 470, 0.9, 10, t)
        text(c, "+", 380, 470, 100, "#ffffff", "#000000", 8)
        c.save(); c.translate(-30, 0)
        rgb(c, "#7ff3ff"); c.set_line_width(10); c.move_to(450, 470)
        for x in range(450, 590, 10): c.line_to(x, 470 + 30*math.sin(x/15 - t*9))
        c.stroke(); c.restore()
        text(c, "=", 640, 470, 100, "#ffffff", "#000000", 8)
        bowl(c, 860, 520, 0.75, t, happy=True, steam=1.0)
        if lt > 2.2:
            q = pop((lt - 2.2) / 0.3)
            c.save(); c.translate(540, 300); c.rotate(-0.06); c.scale(q, q); text(c, "SCIENCE!", 0, 0, 90, "#ffe100", "#000000", 12); c.restore()
    else:
        # door swings open (light floods in), phone glows on the counter
        op = ease(lt / 0.8)
        bowl(c, 820, 1330, 0.9, t)
        if lt <= dur and int(t*6) % 2 == 0 and lt < 1.2:
            text(c, "BEEP!", 540, 330, 120, "#ffffff", "#e01b1b", 14)
        rgb(c, "#ffffff", 0.25*op); c.rectangle(0, 0, W, H); c.fill()
        if lt > 1.2 and lt <= dur:
            q = pop((lt - 1.2) / 0.35)
            c.save(); c.translate(560, 500); c.rotate(0.1); c.scale(q, q)
            rgb(c, "#1a1a1a"); rr(c, -120, -220, 240, 440, 36); c.fill()
            g2 = cairo.LinearGradient(0, -200, 0, 200); g2.add_color_stop_rgb(0, 0.3, 0.9, 0.6); g2.add_color_stop_rgb(1, 0.1, 0.4, 0.5)
            c.set_source(g2); rr(c, -104, -196, 208, 392, 24); c.fill()
            rgb(c, "#000000"); rr(c, -30, -186, 60, 14, 7); c.fill()
            c.restore()
            text(c, "PHONE!", 860, 330, 64, "#ffe100", "#000000", 10)
        st["scared"] = 0.5; st["look"] = 0.9
        st["rx"] = 330 + 120*ease((lt - 2.8) / 1.2); st["ry"] = 1175 - 200*math.sin(math.pi*min(1, max(0, (lt - 2.8) / 1.2)))
    return st

def front(c, si, lt, t, dur):
    # glass turntable under the reporter
    c.save(); c.translate(540, 1460); c.scale(1, 0.18)
    rgb(c, "#ffffff", 0.22); c.arc(0, 0, 560, 0, 2*math.pi); c.fill()
    rgb(c, "#ffffff", 0.5); c.set_line_width(18)
    a = t*1.2
    for k in range(6):
        c.arc(0, 0, 470, a + k*math.pi/3, a + k*math.pi/3 + 0.35); c.stroke()
    c.restore()
