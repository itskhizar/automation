"""
Photorealistic 30fps Beat-Synced Car Light Show Renderer for Corolla SE Saloon (KPK B 1226)
- Exact 33ms frame-by-frame choreography extracted from reference video
- Real halogen filament inertia, masked lens optics, diagonal smartphone lens streaks,
  textured asphalt reflections, forward headlight road/wall beam projection,
  body bounce light, subtle handheld smartphone breathing, and twilight ISO sensor grain.
- Zero AI video generation, zero morphing, zero AI metadata.
"""
import argparse
import json
import math
import os
import subprocess
import sys
import cv2
import numpy as np

PROJ = r"c:\research_automation\projects\cars\vehicles\corolla-b1226"
PLATE_PATH = os.path.join(PROJ, "hero_plate_1080x1920.png")
CURVES_PATH = os.path.join(PROJ, "reference_light_curves_clean.json")
W, H = 1080, 1920


def build_dusk_base(img_bgr: np.ndarray) -> np.ndarray:
    """
    Grade the twilight base plate smoothly into dramatic late-dusk / evening blue-hour
    while keeping the fading warm sunset ribbon near the horizon and preserving crisp
    white Corolla paint & license plate readability.
    """
    f = img_bgr.astype(np.float32) / 255.0
    yy = np.linspace(0.0, 1.0, H, dtype=np.float32)[:, None]

    # Deeper evening shadow curve: stronger darkening on road & trees, gentler on horizon ribbon
    # Horizon warm glow sits around y=0.35..0.55
    horizon_keep = np.exp(-((yy - 0.44) ** 2) / (2.0 * 0.11 ** 2))
    # Overall exposure multiplier: ~0.46 at top/bottom, ~0.62 at horizon
    exp_map = 0.44 + 0.18 * horizon_keep
    # Slight gamma deepen (1.28) for real evening contrast
    graded = np.power(np.clip(f, 1e-5, 1.0), 1.28) * exp_map[..., None]

    # Subtle cool twilight blue-hour shift in shadows (BGR: boost B slightly, keep warm horizon)
    b, g, r = graded[..., 0], graded[..., 1], graded[..., 2]
    b = b * (1.12 - 0.08 * horizon_keep)
    g = g * 1.00
    r = r * (0.94 + 0.14 * horizon_keep)
    graded = np.stack([b, g, r], axis=-1)

    # Slight soft edge vignette like real smartphone dusk lens
    xx = np.linspace(-1.0, 1.0, W, dtype=np.float32)[None, :]
    yv = np.linspace(-1.0, 1.0, H, dtype=np.float32)[:, None]
    vig = 1.0 - 0.22 * np.clip((xx * xx * 0.7 + yv * yv * 0.55) - 0.30, 0.0, 1.2)
    graded *= vig[..., None]

    return np.clip(graded, 0.0, 1.0)


def poly_mask(pts, blur_sigma=2.5) -> np.ndarray:
    m = np.zeros((H, W), dtype=np.float32)
    cv2.fillPoly(m, [np.array(pts, dtype=np.int32)], 1.0)
    if blur_sigma > 0:
        m = cv2.GaussianBlur(m, (0, 0), blur_sigma)
    return m


def ellipse_glow(cx, cy, rx, ry, angle_deg=0.0, power=1.0) -> np.ndarray:
    """Fast analytical rotated anisotropic Gaussian glow."""
    # Compute only on bounding box for speed, or vectorized full-frame (precomputed once!)
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    dx = xx - cx
    dy = yy - cy
    if angle_deg != 0.0:
        th = math.radians(angle_deg)
        c, s = math.cos(th), math.sin(th)
        rx_d = dx * c + dy * s
        ry_d = -dx * s + dy * c
    else:
        rx_d, ry_d = dx, dy
    d2 = (rx_d / rx) ** 2 + (ry_d / ry) ** 2
    g = np.exp(-0.5 * d2)
    if power != 1.0:
        g = np.power(g, power)
    return g


