// Base del estilo /corte-pixel: lienzo 360x640, paleta tramada, textos, retratos, calle, tejido y fachada.
const W = 360, H = 640, TAU = Math.PI * 2;
const clamp = (x, a = 0, b = 1) => Math.min(b, Math.max(a, x)), P = (t, a, d) => clamp((t - a) / d), lerp = (a, b, u) => a + (b - a) * u;
const io = u => u * u * (3 - 2 * u), eb = u => 1 + 2.7 * Math.pow(u - 1, 3) + 1.7 * Math.pow(u - 1, 2);
const rnd = n => { const x = Math.sin(n * 127.1 + 11.7) * 43758.5453; return x - Math.floor(x); };
const mk = (w = W, h = H) => { const c = document.createElement('canvas'); c.width = w; c.height = h; const x = c.getContext('2d', { willReadFrequently: true }); return x; };
const out = document.getElementById('c').getContext('2d', { willReadFrequently: true });
const INK = '#141428';
// ---------- paleta y tramado ----------
const PAL = ['#141428','#1f2140','#2c3158','#3c4672','#56618c','#7b89ad','#a9b6cc','#d6deE4','#f6f1e0','#ffffff','#173a6b','#22508c','#2f68ad','#4583c8','#6fa6dd','#a4cbee','#d8a04a','#f5c531','#ffe37a','#e8692b','#b8431f','#7a2318','#3f1420','#d9a07a','#b97f5c','#8a5638','#5a3626','#3a2418','#1c1714','#2f7f78','#55aba0','#8fd0c2','#3f7d43','#74ad55','#8a5a9a','#5f3a70','#d9c9a4','#b39f78','#c9c4bb','#8c8a90','#e23b3b','#c3d3e6','#6a4a34','#a93240','#8fb4cc','#b7d2dc'];
const PR = PAL.map(h => [1, 3, 5].map(i => parseInt(h.slice(i, i + 2), 16))), LUT = new Uint8Array(32768);
for (let i = 0; i < 32768; i++) { const r = (i >> 10) * 8 + 4, g = (i >> 5 & 31) * 8 + 4, b = (i & 31) * 8 + 4; let m = 1e9; PR.forEach((p, k) => { const d = 3 * (r - p[0]) ** 2 + 5 * (g - p[1]) ** 2 + 2 * (b - p[2]) ** 2; if (d < m) { m = d; LUT[i] = k; } }); }
const BAY = [0, 8, 2, 10, 12, 4, 14, 6, 3, 11, 1, 9, 15, 7, 13, 5];
function flush(a, b, mix) { // cuantiza y mezcla dos escenas con disolución tramada
  const A = a.getImageData(0, 0, W, H), D = A.data, B = b ? b.getImageData(0, 0, W, H).data : null, c8 = v => v < 0 ? 0 : v > 255 ? 31 : v >> 3;
  for (let y = 0, i = 0; y < H; y++) for (let x = 0; x < W; x++, i += 4) {
    const S = B && (BAY[(y >> 2 & 3) * 4 + (x >> 2 & 3)] + .5) / 16 < mix ? B : D, d = (BAY[(y & 3) * 4 + (x & 3)] - 7.5) * 1.7;
    const p = PR[LUT[c8(S[i] + d) << 10 | c8(S[i + 1] + d) << 5 | c8(S[i + 2] + d)]]; D[i] = p[0]; D[i + 1] = p[1]; D[i + 2] = p[2]; D[i + 3] = 255; }
  out.putImageData(A, 0, 0);
}
// ---------- texto ----------
function txt(s0, x, y, size, col, o = {}) { const s = s0.replace(/Í/g, 'I').replace(/Á/g, 'A').replace(/É/g, 'E').replace(/Ó/g, 'O').replace(/Ú/g, 'U'), til = [...s0].map((q, i) => 'ÍÁÉÓÚ'.includes(q) ? i : -1).filter(i => i >= 0), u = size / 8; const c = o.c || out; c.font = size + 'px PX'; c.letterSpacing = '0.01px'; c.textBaseline = 'top'; const w = s.length * size; x = Math.round(o.left ? x : x - w / 2); y = Math.round(y);
  const b = o.b ?? Math.max(2, size >> 3); c.fillStyle = INK; for (let i = -b; i <= b; i++) for (let j = -b; j <= b + (size > 12 ? 2 : 0); j++) c.fillText(s, x + i, y + j); til.forEach(i => c.fillRect(x + (i * 8 + 3) * u - b, y - 3 * u - b, 3 * u + 2 * b, 2 * u + 2 * b)); c.fillStyle = col; c.fillText(s, x, y); til.forEach(i => { c.fillRect(x + (i * 8 + 4) * u, y - 3 * u, 2 * u, u); c.fillRect(x + (i * 8 + 3) * u, y - 2 * u, 2 * u, u); }); }
