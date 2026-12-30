"""
Synthesize a 100% original, copyright-free dark phonk / 808 car-edit beat
locked to the exact millisecond light flash pulses of the reference video.
Zero samples, zero third-party audio -> 100% safe across TikTok, IG, FB, YT.
"""
import json
import os
import subprocess
import wave
import numpy as np

PROJ = r"c:\research_automation\projects\cars\vehicles\corolla-b1226"
SR = 48000
DUR = 23.167
N_SAMPLES = int(SR * DUR)

# Exact choreography timestamps extracted from reference_light_curves_clean.json (30fps)
BOOMS = [0.07, 2.37, 4.60, 6.83, 7.40, 7.93, 9.00, 11.33, 13.57, 15.83, 18.10, 20.37, 22.60]
BANG_R1 = [0.73, 2.97, 5.20, 9.70, 11.93, 14.20, 16.43, 18.60, 20.93]
BANG_L2 = [1.27, 3.57, 5.87, 10.30, 12.57, 14.83, 17.07, 19.33, 21.60]
BANG_R3 = [1.83, 4.07, 6.37, 10.83, 13.10, 15.33, 19.87, 22.03]
CLICKS = [8.50, 8.80]
STROBES = [17.50, 17.63, 17.73, 17.83, 17.95]

rng = np.random.default_rng(42)
mix_L = np.zeros(N_SAMPLES, dtype=np.float64)
mix_R = np.zeros(N_SAMPLES, dtype=np.float64)


def add_stereo(buf_l, buf_r, start_s, sig_l, sig_r=None):
    if sig_r is None:
        sig_r = sig_l
    i0 = int(start_s * SR)
    if i0 >= len(buf_l):
        return
    n = min(len(sig_l), len(buf_l) - i0)
    if n <= 0:
        return
    buf_l[i0 : i0 + n] += sig_l[:n]
    buf_r[i0 : i0 + n] += sig_r[:n]


def synth_808_boom(heavy=True):
    """Deep distorted 808 sub-bass drop with punchy transient click."""
    dur = 0.65 if heavy else 0.42
    t = np.arange(int(SR * dur)) / SR
    # Pitch envelope: 145Hz -> 44Hz rapid drop
    f0, f1 = (155.0, 42.0) if heavy else (130.0, 52.0)
    tau = 0.045
    freq = f1 + (f0 - f1) * np.exp(-t / tau)
    phase = 2.0 * np.pi * np.cumsum(freq) / SR
    sub = np.sin(phase)
    # Soft analog distortion harmonics
    sub = np.tanh(sub * (2.6 if heavy else 1.8))
    env = np.exp(-t / (0.28 if heavy else 0.16)) * np.minimum(t / 0.004, 1.0)
    # Punchy attack click
    click = np.sin(2 * np.pi * 1200 * t) * np.exp(-t / 0.006) * 0.35
    out = (sub * env + click) * (0.95 if heavy else 0.78)
    return out


def synth_phonk_bang(pitch_hz=540.0, pan=0.0):
    """Metallic dark-phonk cowbell + tight trap snare snap."""
    dur = 0.24
    t = np.arange(int(SR * dur)) / SR
    # Classic dual-detuned 808 cowbell ratio (1 : 1.48)
    s1 = np.sign(np.sin(2 * np.pi * pitch_hz * t))
    s2 = np.sign(np.sin(2 * np.pi * (pitch_hz * 1.48) * t))
    bell = np.tanh((s1 + 0.85 * s2) * 0.9) * np.exp(-t / 0.055)
    # Low-mid punch body
    body = np.sin(2 * np.pi * (185.0 * np.exp(-t / 0.04) + 95.0) * t) * np.exp(-t / 0.06)
    # Crisp snare noise snap
    noise = rng.standard_normal(len(t))
    # Simple 1-pole highpass
    hp = np.diff(noise, prepend=0.0)
    snap = hp * np.exp(-t / 0.035) * 0.35
    mono = np.tanh((0.55 * bell + 0.55 * body + snap) * 1.35) * 0.72
    # Stereo pan (-1 left, +1 right)
    gL = np.sqrt(0.5 * (1.0 - pan * 0.55))
    gR = np.sqrt(0.5 * (1.0 + pan * 0.55))
    return mono * gL, mono * gR


def synth_mech_click():
    """Crisp metallic gun-cock / switch click before main bass drop."""
    dur = 0.12
    t = np.arange(int(SR * dur)) / SR
    noise = rng.standard_normal(len(t))
    hp = np.diff(np.diff(noise, prepend=0.0), prepend=0.0)
    ping = np.sin(2 * np.pi * 2400 * t) * np.exp(-t / 0.015)
    click = np.tanh((hp * 0.35 + ping * 0.8) * np.exp(-t / 0.025) * 2.0) * 0.70
    return click