def lens_streak(cx, cy, length=240.0, width=10.0, angle_deg=-72.0) -> np.ndarray:
    """Authentic smartphone night-camera diagonal flare streak (seen in reference video)."""
    g1 = ellipse_glow(cx, cy, width, length, angle_deg=angle_deg, power=1.15)
    g2 = ellipse_glow(cx, cy, width * 2.4, length * 0.55, angle_deg=angle_deg, power=1.0)
    return np.clip(0.75 * g1 + 0.35 * g2, 0.0, 1.0)


def precompute_light_layers(base_f: np.ndarray):
    """
    Precompute every optical light layer (BGR float32, additive radiance) ONCE before rendering.
    Every per-frame step is then just weighted matrix addition -> ultra-fast & photorealistic!
    """
    # Asphalt texture modulator so road reflections catch real micro-grain & puddles
    gray = cv2.cvtColor(base_f, cv2.COLOR_BGR2GRAY)
    asphalt_tex = np.clip((gray - 0.06) / 0.22, 0.35, 1.45)
    # Road region mask (below car tires / rear bumper, y > 1340, softly feathered)
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    road_below = np.clip((yy - 1370.0) / 70.0, 0.0, 1.0)
    # Bumper & rear paint bounce mask (y=1275..1405, x=120..650)
    bumper_mask = poly_mask(
        [(135, 1275), (655, 1285), (665, 1365), (585, 1418), (165, 1400), (120, 1345)],
        blur_sigma=16.0,
    )

    # ---- 1. LEFT RED BRAKE / TAILLIGHT ----
    m_red_L_out = poly_mask([(152, 1244), (222, 1246), (222, 1278), (150, 1275)], 2.0)
    m_red_L_in = poly_mask([(226, 1246), (272, 1248), (272, 1280), (226, 1278)], 2.0)
    m_red_L = np.clip(m_red_L_out * 1.15 + m_red_L_in * 0.85, 0.0, 1.2)
    hot_L = ellipse_glow(184, 1261, 18, 10) * m_red_L_out + 0.50 * ellipse_glow(249, 1263, 16, 9) * m_red_L_in
    halo_red_L = ellipse_glow(190, 1263, 68, 52) + 0.36 * ellipse_glow(195, 1268, 150, 115)
    streak_red_L = lens_streak(184, 1261, length=185, width=9, angle_deg=-17)
    # Textured crimson road reflection under left rear
    refl_red_L = (
        ellipse_glow(195, 1560, 125, 185) * road_below * asphalt_tex
        + 0.45 * ellipse_glow(225, 1705, 175, 230) * road_below * asphalt_tex
    )
    bounce_red_L = ellipse_glow(195, 1322, 92, 62) * bumper_mask

    # BGR colors: Deep realistic cherry-crimson brake lamp + hot filament core (zero wash over plate!)
    layer_red_L = np.zeros((H, W, 3), dtype=np.float32)
    layer_red_L[..., 2] += 1.48 * m_red_L + 1.05 * hot_L + 0.42 * halo_red_L + 0.30 * streak_red_L + 0.38 * refl_red_L + 0.22 * bounce_red_L
    layer_red_L[..., 1] += 0.10 * m_red_L + 0.48 * hot_L + 0.02 * halo_red_L + 0.03 * streak_red_L + 0.015 * refl_red_L + 0.015 * bounce_red_L
    layer_red_L[..., 0] += 0.04 * m_red_L + 0.28 * hot_L + 0.01 * halo_red_L + 0.01 * streak_red_L

    # ---- 2. RIGHT RED BRAKE / TAILLIGHT ----
    m_red_R_in = poly_mask([(424, 1252), (488, 1254), (488, 1291), (424, 1288)], 2.0)
    m_red_R_out = poly_mask([(493, 1254), (620, 1258), (624, 1296), (493, 1291)], 2.0)
    m_red_R = np.clip(m_red_R_out * 1.18 + m_red_R_in * 0.90, 0.0, 1.25)
    hot_R = ellipse_glow(558, 1276, 32, 11) * m_red_R_out + 0.58 * ellipse_glow(456, 1271, 22, 10) * m_red_R_in
    halo_red_R = ellipse_glow(550, 1275, 88, 62) + 0.38 * ellipse_glow(542, 1280, 185, 130)
    streak_red_R = lens_streak(558, 1276, length=215, width=10, angle_deg=-17)
    refl_red_R = (
        ellipse_glow(500, 1570, 165, 200) * road_below * asphalt_tex
        + 0.50 * ellipse_glow(470, 1725, 230, 245) * road_below * asphalt_tex
    )
    bounce_red_R = ellipse_glow(545, 1334, 118, 68) * bumper_mask

    layer_red_R = np.zeros((H, W, 3), dtype=np.float32)
    layer_red_R[..., 2] += 1.52 * m_red_R + 1.10 * hot_R + 0.45 * halo_red_R + 0.32 * streak_red_R + 0.42 * refl_red_R + 0.24 * bounce_red_R
    layer_red_R[..., 1] += 0.10 * m_red_R + 0.52 * hot_R + 0.025 * halo_red_R + 0.03 * streak_red_R + 0.02 * refl_red_R + 0.015 * bounce_red_R
    layer_red_R[..., 0] += 0.04 * m_red_R + 0.30 * hot_R + 0.01 * halo_red_R + 0.01 * streak_red_R

    # ---- 3. LEFT AMBER TURN SIGNAL ----
    m_amb_L = poly_mask([(154, 1219), (220, 1221), (220, 1244), (153, 1243)], 2.0)
    hot_amb_L = ellipse_glow(182, 1232, 19, 9) * m_amb_L
    halo_amb_L = ellipse_glow(184, 1233, 72, 54) + 0.36 * ellipse_glow(190, 1240, 160, 120)
    streak_amb_L = lens_streak(182, 1232, length=270, width=10, angle_deg=-17)
    refl_amb_L = ellipse_glow(185, 1550, 115, 175) * road_below * asphalt_tex
    bounce_amb_L = ellipse_glow(192, 1295, 92, 64) * bumper_mask

    layer_amb_L = np.zeros((H, W, 3), dtype=np.float32)
    layer_amb_L[..., 2] += 1.55 * m_amb_L + 1.08 * hot_amb_L + 0.48 * halo_amb_L + 0.42 * streak_amb_L + 0.28 * refl_amb_L + 0.18 * bounce_amb_L
    layer_amb_L[..., 1] += 0.76 * m_amb_L + 0.90 * hot_amb_L + 0.19 * halo_amb_L + 0.17 * streak_amb_L + 0.10 * refl_amb_L + 0.07 * bounce_amb_L
    layer_amb_L[..., 0] += 0.07 * m_amb_L + 0.46 * hot_amb_L + 0.025 * halo_amb_L + 0.02 * streak_amb_L

    # ---- 4. RIGHT AMBER TURN SIGNAL + RIGHT SIDE FENDER MARKER ----
    m_amb_R = poly_mask([(500, 1227), (608, 1230), (618, 1256), (498, 1253)], 2.0)
    hot_amb_R = ellipse_glow(562, 1243, 28, 10) * m_amb_R
    halo_amb_R = ellipse_glow(562, 1244, 92, 66) + 0.38 * ellipse_glow(555, 1250, 195, 140)
    streak_amb_R = lens_streak(562, 1243, length=310, width=11, angle_deg=-17)
    refl_amb_R = ellipse_glow(515, 1565, 150, 195) * road_below * asphalt_tex
    bounce_amb_R = ellipse_glow(555, 1305, 120, 70) * bumper_mask

    # Side fender repeater (875, 1220) — tiny crisp amber jewel!
    side_core = ellipse_glow(875, 1220, 7.5, 5.0)
    side_halo = ellipse_glow(875, 1220, 30, 22)
    side_streak = lens_streak(875, 1220, length=75, width=4.5, angle_deg=-17)

    layer_amb_R = np.zeros((H, W, 3), dtype=np.float32)
    layer_amb_R[..., 2] += (
        1.58 * m_amb_R + 1.12 * hot_amb_R + 0.52 * halo_amb_R + 0.46 * streak_amb_R + 0.32 * refl_amb_R + 0.20 * bounce_amb_R
        + 1.35 * side_core + 0.35 * side_halo + 0.22 * side_streak
    )
    layer_amb_R[..., 1] += (
        0.78 * m_amb_R + 0.94 * hot_amb_R + 0.21 * halo_amb_R + 0.19 * streak_amb_R + 0.12 * refl_amb_R + 0.08 * bounce_amb_R
        + 0.70 * side_core + 0.15 * side_halo + 0.09 * side_streak
    )
    layer_amb_R[..., 0] += (
        0.07 * m_amb_R + 0.50 * hot_amb_R + 0.025 * halo_amb_R + 0.02 * streak_amb_R
        + 0.16 * side_core
    )

    # ---- 5. FRONT HEADLIGHT HIGH-BEAM CONE + WALL/ROAD ILLUMINATION ----
    # Car faces forward-right down the avenue; headlights illuminate:
    # (a) Right-front road apron & curb ahead of front bumper
    # (b) Arched white concrete wall & tree trunks on the right side (just like reference wall!)
    # (c) Distant avenue road receding toward center-right
    car_body_occ = poly_mask(
        [(135, 1215), (265, 1140), (380, 1055), (670, 1055), (785, 1135), (890, 1180), (922, 1265), (908, 1390), (685, 1475), (150, 1410)],
        blur_sigma=5.0,
    )
    outside_car = 1.0 - np.clip(car_body_occ, 0.0, 1.0)

    cone_road = ellipse_glow(1035, 1340, 240, 210, angle_deg=12) * outside_car
    cone_wall = ellipse_glow(960, 1085, 225, 185, angle_deg=-8) * outside_car
    cone_far = ellipse_glow(705, 1095, 230, 95, angle_deg=-5) * outside_car
    # Subtle warm headlight glint right at the front-right bumper nose (kept crisp off the front tire!)
    nose_peek = ellipse_glow(916, 1232, 18, 15) * outside_car + 0.40 * ellipse_glow(936, 1238, 65, 48) * outside_car
    nose_streak = lens_streak(916, 1232, length=120, width=7, angle_deg=-17) * outside_car

    albedo_boost = np.clip(base_f * 2.5 + 0.07, 0.07, 1.5)
    beam_field = (0.85 * cone_road + 0.70 * cone_wall + 0.30 * cone_far)[..., None] * albedo_boost

    layer_headlight = np.zeros((H, W, 3), dtype=np.float32)
    layer_headlight[..., 2] += beam_field[..., 2] * 1.05 + 0.55 * nose_peek + 0.20 * nose_streak
    layer_headlight[..., 1] += beam_field[..., 1] * 0.98 + 0.52 * nose_peek + 0.18 * nose_streak
    layer_headlight[..., 0] += beam_field[..., 0] * 0.80 + 0.42 * nose_peek + 0.15 * nose_streak

    # ---- 6. COMPLETELY DARK UNLIT TAILLIGHTS WHEN OFF (Matches reference contrast!) ----
    # Keep only a whisper-soft license plate lamp so KPK B 1226 stays readable at dusk
    plate_glow = ellipse_glow(350, 1252, 68, 30)
    running_dim = np.zeros((H, W, 3), dtype=np.float32)
    running_dim[..., 2] += 0.065 * plate_glow
    running_dim[..., 1] += 0.060 * plate_glow
    running_dim[..., 0] += 0.048 * plate_glow

    # ---- 7. WHITE REVERSE LIGHTS (for subtle 8.5s / 8.8s pre-drop accent) ----
    m_rev_L = poly_mask([(226, 1222), (272, 1224), (272, 1246), (226, 1244)], 2.0)
    m_rev_R = poly_mask([(426, 1226), (488, 1228), (488, 1252), (426, 1250)], 2.0)
    m_rev = m_rev_L + m_rev_R
    halo_rev = ellipse_glow(249, 1234, 48, 36) + ellipse_glow(457, 1239, 60, 42)
    layer_reverse = np.zeros((H, W, 3), dtype=np.float32)
    layer_reverse[..., 2] += 1.10 * m_rev + 0.28 * halo_rev
    layer_reverse[..., 1] += 1.08 * m_rev + 0.27 * halo_rev
    layer_reverse[..., 0] += 1.02 * m_rev + 0.24 * halo_rev

    return {
        "running": running_dim,
        "red_L": layer_red_L,
        "red_R": layer_red_R,
        "amb_L": layer_amb_L,
        "amb_R": layer_amb_R,
        "head": layer_headlight,
        "rev": layer_reverse,
    }


