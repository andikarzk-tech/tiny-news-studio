import render as R, cairocffi as cairo
W,H=2560,1440
s=cairo.ImageSurface(cairo.FORMAT_ARGB32,W,H); c=cairo.Context(s)
g=cairo.RadialGradient(W/2,H/2,100,W/2,H/2,1500); g.add_color_stop_rgb(0,0.98,0.5,0.55); g.add_color_stop_rgb(1,0.45,0.04,0.12)
c.set_source(g); c.paint()
c.save(); c.translate(720,780); c.scale(0.9,0.9); R.reporter(c,0,0,0.4,0.5,0.3,0.0); c.restore()
R.rgb(c,"#e01b1b"); R.rr(c,900,555,230,80,14); c.fill()
R.rgb(c,"#ffffff"); c.arc(940,595,13,0,6.3); c.fill()
R.text(c,"LIVE",1035,595,48,"#ffffff",None)
R.text(c,"TINY NEWS",900,705,120,"#ffe100","#0b1d4a",16,anchor="l")
R.text(c,"Live from places too small for cameras",902,810,46,"#ffffff","#0b1d4a",8,anchor="l")
R.rgb(c,"#0b1d4a"); c.rectangle(0,1290,W,150); c.fill()
s.write_to_png("banner.png")
