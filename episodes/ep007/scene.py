# Ep 7 - inside a honey jar - WEATHER FORECAST. Helpers injected by engine/core.py.
EP = {
    "ep": 7, "tag": "WEATHER", "next": "A CUP OF TEA", "seed": 71,
    "palette": ["#ffd36a", "#d98a12", "#4a2600"], "shadow": "#5a3000",
    "banners": ["WEATHER: LIVE FROM A HONEY JAR", "SPOILAGE FORECAST: ALMOST ZERO", "ACIDIC + HYDROGEN PEROXIDE",
                "OUTLOOK: THOUSANDS OF YEARS", "KEEP THE LID ON, WATER OUT", "ALERT: SPOON INCOMING", "ALERT: SPOON INCOMING"],
    "ticker": "STICKINESS: EXTREME  -  REPORTING FROM 0.001 METERS TALL  -  SOURCE: SMITHSONIAN MAGAZINE",
    "hot": ["HONEY", "JAR.", "STICKY.", "STICKY.", "ZERO.", "WATER,", "BACTERIA", "ACIDIC", "PEROXIDE.", "DEFENSE!", "EGYPTIAN", "TOMBS,", "PRESERVED.", "LID", "TEA!"],
    "music": {"bpm": 100, "notes": [49, 58.3, 65.4, 55], "wave": "sine"},
    "sfx": [(0, 0.4, "ding", 1.0), (1, 1.4, "pop", 0.3), (1, 3.4, "crack", 0.2), (2, 0.6, "pop", 0.25), (2, 2.0, "pop", 0.25), (2, 3.4, "pop", 0.25),
            (3, 1.0, "rumble", 1.5), (3, 5.0, "shimmer", 2.0), (4, 0.4, "whoosh", 0.5), (5, 0.3, "whoosh", 1.5), (5, 2.0, "splash", 0.6)],
    "busiest": [3.8, 4.5, 4.2, 5.5, 2.4, 3.0, 0.8],
}

def bg_texture(b, R):
    # honeycomb pattern seen through the glass
    s = 70; hgt = s*math.sqrt(3)
    for row in range(-1, int(H/hgt) + 2):
        for col in range(-1, int(W/(1.5*s)) + 2):
            cx = col*1.5*s; cy = row*hgt + (hgt/2 if col % 2 else 0)
            b.move_to(cx + s*0.92, cy)
            for k in range(1, 6): b.line_to(cx + s*0.92*math.cos(k*math.pi/3), cy + s*0.92*math.sin(k*math.pi/3))
            b.close_path(); rgb(b, "#ffffff", 0.06); b.set_line_width(6); b.stroke()
    for k in range(6):
        rgb(b, "#ffffff", 0.08); b.rectangle(80 + k*190, 0, 28, H); b.fill()

def ambient(c, t, parts):
    for (bx, by, br, sp) in parts:
        y = (by - t*sp*0.25) % (H + 100) - 50  # honey: everything moves slowly
        rgb(c, "#fff3c0", 0.35); c.arc(bx, y, br*0.6, 0, 2*math.pi); c.fill()
        rgb(c, "#ffffff", 0.6); c.arc(bx - br*0.2, y - br*0.2, br*0.15, 0, 2*math.pi); c.fill()

def drip(c, x, y, s, col="#ffb320"):
    c.save(); c.translate(x, y); c.scale(s, s)
    c.move_to(0, -60); c.curve_to(30, -10, 40, 10, 40, 25); c.arc(0, 25, 40, 0, math.pi); c.curve_to(-40, 10, -30, -10, 0, -60)
    rgb(c, col); c.fill_preserve(); rgb(c, "#7a4a00"); c.set_line_width(5); c.stroke(); c.restore()

def germ_dry(c, x, y, s, t, k):
    # bacterium shrivelling as honey pulls its water out
    c.save(); c.translate(x, y); c.scale(s*(1 - 0.35*k), s*(1 - 0.2*k))
    c.move_to(55, 0)
    for j in range(1, 25):
        a = j*2*math.pi/24; r = 55 + (4 + 12*k)*math.sin(j*5)
        c.line_to(r*math.cos(a), r*math.sin(a))
    c.close_path(); rgb(c, "#8fd66c" if k < 0.5 else "#a8a070"); c.fill_preserve(); rgb(c, "#3a5a1a"); c.set_line_width(5); c.stroke()
    c.restore()
    if k > 0.6:
        rgb(c, "#1a1a1a"); c.set_line_width(5)
        for dx in (-18, 18):
            c.move_to(x + dx - 8, y - 14); c.line_to(x + dx + 8, y - 2); c.move_to(x + dx + 8, y - 14); c.line_to(x + dx - 8, y - 2); c.stroke()
    else:
        face(c, x, y, 0.6*s, 0.3, t)

