// Pocket Garage viewer. Plain script: three.js r128 (global THREE) + OrbitControls, data in window.GARAGE.
{
const CARS = window.GARAGE, ADDONS = window.ADDONS || [], WHEELS = window.WHEELS || [];
const $ = id => document.getElementById(id);
const SLOTS = [['paint', 'Paint'], ['top', 'Roof'], ['accent', 'Trim'], ['lamp', 'Lamps'], ['glass', 'Glass'], ['hub', 'Hubs'], ['inside', 'Cabin']];
const SWATCH = {
  paint: ['#8e2f2c', '#b5653a', '#c9a24a', '#7fa39a', '#3f5f7a', '#4f6b55', '#dedad1', '#3a3f49', '#c9a3a0'],
  top: ['#efe8d8', '#1d2024', '#8e2f2c', '#7fa39a', '#2b2e35', '#474a50', '#dedad1'],
  accent: ['#ece5d6', '#e6c98a', '#a9d6dc', '#cf7a45', '#27e0e6', '#ff3d9a', '#d8f23a', '#1d2024'],
  lamp: ['#c8322b', '#ff3b2f', '#f2a22c', '#ff2bd0', '#35e6ff', '#ece5d6'],
  glass: ['#1b242b', '#11181c', '#4a6878', '#5e4630', '#b9c4c8'],
  inside: ['#e8dcc0', '#c9c7c1', '#cf7a45', '#8e2f2c', '#a9d6dc', '#27e0e6', '#1d2024'],
  hub: ['#c9c7c1', '#efe8d8', '#c9a24a', '#cf7a45', '#a9d6dc', '#8d939c', '#1d2024'],
};
const FINISH = { gloss: [0.22, 0.05, 1], satin: [0.45, 0.0, 0.5], metal: [0.3, 0.75, 1], matte: [0.85, 0, 0] };
const KEY = 'pocket-garage-v2';

// ---- state (remembered per viewer; survives a republish through claude.hot) ----
let state = { car: CARS[0].id, colors: {}, addon: {}, wheel: {}, finish: 'satin', scale: 100, two: false, swap: {}, flip: {}, explode: false, drive: false, spin: false, see: {}, track: false, steer: false };
const reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;
try { Object.assign(state, JSON.parse(localStorage.getItem(KEY) || '{}')); } catch (e) {}
const hot = window.claude && window.claude.hot;
if (hot && hot.data) Object.assign(state, hot.data);
if (!CARS.some(c => c.id === state.car)) state.car = CARS[0].id;
const save = () => { try { localStorage.setItem(KEY, JSON.stringify(state)); } catch (e) {} };
if (hot && hot.snapshot) hot.snapshot(() => state);
const car = () => CARS.find(c => c.id === state.car);
const seeing = (c = car()) => !!(c.open && (state.see || {})[c.id]);   // the see-through version of a car
const addon = () => car().mount && ADDONS.find(a => a.id === (state.addon || {})[state.car]);
const wheelStyle = (c = car()) => { const w = (state.wheel || {})[c.id]; return c.wheel_files && c.wheel_files[w] ? w : c.wheel_style; };
const wheelFile = (c, a, st) => { const i = c.axles.indexOf(a); return st === c.wheel_style ? a.file : c.wheel_files[st][i]; };
const col = slot => (state.colors[state.car] || {})[slot] || car().colors[slot] || (slot === 'inside' ? SWATCH.inside[0] : undefined);
// two-filament print: one filament change at a layer height. Everything below it takes one colour, everything above the other
const LAYER = 0.2;
const swapAt = (c = car()) => {                 // height of the change above the bed on the printed body, snapped to whole layers
  const s = state.scale / 100, want = ((state.swap || {})[c.id] ?? c.swap.z) * s;
  return Math.max(1, Math.min(Math.floor(c.swap.h * s / LAYER) - 1, Math.round(want / LAYER))) * LAYER;
};
const darkBelow = (c = car()) => c.swap.dark_below !== !!(state.flip || {})[c.id];
const neon = c => c.style === 'Cyber' || c.style === 'Tuner';      // these light up and drive a night road
const esc = s => String(s).replace(/[&<>"']/g, c => '&#' + c.charCodeAt(0) + ';');

// ---- page (works without WebGL) ----
$('cars').innerHTML = CARS.map(c => `<button data-car="${c.id}"><b>${esc(c.name)}</b><span>${esc(c.style)} ${esc(c.kind.toLowerCase())}</span></button>`).join('');
$('slots').innerHTML = SLOTS.map(([k, label]) => `<div class="slot" data-row="${k}"><span>${label}</span><div class="sw" data-slot="${k}">` +
  SWATCH[k].map(h => `<button data-c="${h}" style="background:${h}" aria-label="${label} ${h}"></button>`).join('') +
  `<input type="color" id="c-${k}" aria-label="${label} custom colour"></div></div>`).join('');

$('wheels').innerHTML = WHEELS.map(w => `<button class="pill" data-wheel="${esc(w.id)}">${esc(w.name)}</button>`).join('');
$('addons').innerHTML = `<button class="pill" data-addon="">None</button>` + ADDONS.map(a => `<button class="pill" data-addon="${esc(a.id)}">${esc(a.name)}</button>`).join('');

const wname = id => (WHEELS.find(w => w.id === id) || { name: id }).name;
function pickFile(c, f) {                       // a wheelset download follows the picked wheel face
  const st = wheelStyle(c);
  if (st === c.wheel_style || !/wheelset/.test(f)) return f;
  const a = c.axles.find(x => x.file === f);
  return a ? wheelFile(c, a, st) : f;
}
function renderPage() {
  const c = car(), s = state.scale / 100;
  document.querySelectorAll('#cars button').forEach(b => b.setAttribute('aria-pressed', b.dataset.car === c.id));
  $('tname').textContent = c.name;
  $('tkind').textContent = c.style + ' ' + c.kind.toLowerCase();
  SLOTS.forEach(([k]) => {
    const v = (col(k) || col('accent')).toLowerCase();
    document.querySelectorAll(`[data-slot=${k}] button`).forEach(b => b.setAttribute('aria-pressed', b.dataset.c === v));
    $('c-' + k).value = v;
  });
  const two = !!state.two, h = swapAt(c), below = darkBelow(c);
  $('b-two').setAttribute('aria-pressed', two); $('b-full').setAttribute('aria-pressed', !two);
  $('twobox').hidden = !two;
  SLOTS.forEach(([k, label]) => {
    const row = document.querySelector(`[data-row=${k}]`), pair = k === 'paint' || k === 'top';
    row.hidden = (two && !pair) || (k === 'inside' && !seeing(c));
    row.firstChild.textContent = !two ? label : (k === 'top') === below ? 'Lower' : 'Upper';
    row.style.order = two && row.firstChild.textContent === 'Lower' ? 1 : 0;
  });
  $('swap').min = LAYER; $('swap').max = (Math.floor(c.swap.h * s / LAYER) - 1) * LAYER; $('swap').value = h;
  $('swapv').textContent = h.toFixed(1) + ' mm';
  $('swapout').textContent = `Change filament after layer ${Math.round(h / LAYER)}. ` + ((state.swap || {})[c.id] == null && c.swap.match
    ? `This height puts ${Math.round(c.swap.match * 100)}% of the two-tone paint in the right colour.` : 'Print the wheelsets on their own plate, in either colour.');
  $('cabinbox').hidden = !c.open;
  $('b-solid').setAttribute('aria-pressed', !seeing(c)); $('b-see').setAttribute('aria-pressed', seeing(c));
  $('cabinnote').textContent = seeing(c) ? c.open.blurb : '';
  document.querySelectorAll('[data-finish]').forEach(b => b.setAttribute('aria-pressed', b.dataset.finish === state.finish));
  const ws = wheelStyle(c);
  document.querySelectorAll('[data-wheel]').forEach(b => b.setAttribute('aria-pressed', b.dataset.wheel === ws));
  $('wheelnote').textContent = ws === c.wheel_style ? '· this car\'s own face' : '· same fit, different face';
  const ad = addon();
  document.querySelectorAll('[data-addon]').forEach(b => b.setAttribute('aria-pressed', b.dataset.addon === (ad ? ad.id : '')));
  $('addonbox').hidden = !c.mount;                 // a fully sculpted truck has no roof socket
  $('addnote').textContent = ad ? '· ' + ad.summary : '· pushes into the roof socket';
  [['explode', 'b-explode'], ['drive', 'b-drive'], ['spin', 'b-spin'], ['track', 'b-track'], ['steer', 'b-steer']].forEach(([k, id]) => $(id).setAttribute('aria-pressed', !!state[k]));
  $('b-track').hidden = !c.track; $('b-steer').hidden = !c.steer;
  $('scale').value = state.scale;
  $('scalev').textContent = state.scale + '%';
  const gap = c.gap * s;
  $('scaleout').textContent = `${(c.L * s).toFixed(0)} × ${(c.W * s).toFixed(0)} × ${(c.H * s).toFixed(0)} mm, axle gap ${gap.toFixed(2)} mm. ` +
    (gap < 0.3 ? 'Below 0.30 mm the wheels may bind: keep the wheelsets a touch smaller than the body.' : gap > 0.5 ? 'Wheels will be looser, and so will the snap.' : 'Wheels spin freely.');
  const R = c.axles.map(a => a.R * 2 * s);
  const vol = c.parts.reduce((t, p) => t + p.vol * p.qty, 0) * s ** 3;
  const open = seeing(c), os = open && c.open.sliced, sliced = c.sliced && (!open || os);
  const grams = sliced ? c.sliced.car_g + (open ? os.body_g - c.sliced.body_g : 0) : 0;
  const mins = sliced ? c.sliced.car_min + (open ? os.body_min - c.sliced.body_min : 0) : 0;
  $('figs').innerHTML = [
    [(c.L * s).toFixed(0) + ' mm', 'long, ' + (c.W * s).toFixed(0) + ' wide, ' + (c.H * s).toFixed(0) + ' tall'],
    [[...new Set(R.map(r => r.toFixed(0)))].join(' / ') + ' mm', 'wheel diameter on a ' + (7 * s).toFixed(1) + ' mm axle'],
    [c.parts.reduce((t, p) => t + p.qty, 0) + ' parts', 'snap together: no supports, no screw, no glue'],
    sliced && state.scale === 100
      ? [grams.toFixed(0) + ' g', 'of filament and about ' + Math.floor(mins / 60) + ' h ' + String(mins % 60).padStart(2, '0') + ' min of printing (slicer estimate, Prusa MINI, PLA)']
      : [vol.toFixed(0) + ' cm³', 'solid volume, about ' + (vol * 1.27).toFixed(0) + ' g in PETG at 100% infill'],
  ].map(([b, t]) => `<div><b>${esc(b)}</b><span>${esc(t)}</span></div>`).join('');
  const tr = c.track;
  $('fitnote').innerHTML = tr ? (state.scale === 100
      ? `<b>Track size.</b> ${tr.width_mm.toFixed(0)} mm at its widest, for standard orange die-cast track. ` + (tr.long ? 'Too long for loops and tight bends: keep it on straights.' : `Clears a loop of ${tr.min_loop_radius_mm} mm radius or more, with no roof add-on.`)
      : '<b>Off track size.</b> Print at 100% to fit standard orange die-cast track.')
    : c.steer ? '<b>Press to steer.</b> Push down on one side and both axles turn, so it carves that way. Let go and it runs straight.' : '';
  $('partsh').textContent = c.name + ': parts and print check';
  const label = f => f.includes('body') ? (open ? 'See-through body' : 'Body') : 'Wheelset' + (/_r(\d+)/.test(f) ? ' ' + 2 * RegExp.$1 + ' mm' : '');
  const list = open ? [...c.open.parts, ...c.parts.filter(p => !p.file.includes('body'))] : c.parts;
  $('parts').tBodies[0].innerHTML = list.map(p => `<tr><td><b>${label(p.file)}</b></td><td class="n">× ${p.qty}</td><td class="n">${p.dims.map(d => d.toFixed(1)).join(' × ')}</td>` +
    `<td class="n">${p.wall.toFixed(2)} mm</td><td class="n">${p.overhang.toFixed(2)}%</td><td><span class="ok">${p.verdict === 'pass' ? 'Pass' : p.verdict === 'review' ? (open && p.file.includes('open') ? 'Review: bridges' : 'Review: thin edges') : esc(p.verdict)}</span></td>` +
    `<td><button class="dl" data-file="${esc(pickFile(c, p.file))}">STL${pickFile(c, p.file) === p.file ? ', ' + (p.bytes / 1024).toFixed(0) + ' KB' : ', ' + esc(wname(ws))}</button></td></tr>`).join('') +
    (open ? '' : `<tr><td><b>All parts on one plate</b></td><td class="n">× 1</td><td colspan="4">Body and both wheelsets arranged for one print</td><td><button class="dl" data-file="${esc(c.plate.file)}">STL, ${(c.plate.bytes / 1024).toFixed(0)} KB</button></td></tr>`) +
    (two ? `<tr><td><b>Body in two colours</b></td><td class="n">× 1</td><td colspan="4">PrusaSlicer project with the filament change at ${h.toFixed(1)} mm built in, at ${state.scale}% scale</td><td><button class="dl" data-two="body">3MF</button></td></tr>` +
      `<tr><td><b>Both wheelsets on one plate</b></td><td class="n">× 1</td><td colspan="4">One colour, at ${state.scale}% scale. Add a brim</td><td><button class="dl" data-two="wheels">3MF</button></td></tr>` : '') +
    (ad ? `<tr><td><b>Add-on: ${esc(ad.name)}</b></td><td class="n">× 1</td><td class="n">${ad.size_mm.map(d => d.toFixed(1)).join(' × ')}</td><td class="n">${ad.wall_min_mm.toFixed(2)} mm</td><td class="n">${ad.overhang_pct.toFixed(2)}%</td><td><span class="ok">${ad.print_check === 'pass' ? 'Pass' : esc(ad.print_check)}</span></td><td><button class="dl" data-addon-file="addon_${esc(ad.id)}.stl">STL, ${(ad.bytes / 1024).toFixed(0)} KB</button></td></tr>` : '');
}

// ---- 3D ----
let three = null;
function initThree() {
  if (!window.THREE) { $('load').textContent = '3D viewer could not load. Specs and files below still work.'; return; }
  const canvas = $('view');
  let renderer;
  try { renderer = new THREE.WebGLRenderer({ canvas, antialias: true, alpha: true }); } catch (e) { $('load').textContent = 'This browser has no WebGL. Specs and files below still work.'; return; }
  renderer.setPixelRatio(Math.min(devicePixelRatio, 2));
  renderer.shadowMap.enabled = true;
  renderer.shadowMap.type = THREE.PCFSoftShadowMap;
  renderer.outputEncoding = THREE.sRGBEncoding;
  const scene = new THREE.Scene();
  // small studio for reflections
  const studio = new THREE.Scene();
  studio.add(new THREE.Mesh(new THREE.BoxGeometry(10, 10, 10), new THREE.MeshBasicMaterial({ color: 0x3c3a34, side: THREE.BackSide })));
  [[0, 4.9, 0, 6, 0.1, 6, 0xffffff], [-4.9, 1, 0, 0.1, 3, 7, 0xfff1c0], [4.9, 0, 2, 0.1, 2, 3, 0xd8ecff], [0, -4.9, 0, 10, 0.1, 10, 0xd8d2c4]].forEach(([x, y, z, w, h, d, c]) => {
    const m = new THREE.Mesh(new THREE.BoxGeometry(w, h, d), new THREE.MeshBasicMaterial({ color: c })); m.position.set(x, y, z); studio.add(m);
  });
  const pm = new THREE.PMREMGenerator(renderer);
  scene.environment = pm.fromScene(studio, 0.04).texture;
  const cam = new THREE.PerspectiveCamera(32, 1, 5, 2000);
  cam.position.set(108, 61, 122);
  const ctl = new THREE.OrbitControls(cam, canvas);
  ctl.enableDamping = true; ctl.enablePan = false; ctl.minDistance = 80; ctl.maxDistance = 380; ctl.maxPolarAngle = Math.PI * 0.6; ctl.autoRotateSpeed = 1.6;
  ctl.target.set(0, 14, 0);
  const sun = new THREE.DirectionalLight(0xffffff, 0.86);        // low enough that white paint keeps its facets
  sun.position.set(65, 137, 79); sun.castShadow = true;
  sun.shadow.mapSize.set(2048, 2048);        // fine map + normal bias: clean shadow edges on curved bodies, no acne
  Object.assign(sun.shadow.camera, { left: -80, right: 80, top: 80, bottom: -80, near: 10, far: 400 });
  sun.shadow.bias = -0.0005; sun.shadow.normalBias = 0.25; sun.shadow.radius = 3;
  scene.add(sun, new THREE.HemisphereLight(0xffffff, 0x8a857a, 0.32));
  const floor = new THREE.Mesh(new THREE.CircleGeometry(400, 48), new THREE.ShadowMaterial({ opacity: 0.28 }));
  floor.rotation.x = -Math.PI / 2; floor.receiveShadow = true; scene.add(floor);
  const root = new THREE.Group(); root.rotation.x = -Math.PI / 2; scene.add(root);   // CAD is z-up
  three = { renderer, scene, cam, ctl, root, cache: {}, cur: null, v: 0, dist: 0, ex: 0, turn: 0, last: 0, dirty: true, fx: buildFx(root), track: buildTrack(), floor };
  root.add(three.track);
  ctl.addEventListener('change', () => { three.dirty = true; });
  const sizeWatch = new ResizeObserver(() => {
    const w = canvas.clientWidth, h = canvas.clientHeight;
    if (!w || !h) return;
    renderer.setSize(w, h, false); cam.aspect = w / h; cam.fov = w / h < 1.1 ? 40 : 32; cam.updateProjectionMatrix(); three.dirty = true;
  });
  sizeWatch.observe(canvas);
  showCar();
  requestAnimationFrame(frame);
}

const packs = {};                              // models/<car>.json: every mesh of a car as base64 binary STL
function pack(c, onBytes) {
  return packs[c.id] || (packs[c.id] = (async () => {
    const r = await fetch(`models/${c.id}.json`);
    if (!r.ok) throw new Error('models ' + r.status);
    const reader = r.body.getReader(), chunks = [];
    let got = 0;
    for (;;) { const { done, value } = await reader.read(); if (done) break; chunks.push(value); got += value.length; if (onBytes) onBytes(got); }
    return JSON.parse(await new Blob(chunks).text());
  })().catch(e => { delete packs[c.id]; throw e; }));
}
function bytes(b64) { const s = atob(b64), u = new Uint8Array(s.length); for (let i = 0; i < s.length; i++) u[i] = s.charCodeAt(i); return u; }
function stl(b64) {                            // binary STL -> Float32Array of positions
  const u = bytes(b64), dv = new DataView(u.buffer), n = dv.getUint32(80, true), pos = new Float32Array(n * 9);
  for (let i = 0, o = 96; i < n; i++, o += 50) for (let k = 0; k < 9; k++) pos[i * 9 + k] = dv.getFloat32(o + k * 4, true);
  return pos;
}
function plateStl(P, layout) {                 // join the part STLs into one, each moved to its place on the bed
  const parts = layout.map(([f, dx, dy]) => ({ u: bytes(P['stl/' + f]), dx, dy }));
  const n = parts.reduce((s, p) => s + new DataView(p.u.buffer).getUint32(80, true), 0);
  const out = new Uint8Array(84 + 50 * n), dv = new DataView(out.buffer);
  dv.setUint32(80, n, true);
  let o = 84;
  for (const p of parts) {
    const src = new DataView(p.u.buffer), m = src.getUint32(80, true);
    out.set(p.u.subarray(84, 84 + 50 * m), o);
    for (let i = 0; i < m; i++, o += 50) for (let k = 0; k < 3; k++) {
      dv.setFloat32(o + 12 + k * 12, src.getFloat32(84 + i * 50 + 12 + k * 12, true) + p.dx, true);
      dv.setFloat32(o + 16 + k * 12, src.getFloat32(84 + i * 50 + 16 + k * 12, true) + p.dy, true);
    }
  }
  return out;
}
function crc32(u) {
  let c = ~0;
  for (let i = 0; i < u.length; i++) { c ^= u[i]; for (let k = 0; k < 8; k++) c = (c >>> 1) ^ (0xedb88320 & -(c & 1)); }
  return ~c >>> 0;
}
function zip(files) {                          // an uncompressed zip: [[name, text]] -> Uint8Array
  const enc = new TextEncoder(), out = [], dir = [];
  let at = 0;
  const head = (sig, name, data, crc, extra) => {
    const u = new Uint8Array((extra ? 46 : 30) + name.length), d = new DataView(u.buffer), o = extra ? 2 : 0;
    d.setUint32(0, sig, true); if (extra) d.setUint16(4, 20, true);
    d.setUint16(4 + o, 20, true); d.setUint16(12 + o, 0x5c21, true);                      // a fixed date: the same car gives the same file
    d.setUint32(14 + o, crc, true); d.setUint32(18 + o, data.length, true); d.setUint32(22 + o, data.length, true); d.setUint16(26 + o, name.length, true);
    if (extra) d.setUint32(42, extra.at, true);
    u.set(name, extra ? 46 : 30);
    return u;
  };
  for (const [n, text] of files) {
    const name = enc.encode(n), data = enc.encode(text), crc = crc32(data);
    const h = head(0x04034b50, name, data, crc);
    out.push(h, data); dir.push(head(0x02014b50, name, data, crc, { at })); at += h.length + data.length;
  }
  const size = dir.reduce((t, u) => t + u.length, 0), end = new Uint8Array(22), d = new DataView(end.buffer);
  d.setUint32(0, 0x06054b50, true); d.setUint16(8, files.length, true); d.setUint16(10, files.length, true); d.setUint32(12, size, true); d.setUint32(16, at, true);
  const all = [...out, ...dir, end], u = new Uint8Array(at + size + 22);
  let o = 0;
  for (const p of all) { u.set(p, o); o += p.length; }
  return u;
}
function threeMF(title, parts, scale, swap) {  // parts: [{name, pos, x, y}] on a 180 mm bed. swap: {z, colour} adds a filament change for PrusaSlicer
  const num = v => +v.toFixed(5), objects = [], items = [];
  parts.forEach((p, i) => {
    const ids = new Map(), V = [], T = [];
    for (let k = 0; k < p.pos.length; k += 9) {
      const t = [0, 3, 6].map(j => {
        const v = [num(p.pos[k + j]), num(p.pos[k + j + 1]), num(p.pos[k + j + 2])], key = v.join();
        if (!ids.has(key)) { ids.set(key, V.length); V.push(`<vertex x="${v[0]}" y="${v[1]}" z="${v[2]}"/>`); }
        return ids.get(key);
      });
      if (t[0] !== t[1] && t[1] !== t[2] && t[2] !== t[0]) T.push(`<triangle v1="${t[0]}" v2="${t[1]}" v3="${t[2]}"/>`);
    }
    objects.push(`<object id="${i + 1}" name="${esc(p.name)}" type="model"><mesh><vertices>${V.join('')}</vertices><triangles>${T.join('')}</triangles></mesh></object>`);
    items.push(`<item objectid="${i + 1}" transform="${scale} 0 0 0 ${scale} 0 0 0 ${scale} ${num(90 + p.x)} ${num(90 + p.y)} 0" printable="1"/>`);
  });
  const xml = '<?xml version="1.0" encoding="UTF-8"?>\n';
  const files = [
    ['[Content_Types].xml', xml + '<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types"><Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/><Default Extension="model" ContentType="application/vnd.ms-package.3dmanufacturing-3dmodel+xml"/><Default Extension="xml" ContentType="application/xml"/></Types>'],
    ['_rels/.rels', xml + '<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships"><Relationship Target="/3D/3dmodel.model" Id="rel-1" Type="http://schemas.microsoft.com/3dmanufacturing/2013/01/3dmodel"/></Relationships>'],
    ['3D/3dmodel.model', xml + `<model unit="millimeter" xml:lang="en-US" xmlns="http://schemas.microsoft.com/3dmanufacturing/core/2015/02" xmlns:slic3rpe="http://schemas.slic3r.org/3mf/2017/06"><metadata name="slic3rpe:Version3mf">1</metadata><metadata name="Title">${esc(title)}</metadata><metadata name="Designer">designed by neuralDEEP.net</metadata><resources>${objects.join('')}</resources><build>${items.join('')}</build></model>`],
  ];
  if (swap) files.push(['Metadata/Prusa_Slicer_custom_gcode_per_print_z.xml', xml + `<custom_gcodes_per_print_z><code print_z="${swap.z.toFixed(2)}" type="0" extruder="1" color="${swap.colour.toUpperCase()}" extra="" gcode="M600"/><mode value="SingleExtruder"/></custom_gcodes_per_print_z>`]);
  return zip(files);
}
function creaseNormals(pos, deg = 32) {        // smooth shading across gentle bends, crisp edges where faces meet sharply
  const n = pos.length / 9, fn = new Float32Array(n * 3), cos = Math.cos(deg * Math.PI / 180), groups = new Map();
  for (let f = 0; f < n; f++) {
    const o = f * 9, ax = pos[o + 3] - pos[o], ay = pos[o + 4] - pos[o + 1], az = pos[o + 5] - pos[o + 2];
    const bx = pos[o + 6] - pos[o], by = pos[o + 7] - pos[o + 1], bz = pos[o + 8] - pos[o + 2];
    let x = ay * bz - az * by, y = az * bx - ax * bz, z = ax * by - ay * bx;
    const l = Math.hypot(x, y, z) || 1;
    fn[f * 3] = x / l; fn[f * 3 + 1] = y / l; fn[f * 3 + 2] = z / l;
    for (let k = 0; k < 3; k++) {
      const key = `${Math.round(pos[o + k * 3] * 1e3)},${Math.round(pos[o + k * 3 + 1] * 1e3)},${Math.round(pos[o + k * 3 + 2] * 1e3)}`;
      let g = groups.get(key); if (!g) groups.set(key, g = []); g.push(f * 3 + k);
    }
  }
  const nor = new Float32Array(pos.length);
  for (const g of groups.values()) for (const vi of g) {
    const f = (vi / 3) | 0; let x = 0, y = 0, z = 0;
    for (const vj of g) {
      const h = (vj / 3) | 0;
      if (fn[f * 3] * fn[h * 3] + fn[f * 3 + 1] * fn[h * 3 + 1] + fn[f * 3 + 2] * fn[h * 3 + 2] >= cos) { x += fn[h * 3]; y += fn[h * 3 + 1]; z += fn[h * 3 + 2]; }
    }
    const l = Math.hypot(x, y, z) || 1;
    nor[vi * 3] = x / l; nor[vi * 3 + 1] = y / l; nor[vi * 3 + 2] = z / l;
  }
  return nor;
}
function geo(pos) {
  const g = new THREE.BufferGeometry();
  g.setAttribute('position', new THREE.BufferAttribute(pos, 3));
  g.setAttribute('normal', new THREE.BufferAttribute(creaseNormals(pos), 3));
  return g;
}
function mesh(pos, slot) {
  const m = new THREE.Mesh(geo(pos), new THREE.MeshStandardMaterial());
  m.castShadow = m.receiveShadow = true; m.userData.slot = slot;
  return m;
}

// the body in two filaments: one shader switch shared by every body piece, so the slider moves the colour line live
const TWO = window.THREE ? { on: { value: 0 }, z: { value: 0 }, lo: { value: new THREE.Color() }, hi: { value: new THREE.Color() } } : null;
function twoTone(m) {
  m.material.onBeforeCompile = sh => {
    Object.assign(sh.uniforms, { twoOn: TWO.on, twoZ: TWO.z, twoLo: TWO.lo, twoHi: TWO.hi });
    sh.vertexShader = 'varying float vCarZ;\n' + sh.vertexShader.replace('#include <begin_vertex>', '#include <begin_vertex>\n  vCarZ = position.z;');
    sh.fragmentShader = 'uniform float twoOn, twoZ;\nuniform vec3 twoLo, twoHi;\nvarying float vCarZ;\n' +
      sh.fragmentShader.replace('#include <color_fragment>', '#include <color_fragment>\n  if (twoOn > 0.5) diffuseColor.rgb = vCarZ < twoZ ? twoLo : twoHi;');
  };
  return m;
}

async function loadCar(c) {
  const T = three;
  if (T.cache[c.id]) return T.cache[c.id];
  const P = await pack(c, got => { $('load').textContent = `Loading ${c.name}: ${(got / 1024).toFixed(0)} KB`; });
  const g = new THREE.Group(), body = new THREE.Group(), wheels = [];
  const views = c.view.map(v => stl(P[`view/${c.id}_${v}.stl`]));
  c.view.forEach((v, i) => body.add(twoTone(mesh(views[i], v))));
  const shell = new THREE.Group(); shell.add(...body.children); body.add(shell);
  let open = null;
  if (c.open) {                                 // the see-through version: its own body pieces, with the interior
    open = new THREE.Group();
    c.open.view.forEach(v => {
      const pos = stl(P[`view/${c.id}_open_${v}.stl`]);
      open.add(v === 'inside' ? mesh(pos, v) : twoTone(mesh(pos, v)));
    });
    body.add(open);
  }
  c.axles.forEach(a => {
    const piv = new THREE.Group(); piv.position.set(a.x, 0, a.R); piv.userData.R = a.R; piv.userData.axle = a; piv.rotation.order = 'ZYX';      // turn with the axle first, then roll
    wheels.push(piv); g.add(piv);
  });
  const lean = new THREE.Group(); lean.position.z = c.axles[0].R; lean.add(body); g.add(lean);      // the body tips over its axles
  body.position.z = -lean.position.z;
  const add = new THREE.Group(); if (c.mount) add.position.set(c.mount[0], 0, c.mount[1]); lean.add(add);
  const m = (T.cache[c.id] = { g, lean, body, shell, open, wheels, add, wheel: null });
  await setWheels(c, m, wheelStyle(c), P);
  return m;
}

function wheelParts(pos, a) {                   // split a wheelset into hub and tyre for colour
  const hub = [], tire = [], lim = (0.78 * a.R + 0.05) ** 2;
  for (let i = 0; i < pos.length; i += 9) {
    let h = true;
    for (let k = 0; k < 9; k += 3) if (pos[i + k] ** 2 + pos[i + k + 1] ** 2 > lim || Math.abs(pos[i + k + 2] - a.len / 2) < a.len / 2 - 3.2) h = false;
    const dst = h ? hub : tire;
    for (let k = 0; k < 9; k++) dst.push(pos[i + k] - (k % 3 === 2 ? a.len / 2 : 0));
  }
  return [new Float32Array(tire), new Float32Array(hub)];
}

async function setWheels(c, m, st, P) {
  if (m.wheel === st) return;
  const src = st === c.wheel_style ? (P || await pack(c)) : await pack({ id: 'wheels/' + c.id + '-' + st });
  const key = f => (st === c.wheel_style ? 'stl/' : 'wheels/') + f;
  const geoms = {};
  m.wheels.forEach(piv => {
    const a = piv.userData.axle, f = wheelFile(c, a, st);
    const [tire, hub] = geoms[f] || (geoms[f] = wheelParts(stl(src[key(f)]), a));
    while (piv.children.length) piv.remove(piv.children[0]);
    const inner = new THREE.Group(); inner.rotation.x = Math.PI / 2;
    inner.add(mesh(tire, 'tire'), mesh(hub, 'hub'));
    piv.add(inner);
  });
  m.wheel = st;
}

async function showWheels() {
  const T = three; if (!T || !T.cur) return;
  const c = car(), m = T.cur;
  try { await setWheels(c, m, wheelStyle(c)); } catch (e) { $('load').textContent = 'Could not load that wheel face.'; }
  if (T.cur === m) { paint(); pose(); }
}

async function showAddon() {
  const T = three; if (!T || !T.cur) return;
  const m = T.cur, ad = addon(), id = state.car;
  while (m.add.children.length) m.add.remove(m.add.children[0]);
  if (ad) {
    try {
      const P = await pack({ id: 'addons' });
      if (id !== state.car || addon() !== ad) return;
      T.addGeo = T.addGeo || {};
      const geo = T.addGeo[ad.id] || (T.addGeo[ad.id] = ['view', 'lit'].map(k => P[`addon_${ad.id}_${k}.stl`]).filter(Boolean).map(stl));
      while (m.add.children.length) m.add.remove(m.add.children[0]);
      geo.forEach((pos, i) => m.add.add(mesh(pos, i ? 'addonlit' : 'addon')));     // the part, and its second colour
    } catch (e) { $('load').textContent = 'Could not load the add-on.'; }
  }
  paint(); pose();
}

function paint() {
  if (!three || !three.cur) return;
  const [rough, metal, env] = FINISH[state.finish], c = car(), ad = addon(), adc = (ad && ad.colours) || {};
  const named = v => v && v[0] === '#' ? v : col(v) || c.colors[v] || col('accent');       // an add-on colour is a hex or one of the car's own colours
  const two = !!state.two, below = darkBelow(c);
  TWO.on.value = two ? 1 : 0;
  TWO.z.value = c.zb + swapAt(c) / (state.scale / 100);
  TWO.lo.value.set(col(below ? 'top' : 'paint')).convertSRGBToLinear();
  TWO.hi.value.set(col(below ? 'paint' : 'top')).convertSRGBToLinear();
  three.cur.g.traverse(o => {
    if (!o.isMesh) return;
    const m = o.material;
    let s = o.userData.slot;
    if (two && (s === 'tire' || s === 'hub')) s = 'top';                                      // wheelsets are printed in the dark filament
    else if (two && s !== 'addon' && s !== 'addonlit' && s !== 'inside') s = 'paint';
    m.color.set(s === 'addon' ? named(adc.body || 'accent') : s === 'addonlit' ? named(adc.lit || 'accent') :
      s === 'trim' ? c.colors.trim || col('hub') : col(s) || c.colors[s] || col('accent')).convertSRGBToLinear();
    const shell = s === 'paint' || s === 'top';
    m.roughness = shell ? rough : s === 'glass' ? 0.08 : s === 'tire' ? 0.9 : s === 'accent' || s === 'lamp' ? 0.3 : 0.45;
    m.metalness = shell ? metal : s === 'hub' ? 0.6 : s === 'trim' ? (c.colors.trim ? 0.1 : 0.6) : s === 'glass' ? 0.4 : 0;
    m.envMapIntensity = shell ? env : 1;
    const glow = (s === 'accent' || s === 'lamp') && (neon(c) || (s === 'lamp' && c.style === 'Monster'));      // light bars and tail lamps glow on the cyberpunk cars
    const lit = s === 'addonlit' && adc.glow;                                                // lamps on an add-on glow on every car
    m.emissive.set(glow ? col(s) || col('accent') : lit ? named(adc.lit) : '#000000').convertSRGBToLinear(); m.emissiveIntensity = glow || lit ? 0.55 : 0;
  });
  dressFx();
  three.dirty = true;
}

// ---- Drive: the road runs under the car, the wheels turn at road speed, and streaks and light trails show the pace ----
const CRUISE = 90;                              // mm per second: slow enough that the tread never seems to turn backwards
const linear = c => new THREE.Color(c).convertSRGBToLinear();
function fxMaterial(uniforms, body) {
  return new THREE.ShaderMaterial({ uniforms, transparent: true, depthWrite: false, side: THREE.DoubleSide,
    vertexShader: 'varying vec2 vUv; varying vec3 vAt; void main() { vUv = uv; vAt = position; gl_Position = projectionMatrix * modelViewMatrix * vec4(position, 1.0); }',
    fragmentShader: 'varying vec2 vUv; varying vec3 vAt; uniform float uShow; uniform vec3 uColor;\n' + body });
}
function buildFx(root) {
  const g = new THREE.Group(); g.visible = false; root.add(g);
  const road = new THREE.Mesh(new THREE.PlaneGeometry(480, 96), fxMaterial(
    { uShow: { value: 0 }, uColor: { value: linear('#1d2024') }, uLine: { value: linear('#1d2024') }, uShift: { value: 0 }, uBase: { value: 0.13 } },
    `uniform vec3 uLine; uniform float uShift, uBase;
     void main() {
       float x = vAt.x + uShift, y = abs(vAt.y);
       float edge = step(41.0, y) * step(y, 42.6);
       float dash = step(27.0, y) * step(y, 28.6) * step(mod(x, 36.0), 20.0);
       float joint = step(mod(x, 72.0), 0.9) * step(y, 41.0);
       float line = max(edge, dash);
       float fade = 1.0 - smoothstep(80.0, 235.0, abs(vAt.x));
       gl_FragColor = vec4(mix(uColor, uLine, max(line, joint)), uShow * fade * max(uBase + joint * 0.12, line * 0.8));
       #include <encodings_fragment>
     }`));
  road.position.z = -0.15; road.renderOrder = -3;
  const glow = new THREE.Mesh(new THREE.PlaneGeometry(1, 1), fxMaterial(
    { uShow: { value: 0 }, uColor: { value: linear('#3df2e6') } },
    `void main() {
       float d = length((vUv - 0.5) * 2.0);
       gl_FragColor = vec4(uColor, uShow * 0.85 * pow(max(0.0, 1.0 - d), 1.3));
       #include <encodings_fragment>
     }`));
  glow.position.z = -0.08; glow.renderOrder = -2;
  const trailMat = fxMaterial({ uShow: { value: 0 }, uColor: { value: linear('#ff3b2f') } },
    `void main() {
       float along = pow(vUv.x, 2.2), across = 1.0 - abs(vUv.y - 0.5) * 2.0;
       gl_FragColor = vec4(uColor, uShow * 0.8 * along * across);
       #include <encodings_fragment>
     }`);
  const trails = new THREE.Group(), trailGeo = new THREE.PlaneGeometry(1, 1);
  [-1, 1].forEach(side => [0, Math.PI / 2].forEach(turn => {          // two crossed ribbons a side, so a trail shows from any angle
    const t = new THREE.Mesh(trailGeo, trailMat); t.rotation.x = turn; t.userData.side = side; trails.add(t);
  }));
  const streakGeo = new THREE.BoxGeometry(1, 0.45, 0.45), streaks = new THREE.Group();
  for (let i = 0; i < 22; i++) {
    const m = new THREE.Mesh(streakGeo, new THREE.MeshBasicMaterial({ transparent: true, depthWrite: false, opacity: 0 }));
    const r = k => { const x = Math.sin((i + 1) * 12.9898 + k * 78.233) * 43758.5453; return x - Math.floor(x); };   // same streaks every time
    m.userData = { x: r(1) * 300, side: i % 2 ? 1 : -1, out: r(2), up: r(3), len: 9 + 22 * r(4), pace: 1.6 + 1.2 * r(5), high: i % 5 === 0 };
    streaks.add(m);
  }
  g.add(road, glow, trails, streaks);
  return { g, road, glow, trails, streaks };
}
function dressFx() {                            // size and colour the effects for the car on show
  const T = three; if (!T || !T.fx) return;
  const c = car(), F = T.fx, s = state.scale / 100, cyber = neon(c);
  const accent = col('accent') || c.colors.accent, lamp = col('lamp') || c.colors.lamp || accent;
  const R = F.road.material.uniforms;                                  // cyber cars drive a night road with neon lines
  R.uColor.value.copy(linear('#1d2024')); R.uLine.value.copy(linear(cyber ? accent : '#1d2024')); R.uBase.value = cyber ? 0.82 : 0.12;
  F.glow.visible = F.trails.visible = cyber;
  F.glow.material.uniforms.uColor.value.copy(linear(accent));
  F.glow.scale.set(c.L * s * 1.35, c.W * s * 2.1, 1);
  F.trails.children[0].material.uniforms.uColor.value.copy(linear(lamp));
  F.trails.children.forEach(t => { t.scale.set(62, 2.6, 1); t.position.set(-c.L * s / 2 - 31, t.userData.side * c.W * s * 0.3, (c.zb + 7) * s); });
  F.streaks.children.forEach(m => {
    const u = m.userData;
    m.material.color.copy(linear(cyber ? accent : '#1d2024'));
    m.position.y = u.high ? u.side * u.out * c.W * s * 0.4 : u.side * (c.W * s / 2 + 3 + 20 * u.out);
    m.position.z = u.high ? (c.H + 4 + 14 * u.up) * s : 3 + u.up * c.H * s;
    m.scale.x = u.len;
  });
}
function moveFx(dt) {                           // returns true while anything is still moving
  const T = three, F = T.fx, target = state.drive ? CRUISE : 0;
  if (!T.v && !target) return false;
  T.v += (target - T.v) * Math.min(1, dt * (target ? 1.8 : 1.1));       // pulls away briskly, coasts to a stop
  if (!target && T.v < 1.5) T.v = 0;
  T.dist += T.v * dt;
  const show = (T.v / CRUISE) * (1 - T.ex);
  F.g.visible = T.v > 0;
  F.road.material.uniforms.uShow.value = T.v / CRUISE;
  F.road.material.uniforms.uShift.value = T.dist % 72;
  F.glow.material.uniforms.uShow.value = show;
  F.trails.children[0].material.uniforms.uShow.value = show * (0.85 + 0.15 * Math.sin(T.dist * 0.35));
  F.streaks.children.forEach(m => {
    const u = m.userData, x = 150 - ((u.x + T.dist * u.pace) % 300);
    m.position.x = x;
    m.material.opacity = 0.38 * show * Math.max(0, 1 - Math.abs(x) / 150);
  });
  return true;
}

async function showCar() {
  if (!three) return;
  const T = three, c = car();
  try {
    const m = await loadCar(c);
    if (c.id !== state.car) return;
    if (T.cur) T.root.remove(T.cur.g);
    T.cur = m; T.root.add(m.g);
    T.ctl.target.set(0, c.H * 0.45, 0);
    const fit = Math.min(1.6, Math.max(1, c.L / 76, c.H / 34));         // long trucks and tall monsters: look from further away
    T.cam.position.sub(T.ctl.target).multiplyScalar(fit / (T.fit || 1)).add(T.ctl.target); T.fit = fit;
    $('load').textContent = '';
    paint(); pose(); showAddon(); showWheels();
  } catch (e) { $('load').textContent = 'Could not load the 3D files for ' + c.name + '.'; }
}

function pose() {
  const T = three; if (!T || !T.cur) return;
  const m = T.cur, e = T.ex, s = state.scale / 100;
  m.g.scale.setScalar(s);
  const low = m.lean.position.z;
  m.body.position.z = 17 * e - low;                    // the body lifts off its two wheelsets
  const c = car(), open = seeing(c);
  m.shell.visible = !open;
  if (m.open) m.open.visible = open;
  if (c.mount) m.add.position.z = c.mount[1] + 22 * e - low;
  m.wheels.forEach(w => { w.position.z = w.userData.R; w.rotation.y = T.dist / (w.userData.R * s); });   // no slipping on the road
  const turn = c.steer ? T.turn : 0;             // -1 to 1: the left side pressed down is 1
  m.lean.rotation.x = -turn * (c.steer ? c.steer.lean : 0) * Math.PI / 180;
  m.wheels.forEach(w => { w.rotation.z = turn * (w.userData.axle.x > 0 ? 1 : -1) * (c.steer ? c.steer.turn : 0) * Math.PI / 180; });
  const onTrack = !!(state.track && c.track);
  T.track.visible = onTrack; T.floor.position.y = onTrack ? -2.4 : 0; T.fx.road.visible = !onTrack;
  T.track.userData.joints.position.x = -(T.dist % 90);
  T.dirty = true;
}

function buildTrack() {                          // a stretch of die-cast track: a flat channel, 33 mm between its walls
  const g = new THREE.Group(), L = 300, In = 16.5, Out = 19.5, H = 8;
  const p = [[-Out, -2.4], [Out, -2.4], [Out, H], [In, H], [In, 0], [-In, 0], [-In, H], [-Out, H]];
  const shape = new THREE.Shape(p.map(([y, z]) => new THREE.Vector2(y, z)));
  const mat = new THREE.MeshStandardMaterial({ color: linear('#ff7a1a'), roughness: 0.42 });
  const rail = new THREE.Mesh(new THREE.ExtrudeGeometry(shape, { depth: L, bevelEnabled: false }), mat);
  rail.rotation.set(Math.PI / 2, Math.PI / 2, 0); rail.position.x = -L / 2; rail.receiveShadow = rail.castShadow = true;
  const joints = new THREE.Group(), dark = new THREE.MeshStandardMaterial({ color: linear('#b9480a'), roughness: 0.6 });
  for (let i = 0; i < 4; i++) { const j = new THREE.Mesh(new THREE.BoxGeometry(0.9, 2 * In, 0.12), dark); j.position.set(-L / 2 + 20 + 90 * i, 0, 0.03); joints.add(j); }
  g.add(rail, joints); g.userData.joints = joints; g.visible = false;
  return g;
}

function frame(now) {
  const T = three, dt = Math.min(0.05, (now - T.last) / 1000 || 0); T.last = now;
  const target = state.explode ? 1 : 0;
  let moving = false;
  if (Math.abs(T.ex - target) > 0.002) { T.ex += (target - T.ex) * (reduce ? 1 : Math.min(1, dt * 7)); moving = true; } else T.ex = target;
  if (moveFx(dt)) moving = true;
  if (state.steer && car().steer) { T.sway = (T.sway || 0) + dt; T.turn = reduce ? 1 : Math.sin(T.sway * 1.7); moving = true; }      // pressed left, then right
  else if (Math.abs(T.turn) > 0.004) { T.turn *= 1 - Math.min(1, dt * 7); moving = true; } else if (T.turn) { T.turn = 0; moving = true; }
  T.ctl.autoRotate = !!state.spin;
  if (moving) pose();
  T.ctl.update();
  if (T.dirty || state.spin) { T.renderer.render(T.scene, T.cam); T.dirty = false; }
  requestAnimationFrame(frame);
}

// ---- events ----
const setColor = (slot, v) => { (state.colors[state.car] = state.colors[state.car] || {})[slot] = v; save(); renderPage(); paint(); };
$('cars').addEventListener('click', e => { const b = e.target.closest('button'); if (!b) return; state.car = b.dataset.car; save(); renderPage(); showCar(); });
$('slots').addEventListener('click', e => { const b = e.target.closest('button'); if (b) setColor(b.parentNode.dataset.slot, b.dataset.c); });
$('slots').addEventListener('input', e => { if (e.target.type === 'color') setColor(e.target.parentNode.dataset.slot, e.target.value); });
$('wheels').addEventListener('click', e => { const b = e.target.closest('button'); if (!b) return; (state.wheel = state.wheel || {})[state.car] = b.dataset.wheel; save(); renderPage(); showWheels(); });
$('addons').addEventListener('click', e => { const b = e.target.closest('button'); if (!b) return; (state.addon = state.addon || {})[state.car] = b.dataset.addon; save(); renderPage(); showAddon(); });
document.querySelectorAll('[data-finish]').forEach(b => b.addEventListener('click', () => { state.finish = b.dataset.finish; save(); renderPage(); paint(); }));
[['explode', 'b-explode'], ['drive', 'b-drive'], ['spin', 'b-spin'], ['track', 'b-track'], ['steer', 'b-steer']].forEach(([k, id]) => $(id).addEventListener('click', () => { state[k] = !state[k]; save(); renderPage(); if (three) { pose(); three.dirty = true; } }));
[['b-solid', false], ['b-see', true]].forEach(([id, v]) => $(id).addEventListener('click', () => { (state.see = state.see || {})[state.car] = v; save(); renderPage(); paint(); pose(); }));
$('scale').addEventListener('input', e => { state.scale = +e.target.value; save(); renderPage(); paint(); pose(); });
[['b-full', false], ['b-two', true]].forEach(([id, v]) => $(id).addEventListener('click', () => { state.two = v; save(); renderPage(); paint(); }));
$('swap').addEventListener('input', e => { (state.swap = state.swap || {})[state.car] = +e.target.value / (state.scale / 100); save(); renderPage(); paint(); });
$('b-flip').addEventListener('click', () => { (state.flip = state.flip || {})[state.car] = !(state.flip || {})[state.car]; save(); renderPage(); paint(); });
$('b-best').addEventListener('click', () => { delete (state.swap || {})[state.car]; delete (state.flip || {})[state.car]; save(); renderPage(); paint(); });
$('b-reset').addEventListener('click', () => { delete state.colors[state.car]; state.finish = 'satin'; save(); renderPage(); paint(); });
$('b-copy').addEventListener('click', async () => {
  const txt = `${car().name} at ${state.scale}%, ` + (state.two ? `two filaments: lower ${col(darkBelow() ? 'top' : 'paint')}, upper ${col(darkBelow() ? 'paint' : 'top')}, change at ${swapAt().toFixed(1)} mm` : `${state.finish}: ` + SLOTS.map(([k, l]) => `${l} ${col(k)}`).join(', ')) + ', wheels ' + wname(wheelStyle()) + (addon() ? ', add-on ' + addon().name : '');
  try { await navigator.clipboard.writeText(txt); $('b-copy').textContent = 'Copied'; } catch (e) { $('b-copy').textContent = 'Copy blocked'; }
  setTimeout(() => { $('b-copy').textContent = 'Copy colour recipe'; }, 1600);
});
$('parts').addEventListener('click', async e => {
  const b = e.target.closest('.dl'); if (!b) return;
  const kind = b.dataset.two, isAddon = !b.dataset.file && !kind, msg = $('dlmsg');
  const file = kind ? `${state.car}-${kind === 'body' ? 'body-two-colour' : 'wheelsets'}${state.scale === 100 ? '' : '-' + state.scale + 'pct'}.3mf` : b.dataset.file || b.dataset.addonFile;
  b.disabled = true; msg.textContent = 'Preparing ' + file;
  try {
    const dl = window.claude && window.claude.use ? await window.claude.use('downloads') : null;
    if (!dl) { msg.textContent = 'Downloads are not available in this view. Open the page signed in to your organisation, or ask the owner for the STL files.'; return; }
    const c = car(), st = wheelStyle(c);
    const wp = st === c.wheel_style ? {} : Object.fromEntries(Object.entries(await pack({ id: 'wheels/' + c.id + '-' + st })).map(([k, v]) => ['stl/' + k.slice(7), v]));
    const P = Object.assign({}, isAddon ? {} : await pack(c), wp);
    if (kind) {
      const s = state.scale / 100, h = swapAt(c), pos = f => stl(P['stl/' + f]);
      const made = kind === 'body'
        ? threeMF(c.name + ' body, two colours', [{ name: c.name + ' body', pos: pos(c.id + (seeing(c) ? '_body_open.stl' : '_body.stl')), x: 0, y: 0 }], s, { z: h + LAYER, colour: col(darkBelow(c) ? 'paint' : 'top') })
        : threeMF(c.name + ' wheelsets', c.axles.map((a, i) => ({ name: c.name + ' wheelset ' + (i + 1), pos: pos(pickFile(c, a.file)), x: (i - (c.axles.length - 1) / 2) * Math.max(32, 2 * a.R + 9) * s, y: 0 })), s);
      await dl.save({ filename: file, data: new Blob([made], { type: 'model/3mf' }) });
      msg.textContent = 'Saved ' + file + (kind === 'body' ? '. Open it in PrusaSlicer with File, Open Project: the filament change is already on the layer slider.' : '');
      return;
    }
    const layout = c.plate.layout.map(([f, dx, dy]) => [pickFile(c, f), dx, dy]);
    const data = new Blob([isAddon ? bytes((await pack({ id: 'addons' }))[file]) : file.endsWith('_printplate.stl') ? plateStl(P, layout) : bytes(P['stl/' + file])], { type: 'model/stl' });
    await dl.save({ filename: file, data });
    msg.textContent = 'Saved ' + file;
  } catch (err) { msg.textContent = 'Download of ' + file + ' did not complete.'; }
  finally { b.disabled = false; }
});

if (reduce) { state.steer = false; state.drive = false; state.spin = false; }
renderPage();
initThree();
}
