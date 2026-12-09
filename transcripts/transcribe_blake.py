
import sys, json
from faster_whisper import WhisperModel
model = WhisperModel("base", device="cpu")
segments, info = model.transcribe(video_path, beam_size=5)
full_parts = []
first_30_parts = []
for seg in segments:
    full_parts.append(f"[{seg.start:.2f}-{seg.end:.2f}] {seg.text}")
    if seg.start < 30:
        first_30_parts.append(f"[{seg.start:.2f}-{seg.end:.2f}] {seg.text}")
    else:
        break
full_text = "\n".join(full_parts)
first_30_text = "\n".join(first_30_parts)
output = {"full": full_text, "first_30": first_30_text}
print(json.dumps(output))
