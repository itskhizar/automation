import * as THREE from "three";
import { RoomEnvironment } from "./vendor/RoomEnvironment.js";
import { RoundedBoxGeometry } from "./vendor/RoundedBoxGeometry.js";

function mulberry32(seed) {
  let a = seed >>> 0;
  return function () {
    a |= 0;
    a = (a + 0x6d2b79f5) | 0;
    let t = Math.imul(a ^ (a >>> 15), 1 | a);
    t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t;
    return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
  };
}

const clamp01 = (v) => Math.max(0, Math.min(1, v));
const lerp = (a, b, t) => a + (b - a) * t;
const smoothstep = (e0, e1, x) => {
  const t = clamp01((x - e0) / Math.max(e1 - e0, 1e-6));
  return t * t * (3 - 2 * t);
};
const easeOutCubic = (x) => 1 - Math.pow(1 - clamp01(x), 3);
const easeInOutCubic = (x) => {
  const t = clamp01(x);
  return t < 0.5 ? 4 * t * t * t : 1 - Math.pow(-2 * t + 2, 3) / 2;
};

// -------------------- PROCEDURAL PBR CANVAS TEXTURES --------------------
function makeBrushedMetalTexture() {
  const c = document.createElement("canvas");
  c.width = 512;
  c.height = 512;
  const g = c.getContext("2d");
  const rng = mulberry32(101);
  g.fillStyle = "#b8c3d0";
  g.fillRect(0, 0, 512, 512);
  for (let y = 0; y < 512; y++) {
    const lum = 172 + Math.floor((rng() - 0.5) * 30);
    g.fillStyle = `rgb(${lum},${lum + 4},${lum + 10})`;
    g.fillRect(0, y, 512, 1);
  }
  const tex = new THREE.CanvasTexture(c);
  tex.colorSpace = THREE.SRGBColorSpace;
  tex.wrapS = tex.wrapT = THREE.RepeatWrapping;
  return tex;
}

function makeCabinWallTexture() {
  const c = document.createElement("canvas");
  c.width = 512;
  c.height = 512;
  const g = c.getContext("2d");
  const rng = mulberry32(202);
  // Warm realistic aircraft interior cream-gray (prevents washed-out white blowouts!)
  const grad = g.createLinearGradient(0, 0, 0, 512);
  grad.addColorStop(0.0, "#dfe5ec");
  grad.addColorStop(0.5, "#d2dae3");
  grad.addColorStop(1.0, "#c3ccd8");
  g.fillStyle = grad;
  g.fillRect(0, 0, 512, 512);
  for (let i = 0; i < 6500; i++) {
    const x = rng() * 512;
    const y = rng() * 512;
    const v = 195 + Math.floor(rng() * 24);
    g.fillStyle = `rgba(${v},${v + 2},${v + 5},0.35)`;
    g.fillRect(x, y, 2, 2);
  }
  // Crisp cabin panel seams
  g.strokeStyle = "rgba(110,122,138,0.52)";
  g.lineWidth = 4;
  g.beginPath();
  g.moveTo(64, 0);
  g.lineTo(64, 512);
  g.moveTo(448, 0);
  g.lineTo(448, 512);
  g.stroke();
  const tex = new THREE.CanvasTexture(c);
  tex.colorSpace = THREE.SRGBColorSpace;
  return tex;
}

function makeSkyCloudTexture() {
  const c = document.createElement("canvas");
  c.width = 1024;
  c.height = 1024;
  const g = c.getContext("2d");
  const rng = mulberry32(303);
  const grad = g.createLinearGradient(0, 0, 0, 1024);
  grad.addColorStop(0.0, "#0b4ca8");
  grad.addColorStop(0.38, "#1e7ce0");
  grad.addColorStop(0.70, "#68bcf9");
  grad.addColorStop(0.92, "#cbeaff");
  grad.addColorStop(1.0, "#f5faff");
  g.fillStyle = grad;
  g.fillRect(0, 0, 1024, 1024);

  // Sunlit bright golden sun halo high-right
  const sun = g.createRadialGradient(780, 210, 10, 780, 210, 240);
  sun.addColorStop(0, "rgba(255,252,235,0.95)");
  sun.addColorStop(0.3, "rgba(255,244,205,0.45)");
  sun.addColorStop(1, "rgba(255,244,205,0)");
  g.fillStyle = sun;
  g.beginPath();
  g.arc(780, 210, 240, 0, Math.PI * 2);
  g.fill();

  // Fluffy layered high-altitude cumulus clouds
  for (let i = 0; i < 85; i++) {
    const cx = rng() * 1024;
    const cy = 530 + rng() * 440;
    const rx = 85 + rng() * 185;
    const ry = 32 + rng() * 58;
    const rg = g.createRadialGradient(cx, cy - ry * 0.3, 8, cx, cy, rx);
    rg.addColorStop(0, "rgba(255,255,255,0.98)");
    rg.addColorStop(0.5, "rgba(235,245,255,0.72)");
    rg.addColorStop(1, "rgba(180,220,255,0)");
    g.fillStyle = rg;
    g.save();
    g.translate(cx, cy);
    g.scale(1, ry / rx);
    g.beginPath();
    g.arc(0, 0, rx, 0, Math.PI * 2);
    g.fill();
    g.restore();
  }
  const tex = new THREE.CanvasTexture(c);
  tex.colorSpace = THREE.SRGBColorSpace;
  return tex;
}

function makeEarthTextures() {
  const c = document.createElement("canvas");
  c.width = 1024;
  c.height = 512;
  const g = c.getContext("2d");
  const rng = mulberry32(404);

  const ocean = g.createLinearGradient(0, 0, 0, 512);
  ocean.addColorStop(0.0, "#0b2e5e");
  ocean.addColorStop(0.25, "#0a3f7d");
  ocean.addColorStop(0.5, "#0d4f96");
  ocean.addColorStop(0.75, "#0a3f7d");
  ocean.addColorStop(1.0, "#0b2e5e");
  g.fillStyle = ocean;
  g.fillRect(0, 0, 1024, 512);

  for (let i = 0; i < 65; i++) {
    const x = rng() * 1024;
    const y = rng() * 512;
    const r = 30 + rng() * 95;
    const rg = g.createRadialGradient(x, y, 4, x, y, r);
    rg.addColorStop(0, "rgba(32,140,210,0.28)");
    rg.addColorStop(1, "rgba(12,70,130,0)");
    g.fillStyle = rg;
    g.beginPath();
    g.arc(x, y, r, 0, Math.PI * 2);
    g.fill();
  }

  // Crisp realistic satellite continents (North America prominent in camera view!)
  const continents = [
    [[115, 92], [235, 76], [335, 118], [308, 195], [262, 245], [208, 232], [156, 185], [108, 145]],
    [[350, 52], [422, 46], [434, 96], [378, 118], [344, 90]],
    [[268, 272], [335, 285], [362, 352], [326, 432], [285, 446], [266, 360], [248, 315]],
    [[472, 92], [568, 84], [602, 138], [546, 168], [478, 156], [460, 126]],
    [[474, 178], [572, 176], [630, 242], [596, 348], [542, 398], [504, 342], [490, 265], [456, 224]],
    [[596, 86], [772, 80], [882, 122], [902, 200], [812, 245], [724, 258], [648, 214], [588, 154]],
    [[796, 322], [892, 316], [904, 380], [835, 402], [785, 366]],
  ];

  for (const poly of continents) {
    g.save();
    g.shadowColor = "rgba(56,189,248,0.65)";
    g.shadowBlur = 14;
    const lg = g.createLinearGradient(0, 65, 0, 420);
    lg.addColorStop(0.0, "#8eb88a");
    lg.addColorStop(0.28, "#3e7d40");
    lg.addColorStop(0.54, "#c5a76a");
    lg.addColorStop(0.78, "#457a42");
    lg.addColorStop(1.0, "#dce8f0");
    g.fillStyle = lg;
    g.beginPath();
    poly.forEach(([x, y], idx) => (idx === 0 ? g.moveTo(x, y) : g.lineTo(x, y)));
    g.closePath();
    g.fill();
    g.restore();

    g.save();
    g.beginPath();
    poly.forEach(([x, y], idx) => (idx === 0 ? g.moveTo(x, y) : g.lineTo(x, y)));
    g.closePath();
    g.clip();
    for (let i = 0; i < 160; i++) {
      const px = rng() * 1024;
      const py = rng() * 512;
      const pr = 5 + rng() * 22;
      g.fillStyle = rng() > 0.45 ? "rgba(28,74,34,0.42)" : "rgba(210,180,115,0.42)";
      g.beginPath();
      g.arc(px, py, pr, 0, Math.PI * 2);
      g.fill();
    }
    g.restore();
  }

  const iceTop = g.createLinearGradient(0, 0, 0, 52);
  iceTop.addColorStop(0, "rgba(244,250,255,0.95)");
  iceTop.addColorStop(1, "rgba(244,250,255,0)");
  g.fillStyle = iceTop;
  g.fillRect(0, 0, 1024, 52);

  const earthTex = new THREE.CanvasTexture(c);
  earthTex.colorSpace = THREE.SRGBColorSpace;

  const cc = document.createElement("canvas");
  cc.width = 1024;
  cc.height = 512;
  const cg = cc.getContext("2d");
  cg.clearRect(0, 0, 1024, 512);
  for (let i = 0; i < 170; i++) {
    const x = rng() * 1024;
    const y = 38 + rng() * 436;
    const rx = 20 + rng() * 78;
    const ry = 7 + rng() * 20;
    const rg = cg.createRadialGradient(x, y, 2, x, y, rx);
    rg.addColorStop(0, "rgba(255,255,255,0.68)");
    rg.addColorStop(0.55, "rgba(245,250,255,0.28)");
    rg.addColorStop(1, "rgba(255,255,255,0)");
    cg.fillStyle = rg;
    cg.save();
    cg.translate(x, y);
    cg.rotate((rng() - 0.5) * 0.45);
    cg.scale(1, ry / rx);
    cg.beginPath();
    cg.arc(0, 0, rx, 0, Math.PI * 2);
    cg.fill();
    cg.restore();
  }
  const cloudTex = new THREE.CanvasTexture(cc);
  cloudTex.colorSpace = THREE.SRGBColorSpace;
  return { earthTex, cloudTex };
}

