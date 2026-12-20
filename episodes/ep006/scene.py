# Ep 6 - on a phone touchscreen - INTERVIEW with the screen. Helpers injected by engine/core.py.
EP = {
    "ep": 6, "tag": "INTERVIEW", "next": "A HONEY JAR", "seed": 61,
    "palette": ["#3fd68a", "#0f6a46", "#03140d"], "shadow": "#001a0c",
    "banners": ["LIVE: ON YOUR PHONE SCREEN", "GUEST: YOUR TOUCHSCREEN", "QUESTION: WHAT DOES A FINGER DO?",
                "FINGER = CAPACITIVE CONTACT", "YOU ARE PART OF THE CIRCUIT", "ALERT: SLIDING INTO HONEY", "ALERT: SLIDING INTO HONEY"],
    "ticker": "SCREEN BRIGHTNESS: 100%  -  REPORTING FROM 0.001 METERS TALL  -  SOURCE: MIT SCHOOL OF ENGINEERING",
    "hot": ["PHONE", "SCREEN!", "FINGERS.", "CONDUCTORS", "ELECTRICITY.", "FINGER", "CAPACITIVE", "CONTACT", "CIRCUIT.", "WILD.", "HONEY", "JAR!"],
    "music": {"bpm": 132, "notes": [82.4, 98, 73.4, 82.4], "wave": "saw"},
    "sfx": [(0, 1.4, "pop", 0.2), (0, 3.2, "pop", 0.2), (1, 1.0, "zap", 0.5), (1, 3.0, "zap", 0.5), (2, 1.6, "pop", 0.2),
            (3, 1.0, "beep", 0.4), (3, 2.6, "shimmer", 1.5), (4, 0.5, "hum", 4.0), (5, 0.6, "ding", 0.6), (5, 2.4, "whoosh", 1.2)],
    "busiest": [3.4, 3.5, 2.0, 3.6, 3.0, 3.8, 0.8],
}

def bg_texture(b, R):
    # sensing-electrode grid + circuit traces
    rgb(b, "#9fffd0", 0.07); b.set_line_width(3)
    for x in range(0, W, 60): b.move_to(x, 0); b.line_to(x, H); b.stroke()
    for y in range(0, H, 60): b.move_to(0, y); b.line_to(W, y); b.stroke()
    b.set_line_cap(cairo.LINE_CAP_ROUND)
    for k in range(26):
        x, y = R.randrange(0, W, 60), R.randrange(0, H, 60)
        rgb(b, "#7dffc0", 0.22); b.set_line_width(6); b.move_to(x, y)
        for j in range(3):
            if j % 2 == 0: x += R.choice((-1, 1))*R.randrange(60, 300, 60)
            else: y += R.choice((-1, 1))*R.randrange(60, 300, 60)
            b.line_to(x, y)
        b.stroke(); rgb(b, "#c8ffe4", 0.35); b.arc(x, y, 10, 0, 2*math.pi); b.fill()
    rgb(b, "#ffffff", 0.06); b.move_to(0, 0); b.line_to(W*0.6, 0); b.line_to(0, H*0.5); b.close_path(); b.fill()

def ambient(c, t, parts):
    for (bx, by, br, sp) in parts:
        if (t*2 + bx) % 3 < 0.4:
            rgb(c, "#c8ffe4", 0.6); c.rectangle(bx - bx % 60, by - by % 60, 8, 8); c.fill()

def screen_guest(c, x, y, talk, t, mood=0.0):
    c.save(); c.translate(x, y + 6*math.sin(t*3))
    rgb(c, "#0a2a1c"); rr(c, -150, -170, 300, 340, 40); c.fill()
    g = cairo.LinearGradient(0, -150, 0, 150); g.add_color_stop_rgb(0, 0.55, 1, 0.8); g.add_color_stop_rgb(1, 0.15, 0.7, 0.5)
    c.set_source(g); rr(c, -132, -152, 264, 304, 28); c.fill()
    rgb(c, "#ffffff", 0.35); c.move_to(-132, -60); c.line_to(-40, -152); c.line_to(0, -152); c.line_to(-132, -20); c.close_path(); c.fill()
    c.restore()
    face(c, x, y + 6*math.sin(t*3), 1.6, talk, t, -0.6, mood)
    text(c, "THE SCREEN", x, y + 215, 34, "#c8ffe4", "#000000", 6)

