"""
Broadcast-Grade Audio Mix for Zack D. Films 3D Explainer Demo:
"Why Every Airplane Window Has A Tiny Hole" (30.00s, 48kHz stereo, -14 LUFS)
- Crisp neural voiceover (voiceover_master.wav)
- Curious plucked marimba/pizzicato underscore (shifts tense at 18.55s crack, resolves at 22.1s)
- Millisecond-accurate Foley SFX locked to exact narration & 3D animation cues
"""
import math
import os
import subprocess
import wave
import numpy as np

EP = r"c:\research_automation\projects\faceless-studio\styles\zack-d-films\demo-airplane-window-hole"
VO_WAV = os.path.join(EP, "audio", "voiceover_master.wav")
OUT_WAV = os.path.join(EP, "audio", "master_mix.wav")
OUT_MP3 = os.path.join(EP, "hf", "assets", "audio", "master_mix.mp3")

SR = 48000
DUR = 30.00
N = int(SR * DUR)
rng = np.random.default_rng(777)

# Load voiceover WAV
with wave.open(VO_WAV, "rb") as wf:
    vo_raw = np.frombuffer(wf.readframes(wf.getnframes()), dtype=np.int16).astype(np.float64) / 32768.0
    ch = wf.getnchannels()
    if ch == 2:
        vo_L = vo_raw[0::2]
        vo_R = vo_raw[1::2]
    else:
        vo_L = vo_R = vo_raw

mix_L = np.zeros(N, dtype=np.float64)
mix_R = np.zeros(N, dtype=np.float64)
bg_L = np.zeros(N, dtype=np.float64)
bg_R = np.zeros(N, dtype=np.float64)
sfx_L = np.zeros(N, dtype=np.float64)
sfx_R = np.zeros(N, dtype=np.float64)


def add_st(bL, bR, t0, sL, sR=None):
    if sR is None:
        sR = sL
    i0 = int(t0 * SR)
    if i0 < 0 or i0 >= len(bL):
        return
    n = min(len(sL), len(bL) - i0)
    if n <= 0:
        return
    bL[i0 : i0 + n] += sL[:n]
    bR[i0 : i0 + n] += sR[:n]


def pluck_note(freq, dur=0.32, amp=0.20):
    """Warm curious marimba/pizzicato pluck (Zack D. Films signature curiosity groove)."""
    t = np.arange(int(SR * dur)) / SR
    sig = (
        0.72 * np.sin(2 * np.pi * freq * t)
        + 0.22 * np.sin(2 * np.pi * 2.0 * freq * t) * np.exp(-t / 0.045)
        + 0.08 * np.sin(2 * np.pi * 3.98 * freq * t) * np.exp(-t / 0.018)
    )
    env = np.minimum(t / 0.004, 1.0) * np.exp(-t / 0.115)
    return sig * env * amp


def soft_bass(freq, dur=0.50, amp=0.22):
    t = np.arange(int(SR * dur)) / SR
    sig = np.sin(2 * np.pi * freq * t) + 0.25 * np.sin(2 * np.pi * 2 * freq * t)
    env = np.minimum(t / 0.015, 1.0) * np.exp(-t / 0.22)
    return np.tanh(sig * 1.2) * env * amp


def whoosh(dur=0.45, f_start=250, f_end=1400, amp=0.28):
    t = np.arange(int(SR * dur)) / SR
    noise = rng.standard_normal(len(t))
    # Envelope swell
    env = np.sin(np.pi * t / dur) ** 1.6
    # Simple resonant sweep via modulated sine + band-shaped noise
    f = f_start + (f_end - f_start) * (t / dur)
    ph = 2 * np.pi * np.cumsum(f) / SR
    tone = np.sin(ph) * 0.18
    # Smooth noise (2-tap lowpass)
    sm = np.convolve(noise, np.ones(18) / 18.0, mode="same")
    return (sm * 0.85 + tone) * env * amp


def ping(freq=1320.0, dur=0.35, amp=0.26):
    t = np.arange(int(SR * dur)) / SR
    sig = np.sin(2 * np.pi * freq * t) + 0.35 * np.sin(2 * np.pi * freq * 1.5 * t)
    env = np.minimum(t / 0.003, 1.0) * np.exp(-t / 0.095)
    return sig * env * amp


