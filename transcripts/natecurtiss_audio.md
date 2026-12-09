# how to make your youtube video's audio sound good

- Source: https://x.com/natecurtiss_yt/status/2096337168243278176 — 'how to make your youtube video's audio sound good'
- Speaker: Nate Curtiss (@natecurtiss_yt)
- Local video: `C:\Users\jpana\AppData\Local\Temp\nate_audio.mp4`
- Local audio: `C:\Users\jpana\AppData\Local\Temp\nate_audio.wav` (72.66s, pcm_s16le 16 kHz mono)
- ASR: faster-whisper `small`, device=`cpu`, compute_type=`int8`, language=`en` (prob=1.000), vad_filter=true, beam_size=5
- Transcribed: 2026-09-05
- Evidence rule: transcript body is ASR-only. No wording was invented or "cleaned." Demo-clip playback (the sample VO he is processing) is kept as heard and marked in LEARN, not rewritten.

## Transcript

[0.0s] Yo, quick one, if your audio ever sounds bad and you're making a YouTube video, you don't
[5.0s] need to be this like professional sound engineer.
[7.3s] The thing that I've always done in the last like seven years of my time making YouTube
[11.9s] videos is you import the audio into either Adobe Audition or there's a free tool called
[17.9s] Audacity.
[18.6s] You can also use this is audacityaudacityteam.org I've used this as well.
[23.0s] And I know I'm going to get hate from the audio engineers in the comments, but
[26.2s] you're going to first go to hard limiter and you're going to limit to negative three
[29.3s] decibels.
[30.2s] Notice how this makes the quiet parts louder and the louder parts like the same.
[34.5s] So then everything's kind of like a similar volume.
[36.9s] Then you're going to do normalize, which will make it like up to zero decibels today.
[41.5s] What happens if your information source is controlled?
[44.0s] Then your thoughts are being controlled.
[45.3s] I'm going to do we're going to limit it one more time as well.
[49.5s] Easy.
[50.2s] Boom.
[52.1s] Today, what happens if your information source is controlled?
[54.9s] Then your thoughts are being noticed now how it's all like consistent volume to real
[58.1s] just.
[58.6s] Think about a pyramid scheme.
[60.5s] Someone's at the top.
[61.5s] Most of it is luck.
[62.4s] Come on.
[62.7s] Got a video though.
[63.7s] Perfect.
[64.2s] Bang.
[64.8s] I probably did a couple extra steps there.
[66.4s] Again, I'm no audio engineer and I don't even need to be because this is like so free
[69.9s] and is the easiest way to just fix your audio.

## LEARN

Nate taught a three-move **peak-squash / raise / squash-again** pass on a VO file. He did not name EQ, denoise, de-esser, compressor ratio, attack, release, lookahead, or LUFS. He did not name an Input Boost / makeup-gain number. He said the hard limiter "makes the quiet parts louder and the louder parts like the same" — that is the audible result of Hard Limiter with makeup, not a brickwall clip that only chops peaks. He also said "I probably did a couple extra steps there" and did not name them. Do not invent those steps.

ASR collisions (do not treat as extra settings):

- `[18.6s] audacityaudacityteam.org` = spoken URL **audacityteam.org** (Audacity).
- `[36.9s] ...up to zero decibels today` = normalize-to-0 dB instruction, then the demo clip starts on **"Today,..."**. The word `today` is the start of the sample VO, not a "normalize today" setting.
- `[41.5s]–[45.1s]` and `[52.1s]–[62.1s]` are **playback of the demo clip** he is processing (plus Nate talking over the second play). Spoken demo lines as heard: "What happens if your information source is controlled? Then your thoughts are being controlled." / "Today, what happens if your information source is controlled?" / "Think about a pyramid scheme. Someone's at the top. Most of it is luck."
- `[54.9s] Then your thoughts are being noticed now how it's all like consistent volume` = demo line colliding with Nate's "notice now how it's all like consistent volume."

### Exact chain (as spoken)

**Tools named**

