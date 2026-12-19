import sys, json, soundfile as sf, numpy as np
from kokoro_onnx import Kokoro

lines = [
    "Breaking news! I'm live inside your stomach... and you just ate a chili.",
    "See this? Capsaicin. It's not actually hot. It's hacking your heat sensors into screaming: FIRE!",
    "Your brain panics. Sweat. Tears. And a rush of endorphins. That's why spicy food feels weirdly good.",
    "But relax. Your stomach is fine. It's coated in mucus, built to survive acid stronger than lemon juice.",
    "Field tip: water won't help. Capsaicin hides in fat. Grab some milk.",
    "Back to you in the studio. Wait... what's that? INCOMING COFFEE!",
]
voice = sys.argv[1] if len(sys.argv) > 1 else "bm_george"
k = Kokoro("kokoro.onnx", "voices.bin")
durs = []
for i, t in enumerate(lines):
    a, sr = k.create(t, voice=voice, speed=1.12, lang="en-us")
    pad = np.zeros(int(sr * 0.25), dtype=a.dtype)
    a = np.concatenate([a, pad])
    sf.write(f"line{i}.wav", a, sr)
    durs.append(round(len(a) / sr, 3))
json.dump(durs, open("durs.json", "w"))
print(durs, sum(durs))
