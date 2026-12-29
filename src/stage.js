// RelicShift home: one cinematic object per chapter. A glass monolith for the company, then each product as a
// floating glass device showing its own screen. Scroll moves the camera from object to object. Bundled with three.js (MIT).
import {
  WebGLRenderer, Scene, PerspectiveCamera, FogExp2, Group, Vector3, Color, BufferGeometry, Float32BufferAttribute,
  Points, PointsMaterial, CanvasTexture, Mesh, MeshBasicMaterial, MeshPhysicalMaterial, PlaneGeometry, PMREMGenerator,
  SRGBColorSpace, ACESFilmicToneMapping, Vector2, Raycaster
} from 'three';
import { RoomEnvironment } from 'three/addons/environments/RoomEnvironment.js';
import { RoundedBoxGeometry } from 'three/addons/geometries/RoundedBoxGeometry.js';

const smooth = t => t * t * t * (t * (t * 6 - 15) + 10);
const clamp01 = v => Math.min(1, Math.max(0, v));
const INK = '#14161B', BLUE = '#2438D6', SOFT = '#E8EBF8';

/* ---------- Screens: each product's interface, drawn step by step ---------- */
const SPECS = [
  { type: 'admin', url: 'yourshop.in/wp-admin', menu: 'GST Returns', title: 'GST Returns', pill: 'November',
    rows: ['4A  B2B invoices', '7  B2C (others)', '9B  Credit notes', '12  HSN summary', '13  Documents issued'], ok: 'Ready',
    button: 'Download GSTR-1 JSON', chip: ['GSTR-1 file, November', 'Ready to upload on the GST portal'] },
  { type: 'admin', url: 'yourshop.in/wp-admin', menu: 'E-invoices', title: 'E-invoices', pill: 'This period',
    rows: ['Invoice INV/26/0381', 'Invoice INV/26/0382', 'Credit note CN/26/0017', 'Invoice INV/26/0384', 'Invoice INV/26/0385'], ok: 'IRN saved',
    button: 'Import portal results', chip: ['IRN and signed QR saved', 'Printed on every tax invoice'] },
  { type: 'admin', url: 'yourshop.in/wp-admin', menu: 'E-way bills', title: 'E-way bills', pill: 'Saved transporter',
    rows: ['Order 1042 · Kochi', 'Order 1043 · Chennai', 'Order 1046 · Pune', 'Order 1049 · Jaipur', 'Order 1051 · Surat'], ok: 'Selected',
    button: 'Download bulk JSON', chip: ['Bulk e-way bill file', 'Upload under e-Waybill › Generate Bulk'] },
  { type: 'checkout' },
  { type: 'popup', url: 'api.example.com', title: 'HeaderGlass', pill: 'Profile: Staging API',
    rows: [['Authorization', 'Bearer ••••••'], ['X-Env', 'staging'], ['Cache-Control', 'no-cache']], chip: 'Only on api.example.com' },
  { type: 'popup', url: 'edge://newtab', title: 'Tabsure', pill: 'Save session',
    rows: [['Research', '24 tabs'], ['Client project', '12 tabs'], ['Reading list', '8 tabs']], chip: 'Backup saved to your Downloads folder' },
  { type: 'pack' },
];
const STEPS = SPECS.map(s => s.type === 'admin' ? 7 : s.type === 'checkout' ? 5 : s.type === 'popup' ? 5 : 4);

