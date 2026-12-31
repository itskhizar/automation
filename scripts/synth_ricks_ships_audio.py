"""
Broadcast Audio & Synced Foley SFX Master for @RicksClips3000 EP 01:
"Why Every Ship Bottom Is Painted Red" (30.60s, -14 LUFS, 48 kHz stereo)

Synced directly to voiceover_words.json timestamps:
  - 0.00-30.60s: Upbeat quirky acoustic-pizzicato & marimba storytelling groove (Rick's Clips energy!)
  - 0.35s: Wet paint roller brush swipe on steel hull
  - 3.85s: Playful comic brass/marimba scoff chime ("captain laughed")
  - 7.05s: Deep ocean wave splash + smooth underwater lowpass dive whoosh
  - 10.15s: Crusty barnacle crackle/click swarm + heavy drag bubbles ("crusty barnacles")
  - 14.65s: Crisp transition whoosh into crimson copper secret ("Meanwhile")
  - 19.25s: Shimmering harmonic copper-shield energy pulse + crisp bubble repel pops ("invisible underwater shield")
  - 23.85s: Heavy cargo container stack thud + water sink splash ("cargo loaded up")
  - 26.40s: Warm deep harbor ship horn swell ("warning captains")
  - 29.75s: Confident bright victory chord closer ("bottom is red")
"""
import math
import os
import subprocess
import wave
import numpy as np

BASE = r"c:\research_automation\projects\faceless-studio\styles\ricks-clips\ep01-why-ships-are-red"
VO_WAV = os.path.join(BASE, "audio", "voiceover_master.wav")
OUT_WAV = os.path.join(BASE, "audio", "master_mix.wav")
OUT_MP3 = os.path.join(BASE, "audio", "master_mix.mp3")

SR = 48000
DUR = 30.60
N = int(SR * DUR)
rng = np.random.default_rng(3000)

def add_sig(buf, start_s, sig, gain=1.0, pan=0.0):
    i0 = int(start_s * SR)
    i1 = min(N, i0 + len(sig))
    if i1 <= i0 or i0 < 0:
        return
    s = sig[: i1 - i0] * gain
    lg = math.cos((pan + 1) * math.pi / 4)
    rg = math.sin((pan + 1) * math.pi / 4)
    buf[i0:i1, 0] += s * lg
    buf[i0:i1, 1] += s * rg

def lowpass(x, alpha=0.15):
    out = np.empty_like(x)
    acc = 0.0
    for i in range(len(x)):
        acc += alpha * (x[i] - acc)
        out[i] = acc
    return out

def pluck(freq, dur=0.22, bright=0.35):
    t = np.arange(int(SR * dur)) / SR
    env = np.exp(-t * 14.0) * (1.0 - np.exp(-t * 280.0))
    sig = (
        np.sin(2 * math.pi * freq * t)
        + bright * np.sin(2 * math.pi * freq * 2.0 * t) * np.exp(-t * 22.0)
        + (bright * 0.45) * np.sin(2 * math.pi * freq * 3.0 * t) * np.exp(-t * 35.0)
    )
    return sig * env

def marimba(freq, dur=0.24):
    t = np.arange(int(SR * dur)) / SR
    env = np.exp(-t * 15.0) * (1.0 - np.exp(-t * 360.0))
    sig = np.sin(2 * math.pi * freq * t) + 0.25 * np.sin(2 * math.pi * freq * 3.98 * t) * np.exp(-t * 42.0)
    return sig * env

def whoosh(dur=0.45, f0=180, f1=920):
    t = np.arange(int(SR * dur)) / SR
    env = np.sin(math.pi * t / dur) ** 1.4
    noise = lowpass(rng.normal(0, 1, len(t)), 0.16)
    phase = 2 * math.pi * np.cumsum(np.linspace(f0, f1, len(t))) / SR
    return (noise * 0.72 + 0.28 * np.sin(phase)) * env