function label(t, a, b, lines, y = 84) { if (t < a || t >= b) return; const u = P(t, a, .22); lines.forEach(([s, col, sz], i) => { const n = Math.ceil(s.length * P(t, a + i * .15, .3)); if (!n) return; txt(s.slice(0, n).padEnd(s.length, ' '), 180, y - (1 - u) * 8, sz || 16, col); y += (sz || 16) + 12; }); }
const CH = []; { let cur = []; WORDS.forEach((w, i) => { cur.push(w); const n = WORDS[i + 1]; if (/[.,:;?!…]$/.test(w.w) || cur.length >= 3 || !n || cur.concat(n).map(q => q.w).join(' ').length > 20) { CH.push(cur); cur = []; } }); }
function caps(t) { for (let i = 0; i < CH.length; i++) { const c = CH[i], n = CH[i + 1], e = Math.min(c[c.length - 1].e + .35, n ? n[0].s - .03 : 99); if (t < c[0].s - .03 || t >= e) continue;
  const full = c.map(w => w.w.replace(/[.,:;…]$/, '')).join(' '); let x = 180 - full.length * 8; const y = 476; out.fillStyle = INK; out.fillRect(x - 10, y - 9, full.length * 16 + 18, 36);
  c.forEach(w => { const s = w.w.replace(/[.,:;…]$/, ''); txt(s, x, y, 16, t >= w.s - .03 && t < w.e + .06 ? '#f5c531' : '#f6f1e0', { left: 1, b: 0 }); x += (s.length + 1) * 16; }); } }
// ---------- retratos ----------
const IMG = {}; const ready = Promise.all(['anc', 'mar', 'son'].map(k => new Promise(r => { const im = new Image(); im.onload = r; im.src = 'data:image/svg+xml;utf8,' + encodeURIComponent(`<svg xmlns="http://www.w3.org/2000/svg" width="360" height="460" viewBox="-180 -640 360 460">${bust(k).replace(/<g class="arm">.*?<\/g>/s, '')}</svg>`); IMG[k] = im; })));
function rbox(t, a, b, k, name, job) { // cuadro de diálogo tipo RPG
  if (t < a || t >= b) return; const y = 152, c = out, X = Math.round(lerp(-300, 0, io(P(t, a, .3)))); c.save(); c.translate(18 + X, 0); c.fillStyle = INK; c.fillRect(22, y, 280, 84); c.fillStyle = '#f6f1e0'; c.fillRect(25, y + 3, 274, 78); c.fillStyle = '#22508c'; c.fillRect(28, y + 6, 268, 72);
  c.drawImage(PORT[k], 32, y + 10); txt(name, 104, y + 20, 14, '#f5c531', { left: 1, b: 0 }); txt(job, 104, y + 48, 11, '#ffffff', { left: 1, b: 0 }); c.restore(); }
const PORT = {};
function ports() { for (const [k, bg] of [['anc', '#d9c9a4'], ['mar', '#8fd0c2'], ['son', '#8fb4cc']]) { const g = mk(64, 64); g.fillStyle = bg; g.fillRect(0, 0, 64, 64); g.imageSmoothingQuality = 'high'; g.drawImage(IMG[k], 0, 0, 360, 400, 3, 0, 58, 64.4);
  const I = g.getImageData(0, 0, 64, 64), D = I.data; for (let i = 0; i < D.length; i += 4) { const p = PR[LUT[(D[i] >> 3) << 10 | (D[i + 1] >> 3) << 5 | D[i + 2] >> 3]]; D[i] = p[0]; D[i + 1] = p[1]; D[i + 2] = p[2]; } g.putImageData(I, 0, 0); PORT[k] = g.canvas; } }