def glass_crack(dur=0.85, amp=0.85):
    """Dramatic 3D acrylic/glass fracture snap + resonant sub thud + high shard tinkle."""
    t = np.arange(int(SR * dur)) / SR
    # 1. Sharp broadband impulse snap + secondary cracks at 0.04s, 0.11s, 0.19s
    snap = np.zeros_like(t)
    for dt_s, g in [(0.0, 1.0), (0.042, 0.65), (0.105, 0.45), (0.18, 0.30)]:
        i0 = int(dt_s * SR)
        m = min(int(0.06 * SR), len(t) - i0)
        if m > 0:
            lt = np.arange(m) / SR
            n_burst = rng.standard_normal(m)
            hp = np.diff(n_burst, prepend=0.0)
            snap[i0 : i0 + m] += hp * np.exp(-lt / 0.011) * g
    # 2. Sub-bass pressure thud (120Hz -> 38Hz)
    f = 38.0 + 95.0 * np.exp(-t / 0.035)
    sub = np.tanh(np.sin(2 * np.pi * np.cumsum(f) / SR) * 2.2) * np.exp(-t / 0.18) * 0.72
    # 3. High crystalline shard chimes
    shards = np.zeros_like(t)
    for f_sh, d_sh in [(3420, 0.02), (4890, 0.06), (6120, 0.12), (4150, 0.21), (5580, 0.30)]:
        i0 = int(d_sh * SR)
        m = min(int(0.22 * SR), len(t) - i0)
        if m > 0:
            lt = np.arange(m) / SR
            shards[i0 : i0 + m] += np.sin(2 * np.pi * f_sh * lt) * np.exp(-lt / 0.045) * 0.14
    out = np.tanh((snap * 0.75 + sub + shards) * 1.15) * amp
    return out


def cabin_chime(amp=0.22):
    """Authentic subtle 2-tone airplane seatbelt/cabin ding (G5 -> E5)."""
    dur = 0.65
    t = np.arange(int(SR * dur)) / SR
    out = np.zeros_like(t)
    # Note 1: G5 (784 Hz)
    out += np.sin(2 * np.pi * 783.99 * t) * np.minimum(t / 0.005, 1.0) * np.exp(-t / 0.16) * 0.65
    # Note 2: E5 (659.25 Hz) at 0.22s
    i2 = int(0.22 * SR)
    t2 = np.arange(len(t) - i2) / SR
    out[i2:] += np.sin(2 * np.pi * 659.25 * t2) * np.minimum(t2 / 0.005, 1.0) * np.exp(-t2 / 0.22) * 0.75
    return out * amp


