// The ride: a gold wireframe campus at night. Scrolling drives the camera from the
// hostel gate past six stations. three.js from a CDN (import map in the page), no build step.
import * as THREE from 'three';
import { EffectComposer } from 'three/addons/postprocessing/EffectComposer.js';
import { RenderPass } from 'three/addons/postprocessing/RenderPass.js';
import { UnrealBloomPass } from 'three/addons/postprocessing/UnrealBloomPass.js';
import { OutputPass } from 'three/addons/postprocessing/OutputPass.js';

const sec = document.querySelector('.jr');
const canvas = sec && sec.querySelector('.jr-gl');
const still = matchMedia('(prefers-reduced-motion: reduce)').matches;
const small = innerWidth < 800;

// ---------- overlay: board clock, chapters, station line, speed, HUD ----------
const chapters = [...sec.querySelectorAll('.jc')];
const arts = [...sec.querySelectorAll('.jart')];
const stops = [...sec.querySelectorAll('.jr-line li')];
const prog = sec.querySelector('.jr-prog');
const kmEl = sec.querySelector('.jr-km'), kmhEl = sec.querySelector('.jr-kmh');
const geo = sec.querySelector('.jr-geo'), alt = sec.querySelector('.jr-alt');
const clock = sec.querySelector('.jb-clock'), dep = sec.querySelector('.jb-dep'), to = sec.querySelector('.jb-to'), no = sec.querySelector('.jb-no');
const NAMES = [...sec.querySelectorAll('.jr-line li')].map(li => li.dataset.name);
const ist = () => new Date().toLocaleTimeString('en-GB', { timeZone: 'Asia/Kolkata', hour12: false });
const tick = () => { const t = ist(); clock.textContent = t; dep.textContent = t.slice(0, 5); };
tick(); setInterval(tick, 1000);

// split-flap destination: one tile per letter, each tile shuffles before it settles
const CELLS = 13;
to.innerHTML = '<span></span>'.repeat(CELLS);
const cells = [...to.children];
const A = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789';
const flap = text => {
  const t = text.padEnd(CELLS, ' ').slice(0, CELLS);
  cells.forEach((c, i) => {
    let n = still ? 0 : 3 + i;
    const step = () => {
      if (n-- > 0) { c.textContent = A[(Math.random() * A.length) | 0]; c.classList.add('f'); setTimeout(step, 45); }
      else { c.textContent = t[i] === ' ' ? '' : t[i]; c.classList.remove('f'); }
    };
    step();
  });
};
flap(NAMES[0]);
sec.dataset.k = 0;

const N = chapters.length - 1;
let p = 0, shown = 0, lastY = scrollY, lastT = performance.now(), speed = 0;
const progress = () => Math.min(1, Math.max(0, -sec.getBoundingClientRect().top / (sec.offsetHeight - innerHeight)));
const update = () => {
  p = progress();
  const k = Math.min(N, Math.round(p * N));
  if (k !== shown) {
    chapters[shown].classList.remove('on'); chapters[k].classList.add('on'); shown = k;
    sec.dataset.k = k;
    arts.forEach(a => a.classList.toggle('on', +a.dataset.k === k));
    flap(NAMES[k]); no.textContent = String(k + 1).padStart(2, '0');
  }
  stops.forEach((li, i) => { li.classList.toggle('past', i <= p * N + .02); li.classList.toggle('now', i === Math.min(N, Math.round(p * N))); });
  prog.style.transform = `scaleX(${p.toFixed(4)})`;
  kmEl.textContent = (p * 4.2).toFixed(2) + ' KM';
  geo.textContent = `${(16.4632 + p * .0261).toFixed(4)}° N · ${(80.5064 + p * .0193).toFixed(4)}° E`;
  document.documentElement.classList.toggle('on-dark', sec.getBoundingClientRect().bottom > 80);
};
addEventListener('scroll', () => {
  const now = performance.now(), dy = Math.abs(scrollY - lastY), dt = Math.max(16, now - lastT);
  speed = Math.min(80, speed * .6 + (dy / dt) * 18); lastY = scrollY; lastT = now;
  requestAnimationFrame(update);
}, { passive: true });
setInterval(() => { speed *= .85; kmhEl.textContent = Math.round(speed) + ' KM/H'; }, 120);
stops.forEach((li, i) => li.addEventListener('click', () => scrollTo({ top: sec.offsetTop + (i / N) * (sec.offsetHeight - innerHeight), behavior: 'smooth' })));
update();