| Step | Tool | Paid? | What he used it for |
|---|---|---|---|
| Host DAW (his default) | **Adobe Audition** | Yes (Creative Cloud) | Import the YouTube VO. Same three effects as the free path. |
| Host DAW (free alt he names) | **Audacity** — audacityteam.org | No | "I've used this as well." Same hard-limiter → normalize → limit-again. |
| Effect 1 | **Hard limiter**, limit to **−3 dB** | — | First pass. Quiet parts come up; loud parts stay. "Similar volume." |
| Effect 2 | **Normalize**, to **0 dB** | — | Raise the whole file so peaks sit at 0 dB. |
| Effect 3 | **Limit one more time** | — | Second limiter pass after normalize. Ceiling not restated; same Hard Limiter still set to −3 dB is the only number he ever gave. |
| Unnamed extras | — | — | "I probably did a couple extra steps there." Not taught. Skip. |

**Steps, in order**

1. Import the audio. Adobe Audition **or** Audacity. He has done this for ~seven years. You do not need to be a sound engineer.
2. **Hard limiter → −3 dB.** Result he wants you to hear: quiet parts louder, loud parts the same, similar volume across the file.
3. **Normalize → 0 dB.**
4. Play the before (demo clip, quiet/uneven).
5. **Limit one more time.**
6. Play the after (same demo clip, "consistent volume").
7. Drop it back on the video. "Perfect. Bang."

**Hard rules he actually stated**

- Bad YouTube audio does not require a professional sound engineer.
- The chain is limiter then normalize then limiter, not the other way around.
- Named ceiling: **−3 dB** on the hard limiter. Named peak target: **0 dB** on normalize.
- The free path (Audacity) is enough. "This is like so free and is the easiest way to just fix your audio."
- Extra clicks he may have made on screen are not the lesson.

**Numbers he did not give** (do not fill in from other tutorials)

