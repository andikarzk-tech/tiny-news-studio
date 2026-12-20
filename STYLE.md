# Tiny News — show bible

**Premise:** an ant-sized reporter (yellow raincoat, PRESS badge, red mic) broadcasts LIVE from places too small for cameras. English, global audience, 30–40 s, 9:16.

## Hard rules (anti-slop)
1. Never repeat a location or core fact: check `episodes/log.json` before choosing.
2. Every episode gets NEW props drawn in code; reuse only the reporter, HUD and background engine.
3. One real, checkable fact per episode, with a source link in the description. No fact without a source.
4. Each episode ends with a cliffhanger that IS the next episode's location (story chain).
5. Rotate formats: live report, interview (organ/cell/object talks), weather forecast, viewer-question.
6. Self-check stills before final render; reject broken frames.
7. Max 1 post/day. A human (Andika) approves every weekly batch.

## Pipeline
voice: Kokoro-82M (Apache-2.0), voice `bm_george`, speed 1.12. Model from github releases thewh1teagle/kokoro-onnx model-files-v1.0.
render: engine/core.py (shared: reporter, HUD, captions, background, render+mux) + episodes/epNNN/scene.py (props, palette, banners, sfx) + lines.json. 1080x1920 @30fps, AAC. engine/render.py is the legacy single-file renderer used for ep001.
run: `python engine/voice.py episodes/epNNN && python engine/music.py episodes/epNNN && python engine/core.py episodes/epNNN sheet && python engine/core.py episodes/epNNN render`. Interview guest lines (speaker G) = bm_george pitch-shifted. Captions y=850, banner y=1490, bottom 340 px kept clear.
music/SFX: engine/music.py (synthesized, no copyright).
upload: push `episodes/epNNN/final.mp4` to this public repo -> vidIQ `vidiq_video_upload` with the raw.githubusercontent URL -> social draft YouTube + Instagram with publishAt 07:00 WIB.