# 1. Curious rhythmic Zack D. Films marimba/pizzicato groove (120 BPM = 0.25s 8th notes)
# Calm C-minor/Eb-major curious science progression
chords = [
    [261.63, 311.13, 392.00, 466.16],  # Cm7
    [233.08, 293.66, 349.23, 466.16],  # Bb
    [207.65, 261.63, 311.13, 392.00],  # Abmaj7
    [196.00, 246.94, 293.66, 392.00],  # G
]
step_s = 0.25
n_steps = int(DUR / step_s)
for s in range(n_steps):
    ts = s * step_s
    if ts >= 29.2:
        break
    # Pause playful plucks during the tense danger crack (18.6s - 21.8s)
    if 18.55 <= ts <= 21.65:
        if s % 2 == 0:
            # Tense low heartbeat sub-pulse!
            hb = soft_bass(55.0, dur=0.35, amp=0.28)
            add_st(bg_L, bg_R, ts, hb, hb)
        continue
    bar = (s // 8) % len(chords)
    chord = chords[bar]
    pattern = [0, 2, 1, 3, 2, 0, 3, 1]
    freq = chord[pattern[s % 8]]
    # Subtle stereo panning alternating left/right
    pan = -0.25 if (s % 2 == 0) else 0.25
    p = pluck_note(freq, dur=0.28, amp=0.17 if ts < 26.2 else 0.19)
    add_st(bg_L, bg_R, ts, p * (1 - pan * 0.4), p * (1 + pan * 0.4))
    if s % 4 == 0:
        b = soft_bass(chord[0] * 0.5, dur=0.45, amp=0.18)
        add_st(bg_L, bg_R, ts, b, b)

# Warm resolving final chord at 28.5s
for f_c in [261.63, 329.63, 392.00, 523.25]:
    t_c = np.arange(int(SR * 1.4)) / SR
    ch_sig = np.sin(2 * np.pi * f_c * t_c) * np.minimum(t_c / 0.04, 1.0) * np.exp(-t_c / 0.65) * 0.09
    add_st(bg_L, bg_R, 28.45, ch_sig, ch_sig)

# 2. Exact Synced Foley SFX (locked to voiceover_words.json!)
# 0.18s: Cabin shade slide up + gentle airplane chime
add_st(sfx_L, sfx_R, 0.15, whoosh(0.55, 220, 780, amp=0.20))
add_st(sfx_L, sfx_R, 0.35, cabin_chime(amp=0.15))

# 3.30s: Discovery reticle ping on "spot a tiny hole"
add_st(sfx_L, sfx_R, 3.35, ping(1396.9, dur=0.35, amp=0.24))

# 4.35s & 6.85s: 3D cutaway rotate + triple-pane mechanical explode swoosh
add_st(sfx_L, sfx_R, 4.32, whoosh(0.42, 300, 1100, amp=0.24))
add_st(sfx_L, sfx_R, 6.95, whoosh(0.50, 260, 1500, amp=0.28))
add_st(sfx_L, sfx_R, 7.25, ping(987.8, dur=0.22, amp=0.16))
add_st(sfx_L, sfx_R, 7.45, ping(1174.7, dur=0.22, amp=0.16))
add_st(sfx_L, sfx_R, 7.65, ping(1318.5, dur=0.25, amp=0.18))

# 8.30s - 14.0s: High-altitude jet turbine ambience during 3D Earth globe shot
t_jet = np.arange(int(SR * 5.8)) / SR
jet_noise = np.convolve(rng.standard_normal(len(t_jet)), np.ones(40) / 40.0, mode="same")
jet_hum = 0.08 * np.sin(2 * np.pi * 112 * t_jet) + 0.05 * np.sin(2 * np.pi * 224 * t_jet)
jet_env = np.minimum(t_jet / 0.4, 1.0) * np.minimum((5.8 - t_jet) / 0.5, 1.0)
jet_sig = (jet_noise * 0.45 + jet_hum) * jet_env * 0.14
add_st(sfx_L, sfx_R, 8.25, jet_sig, jet_sig)
add_st(sfx_L, sfx_R, 8.25, whoosh(0.45, 400, 1600, amp=0.25))

# 14.20s - 18.2s: Pressurized airflow rush through breather hole
t_air = np.arange(int(SR * 3.8)) / SR
air_n = rng.standard_normal(len(t_air))
air_bp = np.convolve(np.diff(air_n, prepend=0.0), np.ones(10) / 10.0, mode="same")
air_env = np.minimum(t_air / 0.35, 1.0) * np.minimum((3.8 - t_air) / 0.35, 1.0)
add_st(sfx_L, sfx_R, 14.30, air_bp * air_env * 0.14)

# 19.65s: EXACT SYLLABLE OF "cracks" -> DRAMATIC GLASS CRACK + SUB IMPACT!
gc = glass_crack(dur=0.90, amp=0.82)
add_st(sfx_L, sfx_R, 19.62, gc, gc)

# 21.85s: Emerald shield backup lock chime on "becomes a lifesaving backup"
add_st(sfx_L, sfx_R, 21.85, ping(880.0, dur=0.35, amp=0.22))
add_st(sfx_L, sfx_R, 22.05, ping(1318.5, dur=0.45, amp=0.26))

# 23.85s: Mist/frost clearing breeze on "vents moisture"
add_st(sfx_L, sfx_R, 23.85, whoosh(0.85, 600, 1900, amp=0.20))

# 26.35s: Triple pane lock-back click + closing resonance
add_st(sfx_L, sfx_R, 26.35, whoosh(0.45, 1200, 350, amp=0.22))
add_st(sfx_L, sfx_R, 26.78, ping(659.25, dur=0.20, amp=0.16))

# 3. Mix: Voiceover upfront (1.0), gentle ducked underscore (0.28), crisp SFX (0.48)
vo_start = 0.0  # Starts cleanly at 0.10s inside voiceover_master.wav!
add_st(mix_L, mix_R, vo_start, vo_L * 1.00, vo_R * 1.00)
mix_L += bg_L * 0.28 + sfx_L * 0.46
mix_R += bg_R * 0.28 + sfx_R * 0.46

# Clean fade-out last 0.35s + soft limiter
fade_n = int(SR * 0.35)
fade = np.linspace(1.0, 0.0, fade_n)
mix_L[-fade_n:] *= fade
mix_R[-fade_n:] *= fade

mix_L = np.tanh(mix_L * 1.05)
mix_R = np.tanh(mix_R * 1.05)
peak = max(np.max(np.abs(mix_L)), np.max(np.abs(mix_R)), 1e-6)
mix_L = (mix_L / peak * 0.94 * 32767).astype(np.int16)
mix_R = (mix_R / peak * 0.94 * 32767).astype(np.int16)

stereo = np.empty(N * 2, dtype=np.int16)
stereo[0::2] = mix_L
stereo[1::2] = mix_R

with wave.open(OUT_WAV, "wb") as wf:
    wf.setnchannels(2)
    wf.setsampwidth(2)
    wf.setframerate(SR)
    wf.writeframes(stereo.tobytes())

os.makedirs(os.path.dirname(OUT_MP3), exist_ok=True)
subprocess.run(
    [
        "ffmpeg", "-y", "-i", OUT_WAV,
        "-af", "loudnorm=I=-14:TP=-1.5:LRA=11",
        "-c:a", "libmp3lame", "-b:a", "192k", "-ar", "48000",
        OUT_MP3, "-loglevel", "error",
    ],
    check=True,
)
print("MASTER_AUDIO_MIX_OK:", OUT_MP3)