const poly = (c, pts, f, s, lw = 3) => { c.beginPath(); pts.forEach((p, i) => i ? c.lineTo(p[0], p[1]) : c.moveTo(p[0], p[1])); c.closePath(); if (f) { c.fillStyle = f; c.fill(); } if (s) { c.strokeStyle = s; c.lineWidth = lw; c.lineJoin = 'round'; c.stroke(); } };
function street(c, t, k) {
  let g = c.createLinearGradient(0, 0, 0, 330); g.addColorStop(0, '#6fa6dd'); g.addColorStop(1, '#b7d2dc'); c.fillStyle = g; c.fillRect(-60, -60, 480, 760);
  c.fillStyle = '#f6f1e0'; for (let i = 0; i < 6; i++) { const x = ((i * 97 + t * 5) % 520) - 80, y = 30 + rnd(i) * 150; c.beginPath(); c.ellipse(x, y, 46, 9, 0, 0, TAU); c.ellipse(x + 22, y - 7, 26, 10, 0, 0, TAU); c.ellipse(x - 30, y + 7, 40, 6, 0, 0, TAU); c.fill(); }
  const hill = (y, a, f, col) => { c.fillStyle = col; c.beginPath(); c.moveTo(-60, 420); for (let x = -60; x <= 420; x += 10) c.lineTo(x, y - Math.sin(x * f + y) * a - Math.sin(x * f * 2.3) * a * .4); c.lineTo(420, 420); c.fill(); };
  hill(230, 34, .013, '#55aba0'); hill(280, 22, .02, '#3f7d43');
  const CO = ['#d8a04a', '#e8692b', '#f6f1e0', '#55aba0', '#b8431f', '#d9c9a4', '#6fa6dd']; for (let i = 0; i < 9; i++) { const x = -50 + i * 52, h = 74 + rnd(i + 3) * 52; c.fillStyle = CO[i % 7]; c.fillRect(x, 400 - h, 52, h); c.strokeStyle = INK; c.lineWidth = 2; c.strokeRect(x, 400 - h, 52, h); poly(c, [[x - 4, 400 - h], [x + 56, 400 - h], [x + 48, 388 - h], [x + 4, 388 - h]], '#7a2318', INK, 2); c.fillStyle = '#2c3158'; c.fillRect(x + 8, 414 - h, 13, 17); c.fillRect(x + 31, 414 - h, 13, 17); c.fillStyle = '#ffe37a'; c.fillRect(x + 10, 416 - h, 4, 6); c.fillStyle = '#5a3626'; c.fillRect(x + 19, 372, 14, 28); }
  c.fillStyle = '#8c8a90'; c.fillRect(-60, 400, 480, 300); c.fillStyle = '#c9c4bb'; poly(c, [[70, 400], [290, 400], [520, 700], [-160, 700]], '#c9c4bb', INK, 2);
  c.strokeStyle = '#8c8a90'; c.lineWidth = 3; for (let i = 0; i < 6; i++) { const u = ((i + t * k * .8) % 6) / 6, y = 400 + 260 * u * u; c.beginPath(); c.moveTo(70 - 230 * (y - 400) / 300, y); c.lineTo(290 + 230 * (y - 400) / 300, y); c.stroke(); }
}
const FW = 760, FH = 150, FC = 75, SP = 84;
function weave(cols) { const c = mk(FW, FH);
  const path = ph => { c.beginPath(); for (let x = -10; x <= FW + 10; x += 3) c.lineTo(x, FC + Math.sin((x / SP) * Math.PI + ph) * 42); };
  const weft = (ph, a, b, d) => { c.lineCap = 'butt'; path(ph); c.strokeStyle = INK; c.lineWidth = 30; c.stroke(); path(ph); c.strokeStyle = b; c.lineWidth = 24; c.stroke(); c.save(); c.translate(0, -4); path(ph); c.strokeStyle = a; c.lineWidth = 14; c.stroke(); c.restore();
    c.strokeStyle = d; c.lineWidth = 2; for (let x = 0; x < FW; x += 9) { const y = FC + Math.sin(x / SP * Math.PI + ph) * 42; c.beginPath(); c.moveTo(x - 5, y + 11); c.quadraticCurveTo(x + 1, y, x + 5, y - 11); c.stroke(); } };
  weft(Math.PI, cols.w2, cols.w3, cols.w4);
  for (let i = 0; i * SP < FW + SP; i++) { const x = i * SP, r = 31; c.save(); c.beginPath(); c.ellipse(x, FC, r, r - 3, 0, 0, TAU); c.fillStyle = cols.b0; c.fill(); c.clip();
    for (let a = -5; a <= 5; a++) for (let b = -5; b <= 5; b++) { const px = x + a * 8 + (b & 1) * 4 + (rnd(a * 7 + b + i) - .5) * 3, py = FC + b * 7 + (rnd(a + b * 9 + i) - .5) * 3, q = Math.hypot(px - x, py - FC) / r; c.fillStyle = q < .45 ? (rnd(a + b * 3 + i * 5) > .4 ? cols.w1 : cols.w2) : rnd(a * 3 + b * 5 + i) > .5 ? cols.b1 : cols.b2; c.beginPath(); c.arc(px, py, 3.6, 0, TAU); c.fill(); c.strokeStyle = cols.b0; c.lineWidth = 1; c.stroke(); }
    c.restore(); c.strokeStyle = INK; c.lineWidth = 3; c.beginPath(); c.ellipse(x, FC, r, r - 3, 0, 0, TAU); c.stroke(); }
  weft(0, cols.w1, cols.w2, cols.w3); return c.canvas; }