# 1. Playful Upbeat @RicksClips3000 Storytelling Underscore (118 BPM, D-major / maritime adventure vibe!)
bed = np.zeros((N, 2), dtype=np.float64)
bpm = 118.0
step = 60.0 / bpm / 2.0  # eighth note (~0.254s)
# Playful bounce pattern (D4, F#4, A4, B4, G4, E4, A3)
melody = [
    293.66, 0, 369.99, 440.00, 493.88, 0, 440.00, 369.99,
    392.00, 0, 493.88, 587.33, 440.00, 0, 329.63, 369.99,
]
bass_line = [146.83, 146.83, 196.00, 220.00]
t_cur = 0.08
idx = 0
while t_cur < DUR - 0.5:
    # Subtle underwater muffle during underwater barnacle scene (8.2-14.5s)
    underwater = 8.2 <= t_cur <= 14.5
    f = melody[idx % len(melody)]
    if f > 0:
        g = 0.058 if not underwater else 0.032
        add_sig(bed, t_cur, marimba(f, 0.22), gain=g, pan=0.18 if idx % 2 == 0 else -0.18)
    if idx % 2 == 0:
        bf = bass_line[(idx // 4) % len(bass_line)]
        add_sig(bed, t_cur, pluck(bf, 0.30, bright=0.15 if underwater else 0.28), gain=0.070, pan=-0.05)
    # Crisp light shaker / woodblock tick on offbeats
    if idx % 2 == 1 and not underwater:
        sh = rng.normal(0, 1, int(SR * 0.045)) * np.exp(-np.linspace(0, 10, int(SR * 0.045)))
        add_sig(bed, t_cur, sh, gain=0.016, pan=0.25)
    t_cur += step
    idx += 1

# 2. Synced Storytelling Foley & Comic SFX
sfx = np.zeros((N, 2), dtype=np.float64)

# 0.35s: Wet paint roller swoosh on steel hull
add_sig(sfx, 0.30, whoosh(0.55, 220, 620), gain=0.24, pan=-0.2)
add_sig(sfx, 1.35, whoosh(0.45, 280, 520), gain=0.18, pan=-0.1)

# 3.85s: Playful comic scoff/laugh bounce ("captain laughed")
for k, f in enumerate([523.25, 440.00, 392.00]):
    add_sig(sfx, 3.85 + k * 0.10, pluck(f, 0.16, 0.5), gain=0.20, pan=0.30)

# 8.28s: EXACT Captain splash into ocean + underwater dive (Scene 2 @ 1.48s = 6.80 + 1.48 = 8.28s!)
splash_t = np.arange(int(SR * 1.15)) / SR
splash = lowpass(rng.normal(0, 1, len(splash_t)), 0.22) * np.exp(-splash_t * 2.8) * (1 - np.exp(-splash_t * 35))
add_sig(sfx, 8.25, splash, gain=0.40, pan=0.0)
add_sig(sfx, 8.45, whoosh(0.65, 580, 110), gain=0.28, pan=0.0)

# 9.8-14.2s: Underwater barnacle swarming clicks + muffled bubbling drag
for k in range(18):
    bt = 9.85 + k * 0.22 + rng.uniform(-0.04, 0.04)
    freq = rng.uniform(260, 740)
    t_b = np.arange(int(SR * 0.09)) / SR
    bub = np.sin(2 * math.pi * (freq + 450 * t_b) * t_b) * np.exp(-t_b * 28.0)
    add_sig(sfx, bt, bub, gain=0.13, pan=rng.uniform(-0.5, 0.5))

# 14.60s: Crisp transition whoosh into crimson copper secret
add_sig(sfx, 14.55, whoosh(0.42, 240, 1150), gain=0.25, pan=0.0)

# 18.90-21.60s: Shimmering crimson copper shield chime + repelled barnacle pops
for k, f in enumerate([587.33, 739.99, 880.00, 1174.66]):
    t_c = np.arange(int(SR * 0.65)) / SR
    ch = (np.sin(2 * math.pi * f * t_c) + 0.3 * np.sin(2 * math.pi * f * 2 * t_c)) * np.exp(-t_c * 4.2)
    add_sig(sfx, 19.05 + k * 0.14, ch, gain=0.15, pan=-0.2 + k * 0.13)
for k in range(7):
    pt = 20.40 + k * 0.16
    t_p = np.arange(int(SR * 0.07)) / SR
    pop = np.sin(2 * math.pi * (420 + 1800 * t_p) * t_p) * np.exp(-t_p * 36.0)
    add_sig(sfx, pt, pop, gain=0.16, pan=rng.uniform(-0.4, 0.4))

# 23.70s: Heavy shipping container thud + splash settle ("cargo loaded up")
t_th = np.arange(int(SR * 0.45)) / SR
thud = np.sin(2 * math.pi * np.cumsum(np.linspace(125, 42, len(t_th))) / SR) * np.exp(-t_th * 9.5)
add_sig(sfx, 23.75, thud, gain=0.36, pan=0.0)
add_sig(sfx, 24.90, splash[: int(SR * 0.7)], gain=0.22, pan=0.0)

# 26.30s: Majestic warm harbor ship horn (low brass fifth — D2 + A2 + D3!)
t_h = np.arange(int(SR * 1.45)) / SR
h_env = np.sin(math.pi * np.minimum(1.0, t_h / 1.45)) ** 0.75 * np.exp(-t_h * 0.85)
horn = (
    0.55 * np.sin(2 * math.pi * 110.0 * t_h)
    + 0.35 * np.sin(2 * math.pi * 165.0 * t_h)
    + 0.25 * np.sin(2 * math.pi * 220.0 * t_h)
    + 0.12 * np.sin(2 * math.pi * 330.0 * t_h)
) * h_env
add_sig(sfx, 26.30, horn, gain=0.16, pan=0.0)

# 29.65s: Bright confident D-major finale chord ("is red.")
for f in [293.66, 369.99, 440.00, 587.33]:
    add_sig(sfx, 29.65, marimba(f, 0.85), gain=0.12, pan=0.0)

# 3. Load Neural Voiceover & Sidechain Duck Music Bed Cleanly (built-in wave module!)
with wave.open(VO_WAV, "rb") as wf:
    vo_sr = wf.getframerate()
    vo_ch = wf.getnchannels()
    raw = wf.readframes(wf.getnframes())
    vo = np.frombuffer(raw, dtype=np.int16).astype(np.float64) / 32768.0
    if vo_ch > 1:
        vo = vo.reshape(-1, vo_ch).mean(axis=1)
if vo_sr != SR:
    x_old = np.linspace(0, 1, len(vo))
    x_new = np.linspace(0, 1, int(len(vo) * SR / vo_sr))
    vo = np.interp(x_new, x_old, vo)

vo_pad = np.zeros(N, dtype=np.float64)
vo_len = min(N, len(vo))
vo_pad[:vo_len] = vo[:vo_len]

# Smooth speech envelope for subtle music ducking (voice always crystal clear!)
env_win = int(SR * 0.08)
abs_vo = np.abs(vo_pad)
kernel = np.ones(env_win) / env_win
speech_env = np.convolve(abs_vo, kernel, mode="same")
duck = np.clip(1.0 - speech_env * 2.2, 0.52, 1.0)

mix = np.zeros((N, 2), dtype=np.float64)
mix[:, 0] = vo_pad * 0.96 + bed[:, 0] * duck + sfx[:, 0] * 0.82
mix[:, 1] = vo_pad * 0.96 + bed[:, 1] * duck + sfx[:, 1] * 0.82

# Smooth fade-out tail (last 0.35s)
fade_n = int(SR * 0.35)
mix[-fade_n:, 0] *= np.linspace(1.0, 0.0, fade_n)
mix[-fade_n:, 1] *= np.linspace(1.0, 0.0, fade_n)

peak = np.max(np.abs(mix)) + 1e-9
if peak > 0.92:
    mix *= 0.92 / peak

tmp_raw = os.path.join(BASE, "audio", "_raw_mix.wav")
pcm = np.clip(mix * 32767.0, -32768, 32767).astype(np.int16)
with wave.open(tmp_raw, "wb") as wf:
    wf.setnchannels(2)
    wf.setsampwidth(2)
    wf.setframerate(SR)
    wf.writeframes(pcm.tobytes())

# Master to broadcast -14 LUFS true-peak -1.5 dB via FFmpeg loudnorm
subprocess.run([
    "ffmpeg", "-y", "-i", tmp_raw,
    "-af", "loudnorm=I=-14:TP=-1.5:LRA=9",
    "-ar", "48000", "-ac", "2", OUT_WAV, "-loglevel", "error"
], check=True)
subprocess.run([
    "ffmpeg", "-y", "-i", OUT_WAV,
    "-c:a", "libmp3lame", "-b:a", "192k", OUT_MP3, "-loglevel", "error"
], check=True)
os.remove(tmp_raw)
print("AUDIO_MASTER_OK:", OUT_MP3)