- Input Boost / makeup gain dB
- Limiter attack, release, hold, lookahead
- Normalize "remove DC offset" checkbox
- Second-pass limiter ceiling (only −3 dB was ever spoken)
- LUFS / true-peak / YouTube −14 integrated
- BGM ducking (that's a different Nate post, not this clip)

### How this plugs into The Machine Room

Machine Room VO is **edge-TTS**, not a mic. Long-form V1 uses `en-US-GuyNeural` at `rate="-4%"` (`work/make_v1_srt.py`). Shorts/UGC uses `en-US-JennyNeural` at `rate="+8%"` (`work/make_ugc_clip.py`). Assembly is ffmpeg (`work/assemble_ugc.py`): `adelay`, `apad`, `atrim`, `afade` on the VO, then `aac 128k`. V1 subtitle burn is `-c:a copy`. **There is no limiter and no normalize on the current path.** Nate's chain is the missing VO master, inserted **after** edge-TTS writes the mp3 and **before** mux/xfade.

TTS is already fairly flat (synthesizer, not a room mic). The chain still earns its keep on V1: per-paragraph `p00.mp3`…`p18.mp3` concatenated with a 0.35s gap can sit at slightly different peaks; one limiter→normalize→limiter pass on the concat makes the whole narration one volume. On UGC (single 15s line) it is optional; run it anyway so long-form and shorts share one master.

Adobe Audition is the paid tool. Do not add Creative Cloud. Audacity is the GUI he named; Machine Room does not click a GUI. The bash stand-in is ffmpeg.

**Nate step → our bash**

| Nate (spoken) | Paid tool | Machine Room bash |
|---|---|---|
| Import VO | Audition / Audacity | edge-TTS already wrote `vo.mp3` (or concat of `pXX.mp3`). No import GUI. |
| Hard limiter −3 dB (quiet up, loud stays) | Audition Hard Limiter / Audacity Limiter type Hard Limit | `alimiter` with `limit=0.7079` (−3 dB linear) and `level_in>1` as the unnamed makeup. He never gave the boost number; `level_in=6` (~+15.6 dB) is a starting point, listen, do not treat as his setting. |
| Normalize to 0 dB | Audition/Audacity Normalize | Two-pass peak: `volumedetect` then `volume=` so `max_volume` hits 0 dB. |
| Limit one more time | Same Hard Limiter | Second `alimiter=limit=0.7079`. |
| Drop on the video | Editor | Existing ffmpeg graph (`adelay` / `xfade` / `afade` / `aac`). Do not replace that graph. |

**Drop-in master (Nate's three named moves, $0, no Audition)**

Run this on the concat VO, not on the finished picture file (V1 burn copies audio).

```bash
# 0. edge-TTS is already done. Concat per-paragraph VO if V1:
#    ffmpeg -y -f concat -safe 0 -i concat.txt -c copy vo_raw.mp3

# 1. Hard limiter to -3 dB with input boost (quiet parts come up).
#    limit=0.7079 == -3 dB. level_in is OUR stand-in for the makeup
#    he described but did not number — start 6, audition by ear.
ffmpeg -y -i vo_raw.mp3 -af "alimiter=level_in=6:limit=0.7079:attack=5:release=50:level=0" vo_lim1.wav

# 2. Measure peak, then normalize to 0 dB (his normalize step).
ffmpeg -i vo_lim1.wav -af volumedetect -f null - 2> vo_peak.txt
# read max_volume (e.g. -3.1 dB) → gain = -(that number)
ffmpeg -y -i vo_lim1.wav -af "volume=3.1dB" vo_norm.wav

# 3. Limit one more time, same -3 dB ceiling (only ceiling he named).
ffmpeg -y -i vo_norm.wav -af "alimiter=level_in=1:limit=0.7079:attack=5:release=50:level=0" vo_nate.wav
```

One-filter form of the same named order (still not his unnamed extras):

```bash
ffmpeg -y -i vo_raw.mp3 -af "alimiter=level_in=6:limit=0.7079:attack=5:release=50:level=0,loudnorm=I=-16:TP=0.0:LRA=11,alimiter=level_in=1:limit=0.7079:attack=5:release=50:level=0" vo_nate.wav
```

`loudnorm` here is a one-pass stand-in for "raise toward 0 dB peak." It is **not** what he clicked (he clicked peak Normalize to 0 dB). Prefer the two-pass `volumedetect` + `volume=` if you want his normalize literally.

**Where it sits in the existing graphs**

- `assemble_ugc.py` today: `[4:a]adelay=400|400,apad,atrim=0:15,afade=t=out:st=13.5:d=1.5[aout]` then `-c:a aac -b:a 128k`. Pre-master `vo.mp3` → `vo_nate.wav`, then keep that adelay/afade graph on `[4:a]`. Do not put `alimiter` after `afade` or the fade-out gets pumped.
- V1 subtitle burn today: `-c:a copy`. Master the concat VO **before** the picture mux; leave the burn as copy.
- edge-TTS flags stay as they are (`GuyNeural -4%` / `JennyNeural +8%`). Nate is post on the file, not a TTS setting.

**YouTube-safe add-on (ours, not Nate's)**

He masters to 0 dB peak. YouTube integrated target is about **−14 LUFS**, true peak **≤ −1.0 dBTP**. A 0 dB-peak VO will get turned down on the platform. After Nate's chain, **and after** BGM is mixed under the VO, run:

```bash
ffmpeg -y -i mix.wav -af "loudnorm=I=-14:TP=-1.5:LRA=7" vo_yt.wav
```

Do this on the **mix**, not on the dry VO, or the BGM will sit too hot relative to speech. He did not teach BGM levels in this clip.

**What stays off this pipeline**

- Adobe Audition / Creative Cloud. Named, paid, replaced by ffmpeg.
- Audacity as a required click-path. Named as the free GUI; automation is ffmpeg.
- Invented EQ / denoise / compressor presets. He did not teach them here. edge-TTS has no room noise to denoise.
- Replacing the narrator. This clip is how to level a VO, not how to pick a voice. Keep Guy/Jenny.
- Applying the chain to Pexels/BGM as if it were speech. Nate's demo is a talking-head VO file.

**Practical insert**

1. Keep edge-TTS as the source (Guy long-form, Jenny shorts).
2. Concat paragraph mp3s (V1) or use the single shorts mp3.
3. Run the three ffmpeg moves above → `vo_nate.wav`.
4. Feed `vo_nate.wav` into the existing assemble graph (delay/xfade/afade/aac).
5. After picture+BGM mux, `loudnorm=I=-14:TP=-1.5:LRA=7` for upload. That last line is house, not Nate.