def shield(c, x, y, s, label, col):
    c.save(); c.translate(x, y); c.scale(s, s)
    c.move_to(0, -110); c.line_to(95, -75); c.curve_to(95, 30, 60, 90, 0, 120); c.curve_to(-60, 90, -95, 30, -95, -75); c.close_path()
    rgb(c, col); c.fill_preserve(); rgb(c, "#ffffff"); c.set_line_width(8); c.stroke()
    c.restore()
    fit_text(c, label, x, y + 160*s, 40*s + 6, 260, "#ffffff", "#000000", 8)

def bee(c, x, y, s, t):
    c.save(); c.translate(x, y); c.scale(s, s)
    for sgn in (-1, 1):
        rgb(c, "#ffffff", 0.7); c.save(); c.translate(sgn*10, -40); c.rotate(sgn*(0.4 + 0.3*math.sin(t*40))); c.scale(0.6, 1); c.arc(0, -30, 30, 0, 2*math.pi); c.restore(); c.fill()
    rgb(c, "#ffd21f"); c.save(); c.scale(1.4, 1); c.arc(0, 0, 40, 0, 2*math.pi); c.restore(); c.fill()
    rgb(c, "#1a1a1a")
    for dx in (-15, 15): c.rectangle(dx - 7, -38, 14, 76); c.fill()
    c.arc(52, -5, 22, 0, 2*math.pi); c.fill()
    rgb(c, "#ffffff"); c.arc(58, -10, 7, 0, 2*math.pi); c.fill()
    c.restore()

def pot(c, x, y, s):
    c.save(); c.translate(x, y); c.scale(s, s)
    c.move_to(-60, -150); c.line_to(60, -150); c.curve_to(60, -110, 130, -90, 130, 10); c.curve_to(130, 120, 60, 150, 0, 150)
    c.curve_to(-60, 150, -130, 120, -130, 10); c.curve_to(-130, -90, -60, -110, -60, -150); c.close_path()
    rgb(c, "#b8643a"); c.fill_preserve(); rgb(c, "#6a3014"); c.set_line_width(8); c.stroke()
    rgb(c, "#ffd36a"); c.set_line_width(10)
    for yy in (-40, 60): c.move_to(-120, yy); c.curve_to(-40, yy + 20, 40, yy + 20, 120, yy); c.stroke()
    rgb(c, "#2a1a10")
    for k in range(5):  # simple geometric band decoration
        c.move_to(-80 + k*40, 0); c.line_to(-65 + k*40, 30); c.line_to(-95 + k*40, 30); c.close_path(); c.fill()
    rgb(c, "#ffb320"); c.move_to(-60, -150); c.curve_to(-40, -120, -30, -90, -40, -70); c.curve_to(-30, -60, -20, -110, 0, -150); c.close_path(); c.fill()
    c.restore()