function rr(g, x, y, w, h, r) { g.beginPath(); g.roundRect(x, y, w, h, r); }
function chrome(g, W, H, url) {
  g.fillStyle = '#FBFAF7'; g.fillRect(0, 0, W, H);
  g.fillStyle = '#F1EEE8'; g.fillRect(0, 0, W, 70);
  g.fillStyle = '#D6CFC2'; [34, 60, 86].forEach(x => { g.beginPath(); g.arc(x, 35, 8, 0, 7); g.fill(); });
  g.fillStyle = '#fff'; rr(g, 120, 16, 560, 38, 19); g.fill(); g.strokeStyle = '#E6E1D7'; g.lineWidth = 2; g.stroke();
  g.fillStyle = '#7A7F88'; g.font = '500 22px "Instrument Sans", system-ui, sans-serif'; g.fillText(url, 142, 43);
}
function pill(g, x, y, text, on) {
  g.font = '600 22px "Instrument Sans", system-ui, sans-serif';
  const w = g.measureText(text).width + 32;
  g.fillStyle = on ? SOFT : '#F1EEE8'; rr(g, x - w, y - 22, w, 40, 12); g.fill();
  g.fillStyle = on ? BLUE : '#9A9488'; g.fillText(text, x - w + 16, y + 6);
}
function drawScreen(g, W, H, spec, step) {
  const F = '"Instrument Sans", system-ui, sans-serif';
  if (spec.type === 'admin') {
    chrome(g, W, H, spec.url);
    g.fillStyle = '#23262D'; g.fillRect(0, 70, 250, H - 70);
    ['Dashboard', 'Orders', 'Products', 'GST Returns', 'E-way bills', 'E-invoices', 'Settings'].forEach((t, i) => {
      if (t === spec.menu) { g.fillStyle = BLUE; g.fillRect(0, 98 + i * 58, 250, 50); }
      g.fillStyle = t === spec.menu ? '#fff' : '#9AA0AA'; g.font = `500 22px ${F}`; g.fillText(t, 30, 131 + i * 58);
    });
    g.fillStyle = INK; g.font = `600 40px Archivo, ${F}`; g.fillText(spec.title, 300, 145);
    g.font = `500 22px ${F}`; const pw = g.measureText(spec.pill).width + 36;
    g.fillStyle = '#fff'; rr(g, W - 50 - pw, 110, pw, 46, 10); g.fill(); g.strokeStyle = '#D9D3C8'; g.stroke();
    g.fillStyle = '#3A3F48'; g.fillText(spec.pill, W - 32 - pw, 141);
    g.fillStyle = '#fff'; rr(g, 300, 185, W - 350, spec.rows.length * 70, 16); g.fill(); g.strokeStyle = '#E6E1D7'; g.stroke();
    spec.rows.forEach((t, i) => {
      const y = 185 + i * 70, on = step > i;
      if (i) { g.fillStyle = '#EFEBE4'; g.fillRect(300, y, W - 350, 2); }
      g.fillStyle = on ? INK : '#9A9EA6'; g.font = `500 25px ${F}`; g.fillText(t, 330, y + 44);
      pill(g, W - 70, y + 36, on ? spec.ok : 'Waiting', on);
    });
    const by = 185 + spec.rows.length * 70 + 34;
    g.font = `600 24px ${F}`; const bw = g.measureText(spec.button).width + 56;
    g.fillStyle = step > spec.rows.length ? BLUE : INK; rr(g, 300, by, bw, 60, 14); g.fill();
    g.fillStyle = '#fff'; g.fillText(spec.button, 328, by + 39);
    if (step > spec.rows.length + 1) {
      g.fillStyle = SOFT; rr(g, 300 + bw + 24, by - 4, W - 374 - bw, 68, 14); g.fill();
      g.fillStyle = BLUE; g.font = `600 22px ${F}`; g.fillText(spec.chip[0], 300 + bw + 48, by + 26);
      g.fillStyle = '#3A3F48'; g.font = `500 18px ${F}`; g.fillText(spec.chip[1], 300 + bw + 48, by + 52);
    }
  } else if (spec.type === 'checkout') {
    chrome(g, W, H, 'yourshop.in/checkout');
    const x = 300, w = W - 600;
    g.fillStyle = INK; g.font = `600 40px Archivo, ${F}`; g.fillText('Checkout', x, 145);
    g.fillStyle = '#3A3F48'; g.font = `500 22px ${F}`; g.fillText('Total ₹1,250', x + w - 140, 145);
    const field = (y, label, val, on) => {
      g.fillStyle = '#fff'; rr(g, x, y, w, 62, 12); g.fill(); g.strokeStyle = on ? BLUE : '#D9D3C8'; g.lineWidth = 2; g.stroke();
      g.fillStyle = '#3A3F48'; g.font = `500 22px ${F}`; g.fillText(label, x + 22, y + 39);
      if (on) { g.fillStyle = INK; g.font = `600 22px ${F}`; g.fillText(val, x + w - 22 - g.measureText(val).width, y + 39); }
    };
    field(180, 'PIN code', '682001', step >= 1); field(256, 'City, state', 'Kochi, Kerala', step >= 2);
    const opt = (y, label, on) => {
      g.fillStyle = on ? '#F6F7FE' : '#fff'; rr(g, x, y, w, 62, 12); g.fill(); g.strokeStyle = on ? BLUE : '#D9D3C8'; g.stroke();
      g.beginPath(); g.arc(x + 32, y + 31, 11, 0, 7); g.lineWidth = on ? 8 : 2; g.strokeStyle = on ? BLUE : '#BDB5A6'; g.stroke(); g.lineWidth = 2;
      g.fillStyle = INK; g.font = `500 22px ${F}`; g.fillText(label, x + 58, y + 39);
    };
    opt(346, 'Pay online now', false); opt(422, 'Cash on delivery', step >= 3);
    if (step >= 4) { g.fillStyle = '#F6F7FE'; g.fillRect(x, 504, w, 62); g.fillStyle = BLUE; g.fillRect(x, 504, 6, 62);
      g.fillStyle = INK; g.font = `500 22px ${F}`; g.fillText('Pay ₹200 online now and ₹1,050 to the courier.', x + 26, 543); }
    g.fillStyle = step >= 5 ? BLUE : INK; rr(g, x, 600, w, 64, 14); g.fill();
    g.fillStyle = '#fff'; g.font = `600 24px ${F}`; g.fillText('Pay advance and place order', x + 28, 641);
  } else if (spec.type === 'popup') {
    chrome(g, W, H, spec.url);
    g.fillStyle = '#E2DDD3'; [[60, 140, 380, 30], [60, 200, 460, 18], [60, 236, 420, 18], [60, 272, 470, 18], [60, 330, 300, 18], [60, 366, 440, 18]].forEach(([a, b, c, d]) => { rr(g, a, b, c, d, 8); g.fill(); });
    const px = W - 640, py = 110, pw = 590;
    g.fillStyle = 'rgba(20,22,40,.12)'; rr(g, px + 6, py + 14, pw, 600, 26); g.fill();
    g.fillStyle = '#fff'; rr(g, px, py, pw, 600, 26); g.fill(); g.strokeStyle = '#E1DBD0'; g.stroke();
    g.fillStyle = INK; g.font = `600 34px Archivo, ${F}`; g.fillText(spec.title, px + 34, py + 66);
    g.fillStyle = step >= 1 ? BLUE : '#D6CFC2'; rr(g, px + pw - 104, py + 38, 70, 38, 19); g.fill();
    g.fillStyle = '#fff'; g.beginPath(); g.arc(step >= 1 ? px + pw - 53 : px + pw - 85, py + 57, 14, 0, 7); g.fill();
    g.fillStyle = '#F1EEE8'; rr(g, px + 34, py + 100, pw - 68, 50, 12); g.fill();
    g.fillStyle = '#3A3F48'; g.font = `500 22px ${F}`; g.fillText(spec.pill, px + 54, py + 133);
    spec.rows.forEach(([k, v], i) => {
      if (step < i + 2) return;
      const y = py + 176 + i * 84;
      g.strokeStyle = '#EFEBE4'; rr(g, px + 34, y, pw - 68, 66, 12); g.stroke();
      g.fillStyle = BLUE; g.font = `600 22px ui-monospace, Menlo, Consolas, monospace`; g.fillText(k, px + 56, y + 41);
      g.fillStyle = INK; g.font = `500 22px ui-monospace, Menlo, Consolas, monospace`; g.fillText(v, px + pw - 56 - g.measureText(v).width, y + 41);
    });
    if (step >= 5) { g.fillStyle = SOFT; rr(g, px + 34, py + 440, pw - 68, 62, 12); g.fill();
      g.fillStyle = BLUE; g.font = `600 21px ${F}`; g.fillText(spec.chip, px + 56, py + 479); }
  } else {
    chrome(g, W, H, 'yourshop.in/wp-admin');
    ['GSTR-1 Ready', 'E-Invoice Ready', 'EWB Ready'].forEach((t, i) => {
      const x = 120 + i * 360, y = 220, on = step > i, k = step >= 4;
      g.fillStyle = '#fff'; rr(g, x, y, 300, 300, 34); g.fill(); g.lineWidth = k ? 4 : 2; g.strokeStyle = k ? BLUE : '#E1DBD0'; g.stroke(); g.lineWidth = 2;
      g.globalAlpha = on ? 1 : 0.35; g.fillStyle = INK; g.font = `600 30px Archivo, ${F}`; g.fillText(t, x + 30, y + 64);
      g.fillStyle = k ? BLUE : '#9A9488'; g.font = `500 22px ${F}`; g.fillText(k ? 'Pro unlocked' : 'Pro', x + 30, y + 264); g.globalAlpha = 1;
    });
    if (step >= 4) { g.fillStyle = BLUE; rr(g, W / 2 - 170, 600, 340, 66, 33); g.fill();
      g.fillStyle = '#fff'; g.font = `600 26px ${F}`; g.fillText('One licence key', W / 2 - 100, 642); }
  }
}