function makeSpiderwebCrackTexture() {
  const c = document.createElement("canvas");
  c.width = 512;
  c.height = 512;
  const g = c.getContext("2d");
  const rng = mulberry32(505);
  g.clearRect(0, 0, 512, 512);

  const cx = 256;
  const cy = 232;

  const core = g.createRadialGradient(cx, cy, 4, cx, cy, 92);
  core.addColorStop(0, "rgba(255,255,255,1.0)");
  core.addColorStop(0.28, "rgba(255,95,70,0.88)");
  core.addColorStop(0.65, "rgba(239,68,68,0.35)");
  core.addColorStop(1, "rgba(239,68,68,0)");
  g.fillStyle = core;
  g.beginPath();
  g.arc(cx, cy, 92, 0, Math.PI * 2);
  g.fill();

  const rays = 20;
  const rayPts = [];
  for (let i = 0; i < rays; i++) {
    const baseAngle = (i / rays) * Math.PI * 2 + (rng() - 0.5) * 0.14;
    const pts = [[cx, cy]];
    let r = 0;
    let a = baseAngle;
    const maxR = 175 + rng() * 115;
    while (r < maxR) {
      r += 16 + rng() * 22;
      a += (rng() - 0.5) * 0.18;
      pts.push([cx + Math.cos(a) * r, cy + Math.sin(a) * r]);
    }
    rayPts.push(pts);
    for (const [lw, col] of [
      [10, "rgba(220,38,38,0.68)"],
      [4.5, "rgba(255,220,210,0.98)"],
      [2.0, "rgba(255,255,255,1.0)"],
    ]) {
      g.strokeStyle = col;
      g.lineWidth = lw;
      g.lineCap = "round";
      g.beginPath();
      pts.forEach(([px, py], k) => (k === 0 ? g.moveTo(px, py) : g.lineTo(px, py)));
      g.stroke();
    }
  }

  for (let ring = 1; ring <= 4; ring++) {
    g.strokeStyle = ring <= 2 ? "rgba(255,255,255,0.96)" : "rgba(255,180,170,0.82)";
    g.lineWidth = ring <= 2 ? 3.2 : 2.0;
    g.beginPath();
    for (let i = 0; i <= rays; i++) {
      const pts = rayPts[i % rays];
      const p = pts[Math.min(ring, pts.length - 1)];
      if (i === 0) g.moveTo(p[0], p[1]);
      else g.lineTo(p[0], p[1]);
    }
    g.stroke();
  }

  const tex = new THREE.CanvasTexture(c);
  tex.colorSpace = THREE.SRGBColorSpace;
  return tex;
}

function makeFrostTexture() {
  const c = document.createElement("canvas");
  c.width = 512;
  c.height = 512;
  const g = c.getContext("2d");
  const rng = mulberry32(606);
  g.clearRect(0, 0, 512, 512);

  for (let i = 0; i < 75; i++) {
    const x = rng() * 512;
    const y = rng() * 512;
    const r = 45 + rng() * 88;
    const rg = g.createRadialGradient(x, y, 4, x, y, r);
    rg.addColorStop(0, "rgba(225,244,255,0.68)");
    rg.addColorStop(1, "rgba(195,232,255,0)");
    g.fillStyle = rg;
    g.beginPath();
    g.arc(x, y, r, 0, Math.PI * 2);
    g.fill();
  }
  g.strokeStyle = "rgba(255,255,255,0.92)";
  for (let i = 0; i < 110; i++) {
    const x = rng() * 512;
    const y = rng() * 512;
    const ang = rng() * Math.PI * 2;
    const len = 18 + rng() * 48;
    g.lineWidth = 1.4 + rng() * 1.6;
    g.beginPath();
    g.moveTo(x, y);
    const ex = x + Math.cos(ang) * len;
    const ey = y + Math.sin(ang) * len;
    g.lineTo(ex, ey);
    for (let b = 0.35; b <= 0.85; b += 0.25) {
      const bx = lerp(x, ex, b);
      const by = lerp(y, ey, b);
      const bl = len * 0.34;
      g.moveTo(bx, by);
      g.lineTo(bx + Math.cos(ang + 0.65) * bl, by + Math.sin(ang + 0.65) * bl);
      g.moveTo(bx, by);
      g.lineTo(bx + Math.cos(ang - 0.65) * bl, by + Math.sin(ang - 0.65) * bl);
    }
    g.stroke();
  }
  const tex = new THREE.CanvasTexture(c);
  tex.colorSpace = THREE.SRGBColorSpace;
  return tex;
}

function makeFuselageTexture() {
  const c = document.createElement("canvas");
  c.width = 512;
  c.height = 512;
  const g = c.getContext("2d");
  g.fillStyle = "#f4f7fb";
  g.fillRect(0, 0, 512, 512);
  // Crisp cobalt airline cheatline stripe
  g.fillStyle = "#1d4ed8";
  g.fillRect(0, 295, 512, 26);
  g.fillStyle = "#38bdf8";
  g.fillRect(0, 321, 512, 8);
  // Authentic row of dark oval passenger cabin windows along both sides!
  g.fillStyle = "#0f172a";
  for (let i = 0; i < 24; i++) {
    const x = 44 + i * 18;
    g.beginPath();
    g.ellipse(x, 262, 4.2, 6.2, 0, 0, Math.PI * 2);
    g.fill();
  }
  const tex = new THREE.CanvasTexture(c);
  tex.colorSpace = THREE.SRGBColorSpace;
  return tex;
}

function createStadiumShape(w, h, r) {
  const s = new THREE.Shape();
  const hw = w / 2;
  const hh = h / 2;
  const rad = Math.min(r, hw, hh);
  s.moveTo(-hw + rad, -hh);
  s.lineTo(hw - rad, -hh);
  s.quadraticCurveTo(hw, -hh, hw, -hh + rad);
  s.lineTo(hw, hh - rad);
  s.quadraticCurveTo(hw, hh, hw - rad, hh);
  s.lineTo(-hw + rad, hh);
  s.quadraticCurveTo(-hw, hh, -hw, hh - rad);
  s.lineTo(-hw, -hh + rad);
  s.quadraticCurveTo(-hw, -hh, -hw + rad, -hh);
  return s;
}

function createStadiumPath(w, h, r) {
  const p = new THREE.Path();
  const hw = w / 2;
  const hh = h / 2;
  const rad = Math.min(r, hw, hh);
  p.moveTo(-hw + rad, -hh);
  p.lineTo(hw - rad, -hh);
  p.quadraticCurveTo(hw, -hh, hw, -hh + rad);
  p.lineTo(hw, hh - rad);
  p.quadraticCurveTo(hw, hh, hw - rad, hh);
  p.lineTo(-hw + rad, hh);
  p.quadraticCurveTo(-hw, hh, -hw, hh - rad);
  p.lineTo(-hw, -hh + rad);
  p.quadraticCurveTo(-hw, -hh, -hw + rad, -hh);
  return p;
}

