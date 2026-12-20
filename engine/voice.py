"""Voice: python engine/voice.py episodes/epNNN  (reads lines.json, writes line0-5.wav + durs.json)
Kokoro-82M bm_george @1.12. Interview guest lines (speaker "G") use the same voice, pitch-shifted up."""
import sys, os, json, subprocess, soundfile as sf, numpy as np
from kokoro_onnx import Kokoro

MODELS = os.environ.get("KOKORO_DIR", "/home/claude/models")
d = sys.argv[1]
lines = json.load(open(os.path.join(d, "lines.json")))
k = Kokoro(os.path.join(MODELS, "kokoro.onnx"), os.path.join(MODELS, "voices.bin"))
durs = []
for i, l in enumerate(lines):
    a, sr = k.create(l["text"], voice="bm_george", speed=1.12, lang="en-us")
    f = os.path.join(d, f"line{i}.wav")
    if l.get("speaker") == "G":
        sf.write(f + ".raw.wav", a, sr)
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", f + ".raw.wav", "-af",
                        f"asetrate={sr}*1.28,aresample={sr},atempo=0.88", f + ".g.wav"], check=True)
        a, _ = sf.read(f + ".g.wav"); os.remove(f + ".raw.wav"); os.remove(f + ".g.wav")
    a = np.concatenate([a, np.zeros(int(sr * 0.25), dtype=a.dtype)])
    sf.write(f, a, sr)
    durs.append(round(len(a) / sr, 3))
json.dump(durs, open(os.path.join(d, "durs.json"), "w"))
print(d, durs, round(sum(durs), 2))
