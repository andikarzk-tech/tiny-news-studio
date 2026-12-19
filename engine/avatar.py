import render as R, cairocffi as cairo, math
S=800
s=cairo.ImageSurface(cairo.FORMAT_ARGB32,S,S); c=cairo.Context(s)
g=cairo.RadialGradient(S/2,S/2,50,S/2,S/2,560); g.add_color_stop_rgb(0,0.98,0.45,0.5); g.add_color_stop_rgb(1,0.55,0.05,0.15)
c.set_source(g); c.paint()
c.save(); c.translate(S/2-40,S/2+75); c.scale(1.55,1.55); R.reporter(c,0,0,0.5,0.6,0.2,0.0); c.restore()
R.rgb(c,"#e01b1b"); R.rr(c,305,70,190,80,14); c.fill()
R.rgb(c,"#ffffff"); c.arc(345,110,13,0,2*math.pi); c.fill()
R.text(c,"LIVE",420,110,46,"#ffffff",None)
s.write_to_png("avatar.png")
