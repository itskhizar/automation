"""
Broadcast 1080x1920 30fps Assembly + Exact Word-Synced @RicksClips3000 ASS Captions
for "Why Skyscrapers Hide A 660-Ton Golden Ball" (30.30s, -14 LUFS, 5-scene dynamic cut!)
"""
import json
import os
import subprocess

BASE = r"c:\research_automation\projects\faceless-studio\styles\ricks-clips\demo-skyscraper-golden-ball"
CLIPS = os.path.join(BASE, "clips")
WORDS_JSON = os.path.join(BASE, "audio", "voiceover_words.json")
AUDIO_WAV = os.path.join(BASE, "audio", "master_mix.wav")
ASS_PATH = os.path.join(BASE, "audio", "ricks_captions.ass")
OUT_MP4 = os.path.join(BASE, "Why_Skyscrapers_Hide_A_660_Ton_Golden_Ball_1080p.mp4")
WORK_DIR = os.path.join(BASE, "_work")
os.makedirs(WORK_DIR, exist_ok=True)

with open(WORDS_JSON, "r", encoding="utf-8") as f:
    words = json.load(f)["words"]

ACCENT_GOLD = {"660-ton", "gold", "golden", "ball", "40", "percent", "coffee", "reverse"}
ACCENT_RED = {"typhoon", "140", "violently", "flying", "cracking", "evacuated", "zero"}

def fmt_ass_time(sec):
    h = int(sec // 3600)
    m = int((sec % 3600) // 60)
    s = sec % 60
    return f"{h}:{m:02d}:{s:05.2f}"

chunks = []
i = 0
while i < len(words):
    w1 = words[i]
    w1c = w1["word"].strip(".,!?'\"").lower()
    solo = len(w1["word"]) >= 8 or w1c in ("ball", "laughed", "sway", "typhoon", "violently", "flying", "glass", "reverse", "percent", "evacuated", "coffee")
    if not solo and i + 1 < len(words):
        w2 = words[i + 1]
        if (w2["start_s"] - w1["end_s"]) < 0.22 and (len(w1["word"]) + len(w2["word"]) <= 13):
            chunks.append((w1["start_s"], w2["end_s"], [w1["word"], w2["word"]]))
            i += 2
            continue
    chunks.append((w1["start_s"], w1["end_s"], [w1["word"]]))
    i += 1

for idx in range(len(chunks) - 1):
    s, e, ws = chunks[idx]
    ns = chunks[idx + 1][0]
    if ns - e < 0.14:
        chunks[idx] = (s, ns - 0.01, ws)

ass_header = """[Script Info]
Title: Why Skyscrapers Hide A 660-Ton Golden Ball
ScriptType: v4.00+
PlayResX: 1080
PlayResY: 1920
ScaledBorderAndShadow: yes

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Ricks,Arial Black,76,&H00FFFFFF,&H00FFFFFF,&H000A0F1A,&H96000000,-1,0,0,0,100,100,0,0,1,6,3,2,70,70,415,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""

lines = [ass_header]
for s, e, ws in chunks:
    parts = []
    for tok in ws:
        cl = tok.strip(".,!?'\"").lower()
        if cl in ACCENT_GOLD:
            parts.append(r"{\c&H0026D0FF&}" + tok + r"{\c&H00FFFFFF&}")
        elif cl in ACCENT_RED:
            parts.append(r"{\c&H004242FF&}" + tok + r"{\c&H00FFFFFF&}")
        else:
            parts.append(tok)
    txt = r"{\fscx90\fscy90\t(0,70,\fscx100\fscy100)}" + " ".join(parts)
    lines.append(f"Dialogue: 0,{fmt_ass_time(s)},{fmt_ass_time(max(e, s + 0.15))},Ricks,,0,0,0,,{txt}\n")

with open(ASS_PATH, "w", encoding="utf-8") as f:
    f.writelines(lines)
print(f"CAPTIONS_ASS_OK: {ASS_PATH} ({len(chunks)} chunks)")

# 5 exact beat-synced clips totaling 30.30s (zero slow-mo, zero AI warm-up/tail artifacts!)
SCENE_SPECS = [
    ("scene01.mp4", 0.00, 7.50, 7.50),  # 0.00 - 7.50s
    ("scene02.mp4", 0.80, 5.50, 5.50),  # 7.50 - 13.00s (twins + zoom + lightning horror!)
    ("scene03.mp4", 0.15, 6.30, 6.30),  # 13.00 - 19.30s (desks flying + glass cracks!)
    ("scene04.mp4", 0.15, 5.95, 5.95),  # 19.30 - 25.25s (660-ton golden ball counter-swing!)
    ("scene05.mp4", 0.15, 5.05, 5.05),  # 25.25 - 30.30s (hero sips steady coffee + rival evacuated!)
]

COLOR_GRADE = (
    "scale=1080:1920:flags=lanczos,"
    "eq=contrast=1.05:brightness=0.01:saturation=1.07,"
    "colorbalance=rs=-0.01:gs=0.0:bs=0.02:rh=0.02:gh=0.01:bh=-0.01,"
    "unsharp=5:5:0.45:5:5:0.0"
)

norm_files = []
for idx, (fname, ts, td, tgt) in enumerate(SCENE_SPECS):
    src = os.path.join(CLIPS, fname)
    dst = os.path.join(WORK_DIR, f"norm_{idx+1:02d}.mp4")
    sf = tgt / td
    vf = f"trim=start={ts:.3f}:duration={td:.3f},setpts=({sf:.5f})*(PTS-STARTPTS),{COLOR_GRADE},fps=30,format=yuv420p"
    subprocess.run([
        "ffmpeg", "-y", "-i", src,
        "-vf", vf,
        "-an", "-c:v", "libx264", "-crf", "16", "-preset", "fast",
        "-t", f"{tgt:.3f}",
        dst, "-loglevel", "error"
    ], check=True)
    norm_files.append(dst)
    print(f"NORM_OK: {fname} -> {tgt:.2f}s")

concat_list = os.path.join(WORK_DIR, "concat.txt")
with open(concat_list, "w", encoding="utf-8") as f:
    for p in norm_files:
        f.write(f"file '{p.replace(chr(92), '/')}'\n")

ass_esc = ASS_PATH.replace("\\", "/").replace(":", "\\:")
subprocess.run([
    "ffmpeg", "-y",
    "-f", "concat", "-safe", "0", "-i", concat_list,
    "-i", AUDIO_WAV,
    "-map", "0:v:0", "-map", "1:a:0",
    "-vf", f"ass='{ass_esc}'",
    "-c:v", "libx264", "-profile:v", "high", "-level", "4.2",
    "-pix_fmt", "yuv420p", "-crf", "18", "-preset", "medium",
    "-c:a", "aac", "-b:a", "192k", "-ar", "48000",
    "-shortest", "-map_metadata", "-1", "-movflags", "+faststart",
    OUT_MP4, "-loglevel", "error"
], check=True)

print("FINAL_MP4_OK:", OUT_MP4)