def finger(c, x, tip_y, s=1.0):
    c.save(); c.translate(x, tip_y); c.scale(s, s)
    rgb(c, "#f1b48c"); rr(c, -85, -900, 170, 900, 85); c.fill_preserve(); rgb(c, "#b9785a"); c.set_line_width(6); c.stroke()
    rgb(c, "#ffe0d0"); rr(c, -55, -150, 110, 120, 45); c.fill_preserve(); rgb(c, "#d8a890"); c.set_line_width(4); c.stroke()
    rgb(c, "#b9785a"); c.set_line_width(5)
    for yy in (-330, -350): c.move_to(-50, yy); c.curve_to(-20, yy + 12, 20, yy + 12, 50, yy); c.stroke()
    c.restore()

def ripple(c, x, y, p):
    for k in range(3):
        r = 30 + 160*((p + k/3) % 1)
        rgb(c, "#c8ffe4", max(0, 0.8 - r/200)); c.set_line_width(8)
        c.save(); c.translate(x, y); c.scale(1, 0.4); c.arc(0, 0, r, 0, 2*math.pi); c.restore(); c.stroke()

def bolt(c, x, y, s, col="#ffe14a"):
    c.save(); c.translate(x, y); c.scale(s, s)
    c.move_to(10, -60); c.line_to(-25, 5); c.line_to(2, 5); c.line_to(-10, 60); c.line_to(28, -10); c.line_to(0, -10); c.close_path()
    rgb(c, col); c.fill_preserve(); rgb(c, "#7a5a00"); c.set_line_width(4); c.stroke(); c.restore()