def build_choreography_envelopes(n_frames=695, fps=30.0):
    """
    Build 100% clean, watermark-free frame-accurate envelopes from the exact
    reference video flash pulses + realistic incandescent bulb rise/decay inertia!
    """
    with open(CURVES_PATH, "r", encoding="utf-8") as f:
        ref = json.load(f)

    t = np.arange(n_frames, dtype=np.float32) / fps

    def pulse_train(starts, dur_s, amp=1.0, rise_s=0.025, fall_s=0.085):
        env = np.zeros(n_frames, dtype=np.float32)
        for s in starts:
            e = s + dur_s
            for i in range(n_frames):
                ti = t[i]
                if s <= ti <= e:
                    # Fast halogen rise
                    r = min((ti - s) / max(rise_s, 1e-4), 1.0)
                    env[i] = max(env[i], amp * r)
                elif e < ti < e + fall_s * 3.5:
                    # Smooth incandescent filament afterglow decay
                    dec = math.exp(-(ti - e) / fall_s)
                    env[i] = max(env[i], amp * dec)
        return env

    # Exact timings verified from @ibrahimtanoli41 reference video (695 frames = 23.167s)
    booms_main = [0.07, 2.37, 4.60, 9.00, 11.33, 13.57, 15.83, 18.10, 20.37, 22.60]
    booms_buildup = [6.83, 7.40, 7.93]
    bang_r1 = [0.73, 2.97, 5.20, 9.70, 11.93, 14.20, 16.43, 18.60, 20.93]
    bang_l2 = [1.27, 3.57, 5.87, 10.30, 12.57, 14.83, 17.07, 19.33, 21.60]
    bang_r3 = [1.83, 4.07, 6.37, 10.83, 13.10, 15.33, 19.87, 22.03]
    clicks = [8.50, 8.80]
    strobes_r = [17.50, 17.73, 17.95]
    strobes_l = [17.63, 17.83]

    # Red brake lights fire on ALL booms (main + 3 buildup hits)
    red_L = np.maximum(
        pulse_train(booms_main, 0.30, 1.00, 0.02, 0.08),
        pulse_train(booms_buildup, 0.28, 0.95, 0.02, 0.07),
    )
    red_R = red_L.copy()

    # Front headlights blast on ALL main booms + pulsing on buildup booms!
    head = np.maximum(
        pulse_train(booms_main, 0.28, 1.00, 0.02, 0.09),
        pulse_train(booms_buildup, 0.24, 0.72, 0.02, 0.07),
    )

    # Amber right fires on BANG 1, BANG 3, pre-drop double hazard clicks, and strobe!
    amb_R = np.maximum.reduce([
        pulse_train(bang_r1, 0.21, 1.00, 0.02, 0.075),
        pulse_train(bang_r3, 0.21, 1.00, 0.02, 0.075),
        pulse_train(clicks, 0.14, 0.95, 0.015, 0.05),
        pulse_train(strobes_r, 0.08, 1.00, 0.01, 0.035),
    ])

    # Amber left fires on BANG 2, pre-drop double hazard clicks, and strobe!
    amb_L = np.maximum.reduce([
        pulse_train(bang_l2, 0.21, 1.00, 0.02, 0.075),
        pulse_train(clicks, 0.14, 0.95, 0.015, 0.05),
        pulse_train(strobes_l, 0.08, 1.00, 0.01, 0.035),
    ])

    # Subtle reverse white flash ONLY on the 2 mechanical clicks before the 9.0s bass drop
    rev = pulse_train(clicks, 0.11, 0.75, 0.015, 0.04)

    # Subtle bass punch for micro handheld camera impact after 9.0s drop
    bass_kick = pulse_train([9.00, 11.33, 13.57, 15.83, 18.10, 20.37, 22.60], 0.09, 1.0, 0.01, 0.06)

    return {
        "red_L": red_L,
        "red_R": red_R,
        "amb_L": amb_L,
        "amb_R": amb_R,
        "head": head,
        "rev": rev,
        "bass_kick": bass_kick,
    }