def scene(c, si, lt, t, dur, g):
    st = {"look": 0.5}
    if si == 0:
        q = pop((lt - 0.5) / 0.35)
        c.save(); c.translate(540, 470); c.scale(q, q)
        rgb(c, "#4a2600", 0.9); rr(c, -400, -190, 800, 380, 30); c.fill()
        text(c, "HONEY WEATHER", 0, -130, 56, "#ffe100", None)
        drip(c, -230, 20, 1.3); drip(c, -110, 40, 0.9)
        text(c, "STICKY", 150, -30, 64, "#ffffff", None)
        rgb(c, "#7a4a00"); rr(c, -20, 40, 340, 50, 25); c.fill()
        lvl = ease((lt - 2.5) / 2.0)
        rgb(c, "#ffb320"); rr(c, -20, 40, max(50, 340*lvl), 50, 25); c.fill()
        text(c, "EXTREME" if lvl > 0.95 else f"{int(100*lvl)}%", 150, 65, 32, "#ffffff", "#4a2600", 5)
        c.restore()
        st["rx"] = 330; st["look"] = 0.9*math.sin(t*1.5)
    elif si == 1:
        q = pop(lt / 0.3)
        c.save(); c.translate(540, 330); c.scale(q, q)
        rgb(c, "#ffffff", 0.92); rr(c, -400, -80, 800, 160, 30); c.fill()
        text(c, "SPOILAGE: ~0%", 0, 0, 84, "#c0480a", None); c.restore()
        # water droplet crossed out + bacterium drying up
        drip(c, 280, 590, 1.3, "#7fc8ff")
        if lt > 1.4:
            p = pop((lt - 1.4) / 0.25)
            c.save(); c.translate(280, 590); c.scale(p, p); rgb(c, "#e01b1b"); c.set_line_width(20); c.set_line_cap(cairo.LINE_CAP_ROUND)
            c.move_to(-80, -80); c.line_to(80, 80); c.stroke(); c.restore()
            text(c, "LOW WATER", 280, 730, 40, "#ffffff", "#000000", 8)
        k = ease((lt - 2.6) / 2.4)
        germ_dry(c, 780, 590, 1.3, t, k)
        if lt > 3.4: text(c, "TOO DRY!", 780, 730, 44, "#ffffff", "#c0480a", 8)
    elif si == 2:
        items = [(0.4, 220, "ACIDIC", "#e0502a"), (1.8, 540, "ENZYME", "#3f8fd6"), (3.2, 860, "H2O2", "#3fb06a")]
        for (t0, x, lab, col) in items:
            if lt > t0:
                p = pop((lt - t0) / 0.3)
                shield(c, x, 440, p, lab, col)
                if lab == "ACIDIC": text(c, "pH", x, 440, 70*p + 1, "#ffffff", None)
                if lab == "ENZYME": bee(c, x - 10, 445, 0.8*p, t)
                if lab == "H2O2":
                    c.save(); c.translate(x, 450); c.scale(p, p)
                    rgb(c, "#ffffff"); rr(c, -30, -60, 60, 110, 12); c.fill(); rgb(c, "#6a4a2a"); rr(c, -16, -82, 32, 26, 6); c.fill(); c.restore()
        if lt > 4.3:
            q = pop((lt - 4.3) / 0.3)
            c.save(); c.translate(540, 270); c.rotate(-0.05); c.scale(q, q); text(c, "TRIPLE DEFENSE!", 0, 0, 70, "#ffe100", "#000000", 10); c.restore()
    elif si == 3:
        # tomb doorway, honey pot, ancient-years counter
        q = ease(lt / 0.8)
        rgb(c, "#8a6a40"); c.rectangle(170, 240, 740, 520); c.fill()
        rgb(c, "#6a4a28"); c.set_line_width(5)
        for yy in range(240, 760, 65): c.move_to(170, yy); c.line_to(910, yy); c.stroke()
        for yy in range(240, 760, 65):
            off = 0 if (yy // 65) % 2 else 60
            for xx in range(170 + off, 910, 120): c.move_to(xx, yy); c.line_to(xx, yy + 65); c.stroke()
        rgb(c, "#1a0e04"); c.move_to(390, 760); c.line_to(390, 380); c.curve_to(390, 300, 690, 300, 690, 380); c.line_to(690, 760); c.close_path(); c.fill()
        g2 = cairo.RadialGradient(540, 600, 10, 540, 600, 260); g2.add_color_stop_rgba(0, 1, 0.8, 0.3, 0.6*q); g2.add_color_stop_rgba(1, 1, 0.8, 0.3, 0)
        c.set_source(g2); c.rectangle(390, 300, 300, 460); c.fill()
        pot(c, 540, 600, 0.85*pop((lt - 0.6) / 0.4))
        # small pyramid icon
        rgb(c, "#e8c070"); c.move_to(840, 200); c.line_to(960, 330); c.line_to(720, 330); c.close_path(); c.fill()
        rgb(c, "#b8904a"); c.move_to(840, 200); c.line_to(960, 330); c.line_to(860, 330); c.close_path(); c.fill()
        if lt > 2.8:
            rgb(c, "#0b1d4a"); rr(c, 150, 180, 380, 80, 16); c.fill(); text(c, "1000s OF YEARS", 340, 220, 38, "#ffe100", None)
        if lt > 5.2:
            p = pop((lt - 5.2) / 0.3)
            c.save(); c.translate(540, 700); c.rotate(-0.08); c.scale(p, p)
            rgb(c, "#3fb06a"); rr(c, -300, -50, 600, 100, 20); c.fill(); text(c, "STILL PRESERVED", 0, 0, 52, "#ffffff", None); c.restore()
        st["look"] = 0.9
    elif si == 4:
        # lid screws on, water drop bounces off
        ld = ease(lt / 1.2)
        c.save(); c.translate(540, 260 + 160*ld); c.rotate(ld*math.pi*2)
        rgb(c, "#e8b030"); rr(c, -230, -50, 460, 100, 24); c.fill_preserve(); rgb(c, "#8a5a00"); c.set_line_width(8); c.stroke()
        rgb(c, "#8a5a00", 0.6)
        for k in range(-9, 10, 2): c.rectangle(k*22, -45, 8, 90); c.fill()
        c.restore()
        if lt > 1.2:
            text(c, "LID ON", 540, 560, 64, "#ffffff", "#8a5a00", 10)
            b = abs(math.sin((lt - 1.2)*5))*90
            drip(c, 860, 650 - b, 0.9, "#7fc8ff")
            rgb(c, "#e01b1b"); c.set_line_width(12); c.arc(860, 660 - b, 60, 0, 2*math.pi); c.stroke(); c.move_to(818, 618 - b); c.line_to(902, 702 - b); c.stroke()
            text(c, "WATER OUT", 860, 760, 38, "#ffffff", "#000000", 8)
    else:
        # giant spoon descends; tea cup tease
        sp = ease(lt / 1.6)
        c.save(); c.translate(720, -300 + 900*sp); c.rotate(0.25)
        rgb(c, "#c8ccd4"); rr(c, -26, -700, 52, 620, 26); c.fill()
        c.save(); c.scale(1, 1.3); c.arc(0, 0, 110, 0, 2*math.pi); c.restore()
        g2 = cairo.LinearGradient(-110, 0, 110, 0); g2.add_color_stop_rgb(0, 0.65, 0.68, 0.72); g2.add_color_stop_rgb(0.4, 0.95, 0.96, 0.98); g2.add_color_stop_rgb(1, 0.6, 0.62, 0.66)
        c.set_source(g2); c.fill()
        c.restore()
        if lt > 2.0 and lt <= dur:
            q = pop((lt - 2.0) / 0.3)
            c.save(); c.translate(250, 420); c.scale(q, q)
            for k in range(3):
                rgb(c, "#ffffff", 0.6); c.set_line_width(10); c.set_line_cap(cairo.LINE_CAP_ROUND)
                c.move_to(-50 + k*50, -110); c.curve_to(-70 + k*50 + 15*math.sin(t*3 + k), -150, -30 + k*50, -180, -50 + k*50, -220); c.stroke()
            rgb(c, "#ffffff"); c.move_to(-120, -80); c.line_to(120, -80); c.curve_to(110, 60, -110, 60, -120, -80); c.close_path(); c.fill()
            rgb(c, "#b06a2a"); c.save(); c.scale(1, 0.25); c.arc(0, -320, 118, 0, 2*math.pi); c.restore(); c.fill()
            rgb(c, "#ffffff"); c.set_line_width(18); c.arc(130, -30, 40, -1.4, 1.4); c.stroke()
            c.restore()
            text(c, "TEA?!", 250, 560, 60, "#ffffff", "#b06a2a", 10)
        if 1.0 < lt <= dur and int(t*6) % 2 == 0:
            rgb(c, "#e01b1b", 0.92); rr(c, 470, 640, 540, 100, 20); c.fill(); text(c, "SPOON INCOMING!", 740, 690, 50, "#ffffff", None)
        st["scared"] = 0.9; st["look"] = 0.9; st["shake"] = 5*ease((lt - 1.4) / 0.3)
    return st

def front(c, si, lt, t, dur):
    # thick honey the reporter is wading through
    lvl = 1360
    c.move_to(0, H)
    for x in range(0, W + 40, 40): c.line_to(x, lvl + 10*math.sin(x/140 + t*0.8))
    c.line_to(W, H); c.close_path()
    g2 = cairo.LinearGradient(0, lvl, 0, lvl + 140); g2.add_color_stop_rgba(0, 1, 0.75, 0.15, 0.95); g2.add_color_stop_rgba(1, 0.8, 0.45, 0.02, 1)
    c.set_source(g2); c.fill()
    rgb(c, "#fff3c0", 0.6); c.set_line_width(8); c.move_to(60, lvl + 20); c.curve_to(300, lvl + 6, 500, lvl + 30, 760, lvl + 14); c.stroke()
