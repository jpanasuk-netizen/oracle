"""Assemble V3_UGC_TIER_A.mp4: 4 cards, 2s xfades, handheld zoompan, VO mixed."""
import subprocess
from pathlib import Path

OUT = Path(r"C:/Users/jpana/Documents/HermesVault/50-YouTube/machine-room/work/ugc")
FINAL = r"C:/Users/jpana/Documents/HermesVault/50-YouTube/machine-room/V3_UGC_TIER_A.mp4"
DUR = [3.5, 4.5, 5.5, 3.0]  # sum 16.5 - 3*0.5s xfades = 15s
FPS = 30

def zoompan(idx, d):
    frames = d * FPS
    return (f"[{idx}:v]scale=1080:1920,"
            f"zoompan=z='min(zoom+0.0008,1.12)':d={frames}:fps={FPS}:"
            f"x='iw/2-(iw/zoom/2)+sin(on/29)*3':y='ih/2-(ih/zoom/2)+cos(on/23)*3':"
            f"s=1080x1920[v{idx}]")

parts = [zoompan(i, DUR[i]) for i in range(4)]
graph = ";".join(parts)
graph += (
    ";[v0][v1]xfade=transition=fade:duration=0.5:offset=3[x1]"
    ";[x1][v2]xfade=transition=fade:duration=0.5:offset=7[x2]"
    ";[x2][v3]xfade=transition=fade:duration=0.5:offset=12[vout]"
    ";[4:a]adelay=400|400,apad,atrim=0:15,afade=t=out:st=13.5:d=1.5[aout]"
)

cmd = ["ffmpeg", "-y"]
for i, d in enumerate(DUR):
    cmd += ["-loop", "1", "-t", str(d), "-i", str(OUT / f"b{i+1}.png")]
cmd += ["-i", str(OUT / "vo.mp3"),
        "-filter_complex", graph,
        "-map", "[vout]", "-map", "[aout]",
        "-c:v", "libx264", "-preset", "medium", "-crf", "19", "-pix_fmt", "yuv420p",
        "-c:a", "aac", "-b:a", "128k", "-shortest", FINAL]
r = subprocess.run(cmd, capture_output=True, text=True)
print("exit:", r.returncode)
if r.returncode:
    print(r.stderr[-2000:])
else:
    p = subprocess.run(["ffprobe", "-v", "quiet", "-show_entries", "format=duration,size",
                        "-of", "csv=p=0", FINAL], capture_output=True, text=True)
    print("probe:", p.stdout.strip())