def scene(c, si, lt, t, dur, g):
    st = {"look": 0.6}
    if si == 0:
        # giant finger taps twice near the reporter
        for t0 in (1.0, 2.8):
            p = lt - t0
            if -0.6 < p < 1.0:
                tip = 700 - 500*(1 - ease((p + 0.6) / 0.6)) if p < 0 else 700 - 500*ease((p - 0.25) / 0.6)
                finger(c, 740, tip)
                if 0 <= p < 0.9: ripple(c, 740, 710, p)
        if lt > 2.0 and lt < 2.9: st["scared"] = 1.0
        if lt > 4.2:
            q = pop((lt - 4.2) / 0.3)
            screen_guest(c, 800, 1180, 0, t)
            c.save(); c.translate(540, 470); c.rotate(-0.06); c.scale(q, q)
            rgb(c, "#e01b1b"); rr(c, -400, -90, 800, 180, 30); c.fill()
            text(c, "EXCLUSIVE", 0, -30, 90, "#ffffff", None); text(c, "THE SCREEN SPEAKS", 0, 50, 50, "#ffe100", None)
            c.restore()
        st["look"] = 0.9
    elif si == 1:
        screen_guest(c, 800, 1180, g, t)
        # fingertip icon with current flowing
        q = pop(lt / 0.3)
        c.save(); c.translate(260, 520); c.scale(q, q); c.rotate(-0.5)
        finger(c, 0, 120, 0.45); c.restore()
        for k in range(3):
            if lt > 0.8 + k*0.8: bolt(c, 470 + k*170, 470 + 40*math.sin(t*8 + k), 1.2)
        if lt > 2.6:
            q = pop((lt - 2.6) / 0.3)
            c.save(); c.translate(660, 680); c.scale(q, q)
            rgb(c, "#0b1d4a"); rr(c, -320, -45, 640, 90, 45); c.fill(); text(c, "HUMANS = CONDUCTORS", 0, 0, 40, "#ffe14a", None); c.restore()
    elif si == 2:
        screen_guest(c, 800, 1180, 0, t)
        tip = 620 - 380*(1 - ease(lt / 1.4))
        finger(c, 560, tip)
        text(c, "?", 820, 430, 160, "#ffe14a", "#000000", 12)
        st["look"] = 0.9; st["scared"] = 0.3
    elif si == 3:
        screen_guest(c, 800, 1180, g, t)
        # electrode grid with locked contact point that follows a swipe
        x0, y0, w, h = 140, 260, 800, 480
        rgb(c, "#000000", 0.35); rr(c, x0, y0, w, h, 24); c.fill()
        for k in range(1, 8):
            rgb(c, "#7dffc0", 0.5); c.set_line_width(4)
            c.move_to(x0 + k*w/8, y0 + 10); c.line_to(x0 + k*w/8, y0 + h - 10); c.stroke()
        for k in range(1, 5):
            rgb(c, "#ffe14a", 0.5); c.move_to(x0 + 10, y0 + k*h/5); c.line_to(x0 + w - 10, y0 + k*h/5); c.stroke()
        sw = ease((lt - 2.2) / 1.8)
        px, py = x0 + 200 + 400*sw, y0 + 240 - 100*sw
        rgb(c, "#ffffff", 0.35); c.arc(px, py, 70, 0, 2*math.pi); c.fill()
        rgb(c, "#ff4a7a"); c.set_line_width(6)
        c.arc(px, py, 40, 0, 2*math.pi); c.stroke(); c.move_to(px - 60, py); c.line_to(px + 60, py); c.move_to(px, py - 60); c.line_to(px, py + 60); c.stroke()
        rgb(c, "#0b1d4a"); rr(c, x0 + 20, y0 + 20, 300, 60, 12); c.fill()
        text(c, f"X:{int(px)}  Y:{int(py)}", x0 + 170, y0 + 50, 30, "#7dffc0", None)
        if lt > 0.8: text(c, "CAPACITIVE CONTACT", 540, y0 + h - 40, 42, "#ffffff", "#000000", 8)
    elif si == 4:
        screen_guest(c, 800, 1180, 0, t, 0.5)
        # loop: person -> screen -> phone -> back
        cx, cy, rx_, ry_ = 540, 490, 360, 200
        rgb(c, "#7dffc0", 0.6); c.set_line_width(16)
        c.save(); c.translate(cx, cy); c.scale(1, ry_/rx_); c.arc(0, 0, rx_, 0, 2*math.pi); c.restore(); c.stroke()
        for k in range(10):
            a = t*2 + k*2*math.pi/10
            rgb(c, "#ffe14a"); c.arc(cx + rx_*math.cos(a), cy + ry_*math.sin(a), 14, 0, 2*math.pi); c.fill()
        for (a, lab) in [(math.pi, "YOU"), (0, "PHONE")]:
            x, y = cx + rx_*math.cos(a), cy + ry_*math.sin(a)
            rgb(c, "#0b1d4a"); rr(c, x - 110, y - 45, 220, 90, 45); c.fill(); text(c, lab, x, y, 46, "#ffffff", None)
        if lt > 2.2:
            q = pop((lt - 2.2) / 0.3)
            c.save(); c.translate(cx, cy); c.scale(q, q); text(c, "CIRCUIT", 0, 0, 70, "#ffe14a", "#000000", 10); c.restore()
    else:
        # honey recipe card pops up; screen tilts; reporter slides off
        q = pop((lt - 0.4) / 0.35)
        if lt <= dur:
            c.save(); c.translate(540, 480); c.scale(q, q)
            rgb(c, "#ffffff"); rr(c, -340, -200, 680, 400, 30); c.fill()
            rgb(c, "#ffb320"); rr(c, -300, -160, 200, 240, 30); c.fill_preserve(); rgb(c, "#a8640a"); c.set_line_width(6); c.stroke()
            rgb(c, "#a8640a"); rr(c, -310, -180, 220, 40, 10); c.fill()
            text(c, "HONEY", 90, -110, 62, "#a8640a", None); text(c, "RECIPE", 90, -30, 62, "#a8640a", None)
            rgb(c, "#3fd68a"); rr(c, -20, 60, 220, 70, 35); c.fill(); text(c, "OPEN", 90, 95, 40, "#ffffff", None)
            c.restore()
            if lt > 1.0 and lt < 1.8: finger(c, 630, 590 - 200*(1 - ease((lt - 1.0) / 0.4)), 0.8)
        tilt = ease((lt - 2.2) / 1.0)
        for k in range(5):  # honey drips from the top
            hgt = 120 + 500*tilt*(0.6 + 0.4*math.sin(k*1.7))
            rgb(c, "#ffb320", 0.9); rr(c, 60 + k*230, -40, 60, hgt, 30); c.fill()
        st["shake"] = 4*tilt; st["scared"] = 0.9*tilt + 0.1; st["look"] = -0.4
        st["rx"] = 330 + 200*tilt; st["ry"] = 1175 + 60*tilt
    return st