// -------------------- BUILD AIRLINER 3D MODEL (SHOT 3) --------------------
function createCommercialAirliner(brushedMetal) {
  const jet = new THREE.Group();

  const whitePaint = new THREE.MeshPhysicalMaterial({
    color: 0xf7f9fc,
    roughness: 0.22,
    metalness: 0.08,
    clearcoat: 0.85,
    clearcoatRoughness: 0.12,
  });
  const cobaltLivery = new THREE.MeshPhysicalMaterial({
    color: 0x1a56db,
    roughness: 0.22,
    metalness: 0.15,
    clearcoat: 0.85,
  });
  const metalMat = new THREE.MeshStandardMaterial({
    map: brushedMetal,
    color: 0xd8e0ea,
    roughness: 0.30,
    metalness: 0.88,
  });
  const darkGlass = new THREE.MeshPhysicalMaterial({
    color: 0x0b1628,
    roughness: 0.06,
    metalness: 0.25,
    clearcoat: 1.0,
  });

  const pts = [
    new THREE.Vector2(0.001, 2.38),
    new THREE.Vector2(0.10, 2.24),
    new THREE.Vector2(0.22, 1.98),
    new THREE.Vector2(0.30, 1.58),
    new THREE.Vector2(0.33, 0.90),
    new THREE.Vector2(0.33, -0.90),
    new THREE.Vector2(0.29, -1.55),
    new THREE.Vector2(0.17, -2.06),
    new THREE.Vector2(0.04, -2.42),
    new THREE.Vector2(0.001, -2.48),
  ];
  const fuseGeo = new THREE.LatheGeometry(pts, 36);
  fuseGeo.rotateX(Math.PI / 2);
  const fuse = new THREE.Mesh(fuseGeo, whitePaint);
  fuse.castShadow = true;
  jet.add(fuse);

  // Dark cockpit wrap + row of 14 crisp dark passenger windows along both sides!
  const cockpit = new THREE.Mesh(new THREE.SphereGeometry(0.255, 24, 16, 0, Math.PI, 0.25, 0.55), darkGlass);
  cockpit.position.set(0, 0.09, 1.88);
  cockpit.rotation.y = -Math.PI / 2;
  cockpit.scale.set(1.05, 0.84, 0.94);
  jet.add(cockpit);

  const winDotGeo = new THREE.BoxGeometry(0.02, 0.055, 0.038);
  for (const side of [-1, 1]) {
    for (let i = 0; i < 16; i++) {
      const wMesh = new THREE.Mesh(winDotGeo, darkGlass);
      wMesh.position.set(side * 0.326, 0.06, 1.32 - i * 0.165);
      jet.add(wMesh);
    }
  }

  // Cobalt belly livery stripe
  const stripe = new THREE.Mesh(new THREE.CylinderGeometry(0.335, 0.335, 2.8, 32, 1, true), cobaltLivery);
  stripe.rotation.x = Math.PI / 2;
  stripe.scale.set(1, 1, 0.26);
  stripe.position.set(0, -0.14, 0.05);
  jet.add(stripe);

  function makeWing(side) {
    const wg = new THREE.Group();
    const s = new THREE.Shape();
    s.moveTo(0, 0.44);
    s.lineTo(side * 2.25, -0.56);
    s.lineTo(side * 2.25, -0.82);
    s.lineTo(0, -0.34);
    s.closePath();
    const geo = new THREE.ExtrudeGeometry(s, {
      depth: 0.055,
      bevelEnabled: true,
      bevelThickness: 0.018,
      bevelSize: 0.018,
      bevelSegments: 2,
    });
    geo.rotateX(-Math.PI / 2);
    const mesh = new THREE.Mesh(geo, whitePaint);
    mesh.position.set(0, -0.07, 0.15);
    mesh.rotation.z = side * 0.075;
    wg.add(mesh);

    const wl = new THREE.Mesh(new RoundedBoxGeometry(0.05, 0.38, 0.24, 2, 0.015), cobaltLivery);
    wl.position.set(side * 2.26, 0.22, -0.55);
    wl.rotation.z = -side * 0.28;
    wl.rotation.x = -0.22;
    wg.add(wl);

    const strobe = new THREE.Mesh(
      new THREE.SphereGeometry(0.036, 10, 10),
      new THREE.MeshBasicMaterial({ color: side > 0 ? 0x22c55e : 0xff2b2b }),
    );
    strobe.position.set(side * 2.28, 0.08, -0.52);
    wg.add(strobe);

    const eng = new THREE.Group();
    eng.position.set(side * 0.88, -0.25, 0.12);
    const cowling = new THREE.Mesh(new THREE.CylinderGeometry(0.165, 0.145, 0.62, 24, 1, false), whitePaint);
    cowling.rotation.x = Math.PI / 2;
    eng.add(cowling);
    const lip = new THREE.Mesh(new THREE.TorusGeometry(0.162, 0.022, 12, 24), metalMat);
    lip.position.z = 0.30;
    eng.add(lip);
    const coreDark = new THREE.Mesh(new THREE.CylinderGeometry(0.14, 0.14, 0.06, 20), darkGlass);
    coreDark.rotation.x = Math.PI / 2;
    coreDark.position.z = 0.26;
    eng.add(coreDark);
    const nozzle = new THREE.Mesh(new THREE.ConeGeometry(0.115, 0.24, 18), metalMat);
    nozzle.rotation.x = -Math.PI / 2;
    nozzle.position.z = -0.38;
    eng.add(nozzle);
    wg.add(eng);

    const trail = new THREE.Mesh(
      new THREE.CylinderGeometry(0.025, 0.16, 4.8, 12),
      new THREE.MeshBasicMaterial({ color: 0xe0f2fe, transparent: true, opacity: 0.38, depthWrite: false }),
    );
    trail.rotation.x = Math.PI / 2;
    trail.position.set(side * 0.88, -0.25, -2.95);
    wg.add(trail);

    return wg;
  }
  jet.add(makeWing(1), makeWing(-1));

  const tailS = new THREE.Shape();
  tailS.moveTo(0, 0);
  tailS.lineTo(-0.56, 0.90);
  tailS.lineTo(-0.90, 0.90);
  tailS.lineTo(-0.60, 0);
  tailS.closePath();
  const tailGeo = new THREE.ExtrudeGeometry(tailS, {
    depth: 0.055,
    bevelEnabled: true,
    bevelThickness: 0.015,
    bevelSize: 0.015,
    bevelSegments: 2,
  });
  tailGeo.rotateY(Math.PI / 2);
  tailGeo.translate(-0.028, 0.18, -1.65);
  jet.add(new THREE.Mesh(tailGeo, cobaltLivery));

  for (const side of [-1, 1]) {
    const hs = new THREE.Shape();
    hs.moveTo(0, 0.18);
    hs.lineTo(side * 0.82, -0.26);
    hs.lineTo(side * 0.82, -0.40);
    hs.lineTo(0, -0.18);
    hs.closePath();
    const hGeo = new THREE.ExtrudeGeometry(hs, { depth: 0.035, bevelEnabled: false });
    hGeo.rotateX(-Math.PI / 2);
    const hMesh = new THREE.Mesh(hGeo, whitePaint);
    hMesh.position.set(0, 0.12, -1.95);
    jet.add(hMesh);
  }

  return jet;
}

