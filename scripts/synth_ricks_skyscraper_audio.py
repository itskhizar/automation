"""
Broadcast Audio, Quirky @RicksClips3000 Underscore & Synced Foley SFX Master:
"Why Skyscrapers Hide A 660-Ton Golden Ball" (30.30s, -14 LUFS, 48 kHz stereo)
Uses built-in wave + numpy + FFmpeg loudnorm (zero extra packages needed).
"""
import math
import os
import subprocess
import wave
import numpy as np

BASE = r"c:\research_automation\projects\faceless-studio\styles\ricks-clips\demo-skyscraper-golden-ball"
VO_WAV = os.path.join(BASE, "audio", "voiceover_master.wav")
OUT_WAV = os.path.join(BASE, "audio", "master_mix.wav")
OUT_MP3 = os.path.join(BASE, "audio", "master_mix.mp3")

SR = 48000
DUR = 30.30
N = int(SR * DUR)
rng = np.random.default_rng(2026)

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

def lowpass(x, alpha=0.14):
    out = np.empty_like(x)
    acc = 0.0
    for i in range(len(x)):
        acc += alpha * (x[i] - acc)
        out[i] = acc
    return out

def marimba(freq, dur=0.22):
    t = np.arange(int(SR * dur)) / SR
    env = np.exp(-t * 15.0) * (1.0 - np.exp(-t * 360.0))
    return (np.sin(2 * math.pi * freq * t) + 0.24 * np.sin(2 * math.pi * freq * 3.98 * t) * np.exp(-t * 42.0)) * env

def pluck(freq, dur=0.26, bright=0.32):
    t = np.arange(int(SR * dur)) / SR
    env = np.exp(-t * 12.5) * (1.0 - np.exp(-t * 280.0))
    return (
        np.sin(2 * math.pi * freq * t)
        + bright * np.sin(2 * math.pi * freq * 2.0 * t) * np.exp(-t * 20.0)
        + (bright * 0.4) * np.sin(2 * math.pi * freq * 3.0 * t) * np.exp(-t * 34.0)
    ) * env

def whoosh(dur=0.55, f0=160, f1=720):
    t = np.arange(int(SR * dur)) / SR
    env = np.sin(math.pi * t / dur) ** 1.35
    noise = lowpass(rng.normal(0, 1, len(t)), 0.14)
    phase = 2 * math.pi * np.cumsum(np.linspace(f0, f1, len(t))) / SR
    return (noise * 0.72 + 0.28 * np.sin(phase)) * env

# 1. Quirky Upbeat Storytelling Groove (120 BPM — drops tense during storm 7.5-19.2s, brightens on hero payoff!)
bed = np.zeros((N, 2), dtype=np.float64)
step = 0.25  # 120 BPM eighth notes
melody_bright = [
    329.63, 0, 392.00, 493.88, 523.25, 0, 493.88, 392.00,
    349.23, 0, 440.00, 523.25, 392.00, 0, 329.63, 293.66,
]
melody_tense = [
    220.00, 0, 261.63, 246.94, 220.00, 0, 196.00, 220.00,
]
bass_bright = [130.81, 130.81, 174.61, 196.00]
bass_tense = [110.00, 110.00, 98.00, 110.00]

