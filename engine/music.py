"""Music + SFX (synthesized, copyright-free): python engine/music.py episodes/epNNN
Uses EP["music"] = {"bpm", "notes", "wave"} and EP["sfx"] = [(scene, local_time, kind, dur)] from scene.py."""
import sys, os, json, importlib.util, numpy as np, soundfile as sf

d = sys.argv[1]
spec = importlib.util.spec_from_file_location("scene", os.path.join(d, "scene.py")); m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
E = m.EP; durs = json.load(open(os.path.join(d, "durs.json")))
starts = [sum(durs[:i]) for i in range(7)]
sr = 48000; T = sum(durs) + 1.4; n = int(T*sr); out = np.zeros(n)
rng = np.random.default_rng(E["ep"])
mu = E["music"]; beat = 60 / mu["bpm"]
for k in range(int(T/beat) + 1):
    t0 = k*beat; i = int(t0*sr); mm = min(n-i, int(0.4*sr)); x = np.arange(mm)/sr
    out[i:i+mm] += 0.5*np.sin(2*np.pi*(55+90*np.exp(-x*30))*x)*np.exp(-x*9)
    j = int((t0 + beat/2)*sr)
    if j < n:
        m2 = min(n-j, int(0.06*sr)); out[j:j+m2] += 0.12*rng.standard_normal(m2)*np.exp(-np.arange(m2)/sr*60)
notes = mu["notes"]
for k in range(int(T/(beat*2)) + 1):
    t0 = k*beat*2; i = int(t0*sr); mm = min(n-i, int(beat*2*sr)); x = np.arange(mm)/sr
    f = notes[(k//2) % len(notes)]
    ph = 2*np.pi*f*x
    w = np.sign(np.sin(ph)) if mu.get("wave") == "square" else (2*(x*f % 1) - 1 if mu.get("wave") == "saw" else np.sin(ph) + 0.3*np.sin(2*ph))
    out[i:i+mm] += 0.22*w*np.exp(-x*5)
    # light arpeggio on top
    for q in range(4):
        a = int((t0 + q*beat/2)*sr)
        if a < n:
            l = min(n-a, int(0.18*sr)); xx = np.arange(l)/sr
            out[a:a+l] += 0.05*np.sin(2*np.pi*f*4*(1, 1.25, 1.5, 2)[q]*xx)*np.exp(-xx*18)
out *= 0.35

def add(at, sig):
    i = int(at*sr)
    if i >= n: return
    mm = min(n-i, len(sig)); out[i:i+mm] += sig[:mm]

def sfx(kind, dur):
    x = np.arange(int(dur*sr))/sr
    if kind == "sting": return 0.35*(np.sin(2*np.pi*523*x)+np.sin(2*np.pi*659*x)+np.sin(2*np.pi*784*x))*np.exp(-x*4)
    if kind == "splash": return 0.5*rng.standard_normal(len(x))*np.exp(-x*7)*np.sin(2*np.pi*3*x+0.3)**2
    if kind == "alarm": return 0.22*np.sign(np.sin(2*np.pi*(700+300*np.sign(np.sin(2*np.pi*4*x)))*x))*np.exp(-x*1.5)
    if kind == "rumble":
        r = np.convolve(rng.standard_normal(len(x)), np.ones(200)/200, 'same'); return 1.8*r*np.minimum(x/1.0, 1)
    if kind == "pop": return 0.45*np.sin(2*np.pi*(300+900*x/dur)*x)*np.exp(-x*25)
    if kind == "whoosh":
        r = np.convolve(rng.standard_normal(len(x)), np.ones(30)/30, 'same'); return 1.2*r*np.sin(np.pi*x/dur)**2
    if kind == "ding": return 0.3*(np.sin(2*np.pi*1318*x)+0.5*np.sin(2*np.pi*2637*x))*np.exp(-x*3)
    if kind == "beep": return 0.25*np.sin(2*np.pi*1000*x)*((x % 0.3) < 0.18)
    if kind == "zap": return 0.25*np.sign(np.sin(2*np.pi*(1500-1200*x/dur)*x))*np.exp(-x*6)
    if kind == "crack": return 0.7*rng.standard_normal(len(x))*np.exp(-x*40)
    if kind == "shimmer": return 0.12*sum(np.sin(2*np.pi*f*x) for f in (1760, 2217, 2637))*np.sin(np.pi*x/dur)
    if kind == "hum": return 0.18*(np.sin(2*np.pi*120*x)+0.4*np.sin(2*np.pi*240*x))*np.minimum(x/0.3, 1)
    if kind == "burp": return 0.5*np.sin(2*np.pi*(90+25*np.sin(2*np.pi*11*x))*x)*np.exp(-x*2)
    if kind == "boing": return 0.35*np.sin(2*np.pi*(200+150*np.sin(2*np.pi*6*x)*np.exp(-x*3))*x)*np.exp(-x*3)
    raise ValueError(kind)

add(0.0, sfx("sting", 0.9))
for (si, lt, kind, dur) in E["sfx"]:
    add(starts[si] + lt, sfx(kind, dur))
fade = np.ones(n); fade[-int(0.8*sr):] = np.linspace(1, 0, int(0.8*sr))
out = out*fade; out /= max(1.0, np.abs(out).max()/0.9)
sf.write(os.path.join(d, "music.wav"), out.astype(np.float32), sr)
print("music", d, round(T, 2))