def synth_dark_bass_bed(start_s, end_s):
    """Dark minor-key phonk synth bass groove from drop (9.0s) to end."""
    dur = end_s - start_s
    t = np.arange(int(SR * dur)) / SR
    # 2.27s bar cycle matching the boom cadence (F# minor dark progression: F#1 -> D1 -> E1 -> C#1)
    bar_len = 2.27
    notes = [46.25, 36.71, 41.20, 34.65]  # F#1, D1, E1, C#1
    bar_idx = (t / bar_len).astype(int) % len(notes)
    freq = np.array([notes[i] for i in bar_idx])
    phase = 2.0 * np.pi * np.cumsum(freq) / SR
    # Rich saw-like dark bass via harmonics
    wave_l = (
        0.60 * np.sin(phase)
        + 0.30 * np.sin(2 * phase + 0.1)
        + 0.16 * np.sin(3 * phase)
        + 0.08 * np.sin(4 * phase)
    )
    wave_r = (
        0.60 * np.sin(phase + 0.04)
        + 0.30 * np.sin(2 * phase - 0.1)
        + 0.16 * np.sin(3 * phase + 0.08)
        + 0.08 * np.sin(4 * phase)
    )
    # Sidechain pump ducking every 0.567s so kicks breathe!
    beat_phase = (t % (bar_len / 4.0)) / (bar_len / 4.0)
    duck = 0.25 + 0.75 * np.minimum(beat_phase / 0.22, 1.0)
    env = np.minimum(t / 0.08, 1.0) * duck
    return np.tanh(wave_l * 1.4) * env * 0.30, np.tanh(wave_r * 1.4) * env * 0.30


# 1. Place all 808 BOOMS (heavier after 9.0s drop!)
for ts in BOOMS:
    heavy = ts >= 8.95 or ts < 6.0
    boom = synth_808_boom(heavy=heavy)
    add_stereo(mix_L, mix_R, ts, boom, boom)

# 2. Place BANG 1 (Right), BANG 2 (Left), BANG 3 (Right)
for ts in BANG_R1:
    l, r = synth_phonk_bang(pitch_hz=520.0, pan=0.45)
    add_stereo(mix_L, mix_R, ts, l, r)
for ts in BANG_L2:
    l, r = synth_phonk_bang(pitch_hz=585.0, pan=-0.45)
    add_stereo(mix_L, mix_R, ts, l, r)
for ts in BANG_R3:
    l, r = synth_phonk_bang(pitch_hz=495.0, pan=0.45)
    add_stereo(mix_L, mix_R, ts, l, r)

# 3. Pre-drop clicks (8.50s, 8.80s)
for ts in CLICKS:
    c = synth_mech_click()
    add_stereo(mix_L, mix_R, ts, c, c)

# 4. Strobe snare roll (17.50s - 17.95s)
for idx, ts in enumerate(STROBES):
    l, r = synth_phonk_bang(pitch_hz=560.0 + idx * 45.0, pan=-0.3 if idx % 2 else 0.3)
    add_stereo(mix_L, mix_R, ts, l * 0.85, r * 0.85)

# 5. Dark phonk bass bed after 9.0s drop + crisp driving hi-hat ticks
bed_l, bed_r = synth_dark_bass_bed(9.00, DUR)
add_stereo(mix_L, mix_R, 9.00, bed_l, bed_r)

# Subtle driving 8th-note hi-hats after 9.0s drop
t_hat = 9.00
step = 0
while t_hat < DUR - 0.2:
    ht = np.arange(int(SR * 0.045)) / SR
    hn = np.diff(rng.standard_normal(len(ht)), prepend=0.0)
    hat = hn * np.exp(-ht / 0.011) * (0.12 if step % 2 == 0 else 0.07)
    add_stereo(mix_L, mix_R, t_hat, hat, hat * 0.92)
    t_hat += 0.28375
    step += 1

# Soft master limiter + clean 0.25s tail fade-out
mix_L = np.tanh(mix_L * 1.15)
mix_R = np.tanh(mix_R * 1.15)
fade_n = int(SR * 0.25)
fade = np.linspace(1.0, 0.0, fade_n)
mix_L[-fade_n:] *= fade
mix_R[-fade_n:] *= fade

peak = max(np.max(np.abs(mix_L)), np.max(np.abs(mix_R)), 1e-6)
mix_L = (mix_L / peak * 0.92 * 32767).astype(np.int16)
mix_R = (mix_R / peak * 0.92 * 32767).astype(np.int16)

stereo = np.empty(N_SAMPLES * 2, dtype=np.int16)
stereo[0::2] = mix_L
stereo[1::2] = mix_R

wav_path = os.path.join(PROJ, "audio_original_copyright_free.wav")
m4a_path = os.path.join(PROJ, "audio_original_copyright_free.m4a")
with wave.open(wav_path, "wb") as wf:
    wf.setnchannels(2)
    wf.setsampwidth(2)
    wf.setframerate(SR)
    wf.writeframes(stereo.tobytes())

subprocess.run(
    [
        "ffmpeg", "-y", "-i", wav_path,
        "-af", "loudnorm=I=-14:TP=-1.5:LRA=11",
        "-c:a", "aac", "-b:a", "192k", "-ar", "48000",
        m4a_path, "-loglevel", "error",
    ],
    check=True,
)
print("ORIGINAL_COPYRIGHT_FREE_AUDIO_OK:", m4a_path)