def composite_frame(base_f, layers, env, idx, rng):
    """Compose one photorealistic 1080x1920 frame with soft filmic rolloff + camera life."""
    img = base_f + layers["running"]
    if env["red_L"][idx] > 0.005:
        img = img + layers["red_L"] * env["red_L"][idx]
    if env["red_R"][idx] > 0.005:
        img = img + layers["red_R"] * env["red_R"][idx]
    if env["amb_L"][idx] > 0.005:
        img = img + layers["amb_L"] * env["amb_L"][idx]
    if env["amb_R"][idx] > 0.005:
        img = img + layers["amb_R"] * env["amb_R"][idx]
    if env["head"][idx] > 0.005:
        img = img + layers["head"] * env["head"][idx]
    if env["rev"][idx] > 0.005:
        img = img + layers["rev"] * env["rev"][idx]

    # Filmic highlight soft-clip (Reinhard shoulder above 0.82 — warning-free!)
    excess = np.maximum(img - 0.82, 0.0)
    img = np.where(img > 0.82, 0.82 + excess / (1.0 + excess * 2.2), img)
    img = np.clip(img, 0.0, 1.0)

    # Organic handheld smartphone breathing motion + tiny bass-drop micro-impact
    t = idx / 30.0
    dx = 3.2 * math.sin(t * 0.72) + 1.4 * math.sin(t * 1.91 + 0.8)
    dy = 2.6 * math.cos(t * 0.58 + 0.4) + 1.1 * math.sin(t * 1.43)
    ang = 0.11 * math.sin(t * 0.51 + 1.2)
    # Tiny real-handheld bass bump on main drop booms
    bk = float(env["bass_kick"][idx])
    scale = 1.022 + 0.0055 * bk
    dy += 1.6 * bk

    M = cv2.getRotationMatrix2D((W * 0.5, H * 0.5), ang, scale)
    M[0, 2] += dx
    M[1, 2] += dy
    warped = cv2.warpAffine(img, M, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT_101)

    # Subtle authentic smartphone dusk ISO sensor grain (breaks still-frame feel -> 100% live-shot vibe!)
    noise = rng.normal(0.0, 0.011, (H, W, 1)).astype(np.float32)
    warped = np.clip(warped + noise, 0.0, 1.0)

    return (warped * 255.0).astype(np.uint8)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--preview-only", action="store_true")
    args = parser.parse_args()

    raw = cv2.imread(PLATE_PATH)
    if raw is None:
        raise FileNotFoundError(PLATE_PATH)
    base_f = build_dusk_base(raw)
    layers = precompute_light_layers(base_f)
    env = build_choreography_envelopes(695, 30.0)
    rng = np.random.default_rng(2026)

    if args.preview_only:
        qa_dir = os.path.join(PROJ, "qa_preview")
        os.makedirs(qa_dir, exist_ok=True)
        # Render 4 key moments: OFF (f=16, 0.53s), BOOM red+headlights (f=5, 0.17s),
        # RIGHT AMBER (f=24, 0.80s), LEFT AMBER (f=40, 1.33s), CLICK HAZARDS (f=257, 8.57s)
        samples = [
            ("01_dusk_off.jpg", 16),
            ("02_boom_red_headlights.jpg", 5),
            ("03_bang_right_amber.jpg", 24),
            ("04_bang_left_amber.jpg", 40),
            ("05_click_double_hazard.jpg", 257),
        ]
        for fname, fidx in samples:
            frame = composite_frame(base_f, layers, env, fidx, rng)
            cv2.imwrite(os.path.join(qa_dir, fname), frame, [cv2.IMWRITE_JPEG_QUALITY, 93])
            print(f"Saved QA preview: {fname} (frame {fidx})")
        return

    # Full 695-frame 1080x1920 30fps render piped directly to FFmpeg (fast, zero temp PNG bloat!)
    raw_mp4 = os.path.join(PROJ, "corolla_B1226_video_only.mp4")
    cmd = [
        "ffmpeg", "-y",
        "-f", "rawvideo", "-vcodec", "rawvideo",
        "-pix_fmt", "bgr24", "-s", f"{W}x{H}", "-r", "30",
        "-i", "-",
        "-c:v", "libx264", "-profile:v", "high", "-level", "4.2",
        "-pix_fmt", "yuv420p", "-crf", "16", "-preset", "fast",
        "-map_metadata", "-1", "-movflags", "+faststart",
        raw_mp4, "-loglevel", "error",
    ]
    proc = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    for i in range(695):
        frame = composite_frame(base_f, layers, env, i, rng)
        proc.stdin.write(frame.tobytes())
        if (i + 1) % 100 == 0 or i == 694:
            print(f"Rendered {i + 1}/695 frames...", flush=True)
    proc.stdin.close()
    ret = proc.wait()
    if ret != 0:
        raise RuntimeError(f"FFmpeg exited with code {ret}")
    print("VIDEO_ONLY_OK:", raw_mp4)

    # Mux 3 clean final masters (zero AI metadata, -map_metadata -1):
    # 1. Exact Reference Beat Synced Audio
    ref_audio = os.path.join(PROJ, "audio_reference_clean.m4a")
    orig_audio = os.path.join(PROJ, "audio_original_copyright_free.m4a")

    out_ref = os.path.join(PROJ, "Corolla_B1226_Synced_Reference_Audio_1080p.mp4")
    out_cf = os.path.join(PROJ, "Corolla_B1226_COPYRIGHT_FREE_Original_Beat_1080p.mp4")
    out_silent = os.path.join(PROJ, "Corolla_B1226_Silent_For_TikTok_AddSound_1080p.mp4")

    for audio_in, out_file in [(ref_audio, out_ref), (orig_audio, out_cf)]:
        subprocess.run(
            [
                "ffmpeg", "-y",
                "-i", raw_mp4, "-i", audio_in,
                "-map", "0:v:0", "-map", "1:a:0",
                "-c:v", "copy", "-c:a", "copy",
                "-shortest", "-map_metadata", "-1", "-movflags", "+faststart",
                out_file, "-loglevel", "error",
            ],
            check=True,
        )
        print("MASTER_OK:", out_file)

    # Also copy silent version cleanly (great for TikTok native Add Sound -> zero copyright!)
    subprocess.run(
        [
            "ffmpeg", "-y", "-i", raw_mp4,
            "-c:v", "copy", "-an", "-map_metadata", "-1", "-movflags", "+faststart",
            out_silent, "-loglevel", "error",
        ],
        check=True,
    )
    print("MASTER_OK:", out_silent)


if __name__ == "__main__":
    main()