const FACE = Array.from({ length: 60 }, (_, i) => ({ x: (i % 6) * 74 - 20 + rnd(i) * 30, y: Math.floor(i / 6) * 70 - 20 + rnd(i + 90) * 30, r: 40 + rnd(i + 40) * 16, k: rnd(i + 7) }));
function facets(c, hot) { c.fillStyle = '#1f2140'; c.fillRect(-10, -10, 400, 680); FACE.forEach((f, n) => { const pts = []; for (let i = 0; i < 6; i++) { const a = i / 6 * TAU + f.k; pts.push([f.x + Math.cos(a) * f.r * (.8 + rnd(n * 6 + i) * .4), f.y + Math.sin(a) * f.r * (.8 + rnd(n * 3 + i) * .4)]); } poly(c, pts, f.k > .6 ? '#2c3158' : '#232647', '#141428', 2); if (f.k > .82) { c.save(); c.beginPath(); pts.forEach(p => c.lineTo(p[0], p[1])); c.clip(); c.strokeStyle = '#3c4672'; c.lineWidth = 3; for (let i = -60; i < 60; i += 9) { c.beginPath(); c.moveTo(f.x + i - 40, f.y + 40); c.lineTo(f.x + i + 40, f.y - 40); c.stroke(); } c.restore(); } });
  if (hot > 0) { const g = c.createRadialGradient(180, 255, 10, 180, 255, 210); g.addColorStop(0, `rgba(232,105,43,${.75 * hot})`); g.addColorStop(.5, `rgba(122,35,24,${.6 * hot})`); g.addColorStop(1, 'rgba(63,20,32,0)'); c.fillStyle = g; c.fillRect(-10, -10, 400, 680); } }
function local(c, t) { c.setTransform(1, 0, 0, 1, 0, 0); street(c, 3, 0); c.fillStyle = '#d9c9a4'; c.fillRect(18, 130, 324, 330); c.strokeStyle = INK; c.lineWidth = 4; c.strokeRect(18, 130, 324, 330); c.fillStyle = '#b39f78'; for (let i = 0; i < 40; i++) c.fillRect(24 + rnd(i) * 300, 250 + rnd(i + 50) * 200, 14, 5);
  c.fillStyle = '#22508c'; c.fillRect(28, 142, 304, 72); c.strokeRect(28, 142, 304, 72); c.strokeStyle = '#f5c531'; c.lineWidth = 2; c.setLineDash([6, 4]); c.strokeRect(34, 148, 292, 60); c.setLineDash([]);
  for (let i = 0; i < 10; i++) { const x = 20 + i * 32; poly(c, [[x, 220], [x + 32, 220], [x + 32, 252], [x + 16, 264], [x, 252]], i % 2 ? '#f6f1e0' : '#b8431f', INK, 2); }
  c.fillStyle = '#1f2140'; c.fillRect(34, 276, 292, 150); c.fillStyle = '#5a3626'; c.fillRect(34, 276, 292, 8); const g = c.createLinearGradient(0, 284, 0, 426); g.addColorStop(0, '#8a5638'); g.addColorStop(1, '#d8a04a'); c.fillStyle = g; c.fillRect(38, 284, 284, 138);
  for (let i = 0; i < 9; i++) { c.fillStyle = ['#e8692b', '#55aba0', '#f5c531', '#8a5a9a', '#4583c8'][i % 5]; c.fillRect(48 + i * 31, 290, 12, 18); c.fillStyle = '#5a3626'; c.fillRect(45 + i * 31, 287, 18, 3); c.fillRect(45 + i * 31, 308, 18, 3); }
  c.save(); c.beginPath(); c.rect(38, 284, 284, 138); c.clip(); c.imageSmoothingQuality = 'high'; [['mar', 88], ['son', 272], ['anc', 180]].forEach(([k, x], i) => { const s = k === 'anc' ? 112 : 100, y = 424 - s * 1.12 + Math.round(Math.sin(t * 5 + i * 2) * 1.5) + 90 * (1 - eb(P(t, 23.1 + i * .15, .4))); c.drawImage(IMG[k], x - s / 2, y, s, s * 1.278); }); c.restore();
  c.strokeStyle = INK; c.lineWidth = 4; c.strokeRect(36, 282, 288, 142); c.fillStyle = '#5a3626'; c.fillRect(28, 424, 304, 12); }
const cA = mk(), cB = mk();