function soft(size = 128, inner = 'rgba(160,178,255,.9)') {
  const c = document.createElement('canvas'); c.width = c.height = size;
  const g = c.getContext('2d'), r = size / 2, grd = g.createRadialGradient(r, r, 0, r, r, r);
  grd.addColorStop(0, inner); grd.addColorStop(1, 'rgba(160,178,255,0)');
  g.fillStyle = grd; g.fillRect(0, 0, size, size);
  const t = new CanvasTexture(c); t.colorSpace = SRGBColorSpace; return t;
}
function markTexture() {
  const c = document.createElement('canvas'); c.width = c.height = 512; const g = c.getContext('2d');
  g.strokeStyle = 'rgba(243,244,248,.95)'; g.lineWidth = 14; rr(g, 96, 96, 230, 230, 22); g.stroke();
  g.fillStyle = 'rgba(122,142,255,.95)'; rr(g, 186, 186, 230, 230, 22); g.fill();
  const t = new CanvasTexture(c); t.colorSpace = SRGBColorSpace; return t;
}

export function start({ canvas, S, onFail }) {
  let renderer;
  try { renderer = new WebGLRenderer({ canvas, antialias: true, alpha: true, powerPreference: 'high-performance' }); }
  catch (e) { onFail && onFail(); return () => {}; }
  let dpr = Math.min(window.devicePixelRatio || 1, 1.75);
  renderer.setPixelRatio(dpr); renderer.setClearColor(0x000000, 0);
  renderer.outputColorSpace = SRGBColorSpace; renderer.toneMapping = ACESFilmicToneMapping; renderer.toneMappingExposure = 1.05;

  const scene = new Scene();
  scene.fog = new FogExp2(0x0B1026, 0.03);
  const pmrem = new PMREMGenerator(renderer);
  scene.environment = pmrem.fromScene(new RoomEnvironment(), 0.04).texture;
  const camera = new PerspectiveCamera(36, 1, 0.1, 300);

  // Positions of the chapters' objects: a gentle path receding into the night.
  const P = [];
  for (let i = 0; i < 8; i++) P.push(new Vector3(i === 0 ? 0 : Math.sin(i * 1.15) * 6.5, 0, -i * 17));

  const glass = new MeshPhysicalMaterial({ color: 0xDDE4FF, metalness: 0, roughness: 0.12, transmission: 1, thickness: 0.8, ior: 1.42,
    clearcoat: 1, clearcoatRoughness: 0.08, envMapIntensity: 1.2, transparent: true, opacity: 1 });

  // Chapter 0: the RelicShift monolith, a pane of glass with the mark inside.
  const objs = [];
  {
    const g = new Group(); g.position.copy(P[0]);
    const slab = new Mesh(new RoundedBoxGeometry(2.9, 4.1, 0.55, 8, 0.22), glass);
    const mark = new Mesh(new PlaneGeometry(2.2, 2.2), new MeshBasicMaterial({ map: markTexture(), transparent: true, toneMapped: false, depthWrite: false }));
    mark.position.z = 0.02;
    g.add(mark, slab); scene.add(g);
    objs.push({ g, base: -0.35, hit: slab });
  }
  // Chapters 1 to 7: a floating glass device per product, its screen playing.
  const screens = [];
  SPECS.forEach((spec, i) => {
    const g = new Group(); g.position.copy(P[i + 1]);
    const frame = new Mesh(new RoundedBoxGeometry(5.4, 3.75, 0.24, 6, 0.18), glass);
    const c = document.createElement('canvas'); c.width = 1280; c.height = 860;
    const tex = new CanvasTexture(c); tex.colorSpace = SRGBColorSpace; tex.anisotropy = 8;
    const screen = new Mesh(new PlaneGeometry(5.0, 3.36), new MeshBasicMaterial({ map: tex, toneMapped: false }));
    screen.position.z = 0.135;
    g.add(frame, screen); scene.add(g);
    const sc = { c, g2: c.getContext('2d'), tex, spec, step: STEPS[i], max: STEPS[i], t: 0 };
    drawScreen(sc.g2, 1280, 860, spec, sc.step); tex.needsUpdate = true;
    screens.push(sc);
    objs.push({ g, base: -0.32, hit: frame, screen });
  });

  // Light pool under each object, and a fine mist of dust.
  const poolTex = soft(256, 'rgba(120,145,255,.55)');
  P.forEach(p => {
    const pool = new Mesh(new PlaneGeometry(12, 12), new MeshBasicMaterial({ map: poolTex, transparent: true, depthWrite: false, toneMapped: false }));
    pool.rotation.x = -Math.PI / 2; pool.position.set(p.x, -2.7, p.z); scene.add(pool);
  });
  {
    const n = 900, a = new Float32Array(n * 3);
    for (let i = 0; i < n; i++) { a[i * 3] = (Math.random() - 0.5) * 60; a[i * 3 + 1] = Math.random() * 14 - 3; a[i * 3 + 2] = 8 - Math.random() * 140; }
    const g = new BufferGeometry(); g.setAttribute('position', new Float32BufferAttribute(a, 3));
    scene.add(new Points(g, new PointsMaterial({ size: 0.05, color: 0xB8C4F5, transparent: true, opacity: 0.7, depthWrite: false, map: soft(64, 'rgba(255,255,255,1)') })));
  }

  // Camera, damped so the motion stays calm.
  const camPos = new Vector3(), camFocus = new Vector3(), tPos = new Vector3(), tFocus = new Vector3(), off = new Vector3();
  let W = 1, H = 1, portrait = false;
  function keyPos(i, out) { return out.copy(P[i]).add(off.set(portrait ? 0 : 0.8, 0.45, portrait ? 13.5 : (i === 0 ? 9.5 : 10.5))); }
  function resize() {
    const r = canvas.getBoundingClientRect(); W = Math.max(1, r.width); H = Math.max(1, r.height);
    portrait = W / H < 1.05;
    renderer.setSize(W, H, false); camera.aspect = W / H;
    if (portrait) camera.setViewOffset(W, H, 0, -H * 0.17, W, H); else camera.setViewOffset(W, H, -W * 0.21, 0, W, H);
    camera.updateProjectionMatrix();
  }
  const ro = new ResizeObserver(resize); ro.observe(canvas); resize();
  keyPos(0, camPos); camFocus.copy(P[0]);

  const ray = new Raycaster(), mouse = new Vector2(), tilt = new Vector2(); let pointer = false;
  function onMove(e) {
    const r = canvas.getBoundingClientRect();
    mouse.set(((e.clientX - r.left) / r.width) * 2 - 1, -((e.clientY - r.top) / r.height) * 2 + 1); pointer = true;
  }
  function onClick() { if (hovered >= 0 && S.onOpen) S.onOpen(hovered); }
  window.addEventListener('pointermove', onMove, { passive: true });
  canvas.addEventListener('click', onClick);

  let visible = !document.hidden, inView = true, raf = 0, last = performance.now(), time = 0, frames = 0, slow = 0, hovered = -1;
  const io = new IntersectionObserver(es => { inView = es[0].isIntersecting; kick(); }, { rootMargin: '100px' }); io.observe(canvas);
  const onVis = () => { visible = !document.hidden; kick(); }; document.addEventListener('visibilitychange', onVis);
  function kick() { if (!raf && visible && inView) { last = performance.now(); raf = requestAnimationFrame(frame); } }

  function frame(now) {
    raf = 0; if (!visible || !inView) return;
    const dt = Math.min(0.05, (now - last) / 1000); last = now; time += dt;
    frames++; if (dt > 0.034) slow++;
    if (frames === 90 && slow > 45) {            // a slow device: lighter rendering
      if (dpr > 1) { dpr = 1; renderer.setPixelRatio(1); resize(); }
      else { glass.transmission = 0; glass.opacity = 0.35; glass.needsUpdate = true; }
    }
    const x = clamp01(S.x / 7) * 7, i = Math.min(6, Math.floor(x)), f = smooth(x - i);
    keyPos(i, tPos); const b = keyPos(i + 1, new Vector3());
    tPos.lerp(b, f); tPos.y += Math.sin(Math.PI * f) * 1.6; tPos.x += Math.sin(Math.PI * f) * (i % 2 ? -3 : 3);
    tFocus.lerpVectors(P[i], P[i + 1], f);
    tilt.lerp(pointer ? mouse : tilt.set(0, 0), 1 - Math.exp(-dt * 2));
    const k = 1 - Math.exp(-dt * 3);
    camPos.lerp(tPos, k); camFocus.lerp(tFocus, k);
    camera.position.copy(camPos); camera.position.x += tilt.x * 0.35; camera.position.y += tilt.y * 0.2; camera.lookAt(camFocus);

    // Hover: the object turns to face you and lifts a little.
    hovered = -1;
    if (pointer) {
      ray.setFromCamera(mouse, camera);
      const near = objs.filter((o, j) => Math.abs(j - x) < 0.6);
      const hit = ray.intersectObjects(near.map(o => o.hit), false)[0];
      if (hit) hovered = objs.findIndex(o => o.hit === hit.object);
    }
    canvas.style.cursor = hovered > 0 ? 'pointer' : '';
    objs.forEach((o, j) => {
      const d = Math.abs(j - x); o.g.visible = d < 1.6;
      if (!o.g.visible) return;
      const h = j === hovered ? 1 : 0; o.h = (o.h || 0) + (h - (o.h || 0)) * k;
      o.g.rotation.y = o.base * (1 - o.h) + Math.sin(time * 0.35 + j) * 0.06;
      o.g.rotation.x = Math.sin(time * 0.27 + j) * 0.03;
      o.g.position.y = P[j].y + Math.sin(time * 0.6 + j) * 0.12 + o.h * 0.25;
    });

    // The screen in front plays its task.
    const cur = Math.round(x) - 1;
    screens.forEach((sc, j) => {
      if (j !== cur) { if (sc.step !== sc.max) { sc.step = sc.max; drawScreen(sc.g2, 1280, 860, sc.spec, sc.step); sc.tex.needsUpdate = true; } return; }
      sc.t += dt;
      if (sc.t > (sc.step === 0 ? 0.7 : 1.0)) {
        sc.t = 0; sc.step = sc.step >= sc.max + 2 ? 0 : sc.step + 1;
        if (sc.step <= sc.max) { drawScreen(sc.g2, 1280, 860, sc.spec, Math.min(sc.step, sc.max)); sc.tex.needsUpdate = true; }
      }
    });

    renderer.render(scene, camera);
    raf = requestAnimationFrame(frame);
  }
  if (document.fonts && document.fonts.ready) document.fonts.ready.then(() => screens.forEach(sc => { drawScreen(sc.g2, 1280, 860, sc.spec, sc.step); sc.tex.needsUpdate = true; }));
  kick();

  return function stop() {
    cancelAnimationFrame(raf); raf = 0; ro.disconnect(); io.disconnect();
    window.removeEventListener('pointermove', onMove); canvas.removeEventListener('click', onClick);
    document.removeEventListener('visibilitychange', onVis); pmrem.dispose(); renderer.dispose();
  };
}