// -------------------- MAIN SCENE FACTORY --------------------
export function createAirplaneWindowExperience(canvas, width, height) {
  const renderer = new THREE.WebGLRenderer({
    canvas,
    antialias: false,
    powerPreference: "high-performance",
    preserveDrawingBuffer: true,
  });
  renderer.setPixelRatio(Math.min(window.devicePixelRatio || 1, 1));
  renderer.setSize(width, height, false);
  renderer.toneMapping = THREE.ACESFilmicToneMapping;
  renderer.toneMappingExposure = 1.02;
  renderer.outputColorSpace = THREE.SRGBColorSpace;
  renderer.shadowMap.enabled = true;
  renderer.shadowMap.type = THREE.PCFShadowMap;
  renderer.shadowMap.autoUpdate = false;
  let lastShadowT = -999;

  const scene = new THREE.Scene();
  scene.background = new THREE.Color(0xd9e3ef);

  const pmrem = new THREE.PMREMGenerator(renderer);
  const envRT = pmrem.fromScene(new RoomEnvironment(), 0.04);
  scene.environment = envRT.texture;
  scene.environmentIntensity = 0.78;
  pmrem.dispose();

  const camera = new THREE.PerspectiveCamera(40, width / height, 0.05, 120);
  camera.position.set(0.55, 0.15, 6.0);
  camera.lookAt(0, -0.05, 0);

  // -------- LIGHTING RIG --------
  const hemi = new THREE.HemisphereLight(0xf6faff, 0x9aa9bc, 0.62);
  scene.add(hemi);

  const keyLight = new THREE.DirectionalLight(0xfff5e6, 2.25);
  keyLight.position.set(4.8, 6.4, 5.2);
  keyLight.castShadow = true;
  keyLight.shadow.mapSize.set(512, 512);
  keyLight.shadow.camera.left = -5.5;
  keyLight.shadow.camera.right = 5.5;
  keyLight.shadow.camera.top = 5.5;
  keyLight.shadow.camera.bottom = -5.5;
  keyLight.shadow.camera.near = 1;
  keyLight.shadow.camera.far = 22;
  keyLight.shadow.normalBias = 0.02;
  keyLight.shadow.bias = -0.0003;
  scene.add(keyLight);

  const rimLight = new THREE.DirectionalLight(0x90c8ff, 1.15);
  rimLight.position.set(-5.0, 2.5, -4.0);
  scene.add(rimLight);

  const alarmLight = new THREE.PointLight(0xff2b2b, 0, 14, 1.5);
  alarmLight.position.set(-1.0, 0.3, 1.2);
  scene.add(alarmLight);

  const shieldLight = new THREE.PointLight(0x10b981, 0, 14, 1.5);
  shieldLight.position.set(0.6, 0.0, 1.2);
  scene.add(shieldLight);

  const brushedMetal = makeBrushedMetalTexture();
  const cabinWallTex = makeCabinWallTexture();
  const skyTex = makeSkyCloudTexture();
  const crackTex = makeSpiderwebCrackTexture();
  const frostTex = makeFrostTexture();

  // Load real 2K NASA Blue Marble satellite Earth & Cloud textures locally!
  const texLoader = new THREE.TextureLoader();
  let resolveEarthReady;
  const earthReadyPromise = new Promise((r) => { resolveEarthReady = r; });
  window.__hf = window.__hf || {};
  window.__hf.buildReady = window.__hf.buildReady || {};
  window.__hf.buildReady.earth = earthReadyPromise;

  let loadedCount = 0;
  const markLoaded = () => {
    loadedCount++;
    if (loadedCount >= 2 && resolveEarthReady) resolveEarthReady();
  };
  const earthTex = texLoader.load("./assets/textures/earth_atmos_2048.jpg", markLoaded, undefined, markLoaded);
  earthTex.colorSpace = THREE.SRGBColorSpace;
  const cloudTex = texLoader.load("./assets/textures/earth_clouds_1024.png", markLoaded, undefined, markLoaded);
  cloudTex.colorSpace = THREE.SRGBColorSpace;

  // ================= GROUP A: CABIN + TRIPLE-PANE WINDOW HERO =================
  const windowStudioGroup = new THREE.Group();
  scene.add(windowStudioGroup);

  const studioFloor = new THREE.Mesh(
    new THREE.PlaneGeometry(36, 36),
    new THREE.MeshStandardMaterial({ color: 0xcbd6e4, roughness: 0.72, metalness: 0.04 }),
  );
  studioFloor.rotation.x = -Math.PI / 2;
  studioFloor.position.y = -2.45;
  studioFloor.receiveShadow = true;
  windowStudioGroup.add(studioFloor);

  // Vivid sunlit sky + cumulus clouds outside the airplane window!
  const skyPlane = new THREE.Mesh(
    new THREE.PlaneGeometry(14, 18),
    new THREE.MeshBasicMaterial({ map: skyTex }),
  );
  skyPlane.position.set(0, 0.4, -4.5);
  windowStudioGroup.add(skyPlane);

  // Sleek aircraft wing & cobalt winglet outside window
  const outsideWing = new THREE.Group();
  const outWingMesh = new THREE.Mesh(
    new RoundedBoxGeometry(3.8, 0.10, 1.15, 2, 0.03),
    new THREE.MeshStandardMaterial({ color: 0xf1f5f9, roughness: 0.20, metalness: 0.18, envMapIntensity: 1.25 }),
  );
  outWingMesh.position.set(0.55, -0.45, -3.0);
  outWingMesh.rotation.set(0.06, -0.28, 0.06);
  outsideWing.add(outWingMesh);
  const outWinglet = new THREE.Mesh(
    new RoundedBoxGeometry(0.11, 0.72, 0.44, 2, 0.02),
    new THREE.MeshStandardMaterial({ color: 0x1d4ed8, roughness: 0.20, metalness: 0.15, envMapIntensity: 1.2 }),
  );
  outWinglet.position.set(2.22, -0.05, -3.45);
  outWinglet.rotation.z = -0.26;
  outsideWing.add(outWinglet);
  windowStudioGroup.add(outsideWing);

  // ---- CABIN WALL + NAVY PASSENGER SEATBACK (Shots 1 & 7) ----
  const cabinWallGroup = new THREE.Group();
  windowStudioGroup.add(cabinWallGroup);

  const wallShape = new THREE.Shape();
  wallShape.moveTo(-5.2, -5.2);
  wallShape.lineTo(5.2, -5.2);
  wallShape.lineTo(5.2, 5.4);
  wallShape.lineTo(-5.2, 5.4);
  wallShape.closePath();
  wallShape.holes.push(createStadiumPath(1.92, 2.52, 0.72));

  const wallGeo = new THREE.ExtrudeGeometry(wallShape, {
    depth: 0.36,
    bevelEnabled: true,
    bevelThickness: 0.08,
    bevelSize: 0.07,
    bevelSegments: 2,
    curveSegments: 8,
  });
  wallGeo.translate(0, 0, -0.18);
  const cabinWall = new THREE.Mesh(
    wallGeo,
    new THREE.MeshStandardMaterial({ map: cabinWallTex, color: 0xe4eaf1, roughness: 0.60, metalness: 0.04 }),
  );
  cabinWall.position.z = 0.24;
  cabinWall.castShadow = true;
  cabinWall.receiveShadow = true;
  cabinWallGroup.add(cabinWall);

  // Deeper sculpted inner window reveal molding (realistic cabin shadow depth!)
  const innerBezelShape = createStadiumShape(2.14, 2.74, 0.80);
  innerBezelShape.holes.push(createStadiumPath(1.86, 2.46, 0.69));
  const innerBezel = new THREE.Mesh(
    new THREE.ExtrudeGeometry(innerBezelShape, {
      depth: 0.26,
      bevelEnabled: true,
      bevelThickness: 0.045,
      bevelSize: 0.045,
      bevelSegments: 2,
      curveSegments: 8,
    }),
    new THREE.MeshStandardMaterial({ color: 0xcbd4df, roughness: 0.44, metalness: 0.14 }),
  );
  innerBezel.position.z = 0.30;
  innerBezel.castShadow = true;
  innerBezel.receiveShadow = true;
  cabinWallGroup.add(innerBezel);

  // Animated Window Shade (slides up smoothly in Shot 1!)
  const shadeGroup = new THREE.Group();
  const shadePanel = new THREE.Mesh(
    new RoundedBoxGeometry(1.96, 2.54, 0.055, 3, 0.02),
    new THREE.MeshStandardMaterial({ color: 0xd6dee8, roughness: 0.54, metalness: 0.06 }),
  );
  shadePanel.castShadow = true;
  shadeGroup.add(shadePanel);
  const shadeHandle = new THREE.Mesh(
    new RoundedBoxGeometry(0.48, 0.11, 0.10, 3, 0.03),
    new THREE.MeshStandardMaterial({ color: 0x94a3b8, roughness: 0.32, metalness: 0.38 }),
  );
  shadeHandle.position.set(0, -1.14, 0.045);
  shadeGroup.add(shadeHandle);
  shadeGroup.position.set(0, 0, 0.42);
  cabinWallGroup.add(shadeGroup);

  // Contoured Navy Passenger Seatback + Headrest visible on left foreground (grounds real cabin feel!)
  const seatGroup = new THREE.Group();
  const seatMat = new THREE.MeshStandardMaterial({ color: 0x1b365d, roughness: 0.68, metalness: 0.05 });
  const seatBody = new THREE.Mesh(new RoundedBoxGeometry(1.45, 3.2, 0.50, 5, 0.16), seatMat);
  seatBody.position.set(-1.58, -1.15, 1.48);
  seatBody.rotation.set(-0.06, 0.42, 0.04);
  seatBody.castShadow = true;
  seatGroup.add(seatBody);
  const headrest = new THREE.Mesh(
    new RoundedBoxGeometry(1.12, 0.62, 0.24, 4, 0.10),
    new THREE.MeshStandardMaterial({ color: 0x102542, roughness: 0.55 }),
  );
  headrest.position.set(-1.46, 0.12, 1.72);
  headrest.rotation.set(-0.06, 0.42, 0.04);
  seatGroup.add(headrest);
  // Subtle armrest trim
  const armRest = new THREE.Mesh(
    new RoundedBoxGeometry(0.42, 0.14, 1.1, 3, 0.04),
    new THREE.MeshStandardMaterial({ color: 0x334155, roughness: 0.45, metalness: 0.3 }),
  );
  armRest.position.set(-1.05, -1.65, 1.62);
  seatGroup.add(armRest);
  cabinWallGroup.add(seatGroup);

  // ---- CORE HERO ASSEMBLY: TRIPLE-PANE ACRYLIC WINDOW + ALUMINUM FRAME ----
  const windowAssembly = new THREE.Group();
  windowStudioGroup.add(windowAssembly);

  // Brushed Aluminum Fuselage Structural Frame + Rivets
  const frameGroup = new THREE.Group();
  const frameShape = createStadiumShape(2.24, 2.86, 0.86);
  frameShape.holes.push(createStadiumPath(1.86, 2.46, 0.69));
  const frameGeo = new THREE.ExtrudeGeometry(frameShape, {
    depth: 0.30,
    bevelEnabled: true,
    bevelThickness: 0.035,
    bevelSize: 0.035,
    bevelSegments: 2,
    curveSegments: 8,
  });
  frameGeo.translate(0, 0, -0.15);
  const aluFrame = new THREE.Mesh(
    frameGeo,
    new THREE.MeshStandardMaterial({ map: brushedMetal, color: 0xc2cdd9, roughness: 0.28, metalness: 0.85 }),
  );
  aluFrame.castShadow = true;
  aluFrame.receiveShadow = true;
  frameGroup.add(aluFrame);

  const sealShape = createStadiumShape(1.94, 2.54, 0.72);
  sealShape.holes.push(createStadiumPath(1.84, 2.44, 0.68));
  frameGroup.add(
    new THREE.Mesh(
      new THREE.ExtrudeGeometry(sealShape, { depth: 0.34, bevelEnabled: false }).translate(0, 0, -0.17),
      new THREE.MeshStandardMaterial({ color: 0x1a202c, roughness: 0.88, metalness: 0.05 }),
    ),
  );

  const rivetGeo = new THREE.SphereGeometry(0.032, 12, 10);
  const rivetMat = new THREE.MeshStandardMaterial({ color: 0xf1f5f9, roughness: 0.16, metalness: 0.94 });
  for (let i = 0; i < 16; i++) {
    const a = (i / 16) * Math.PI * 2;
    const rx = Math.cos(a) * 1.03;
    const ry = Math.sin(a) * 1.33;
    for (const sideZ of [-0.17, 0.17]) {
      const r = new THREE.Mesh(rivetGeo, rivetMat);
      r.position.set(rx, ry, sideZ);
      r.scale.set(1, 1, 0.45);
      frameGroup.add(r);
    }
  }
  windowAssembly.add(frameGroup);

  const rimShapeO = createStadiumShape(1.86, 2.46, 0.69);
  rimShapeO.holes.push(createStadiumPath(1.76, 2.36, 0.64));

  // --- PANE 1: OUTER STRUCTURAL PANE (Crystal-clear acrylic, zero milky transmission fog!) ---
  const outerPaneGroup = new THREE.Group();
  const outerShape = createStadiumShape(1.84, 2.44, 0.68);
  const outerGeo = new THREE.ExtrudeGeometry(outerShape, {
    depth: 0.15,
    bevelEnabled: true,
    bevelThickness: 0.025,
    bevelSize: 0.025,
    bevelSegments: 2,
    curveSegments: 8,
  });
  outerGeo.translate(0, 0, -0.075);
  const outerGlassMat = new THREE.MeshStandardMaterial({
    color: 0xbae6fd,
    roughness: 0.06,
    metalness: 0.14,
    envMapIntensity: 1.45,
    transparent: true,
    opacity: 0.24,
    depthWrite: false,
    emissive: new THREE.Color(0x000000),
    emissiveIntensity: 0,
  });
  outerPaneGroup.add(new THREE.Mesh(outerGeo, outerGlassMat));

  const outerRimMat = new THREE.MeshStandardMaterial({
    color: 0x60a5fa,
    emissive: 0x2563eb,
    emissiveIntensity: 0.35,
    roughness: 0.22,
    metalness: 0.55,
  });
  outerPaneGroup.add(
    new THREE.Mesh(
      new THREE.ExtrudeGeometry(rimShapeO, { depth: 0.17, bevelEnabled: false }).translate(0, 0, -0.085),
      outerRimMat,
    ),
  );

  // Spiderweb Fracture Overlay (on BOTH sides of Outer Pane so it's razor-sharp from any angle!)
  const crackMat = new THREE.MeshBasicMaterial({
    map: crackTex,
    transparent: true,
    opacity: 0,
    depthWrite: false,
    side: THREE.DoubleSide,
  });
  const crackOverlay = new THREE.Mesh(new THREE.PlaneGeometry(1.78, 2.34), crackMat);
  crackOverlay.position.z = -0.105;
  crackOverlay.renderOrder = 8;
  outerPaneGroup.add(crackOverlay);
  const crackOverlayFront = new THREE.Mesh(new THREE.PlaneGeometry(1.78, 2.34), crackMat);
  crackOverlayFront.position.z = 0.105;
  crackOverlayFront.renderOrder = 8;
  outerPaneGroup.add(crackOverlayFront);
  windowAssembly.add(outerPaneGroup);

  // --- PANE 2: MIDDLE SAFETY PANE WITH PRECISION 3D BREATHER HOLE (r = 0.058!) ---
  const middlePaneGroup = new THREE.Group();
  const midShape = createStadiumShape(1.84, 2.44, 0.68);
  const breatherHolePath = new THREE.Path();
  breatherHolePath.absarc(0, -0.82, 0.058, 0, Math.PI * 2, true);
  midShape.holes.push(breatherHolePath);

  const midGeo = new THREE.ExtrudeGeometry(midShape, {
    depth: 0.11,
    bevelEnabled: true,
    bevelThickness: 0.018,
    bevelSize: 0.018,
    bevelSegments: 2,
    curveSegments: 8,
  });
  midGeo.translate(0, 0, -0.055);
  const middleGlassMat = new THREE.MeshStandardMaterial({
    color: 0xdbeafe,
    roughness: 0.06,
    metalness: 0.12,
    envMapIntensity: 1.4,
    transparent: true,
    opacity: 0.20,
    depthWrite: false,
    emissive: new THREE.Color(0x000000),
    emissiveIntensity: 0,
  });
  middlePaneGroup.add(new THREE.Mesh(midGeo, middleGlassMat));

  // Precision machined acrylic bore edge (dark subtle refraction rim + specular ring!)
  const holeBore = new THREE.Mesh(
    new THREE.CylinderGeometry(0.059, 0.059, 0.12, 28, 1, true),
    new THREE.MeshStandardMaterial({ color: 0x334155, roughness: 0.25, metalness: 0.45, side: THREE.BackSide }),
  );
  holeBore.rotation.x = Math.PI / 2;
  holeBore.position.set(0, -0.82, 0);
  middlePaneGroup.add(holeBore);

  const holeBevel = new THREE.Mesh(
    new THREE.TorusGeometry(0.060, 0.010, 14, 32),
    new THREE.MeshStandardMaterial({ color: 0xe2e8f0, roughness: 0.14, metalness: 0.82 }),
  );
  holeBevel.position.set(0, -0.82, 0.055);
  middlePaneGroup.add(holeBevel);

  // Crisp Crimson Target Reticle Ring (Shot 1 discovery beat!)
  const targetRingMat = new THREE.MeshBasicMaterial({
    color: 0xef4444,
    transparent: true,
    opacity: 0,
    side: THREE.DoubleSide,
    depthTest: false,
  });
  const targetRing = new THREE.Mesh(new THREE.RingGeometry(0.098, 0.128, 48), targetRingMat);
  targetRing.position.set(0, -0.82, 0.14);
  targetRing.renderOrder = 10;
  middlePaneGroup.add(targetRing);

  const middleRimMat = new THREE.MeshStandardMaterial({
    color: 0x38bdf8,
    emissive: 0x0284c7,
    emissiveIntensity: 0.42,
    roughness: 0.20,
    metalness: 0.55,
  });
  middlePaneGroup.add(
    new THREE.Mesh(
      new THREE.ExtrudeGeometry(rimShapeO, { depth: 0.13, bevelEnabled: false }).translate(0, 0, -0.065),
      middleRimMat,
    ),
  );

  // Crystalline Frost & Fog overlay inside air gap (Shot 6!)
  const frostMat = new THREE.MeshBasicMaterial({
    map: frostTex,
    transparent: true,
    opacity: 0,
    depthWrite: false,
  });
  const frostOverlay = new THREE.Mesh(new THREE.PlaneGeometry(1.78, 2.36), frostMat);
  frostOverlay.position.z = -0.095;
  frostOverlay.renderOrder = 6;
  middlePaneGroup.add(frostOverlay);
  windowAssembly.add(middlePaneGroup);

  // --- PANE 3: INNER SCRATCH-GUARD PANE ---
  const innerPaneGroup = new THREE.Group();
  const innerGeo = new THREE.ExtrudeGeometry(outerShape, {
    depth: 0.06,
    bevelEnabled: true,
    bevelThickness: 0.015,
    bevelSize: 0.015,
    bevelSegments: 2,
    curveSegments: 8,
  });
  innerGeo.translate(0, 0, -0.03);
  const innerGlassMat = new THREE.MeshStandardMaterial({
    color: 0xf0f9ff,
    roughness: 0.06,
    metalness: 0.10,
    envMapIntensity: 1.35,
    transparent: true,
    opacity: 0.13,
    depthWrite: false,
  });
  innerPaneGroup.add(new THREE.Mesh(innerGeo, innerGlassMat));
  innerPaneGroup.add(
    new THREE.Mesh(
      new THREE.ExtrudeGeometry(rimShapeO, { depth: 0.075, bevelEnabled: false }).translate(0, 0, -0.0375),
      new THREE.MeshStandardMaterial({ color: 0x94a3b8, roughness: 0.25, metalness: 0.60 }),
    ),
  );
  windowAssembly.add(innerPaneGroup);

  // ---- 160 GLOWING AIRFLOW PARTICLES ----
  const AIR_COUNT = 160;
  const airGeo = new THREE.SphereGeometry(0.036, 10, 10);
  const airMat = new THREE.MeshStandardMaterial({
    color: 0x0ea5e9,
    emissive: 0x0284c7,
    emissiveIntensity: 1.25,
    roughness: 0.2,
  });
  const airInst = new THREE.InstancedMesh(airGeo, airMat, AIR_COUNT);
  airInst.frustumCulled = false;
  windowAssembly.add(airInst);

  const pRng = mulberry32(909);
  const airSeeds = [];
  for (let i = 0; i < AIR_COUNT; i++) {
    airSeeds.push({
      phase: pRng(),
      sx: (pRng() - 0.5) * 1.35,
      sy: -0.9 + pRng() * 1.85,
      ex: (pRng() - 0.5) * 1.30,
      ey: -0.85 + pRng() * 1.80,
      spd: 0.48 + pRng() * 0.35,
      rad: 0.65 + pRng() * 0.65,
    });
  }

  // ---- 8 BOLD 3D PRESSURE FORCE ARROWS ----
  const arrowsGroup = new THREE.Group();
  const arrowMat = new THREE.MeshStandardMaterial({
    color: 0xef4444,
    emissive: 0xb91c1c,
    emissiveIntensity: 0.72,
    roughness: 0.25,
    metalness: 0.2,
  });
  const arrowCoords = [
    [-0.48, 0.72], [0.0, 0.80], [0.48, 0.72],
    [-0.54, 0.14], [0.0, 0.18], [0.54, 0.14],
    [-0.48, -0.40], [0.48, -0.40],
  ];
  const arrowMeshes = [];
  for (const [ax, ay] of arrowCoords) {
    const ag = new THREE.Group();
    const shaft = new THREE.Mesh(new THREE.CylinderGeometry(0.036, 0.036, 0.46, 14), arrowMat);
    shaft.rotation.x = Math.PI / 2;
    shaft.position.z = 0.23;
    ag.add(shaft);
    const head = new THREE.Mesh(new THREE.ConeGeometry(0.095, 0.23, 16), arrowMat);
    head.rotation.x = -Math.PI / 2;
    head.position.z = -0.10;
    ag.add(head);
    ag.position.set(ax, ay, -0.52);
    arrowsGroup.add(ag);
    arrowMeshes.push({ mesh: ag, bx: ax, by: ay });
  }
  windowAssembly.add(arrowsGroup);

  // ---- 32 FLYING ACRYLIC GLASS SHARDS (Erupt outward from Outer Pane at t = 19.65s!) ----
  const SHARD_COUNT = 32;
  const shardGeo = new THREE.TetrahedronGeometry(0.11, 0);
  const shardMat = new THREE.MeshStandardMaterial({
    color: 0xfff1f2,
    emissive: 0xf87171,
    emissiveIntensity: 0.45,
    roughness: 0.10,
    metalness: 0.28,
    envMapIntensity: 1.4,
    transparent: true,
    opacity: 0.95,
  });
  const shardInst = new THREE.InstancedMesh(shardGeo, shardMat, SHARD_COUNT);
  shardInst.frustumCulled = false;
  windowAssembly.add(shardInst);

  const sRng = mulberry32(1212);
  const shardSeeds = [];
  for (let i = 0; i < SHARD_COUNT; i++) {
    const ang = sRng() * Math.PI * 2;
    const spd = 1.5 + sRng() * 2.8;
    shardSeeds.push({
      ox: (sRng() - 0.5) * 0.72,
      oy: (sRng() - 0.5) * 0.92,
      vx: Math.cos(ang) * spd * 0.65,
      vy: Math.sin(ang) * spd * 0.65 + 0.6,
      vz: -(1.8 + sRng() * 3.1),
      rx: (sRng() - 0.5) * 15,
      ry: (sRng() - 0.5) * 15,
      sc: 0.55 + sRng() * 1.15,
    });
  }

  // ================= GROUP B: 3D EARTH GLOBE + WIDEBODY AIRLINER (SHOT 3) =================
  const globeGroup = new THREE.Group();
  globeGroup.visible = false;
  scene.add(globeGroup);

  const starPos = new Float32Array(320 * 3);
  const stRng = mulberry32(1515);
  for (let i = 0; i < 320; i++) {
    starPos[i * 3] = (stRng() - 0.5) * 28;
    starPos[i * 3 + 1] = -2 + stRng() * 18;
    starPos[i * 3 + 2] = -14 - stRng() * 8;
  }
  const starGeo = new THREE.BufferGeometry();
  starGeo.setAttribute("position", new THREE.BufferAttribute(starPos, 3));
  globeGroup.add(
    new THREE.Points(
      starGeo,
      new THREE.PointsMaterial({ color: 0xe2efff, size: 0.068, transparent: true, opacity: 0.8 }),
    ),
  );

  // Rotating 3D Earth Sphere inside polar-tilted parent so mid-latitudes (USA/Atlantic) crown the horizon!
  const earthTiltGroup = new THREE.Group();
  earthTiltGroup.position.set(0, -6.10, -3.2);
  earthTiltGroup.rotation.set(-1.12, 0, 0.14);
  globeGroup.add(earthTiltGroup);

  const earthMat = new THREE.MeshStandardMaterial({
    map: earthTex,
    roughness: 0.88,
    metalness: 0.0,
    envMapIntensity: 0.08,
  });
  const earthSphere = new THREE.Mesh(new THREE.SphereGeometry(5.5, 64, 48), earthMat);
  earthTiltGroup.add(earthSphere);

  // Separate elevated rotating cloud shell (delicate drifting wisps, zero whitewash!)
  const cloudSphere = new THREE.Mesh(
    new THREE.SphereGeometry(5.56, 48, 36),
    new THREE.MeshStandardMaterial({
      map: cloudTex,
      transparent: true,
      opacity: 0.44,
      roughness: 0.95,
      metalness: 0.0,
      envMapIntensity: 0.06,
      depthWrite: false,
    }),
  );
  earthTiltGroup.add(cloudSphere);

  // FIXED FrontSide Fresnel Atmosphere Rim Shader — crisp electric-cyan glow ONLY along outer horizon!
  const atmoShader = new THREE.ShaderMaterial({
    transparent: true,
    side: THREE.FrontSide,
    blending: THREE.AdditiveBlending,
    depthWrite: false,
    uniforms: {
      uColor: { value: new THREE.Color(0x38bdf8) },
    },
    vertexShader: `
      varying vec3 vNormal;
      varying vec3 vViewDir;
      void main() {
        vNormal = normalize(normalMatrix * normal);
        vec4 mv = modelViewMatrix * vec4(position, 1.0);
        vViewDir = normalize(-mv.xyz);
        gl_Position = projectionMatrix * mv;
      }
    `,
    fragmentShader: `
      uniform vec3 uColor;
      varying vec3 vNormal;
      varying vec3 vViewDir;
      void main() {
        float ndv = clamp(dot(normalize(vNormal), normalize(vViewDir)), 0.0, 1.0);
        float rim = pow(1.0 - ndv, 3.8);
        gl_FragColor = vec4(uColor * 1.45, rim * 0.95);
      }
    `,
  });
  const atmoSphere = new THREE.Mesh(new THREE.SphereGeometry(5.68, 48, 36), atmoShader);
  atmoSphere.position.copy(earthTiltGroup.position);
  globeGroup.add(atmoSphere);

  const airliner = createCommercialAirliner(brushedMetal);
  airliner.scale.setScalar(0.54);
  globeGroup.add(airliner);

  const dummy = new THREE.Object3D();
  const cCyan = new THREE.Color(0x0ea5e9);
  const cRed = new THREE.Color(0xef4444);
  const cAmber = new THREE.Color(0xf97316);
  const cEmerald = new THREE.Color(0x10b981);
  const cFrost = new THREE.Color(0xe0f2fe);
  const cBlack = new THREE.Color(0x000000);

  // -------------------- PURE DETERMINISTIC FRAME RENDERER renderAt(t) --------------------
  function renderAt(t) {
    const time = Math.max(0, Math.min(30.0, t));
    const isGlobeShot = time >= 8.25 && time < 14.15;
    globeGroup.visible = isGlobeShot;
    windowStudioGroup.visible = !isGlobeShot;
    // Calibrate lighting cleanly between bright studio interior and deep space Earth vista
    // Update shadow map cleanly every 0.35s or on shot cuts (massive SwiftShader speedup, identical visuals!)
    if (Math.abs(time - lastShadowT) >= 0.35 || isGlobeShot) {
      renderer.shadowMap.needsUpdate = !isGlobeShot;
      lastShadowT = time;
    }
    keyLight.castShadow = !isGlobeShot;
    keyLight.intensity = isGlobeShot ? 1.55 : 2.25;
    hemi.intensity = isGlobeShot ? 0.35 : 0.62;
    scene.environmentIntensity = isGlobeShot ? 0.42 : 0.78;
    shadeGroup.visible = true;

    alarmLight.intensity = 0;
    shieldLight.intensity = 0;
    targetRingMat.opacity = 0;
    crackMat.opacity = 0;
    frostMat.opacity = 0;
    arrowsGroup.visible = false;
    airInst.visible = false;
    shardInst.visible = false;
    outerGlassMat.emissive.copy(cBlack);
    outerGlassMat.emissiveIntensity = 0;
    outerGlassMat.opacity = 0.24;
    middleGlassMat.emissive.copy(cBlack);
    middleGlassMat.emissiveIntensity = 0;
    middleGlassMat.opacity = 0.20;
    outerRimMat.color.setHex(0x60a5fa);
    outerRimMat.emissive.setHex(0x2563eb);
    outerRimMat.emissiveIntensity = 0.35;
    middleRimMat.color.setHex(0x38bdf8);
    middleRimMat.emissive.setHex(0x0284c7);
    middleRimMat.emissiveIntensity = 0.42;
    outerPaneGroup.scale.set(1, 1, 1);
    outerPaneGroup.rotation.set(0, 0, 0);
    middlePaneGroup.position.set(0, 0, 0);
    outerPaneGroup.visible = true;

    // =================== SHOT 1 (0.00 - 4.30s): BRIGHT CABIN + SHADE UP + MACRO HOLE ===================
    if (time < 4.30) {
      scene.background.setHex(0xd8e2ee);
      cabinWallGroup.visible = true;
      skyPlane.visible = true;
      outsideWing.visible = true;
      studioFloor.visible = false;
      frameGroup.visible = false;
      windowAssembly.rotation.set(0, 0, 0);
      windowAssembly.position.set(0, 0, 0);

      outerPaneGroup.position.set(0, 0, -0.14);
      middlePaneGroup.position.set(0, 0, 0.02);
      innerPaneGroup.position.set(0, 0, 0.16);

      // Shade slides up smoothly and hides cleanly inside upper frame recess when open
      const shadeOpen = easeInOutCubic((time - 0.08) / 1.22);
      shadeGroup.position.y = lerp(0.45, 3.10, shadeOpen);
      if (shadeOpen >= 0.99) shadeGroup.visible = false;
      outsideWing.position.y = Math.sin(time * 1.4) * 0.03;

      // Wider cabin shot showing navy seatback on left -> smooth dolly push to breather hole!
      const push = easeInOutCubic((time - 1.55) / 1.80);
      camera.position.set(lerp(0.62, 0.04, push), lerp(0.08, -0.78, push), lerp(6.15, 2.05, push));
      camera.lookAt(lerp(-0.18, 0.0, push), lerp(-0.08, -0.82, push), 0.0);

      // Crisp crimson target ring locks onto breather hole at 3.10s!
      if (time >= 3.08) {
        const p = smoothstep(3.08, 3.40, time);
        const pulse = 1.0 + 0.12 * Math.sin((time - 3.08) * 15.0);
        targetRingMat.color.setHex(0xef4444);
        targetRingMat.opacity = p * 0.98;
        targetRing.scale.setScalar(lerp(1.75, 1.0, p) * pulse);
      }
    }

    // =================== SHOT 2 (4.30 - 8.25s): 3D EXPLODED TRIPLE-PANE CUTAWAY ===================
    else if (time < 8.25) {
      scene.background.setHex(0xd8e3f0);
      cabinWallGroup.visible = false;
      skyPlane.visible = false;
      outsideWing.visible = false;
      studioFloor.visible = true;
      frameGroup.visible = true;

      const rotP = easeOutCubic((time - 4.30) / 1.65);
      const explode = easeInOutCubic((time - 6.35) / 1.35);

      windowAssembly.position.set(0, 0.15, 0);
      windowAssembly.rotation.set(
        lerp(0.05, 0.11, rotP),
        lerp(-0.20, -0.76, rotP) + Math.sin((time - 4.30) * 0.7) * 0.04,
        0,
      );

      const sep = lerp(0.14, 1.05, explode);
      outerPaneGroup.position.set(0, 0, -sep);
      middlePaneGroup.position.set(0, 0, 0);
      innerPaneGroup.position.set(0, 0, sep);
      outerGlassMat.opacity = 0.30;
      middleGlassMat.opacity = 0.28;
      innerGlassMat.opacity = 0.22;

      outerRimMat.emissiveIntensity = 0.35 + 0.45 * explode;
      middleRimMat.emissiveIntensity = 0.42 + 0.55 * explode;

      // Pulled cleanly back so ALL 3 exploded panes fit inside 9:16 with generous breathing room!
      camera.position.set(lerp(0.35, 0.55, explode), lerp(0.42, 0.52, explode), lerp(6.15, 7.35, explode));
      camera.lookAt(0, 0.12, 0);
    }

    // =================== SHOT 3 (8.25 - 14.15s): 3D AIRLINER OVER 3D EARTH GLOBE ===================
    else if (isGlobeShot) {
      scene.background.setHex(0x050d1c);
      const lt = time - 8.25;

      // Spin smoothly around Earth's polar axis inside tilted mid-latitude mount (USA / Atlantic Ocean!)
      earthSphere.rotation.set(0, -0.32 + lt * 0.055, 0);
      cloudSphere.rotation.set(0, -0.18 + lt * 0.072, 0);

      const flyP = lt / 5.9;
      // Keep jet cruising heroically between telemetry cards above and vibrant Earth below!
      airliner.position.set(
        lerp(-1.05, 0.85, flyP),
        lerp(-0.08, 0.16, flyP) + Math.sin(lt * 1.6) * 0.04,
        lerp(-0.90, 0.30, flyP),
      );
      airliner.rotation.set(
        -0.05,
        0.58 + Math.sin(lt * 0.5) * 0.05,
        -0.15 + Math.sin(lt * 0.9) * 0.04,
      );

      camera.position.set(lerp(-0.28, 0.38, flyP), lerp(0.72, 0.92, flyP), lerp(5.95, 5.25, flyP));
      camera.lookAt(airliner.position.x * 0.35, -0.35, -1.2);
    }

    // =================== SHOT 4 (14.15 - 18.55s): BREATHER HOLE AIRFLOW & OUTER LOAD ===================
    else if (time < 18.55) {
      scene.background.setHex(0xd4e0ee);
      cabinWallGroup.visible = false;
      skyPlane.visible = false;
      outsideWing.visible = false;
      studioFloor.visible = true;
      frameGroup.visible = true;
      airInst.visible = true;
      arrowsGroup.visible = true;

      const lt = time - 14.15;
      const sep = 1.05;
      outerPaneGroup.position.set(0, 0, -sep);
      middlePaneGroup.position.set(0, 0, 0);
      innerPaneGroup.position.set(0, 0, sep);
      outerGlassMat.opacity = 0.32;
      middleGlassMat.opacity = 0.26;

      windowAssembly.position.set(0, 0.12, 0);
      windowAssembly.rotation.set(0.11, lerp(-0.80, -0.64, lt / 4.4), 0);

      const loadRamp = smoothstep(16.0, 17.6, time);
      outerGlassMat.emissive.copy(cAmber);
      outerGlassMat.emissiveIntensity = 0.45 * loadRamp;
      outerRimMat.color.copy(cAmber);
      outerRimMat.emissive.copy(cRed);
      outerRimMat.emissiveIntensity = 0.55 + 0.95 * loadRamp;

      targetRingMat.color.copy(cCyan);
      targetRingMat.opacity = 0.92;
      targetRing.scale.setScalar(1.08 + 0.08 * Math.sin(lt * 10));

      airMat.color.copy(cCyan);
      airMat.emissive.copy(cCyan);
      airMat.emissiveIntensity = 1.3;
      for (let i = 0; i < AIR_COUNT; i++) {
        const s = airSeeds[i];
        const u = (s.phase + lt * s.spd) % 1.0;
        let x, y, z;
        if (u < 0.48) {
          const k = easeInOutCubic(u / 0.48);
          x = lerp(s.sx, 0, k);
          y = lerp(s.sy, -0.82, k);
          z = lerp(sep + 0.45, 0.0, k);
        } else {
          const k = easeOutCubic((u - 0.48) / 0.52);
          x = lerp(0, s.ex, k);
          y = lerp(-0.82, s.ey, k);
          z = lerp(0.0, -sep + 0.14, k);
        }
        const sc = s.rad * Math.sin(u * Math.PI);
        dummy.position.set(x, y, z);
        dummy.scale.setScalar(Math.max(sc, 0.01));
        dummy.rotation.set(0, 0, 0);
        dummy.updateMatrix();
        airInst.setMatrixAt(i, dummy.matrix);
      }
      airInst.instanceMatrix.needsUpdate = true;

      arrowMat.color.copy(cRed);
      arrowMat.emissive.copy(cRed);
      arrowMat.emissiveIntensity = 0.72;
      for (let i = 0; i < arrowMeshes.length; i++) {
        const a = arrowMeshes[i];
        const thrust = Math.sin(lt * 7.0 + i * 0.5) * 0.08;
        a.mesh.position.set(a.bx, a.by, -sep + 0.36 + thrust);
        a.mesh.scale.setScalar(0.45 + 0.58 * loadRamp);
      }

      camera.position.set(lerp(0.55, 0.35, lt / 4.4), lerp(0.38, 0.22, lt / 4.4), lerp(7.0, 6.25, lt / 4.4));
      camera.lookAt(0, 0.08, -0.15);
    }

    // =================== SHOT 5 (18.55 - 23.35s): HERO OUTER PANE SHATTER + EMERALD BACKUP! ===================
    else if (time < 23.35) {
      const cracked = time >= 19.65;
      const backupLock = smoothstep(21.15, 22.05, time);
      const lt = time - 18.55;

      // Dramatic dark charcoal contrast when Outer Pane shatters, warming slightly as Middle Backup holds!
      const bgLerp = cracked ? (1.0 - backupLock * 0.38) : smoothstep(18.55, 19.60, time) * 0.72;
      scene.background.setRGB(
        lerp(0.84, 0.08, bgLerp),
        lerp(0.88, 0.11, bgLerp),
        lerp(0.93, 0.17, bgLerp),
      );
      cabinWallGroup.visible = false;
      skyPlane.visible = false;
      outsideWing.visible = false;
      studioFloor.visible = true;
      frameGroup.visible = true;
      airInst.visible = true;
      arrowsGroup.visible = true;

      const sep = 1.08;
      outerPaneGroup.position.set(0, 0, -sep);
      middlePaneGroup.position.set(0, 0, 0);
      innerPaneGroup.position.set(0, 0, sep);
      outerGlassMat.opacity = 0.36;
      middleGlassMat.opacity = 0.32;

      windowAssembly.position.set(0, 0.12, 0);
      // ROTATE TO HERO OUTER-SIDE ANGLE (+2.42 rad = ~139°) SO THE SHATTERING OUTER PANE FACES CAMERA DIRECTLY!
      windowAssembly.rotation.set(0.10, lerp(2.48, 2.28, lt / 4.8), 0);

      if (!cracked) {
        const pulse = 0.5 + 0.5 * Math.sin(lt * 18.0);
        alarmLight.intensity = 22 * pulse;
        outerGlassMat.emissive.copy(cRed);
        outerGlassMat.emissiveIntensity = 0.45 + 0.45 * pulse;
        outerRimMat.color.copy(cRed);
        outerRimMat.emissive.copy(cRed);
        outerRimMat.emissiveIntensity = 1.3 + 0.8 * pulse;
      } else {
        const ct = time - 19.65;
        // Bold razor-sharp spiderweb fracture right on the camera-facing Outer Pane!
        crackMat.opacity = clamp01(ct / 0.06) * (1.0 - smoothstep(1.5, 2.6, ct) * 0.25);
        alarmLight.intensity = Math.max(0, 36 * Math.exp(-ct * 1.4));
        outerGlassMat.emissive.copy(cRed);
        outerGlassMat.emissiveIntensity = Math.max(0.22, 0.95 * Math.exp(-ct * 1.6));
        outerRimMat.color.copy(cRed);
        outerRimMat.emissive.copy(cRed);
        outerRimMat.emissiveIntensity = 1.4;

        // Outer pane tilts outward as it gives way!
        const breakShift = easeOutCubic(ct / 1.3);
        outerPaneGroup.position.z = -sep - breakShift * 0.35;
        outerPaneGroup.rotation.y = -breakShift * 0.16;
        outerPaneGroup.rotation.z = breakShift * 0.07;

        // 32 Glittering Flying Acrylic Shards burst STRAIGHT OUTWARD toward viewer!
        shardInst.visible = true;
        for (let i = 0; i < SHARD_COUNT; i++) {
          const s = shardSeeds[i];
          const px = s.ox + s.vx * ct;
          const py = s.oy + s.vy * ct - 1.6 * ct * ct;
          const pz = -sep + s.vz * ct;
          const fade = 1.0 - smoothstep(1.3, 2.5, ct);
          dummy.position.set(px, py, pz);
          dummy.rotation.set(s.rx * ct, s.ry * ct, s.rx * 0.5 * ct);
          dummy.scale.setScalar(Math.max(0.001, s.sc * fade));
          dummy.updateMatrix();
          shardInst.setMatrixAt(i, dummy.matrix);
        }
        shardInst.instanceMatrix.needsUpdate = true;

        // Middle Safety Pane right behind it lights up EMERALD GREEN BACKUP SHIELD!
        const flex = Math.sin(clamp01(ct / 0.45) * Math.PI) * 0.05;
        middlePaneGroup.position.z = -flex;
        shieldLight.intensity = 28 * backupLock;
        middleGlassMat.emissive.copy(cEmerald);
        middleGlassMat.emissiveIntensity = 0.48 * backupLock;
        middleRimMat.color.lerpColors(cCyan, cEmerald, backupLock);
        middleRimMat.emissive.lerpColors(cCyan, cEmerald, backupLock);
        middleRimMat.emissiveIntensity = 0.55 + 1.65 * backupLock;
      }

      const pCol = cracked ? cRed.clone().lerp(cEmerald, backupLock) : cAmber;
      airMat.color.copy(pCol);
      airMat.emissive.copy(pCol);
      for (let i = 0; i < AIR_COUNT; i++) {
        const s = airSeeds[i];
        const u = (s.phase + lt * (cracked ? 0.95 : 0.65)) % 1.0;
        const zTarget = cracked ? 0.08 : -sep + 0.14;
        const z = lerp(sep + 0.35, zTarget, easeOutCubic(u));
        const x = lerp(s.sx, s.ex * 0.7, u);
        const y = lerp(s.sy, s.ey * 0.7, u);
        dummy.position.set(x, y, z);
        dummy.scale.setScalar(Math.max(0.01, s.rad * Math.sin(u * Math.PI)));
        dummy.updateMatrix();
        airInst.setMatrixAt(i, dummy.matrix);
      }
      airInst.instanceMatrix.needsUpdate = true;

      arrowMat.color.copy(cracked ? cRed.clone().lerp(cEmerald, backupLock) : cRed);
      arrowMat.emissive.copy(arrowMat.color);
      for (let i = 0; i < arrowMeshes.length; i++) {
        const a = arrowMeshes[i];
        const thrust = Math.sin(lt * 9.0 + i) * 0.06;
        const az = cracked ? 0.36 + thrust : -sep + 0.36 + thrust;
        a.mesh.position.set(a.bx * 0.85, a.by * 0.85, az);
        a.mesh.scale.setScalar(0.95);
      }

      let shakeX = 0;
      let shakeY = 0;
      if (cracked) {
        const ct = time - 19.65;
        const amp = 0.16 * Math.exp(-ct * 7.5);
        shakeX = Math.sin(ct * 82.0) * amp;
        shakeY = Math.cos(ct * 97.0) * amp;
      }
      camera.position.set(-0.18 + shakeX, 0.24 + shakeY, lerp(7.35, 7.65, lt / 4.8));
      camera.lookAt(-0.12, 0.12, -0.2);
    }

    // =================== SHOT 6 (23.35 - 26.25s): MACRO FROST & MOISTURE VENTING ===================
    else if (time < 26.25) {
      scene.background.setHex(0xd8e8f8);
      cabinWallGroup.visible = false;
      skyPlane.visible = true;
      outsideWing.visible = false;
      studioFloor.visible = false;
      frameGroup.visible = true;
      airInst.visible = true;

      const lt = time - 23.35;
      const clearP = easeInOutCubic((lt - 0.30) / 2.25);

      windowAssembly.position.set(0, 0, 0);
      windowAssembly.rotation.set(0.02, lerp(-0.15, 0.05, lt / 2.9), 0);
      outerPaneGroup.position.set(0, 0, -0.22);
      middlePaneGroup.position.set(0, 0, 0);
      innerPaneGroup.position.set(0, 0, 0.22);

      // Rich visible white crystalline frost clearing downward to reveal vivid azure sky & clouds!
      frostMat.opacity = lerp(0.96, 0.0, clearP);
      frostOverlay.position.y = lerp(0.0, -0.58, clearP);

      airMat.color.copy(cFrost);
      airMat.emissive.copy(cCyan);
      airMat.emissiveIntensity = 0.9;
      for (let i = 0; i < AIR_COUNT; i++) {
        const s = airSeeds[i];
        if (i >= 70) {
          dummy.scale.setScalar(0.0001);
          dummy.updateMatrix();
          airInst.setMatrixAt(i, dummy.matrix);
          continue;
        }
        const u = (s.phase + lt * 0.65) % 1.0;
        const x = lerp(s.sx * 0.78, 0.0, easeInOutCubic(u));
        const y = lerp(0.85 - s.phase * 1.1, -0.82, easeInOutCubic(u));
        const z = lerp(-0.12, 0.18, smoothstep(0.65, 1.0, u));
        const sc = s.rad * 0.80 * (1.0 - clearP * 0.50) * Math.sin(u * Math.PI);
        dummy.position.set(x, y, z);
        dummy.scale.setScalar(Math.max(0.001, sc));
        dummy.updateMatrix();
        airInst.setMatrixAt(i, dummy.matrix);
      }
      airInst.instanceMatrix.needsUpdate = true;

      camera.position.set(lerp(0.16, 0.02, lt / 2.9), lerp(-0.32, -0.55, lt / 2.9), lerp(2.70, 2.30, lt / 2.9));
      camera.lookAt(0, -0.58, 0);
    }

    // =================== SHOT 7 (26.25 - 30.00s): HERO LOCK-IN & SUNLIT CABIN PULL-BACK ===================
    else {
      scene.background.setHex(0xd8e2ee);
      const lt = time - 26.25;
      const lockP = easeInOutCubic(lt / 0.85);
      const pullP = easeOutCubic(lt / 3.4);

      cabinWallGroup.visible = true;
      skyPlane.visible = true;
      outsideWing.visible = true;
      studioFloor.visible = false;
      frameGroup.visible = false;
      shadeGroup.visible = false;

      windowAssembly.position.set(0, 0, 0);
      windowAssembly.rotation.set(0, 0, 0);
      outerPaneGroup.position.set(0, 0, lerp(-0.45, -0.14, lockP));
      middlePaneGroup.position.set(0, 0, 0.02);
      innerPaneGroup.position.set(0, 0, lerp(0.45, 0.16, lockP));

      targetRingMat.color.copy(cCyan);
      targetRingMat.opacity = (1.0 - smoothstep(1.8, 3.0, lt)) * 0.82;
      targetRing.scale.setScalar(1.06 + 0.08 * Math.sin(lt * 8));

      outsideWing.position.y = Math.sin(time * 1.4) * 0.03;

      camera.position.set(lerp(0.05, 0.56, pullP), lerp(-0.62, 0.06, pullP), lerp(2.35, 5.85, pullP));
      camera.lookAt(lerp(0, -0.14, pullP), lerp(-0.68, -0.06, pullP), 0);
    }

    renderer.render(scene, camera);
  }

  return { renderAt };
}