t_cur = 0.08
idx = 0
while t_cur < DUR - 0.5:
    storm = 7.6 <= t_cur < 19.3
    mel = melody_tense if storm else melody_bright
    bas = bass_tense if storm else bass_bright
    f = mel[idx % len(mel)]
    if f > 0:
        g = 0.042 if storm else 0.056
        add_sig(bed, t_cur, marimba(f, 0.21), gain=g, pan=0.18 if idx % 2 == 0 else -0.18)
    if idx % 2 == 0:
        bf = bas[(idx // 4) % len(bas)]
        add_sig(bed, t_cur, pluck(bf, 0.28, bright=0.18 if storm else 0.30), gain=0.068, pan=-0.06)
    if idx % 2 == 1:
        sh = rng.normal(0, 1, int(SR * 0.04)) * np.exp(-np.linspace(0, 11, int(SR * 0.04)))
        add_sig(bed, t_cur, sh, gain=0.014 if storm else 0.018, pan=0.22)
    t_cur += step
    idx += 1

# 2. Synced Storytelling Foley & Cinematic SFX
sfx = np.zeros((N, 2), dtype=np.float64)

# 0.45s: Massive resonant golden steel sphere hum
t_g = np.arange(int(SR * 1.4)) / SR
gold_hum = (0.6 * np.sin(2 * math.pi * 220 * t_g) + 0.35 * np.sin(2 * math.pi * 440 * t_g) + 0.15 * np.sin(2 * math.pi * 660 * t_g)) * np.exp(-t_g * 2.1) * (1 - np.exp(-t_g * 40))
add_sig(sfx, 0.45, gold_hum, gain=0.18, pan=0.0)

# 3.60s: Playful comic scoff ("rival laughed")
for k, f in enumerate([587.33, 523.25, 440.00]):
    add_sig(sfx, 3.60 + k * 0.09, pluck(f, 0.15, 0.48), gain=0.20, pan=0.28)

# 7.60-19.20s: Rising typhoon gale wind + dramatic thunder clap at 10.10s
t_w = np.arange(int(SR * 11.4)) / SR
wind_env = np.minimum(1.0, t_w / 1.2) * np.minimum(1.0, (11.4 - t_w) / 0.8) * (0.65 + 0.35 * np.sin(2 * math.pi * 0.42 * t_w))
wind = lowpass(rng.normal(0, 1, len(t_w)), 0.045) * wind_env
add_sig(sfx, 7.60, wind, gain=0.26, pan=0.0)

t_th = np.arange(int(SR * 2.1)) / SR
thunder = lowpass(rng.normal(0, 1, len(t_th)), 0.03) * np.exp(-t_th * 1.65) * (1 - np.exp(-t_th * 90))
thunder += 0.45 * np.sin(2 * math.pi * np.cumsum(np.linspace(95, 34, len(t_th))) / SR) * np.exp(-t_th * 2.4)
add_sig(sfx, 10.05, thunder, gain=0.52, pan=0.0)

# 13.45s: Violent steel tower groan + office chaos / glass crack!
add_sig(sfx, 13.45, whoosh(0.90, 110, 290), gain=0.34, pan=-0.25)
t_cr = np.arange(int(SR * 0.38)) / SR
crack = rng.normal(0, 1, len(t_cr)) * np.exp(-t_cr * 22.0) + 0.4 * np.sin(2 * math.pi * 2400 * t_cr) * np.exp(-t_cr * 30.0)
add_sig(sfx, 15.60, crack, gain=0.34, pan=0.20)
add_sig(sfx, 17.50, crack, gain=0.24, pan=-0.20)

# 19.45s: Heroic smooth hydraulic pendulum counter-swing whoosh + bright stabilizing chord!
add_sig(sfx, 19.45, whoosh(0.85, 220, 680), gain=0.28, pan=0.0)
for k, f in enumerate([523.25, 659.25, 783.99, 1046.50]):
    t_ch = np.arange(int(SR * 0.75)) / SR
    ch = (np.sin(2 * math.pi * f * t_ch) + 0.25 * np.sin(2 * math.pi * f * 2 * t_ch)) * np.exp(-t_ch * 4.0)
    add_sig(sfx, 21.85 + k * 0.12, ch, gain=0.14, pan=-0.2 + k * 0.13)

# 26.85s: Crisp delicate porcelain coffee cup clink + triumphant bright C-major finale!
t_cl = np.arange(int(SR * 0.30)) / SR
clink = (np.sin(2 * math.pi * 2950 * t_cl) + 0.5 * np.sin(2 * math.pi * 4320 * t_cl)) * np.exp(-t_cl * 26.0)
add_sig(sfx, 26.85, clink, gain=0.18, pan=0.15)
for f in [261.63, 329.63, 392.00, 523.25]:
    add_sig(sfx, 29.40, marimba(f, 0.85), gain=0.12, pan=0.0)

# 3. Mix Neural Voiceover + Sidechain Duck Bed Cleanly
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
vo_pad[: min(N, len(vo))] = vo[: min(N, len(vo))]

env_win = int(SR * 0.08)
speech_env = np.convolve(np.abs(vo_pad), np.ones(env_win) / env_win, mode="same")
duck = np.clip(1.0 - speech_env * 2.1, 0.50, 1.0)

mix = np.zeros((N, 2), dtype=np.float64)
mix[:, 0] = vo_pad * 0.96 + bed[:, 0] * duck + sfx[:, 0] * 0.80
mix[:, 1] = vo_pad * 0.96 + bed[:, 1] * duck + sfx[:, 1] * 0.80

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