// ---------- the 3D scene ----------
let renderer;
try { renderer = new THREE.WebGLRenderer({ canvas, antialias: !small, powerPreference: 'high-performance' }); }
catch (e) { sec.classList.add('no-gl'); }
if (renderer) {
  renderer.setPixelRatio(Math.min(devicePixelRatio, small ? 1.25 : 1.6));
  renderer.setClearColor(0x05060A);
  const scene = new THREE.Scene();
  scene.fog = new THREE.FogExp2(0x05060A, 0.0105);
  const cam = new THREE.PerspectiveCamera(60, 1, 0.1, 700);

  const dot = (() => { const c = document.createElement('canvas'); c.width = c.height = 64; const x = c.getContext('2d'); const gr = x.createRadialGradient(32, 32, 0, 32, 32, 32); gr.addColorStop(0, 'rgba(255,240,200,1)'); gr.addColorStop(.3, 'rgba(255,220,150,.4)'); gr.addColorStop(1, 'rgba(255,220,150,0)'); x.fillStyle = gr; x.fillRect(0, 0, 64, 64); return new THREE.CanvasTexture(c); })();
  const GOLD = 0xF2C230, WARM = 0xFFD98A, BLUE = 0x3A6FB8;
  const lineMat = (c, o) => new THREE.LineBasicMaterial({ color: c, transparent: true, opacity: o, depthWrite: false, blending: THREE.AdditiveBlending });
  const ptsMat = (c, s, o) => new THREE.PointsMaterial({ color: c, size: s, map: dot, alphaTest: .01, transparent: true, opacity: o, blending: THREE.AdditiveBlending, depthWrite: false, sizeAttenuation: true });
  const edges = (geo, mat) => new THREE.LineSegments(new THREE.EdgesGeometry(geo), mat);
  const segs = (arr, mat) => new THREE.LineSegments(new THREE.BufferGeometry().setAttribute('position', new THREE.Float32BufferAttribute(arr, 3)), mat);
  const pts = (arr, mat) => new THREE.Points(new THREE.BufferGeometry().setAttribute('position', new THREE.Float32BufferAttribute(arr, 3)), mat);
  const rnd = (a, b) => a + Math.random() * (b - a);
  const LEN = 1180, STEP = LEN / N, Z0 = 40, Z1 = -LEN - 120;

  // ground: blue survey grid plus a fine warm grid near the road
  const g1 = new THREE.GridHelper(1000, 125, BLUE, BLUE); g1.material.transparent = true; g1.material.opacity = .16; g1.position.z = -LEN / 2; scene.add(g1);
  const g2 = new THREE.GridHelper(1000, 500, GOLD, GOLD); g2.material.transparent = true; g2.material.opacity = .035; g2.position.set(0, .005, -LEN / 2); scene.add(g2);

  // road: kerbs, outer edges, sleepers and a dashed glowing centre line
  const road = [];
  for (const x of [-3.2, 3.2]) road.push(x, .02, Z0, x, .02, Z1);
  for (const x of [-4.4, 4.4]) road.push(x, .02, Z0, x, .02, Z1);
  scene.add(segs(road, lineMat(WARM, .85)));
  const sleepers = [], dashes = [];
  for (let z = Z0; z > Z1; z -= 2.2) sleepers.push(-3.2, .02, z, 3.2, .02, z);
  for (let z = Z0; z > Z1; z -= 6) dashes.push(0, .03, z, 0, .03, z - 3);
  scene.add(segs(sleepers, lineMat(GOLD, .12)));
  scene.add(segs(dashes, lineMat(0xFFFFFF, .7)));

  // street lamps: posts, arms and warm heads
  const posts = [], heads = [];
  for (let z = Z0; z > Z1; z -= 14) for (const s of [-1, 1]) {
    const x = s * 7.5;
    posts.push(x, 0, z, x, 4.6, z, x, 4.6, z, x - s * 1.6, 4.9, z);
    heads.push(x - s * 1.6, 4.85, z);
  }
  scene.add(segs(posts, lineMat(GOLD, .35)));
  scene.add(pts(heads, ptsMat(0xFFE7B0, 1.4, 1)));
  const pools = []; for (let i = 0; i < heads.length; i += 3) pools.push(heads[i], .05, heads[i + 2]);
  scene.add(pts(pools, ptsMat(0xFFC860, 5, .18)));

  // campus blocks: every building gets its edges, floor lines, roof masts and lit windows, all merged
  const near = [], far = [], wins = [], masts = [];
  const block = (x, z, w, h, d, out, isFar) => {
    const xs = [x - w / 2, x + w / 2], zs = [z - d / 2, z + d / 2];
    const ring = y => { out.push(xs[0], y, zs[0], xs[1], y, zs[0], xs[1], y, zs[0], xs[1], y, zs[1], xs[1], y, zs[1], xs[0], y, zs[1], xs[0], y, zs[1], xs[0], y, zs[0]); };
    ring(0); ring(h);
    for (const a of xs) for (const b of zs) out.push(a, 0, b, a, h, b);
    if (!isFar) {
      for (let y = 3; y < h - .5; y += 3) ring(y);
      const face = x > 0 ? xs[0] : xs[1];
      for (let y = 1.5; y < h - 1; y += 3) for (let c = zs[0] + 1; c < zs[1] - .5; c += 1.6) if (Math.random() < .38) wins.push(face, y, c);
      if (Math.random() < .35) { const mh = rnd(2, 6); masts.push(x, h, z, x, h + mh, z); }
    }
  };
  const count = small ? 150 : 280;
  for (let i = 0; i < count; i++) {
    const side = i % 2 ? 1 : -1, isFar = Math.random() < .38;
    const w = rnd(5, 12), h = isFar ? rnd(8, 40) : rnd(6, 21), d = rnd(6, 14);
    const x = side * (isFar ? rnd(38, 110) : rnd(14 + w / 2, 30)), z = rnd(Z1, Z0);
    block(x, z, w, h, d, isFar ? far : near, isFar);
  }
  scene.add(segs(near, lineMat(GOLD, .3)));
  scene.add(segs(far, lineMat(GOLD, .1)));
  scene.add(segs(masts, lineMat(WARM, .5)));
  const winMat = ptsMat(0xFFD98A, .5, .85);
  scene.add(pts(wins, winMat));

  // dust in the air for depth
  const dust = [];
  for (let i = 0; i < (small ? 1600 : 4000); i++) dust.push(rnd(-60, 60), rnd(.5, 30), rnd(Z1, Z0));
  const dustPts = pts(dust, ptsMat(0xFFFFFF, .16, .55));
  scene.add(dustPts);

  // landmarks, one per station
  const bright = lineMat(WARM, .95), mid = lineMat(GOLD, .6);
  const at = k => -k * STEP - 30;
  const spin = [];
  // 01 hostel gate: pillars, an arch, a name board and two guard lamps
  {
    const g = new THREE.Group();
    for (const x of [-6, 6]) { const p = edges(new THREE.BoxGeometry(1.6, 11, 1.6, 1, 4, 1), bright); p.position.set(x, 5.5, 0); g.add(p); const cap = edges(new THREE.ConeGeometry(1.4, 1.6, 4), bright); cap.position.set(x, 11.8, 0); cap.rotation.y = Math.PI / 4; g.add(cap); }
    const arch = new THREE.Mesh(new THREE.TorusGeometry(6, .45, 6, 32, Math.PI), new THREE.MeshBasicMaterial({ color: WARM, wireframe: true, transparent: true, opacity: .75 }));
    arch.position.y = 11; g.add(arch);
    const sign = edges(new THREE.BoxGeometry(7.5, 1.8, .3), bright); sign.position.y = 13.4; g.add(sign);
    const fence = []; for (const s of [-1, 1]) for (let x = 7; x < 26; x += 1.4) fence.push(s * x, 0, 0, s * x, 2.6, 0); fence.push(-26, 2.6, 0, -7, 2.6, 0, 7, 2.6, 0, 26, 2.6, 0, -26, 1.3, 0, -7, 1.3, 0, 7, 1.3, 0, 26, 1.3, 0);
    g.add(segs(fence, mid));
    g.position.z = at(0) + 10; scene.add(g);
  }
  // 02 ZenWe: a large wireframe sun with two rings and orbiting points
  {
    const g = new THREE.Group();
    const sun = new THREE.Mesh(new THREE.IcosahedronGeometry(9, 3), new THREE.MeshBasicMaterial({ color: GOLD, wireframe: true, transparent: true, opacity: .45 }));
    const core = new THREE.Mesh(new THREE.SphereGeometry(5, 24, 24), new THREE.MeshBasicMaterial({ color: 0xFFB800, transparent: true, opacity: .16 }));
    const r1 = new THREE.Mesh(new THREE.TorusGeometry(14, .12, 4, 120), new THREE.MeshBasicMaterial({ color: WARM }));
    const r2 = new THREE.Mesh(new THREE.TorusGeometry(17, .06, 4, 120), new THREE.MeshBasicMaterial({ color: 0xE0533D }));
    r1.rotation.x = 1.25; r2.rotation.set(1.1, .5, 0);
    g.add(sun, core, r1, r2); g.position.set(17, 17, at(1) - 16); scene.add(g); spin.push([sun, 0, .1], [r1, 1.25, .04], [r2, 1.1, -.06]);
  }
  // 03 SV Game Zone: two big dice with pips
  {
    [[-15, 10, 0, 7], [-6, 16, -9, 5]].forEach(([x, y, dz, s], i) => {
      const g = new THREE.Group();
      g.add(edges(new THREE.BoxGeometry(s, s, s), lineMat(0xB79BFF, .95)));
      const pip = []; const h = s / 2 + .01; for (const [a, b] of [[0, 0], [-.25, -.25], [.25, .25], [-.25, .25], [.25, -.25]]) pip.push(a * s, b * s, h, -h, a * s, b * s, a * s, h, b * s);
      g.add(pts(pip, ptsMat(0xFFFFFF, 1.2, 1)));
      g.position.set(x, y, at(2) + dz - 10); scene.add(g); spin.push([g, .4 + i * .2, .3 + i * .1]);
    });
  }
  // 04 SV Watcher: cinema screen with scan lines, a play mark and stand
  {
    const g = new THREE.Group();
    g.add(edges(new THREE.BoxGeometry(24, 13, .4), lineMat(0x7FB6FF, .95)));
    const scan = []; for (let y = -6; y <= 6; y += .8) scan.push(-11.6, y, .25, 11.6, y, .25);
    g.add(segs(scan, lineMat(0x58A6FF, .12)));
    const tri = new THREE.BufferGeometry().setFromPoints([new THREE.Vector3(-2.2, 3.2, .3), new THREE.Vector3(3.2, 0, .3), new THREE.Vector3(-2.2, -3.2, .3), new THREE.Vector3(-2.2, 3.2, .3)]);
    g.add(new THREE.Line(tri, lineMat(0xFFFFFF, .95)));
    for (const x of [-7, 7]) { const l = edges(new THREE.BoxGeometry(.5, 10, .5), mid); l.position.set(x, -11.5, 0); g.add(l); }
    g.position.set(17, 16.5, at(3) - 14); g.rotation.y = -.42; scene.add(g);
  }
  const wire = (geo, c, o = .85) => new THREE.Mesh(geo, new THREE.MeshBasicMaterial({ color: c, wireframe: true, transparent: true, opacity: o }));
  // 05 BESTA: a round table set with a plate, cloche and a QR stand
  {
    const g = new THREE.Group();
    const top = wire(new THREE.CylinderGeometry(7, 7, .4, 36, 1), 0xE8A23A); g.add(top);
    const leg = edges(new THREE.CylinderGeometry(.5, 1.6, 7, 8), mid); leg.position.y = -3.7; g.add(leg);
    const cloche = wire(new THREE.SphereGeometry(3, 18, 10, 0, Math.PI * 2, 0, Math.PI / 2), 0xFFD9A0); cloche.position.y = .2; g.add(cloche);
    const plate = new THREE.Mesh(new THREE.TorusGeometry(3.6, .12, 4, 48), new THREE.MeshBasicMaterial({ color: 0xFFFFFF })); plate.rotation.x = Math.PI / 2; plate.position.y = .25; g.add(plate);
    const qr = edges(new THREE.BoxGeometry(2, 2.6, .2), lineMat(0xFFFFFF, .9)); qr.position.set(4.8, 1.5, 0); g.add(qr);
    g.position.set(-15, 9, at(4) - 12); scene.add(g); spin.push([g, .35, .18]);
  }
  // 06 IPL Auction: a cricket ball with its seam and a set of stumps
  {
    const g = new THREE.Group();
    g.add(wire(new THREE.SphereGeometry(5, 20, 14), 0xFF5A4F, .7));
    for (const r of [-.25, .25]) { const s = new THREE.Mesh(new THREE.TorusGeometry(5.05, .08, 4, 64), new THREE.MeshBasicMaterial({ color: 0xFFFFFF })); s.rotation.y = Math.PI / 2 + r; g.add(s); }
    g.position.set(16, 13, at(5) - 14); scene.add(g); spin.push([g, .3, .5]);
    const st = []; for (const x of [-1.4, 0, 1.4]) st.push(-14 + x, 0, at(5) - 6, -14 + x, 7, at(5) - 6); st.push(-15.6, 7.1, at(5) - 6, -12.4, 7.1, at(5) - 6);
    scene.add(segs(st, lineMat(0xFFE7B0, .95)));
  }
  // 07 Code Practice: big floating code brackets and a turning gear
  {
    const g = new THREE.Group();
    const br = []; br.push(-6, 4, 0, -9, 0, 0, -9, 0, 0, -6, -4, 0, 6, 4, 0, 9, 0, 0, 9, 0, 0, 6, -4, 0, 2, 5, 0, -2, -5, 0);
    g.add(segs(br, lineMat(0x7CF2B0, 1)));
    const gear = wire(new THREE.TorusGeometry(4, 1, 6, 18), 0x4CC38A, .6); gear.position.set(10, -6, -4); g.add(gear); spin.push([gear, 0, .6]);
    g.position.set(-14, 15, at(6) - 14); g.rotation.y = .4; scene.add(g);
  }
  // 08 Smart Messenger: two speech bubbles
  for (const [x, y, c, s] of [[15, 12, 0xB98CFF, 1], [20, 18, 0xFFFFFF, .7]]) {
    const g = new THREE.Group();
    g.add(edges(new THREE.BoxGeometry(10 * s, 6 * s, 2 * s), lineMat(c, .95)));
    const tail = edges(new THREE.ConeGeometry(1.2 * s, 2.4 * s, 3), lineMat(c, .95)); tail.position.set(-3 * s, -4 * s, 0); tail.rotation.z = Math.PI; g.add(tail);
    const dots = []; for (const dx of [-2.4, 0, 2.4]) dots.push(dx * s, 0, 1.1 * s); g.add(pts(dots, ptsMat(c, 1.4, 1)));
    g.position.set(x, y, at(7) - 14 - (s < 1 ? 6 : 0)); g.rotation.y = -.35; scene.add(g);
  }
  // 09 AgriHope: a young plant with leaves and field rows
  {
    const g = new THREE.Group();
    g.add(edges(new THREE.CylinderGeometry(.25, .4, 12, 6), lineMat(0x7FD36B, 1)));
    for (const [y, r, d] of [[2, .9, 1], [5, -.9, -1], [8, .7, 1]]) { const leaf = wire(new THREE.SphereGeometry(2.2, 8, 6), 0x9BE87F, .85); leaf.scale.set(1.6, .35, .8); leaf.position.set(d * 2.4, y - 6, 0); leaf.rotation.z = r; g.add(leaf); }
    g.position.set(-15, 12, at(8) - 12); scene.add(g); spin.push([g, 0, .25]);
    const rows = []; for (let r = 0; r < 7; r++) rows.push(-40, .05, at(8) - r * 3, -12, .05, at(8) - r * 3);
    scene.add(segs(rows, lineMat(0x7FD36B, .4)));
  }
  // 10 Close Chat: two phones facing each other with a signal arc
  {
    for (const [x, ry] of [[10, -.5], [24, .5]]) { const ph = edges(new THREE.BoxGeometry(5, 10, .6), lineMat(0xFF7A8A, .95)); ph.position.set(x, 12, at(9) - 14); ph.rotation.y = ry; scene.add(ph); }
    const arc = new THREE.Mesh(new THREE.TorusGeometry(7, .08, 4, 40, Math.PI), new THREE.MeshBasicMaterial({ color: 0xFFFFFF })); arc.position.set(17, 15, at(9) - 14); scene.add(arc);
  }
  // 11 StudyOS: a curving trail of spheres, like a study path
  for (let i = 0; i < 12; i++) {
    const s = wire(new THREE.SphereGeometry(.6 + i * .12, 10, 8), 0xFFC857, .8);
    s.position.set(-22 + i * 1.6, 6 + Math.sin(i * .5) * 6 + i * .5, at(10) - 10 - i * 1.2); scene.add(s);
  }
  // 12 campus: a clock tower straight ahead, a wide hall and the canopy
  {
    const z = at(N) - 70;
    const t = edges(new THREE.CylinderGeometry(3.2, 4.2, 48, 12, 8), bright); t.position.set(0, 24, z); scene.add(t);
    const top = edges(new THREE.ConeGeometry(4.6, 10, 12), bright); top.position.set(0, 53, z); scene.add(top);
    const face = new THREE.Mesh(new THREE.TorusGeometry(2.4, .15, 4, 40), new THREE.MeshBasicMaterial({ color: 0xFFFFFF })); face.position.set(0, 42, z + 4.2); scene.add(face);
    const hand = segs([0, 42, z + 4.3, 0, 43.8, z + 4.3, 0, 42, z + 4.3, 1.3, 42, z + 4.3], lineMat(0xFFFFFF, 1)); scene.add(hand); spin.push([hand, 0, 0]);
    for (const s of [-1, 1]) { const hall = edges(new THREE.BoxGeometry(34, 12, 14, 6, 3, 1), mid); hall.position.set(s * 26, 6, z + 4); scene.add(hall); }
    const canopy = edges(new THREE.BoxGeometry(70, .6, 22), lineMat(WARM, .7)); canopy.position.set(0, 16, z + 6); scene.add(canopy);
  }

  // light pulses racing along the road like signal lights
  const pulse = new THREE.Points(new THREE.BufferGeometry().setAttribute('position', new THREE.Float32BufferAttribute(new Array(24 * 3).fill(0), 3)), ptsMat(0xFFF1C8, 1.1, 1));
  scene.add(pulse);
  const pulseSeed = Array.from({ length: 24 }, (_, i) => [i % 2 ? 3.2 : -3.2, rnd(0, 1), rnd(.04, .09)]);

  // bokeh sprites
  const boks = [];
  for (let i = 0; i < (small ? 40 : 80); i++) {
    const s = new THREE.Sprite(new THREE.SpriteMaterial({ map: dot, color: [0xFFE2A0, 0xFFFFFF, 0x9CC2FF][i % 3], transparent: true, opacity: rnd(.18, .55), blending: THREE.AdditiveBlending, depthWrite: false }));
    const sz = rnd(.8, 5); s.scale.set(sz, sz, 1); s.position.set(rnd(-34, 34), rnd(1, 22), rnd(Z1, Z0)); scene.add(s); boks.push([s, rnd(0, 6)]);
  }

  // bloom makes the lines glow like light, not like drawing
  const composer = new EffectComposer(renderer);
  composer.addPass(new RenderPass(scene, cam));
  const bloom = new UnrealBloomPass(new THREE.Vector2(256, 256), small ? .6 : .8, .45, .22);
  composer.addPass(bloom);
  composer.addPass(new OutputPass());

  let cz = 22, mx = 0, my = 0, tmx = 0, tmy = 0;
  const stage = sec.querySelector('.jstage');
  addEventListener('pointermove', e => { tmx = e.clientX / innerWidth - .5; tmy = e.clientY / innerHeight - .5; stage.style.setProperty('--mx', tmx.toFixed(3)); stage.style.setProperty('--my', tmy.toFixed(3)); });
  const size = () => {
    const w = canvas.clientWidth, h = canvas.clientHeight;
    renderer.setSize(w, h, false); composer.setSize(w, h);
    bloom.resolution.set(w / 2, h / 2);
    cam.aspect = w / h; cam.fov = w < h ? 76 : 58; cam.updateProjectionMatrix();
  };
  addEventListener('resize', size); size();
  let visible = true;
  new IntersectionObserver(es => { visible = es[0].isIntersecting; }).observe(sec);
  const pp = pulse.geometry.attributes.position;
  const t0 = performance.now();
  const frame = now => {
    requestAnimationFrame(frame);
    if (!visible) return;
    const t = (now - t0) / 1000;
    const target = 22 - p * (LEN - 6);
    cz += (target - cz) * (still ? 1 : .065);
    mx += (tmx - mx) * .05; my += (tmy - my) * .05;
    const sway = Math.sin(cz * .018) * 1.4;
    cam.position.set(sway + mx * 4, 4.3 - my * 1.6 + Math.sin(t * 1.4) * .05, cz);
    cam.lookAt(sway * .4 + mx * 11, 4.9 - my * 3.2, cz - 40);
    cam.rotateZ(-(target - cz) * .0009);
    alt.textContent = `ALT ${cam.position.y.toFixed(1)} M · HDG ${String(Math.round((360 + mx * 40) % 360)).padStart(3, '0')}°`;
    if (!still) {
      spin.forEach(([o, a, b]) => { o.rotation.y = t * b; if (a) o.rotation.x = a + Math.sin(t * .5) * .1; });
      boks.forEach(([s, ph]) => { s.position.y += Math.sin(t + ph) * .004; });
      dustPts.rotation.y = Math.sin(t * .05) * .02;
      pulseSeed.forEach(([x, o, v], i) => { const z = cz + 10 - ((t * v * 100 + o * 200) % 200); pp.setXYZ(i, x, .12, z); });
      pp.needsUpdate = true;
      winMat.opacity = .75 + Math.sin(t * 2.1) * .1;
    }
    composer.render();
  };
  requestAnimationFrame(frame);
  sec.classList.add('gl-on');
}
