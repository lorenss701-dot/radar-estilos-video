window.DURATION = 29.4;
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
function txt(s0, x, y, size, col, o = {}) { const s = s0.replace(/Í/g, 'I').replace(/Á/g, 'A'), til = [...s0].map((q, i) => 'ÍÁ'.includes(q) ? i : -1).filter(i => i >= 0), u = size / 8; const c = o.c || out; c.font = size + 'px PX'; c.textBaseline = 'top'; const w = s.length * size; x = Math.round(o.left ? x : x - w / 2); y = Math.round(y);
  const b = o.b ?? Math.max(2, size >> 3); c.fillStyle = INK; for (let i = -b; i <= b; i++) for (let j = -b; j <= b + (size > 12 ? 2 : 0); j++) c.fillText(s, x + i, y + j); til.forEach(i => c.fillRect(x + (i * 8 + 3) * u - b, y - 3 * u - b, 3 * u + 2 * b, 2 * u + 2 * b)); c.fillStyle = col; c.fillText(s, x, y); til.forEach(i => { c.fillRect(x + (i * 8 + 4) * u, y - 3 * u, 2 * u, u); c.fillRect(x + (i * 8 + 3) * u, y - 2 * u, 2 * u, u); }); }
function label(t, a, b, lines, y = 84) { if (t < a || t >= b) return; const u = P(t, a, .22); lines.forEach(([s, col, sz], i) => { const n = Math.ceil(s.length * P(t, a + i * .15, .3)); if (!n) return; txt(s.slice(0, n).padEnd(s.length, ' '), 180, y - (1 - u) * 8, sz || 16, col); y += (sz || 16) + 12; }); }
const CH = []; { let cur = []; WORDS.forEach((w, i) => { cur.push(w); const n = WORDS[i + 1]; if (/[.,:;?]$/.test(w.w) || cur.length >= 3 || !n || cur.concat(n).map(q => q.w).join(' ').length > 20) { CH.push(cur); cur = []; } }); }
function caps(t) { for (let i = 0; i < CH.length; i++) { const c = CH[i], n = CH[i + 1], e = Math.min(c[c.length - 1].e + .35, n ? n[0].s - .03 : 99); if (t < c[0].s - .03 || t >= e) continue;
  const full = c.map(w => w.w.replace(/[.,:;]$/, '')).join(' '); let x = 180 - full.length * 8; const y = 476; out.fillStyle = INK; out.fillRect(x - 10, y - 9, full.length * 16 + 18, 36);
  c.forEach(w => { const s = w.w.replace(/[.,:;]$/, ''); txt(s, x, y, 16, t >= w.s - .03 && t < w.e + .06 ? '#f5c531' : '#f6f1e0', { left: 1, b: 0 }); x += (s.length + 1) * 16; }); } }
// ---------- retratos ----------
const IMG = {}; const ready = Promise.all(['anc', 'mar', 'son'].map(k => new Promise(r => { const im = new Image(); im.onload = r; im.src = 'data:image/svg+xml;utf8,' + encodeURIComponent(`<svg xmlns="http://www.w3.org/2000/svg" width="360" height="460" viewBox="-180 -640 360 460">${bust(k).replace(/<g class="arm">.*?<\/g>/s, '')}</svg>`); IMG[k] = im; })));
function rbox(t, a, b, k, name, job) { // cuadro de diálogo tipo RPG
  if (t < a || t >= b) return; const y = 152, c = out, X = Math.round(lerp(-300, 0, io(P(t, a, .3)))); c.save(); c.translate(18 + X, 0); c.fillStyle = INK; c.fillRect(22, y, 280, 84); c.fillStyle = '#f6f1e0'; c.fillRect(25, y + 3, 274, 78); c.fillStyle = '#22508c'; c.fillRect(28, y + 6, 268, 72);
  c.drawImage(PORT[k], 32, y + 10); txt(name, 104, y + 20, 14, '#f5c531', { left: 1, b: 0 }); txt(job, 104, y + 48, 11, '#ffffff', { left: 1, b: 0 }); c.restore(); }
const PORT = {};
function ports() { for (const [k, bg] of [['anc', '#d9c9a4'], ['mar', '#8fd0c2'], ['son', '#8fb4cc']]) { const g = mk(64, 64); g.fillStyle = bg; g.fillRect(0, 0, 64, 64); g.imageSmoothingQuality = 'high'; g.drawImage(IMG[k], 0, 0, 360, 400, 3, 0, 58, 64.4);
  const I = g.getImageData(0, 0, 64, 64), D = I.data; for (let i = 0; i < D.length; i += 4) { const p = PR[LUT[(D[i] >> 3) << 10 | (D[i + 1] >> 3) << 5 | D[i + 2] >> 3]]; D[i] = p[0]; D[i + 1] = p[1]; D[i + 2] = p[2]; } g.putImageData(I, 0, 0); PORT[k] = g.canvas; } }
// ---------- calle y persona ----------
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
const CX = 180, CY = 338; // punto de la entrepierna en pantalla
function hole(c, r, jit = 0) { const pts = []; for (let i = 0; i < 26; i++) { const a = i / 26 * TAU, q = (i % 2 ? .72 : 1) * (.85 + rnd(i + jit) * .3); pts.push([Math.cos(a) * 25 * r * q, 13 + Math.sin(a) * 12 * r * q]); } return pts; }
function person(c, t, o) { // origen en la entrepierna
  const w = o.walk ? (t / .84) * TAU : 0, A = o.walk ? 1 : 0, sway = Math.sin(w) * 3 * A; c.save(); c.translate(sway, -Math.abs(Math.sin(w)) * 3 * A);
  // torso
  const arm = (s) => { const q = Math.sin(w) * s * 14 * A; c.lineCap = 'round'; for (const [e, col1, col2] of [[6, INK, INK], [0, '#d9a07a', '#e8692b']]) { c.strokeStyle = c.fillStyle = col1; c.lineWidth = 21 + e; c.beginPath(); c.moveTo(s * 92, -120 + q * .4); c.lineTo(s * 88, -40 + q); c.stroke(); c.beginPath(); c.arc(s * 87, -30 + q, 13 + e / 2, 0, TAU); c.fill(); c.strokeStyle = col2; c.lineWidth = 29 + e; c.beginPath(); c.moveTo(s * 66, -204); c.quadraticCurveTo(s * 90, -170, s * 92, -126 + q * .4); c.stroke(); } };
  // cuello y cabeza genérica
  c.fillStyle = INK; c.fillRect(-19, -262, 38, 40); c.fillStyle = '#b97f5c'; c.fillRect(-16, -262, 32, 40); c.fillStyle = INK; c.beginPath(); c.ellipse(0, -284, 38, 43, 0, 0, TAU); c.fill(); c.fillStyle = '#d9a07a'; c.beginPath(); c.ellipse(0, -284, 35, 40, 0, 0, TAU); c.fill(); c.fillStyle = '#5a3626'; c.beginPath(); c.ellipse(0, -300, 37, 27, 0, Math.PI, TAU); c.quadraticCurveTo(20, -304, 0, -298); c.quadraticCurveTo(-20, -306, -37, -296); c.fill(); c.fillStyle = INK; c.fillRect(-15, -286, 5, 7); c.fillRect(10, -286, 5, 7); c.strokeStyle = INK; c.lineWidth = 2.5; c.beginPath(); c.arc(0, -270, 11, .3, Math.PI - .3); c.stroke();
  arm(-1); arm(1);
  const leg = (s) => { const p = Math.sin(w) * s * A, fy = p * 15, wd = 1 + p * .07, sh = p < -.1; const X = (v) => s * v * wd;
    const L = [[0, -4], [X(-1), 40], [X(5), 118 + fy * .5], [X(9), 212 + fy], [X(54), 212 + fy], [X(55), 118 + fy * .5], [X(65), 10], [s * 62, -66], [0, -66]];
    // zapato
    c.fillStyle = INK; c.beginPath(); c.ellipse(X(32), 226 + fy, 28 * wd, 19, 0, 0, TAU); c.fill(); c.fillStyle = '#f6f1e0'; c.beginPath(); c.ellipse(X(32), 226 + fy, 25 * wd, 16, 0, 0, TAU); c.fill(); c.fillStyle = '#b8431f'; c.beginPath(); c.ellipse(X(32), 221 + fy, 21 * wd, 12, 0, 0, TAU); c.fill();
    const g = c.createLinearGradient(0, 0, s * 62, 0); g.addColorStop(0, sh ? '#173a6b' : '#22508c'); g.addColorStop(.35, sh ? '#22508c' : '#2f68ad'); g.addColorStop(.62, sh ? '#2f68ad' : '#4583c8'); g.addColorStop(1, '#22508c'); poly(c, L, g, INK, 3);
    c.strokeStyle = '#d8a04a'; c.lineWidth = 1.6; c.setLineDash([5, 3]); c.beginPath(); c.moveTo(X(50), 203 + fy); c.lineTo(X(12), 203 + fy); c.stroke(); c.beginPath(); c.moveTo(s * 58, -50); c.lineTo(X(60), 10); c.lineTo(X(50), 118 + fy * .5); c.stroke(); c.setLineDash([]);
    c.strokeStyle = '#173a6b'; c.lineWidth = 2; for (let i = 0; i < 3; i++) { c.beginPath(); c.moveTo(X(8), 20 + i * 13); c.quadraticCurveTo(X(22), 22 + i * 13, X(34), 14 + i * 13); c.stroke(); } };
  if (Math.sin(w) > 0) { leg(-1); leg(1); } else { leg(1); leg(-1); }
  // cadera: tapa la unión y lleva costuras
  poly(c, [[-61, -66], [61, -66], [63, -18], [22, -2], [0, 6], [-22, -2], [-63, -18]], '#2f68ad'); c.strokeStyle = INK; c.lineWidth = 3; c.beginPath(); c.moveTo(-62, -66); c.lineTo(-64, -16); c.moveTo(62, -66); c.lineTo(64, -16); c.stroke();
  if (o.s > 2) { c.save(); c.beginPath(); for (const q of [-1, 1]) { c.moveTo(0, -60); c.lineTo(q * 59, -60); c.lineTo(q * 61, 10); c.lineTo(q * 51, 118); c.lineTo(q * 50, 200); c.lineTo(q * 13, 200); c.lineTo(q * 9, 118); c.lineTo(q * 3, 40); c.closePath(); } c.clip(); c.globalAlpha = clamp((o.s - 2) / 2) * .55; c.strokeStyle = '#6fa6dd'; c.lineWidth = .8; for (let i = -150; i < 150; i += 3) { c.beginPath(); c.moveTo(i - 87, 200); c.lineTo(i + 87, -60); c.stroke(); } c.restore(); }
  c.strokeStyle = INK; c.lineWidth = 2; c.beginPath(); c.moveTo(0, -50); c.lineTo(0, 6); c.stroke(); c.strokeStyle = '#d8a04a'; c.lineWidth = 1.6; c.setLineDash([5, 3]); c.beginPath(); c.moveTo(4, -48); c.lineTo(4, 4); c.moveTo(14, -48); c.quadraticCurveTo(15, -18, 5, -10); c.moveTo(-58, -36); c.quadraticCurveTo(-34, -28, -28, -48); c.moveTo(58, -36); c.quadraticCurveTo(34, -28, 28, -48); c.stroke(); c.setLineDash([]);
  if (o.s > 1.5) { c.strokeStyle = '#d8a04a'; c.lineWidth = 1.2; c.setLineDash([4, 2.5]); for (const s of [-1, 1]) { c.beginPath(); c.moveTo(s * 3, 2); c.quadraticCurveTo(s * 26, -1, s * 60, -14); c.stroke(); } c.setLineDash([]); }
  if (o.worn) { c.save(); c.translate(0, 13); c.scale(1, .5); const wg = c.createRadialGradient(0, 0, 4, 0, 0, 36); wg.addColorStop(0, `rgba(183,210,220,${.95 * o.worn})`); wg.addColorStop(.5, `rgba(164,203,238,${.6 * o.worn})`); wg.addColorStop(1, 'rgba(111,166,221,0)'); c.fillStyle = wg; c.fillRect(-36, -36, 72, 72); c.restore(); }
  if (o.hole) { const h = hole(c, o.hole); poly(c, h, '#1f2140', '#f6f1e0', 1.6); c.strokeStyle = '#d6dee4'; c.lineWidth = 1; for (let i = 0; i < 9; i++) { const x = (-18 + i * 4.5) * o.hole; c.beginPath(); c.moveTo(x, 13 - 9 * o.hole); c.quadraticCurveTo(x + 3, 13, x + (rnd(i) - .5) * 9, 13 + (i % 3 ? -1 : 9) * o.hole); c.stroke(); } }
  if (o.fixed) { c.strokeStyle = '#4583c8'; c.lineWidth = 1.6; c.beginPath(); for (let i = 0; i < 19; i++) c.lineTo(-22 + i * 2.5, i % 2 ? 6 : 20); c.stroke(); }
  // pretina y camiseta
  poly(c, [[-74, -230], [74, -230], [68, -78], [-68, -78]], '#e8692b', INK, 3); c.fillStyle = '#b8431f'; c.fillRect(-66, -92, 132, 12); c.beginPath(); c.moveTo(-72, -200); c.lineTo(-52, -90); c.lineTo(-66, -90); c.fill();
  poly(c, [[-66, -82], [66, -82], [64, -62], [-64, -62]], '#22508c', INK, 3); c.fillStyle = '#f5c531'; c.beginPath(); c.arc(0, -72, 6, 0, TAU); c.fill(); c.fillStyle = '#2f68ad'; for (const x of [-44, 38]) { c.fillRect(x, -85, 7, 25); c.strokeStyle = INK; c.lineWidth = 1.5; c.strokeRect(x, -85, 7, 25); }
  c.restore();
}
function calle(c, t, o) { c.setTransform(1, 0, 0, 1, 0, 0); const s = o.s || 1, u = clamp(Math.log(s) / Math.log(9)), ty = lerp(CY, 300, u);
  c.setTransform(s, 0, 0, s, CX - CX * s, ty - (CY + 8 * u) * s); street(c, t, o.walk ? 1 : 0); c.fillStyle = '#8c8a90'; c.beginPath(); c.ellipse(CX, CY + 236, 92, 12, 0, 0, TAU); c.fill(); c.translate(CX, CY); person(c, t, o); c.setTransform(1, 0, 0, 1, 0, 0); }
// ---------- corte de la tela ----------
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
const DEN = { b0: '#173a6b', b1: '#4583c8', b2: '#2f68ad', w1: '#f6f1e0', w2: '#d9c9a4', w3: '#b39f78', w4: '#8c8a90' };
const TOP = weave({ ...DEN, b0: '#173a6b', b1: '#2f68ad', b2: '#22508c', w1: '#d6dee4', w2: '#a9b6cc', w3: '#7b89ad', w4: '#56618c' }), OUR = weave(DEN), PAT = weave({ b0: '#7a2318', b1: '#e8692b', b2: '#b8431f', w1: '#ffe37a', w2: '#f5c531', w3: '#d8a04a', w4: '#b39f78' });
const FY = 330; // centro de nuestra tela
const SN = [6.2, 6.9, 7.5, 8.1];
const FACE = Array.from({ length: 60 }, (_, i) => ({ x: (i % 6) * 74 - 20 + rnd(i) * 30, y: Math.floor(i / 6) * 70 - 20 + rnd(i + 90) * 30, r: 40 + rnd(i + 40) * 16, k: rnd(i + 7) }));
function facets(c, hot) { c.fillStyle = '#1f2140'; c.fillRect(-10, -10, 400, 680); FACE.forEach((f, n) => { const pts = []; for (let i = 0; i < 6; i++) { const a = i / 6 * TAU + f.k; pts.push([f.x + Math.cos(a) * f.r * (.8 + rnd(n * 6 + i) * .4), f.y + Math.sin(a) * f.r * (.8 + rnd(n * 3 + i) * .4)]); } poly(c, pts, f.k > .6 ? '#2c3158' : '#232647', '#141428', 2); if (f.k > .82) { c.save(); c.beginPath(); pts.forEach(p => c.lineTo(p[0], p[1])); c.clip(); c.strokeStyle = '#3c4672'; c.lineWidth = 3; for (let i = -60; i < 60; i += 9) { c.beginPath(); c.moveTo(f.x + i - 40, f.y + 40); c.lineTo(f.x + i + 40, f.y - 40); c.stroke(); } c.restore(); } });
  if (hot > 0) { const g = c.createRadialGradient(180, 255, 10, 180, 255, 210); g.addColorStop(0, `rgba(232,105,43,${.75 * hot})`); g.addColorStop(.5, `rgba(122,35,24,${.6 * hot})`); g.addColorStop(1, 'rgba(63,20,32,0)'); c.fillStyle = g; c.fillRect(-10, -10, 400, 680); } }
const TMP = mk(FW, FH);
function eroded(src, dep, wid, seed, line) { const c = TMP; c.setTransform(1, 0, 0, 1, 0, 0); c.globalCompositeOperation = 'source-over'; c.clearRect(0, 0, FW, FH); c.drawImage(src, 0, 0); if (dep <= 0) return c.canvas; const ed = []; for (let x = 0; x <= FW; x += 5) { const g = Math.exp(-(((x - 380) / wid) ** 2)); ed.push([x, 14 + dep * g + (rnd(x + seed) - .5) * 16 * Math.min(1, g * 1.6) - (g < .03 ? 12 : 0)]); }
  c.globalCompositeOperation = 'destination-out'; c.beginPath(); c.moveTo(0, -5); ed.forEach(p => c.lineTo(p[0], p[1])); c.lineTo(FW, -5); c.fill(); c.globalCompositeOperation = 'source-atop'; c.lineJoin = 'round'; for (const [w, col] of [[9, '#7a2318'], [4, line]]) { c.beginPath(); ed.forEach(p => c.lineTo(p[0], p[1])); c.strokeStyle = col; c.lineWidth = w; c.stroke(); } c.globalCompositeOperation = 'source-over'; return c.canvas; }
function fray(c, x, dir, seed, len, y0 = -44, n = 15) { for (let i = 0; i < n; i++) { const y = FY + y0 + i * 6.4, l = len * (.45 + rnd(seed + i) * .75), dy = (rnd(seed + i * 3) - .4) * 26; for (const [w, col] of [[5, INK], [2.6, i % 3 ? '#f6f1e0' : '#6fa6dd']]) { c.strokeStyle = col; c.lineWidth = w; c.lineCap = 'round'; c.beginPath(); c.moveTo(x - dir * 12, y); c.quadraticCurveTo(x + dir * l * .5, y - 3, x + dir * l, y + dy); c.stroke(); } } }
function corte(c, t, o = {}) {
  c.setTransform(1, 0, 0, 1, 0, 0); let sh = 0; SN.forEach(s => { if (t >= s && t < s + .28) sh = (1 - (t - s) / .28) * (s > 8 ? 9 : 5); }); if (o.still) sh = 0;
  c.translate(Math.round(Math.sin(t * 90) * sh), Math.round(Math.cos(t * 77) * sh));
  const rep = !o.still && t > 11, z = o.still ? 1 : rep ? 1 : 1 + .16 * io(P(t, 3.4, 4.6)) - .16 * io(P(t, 8.2, 1.3)); c.translate(180, 300); c.scale(z, z); c.translate(-180, -300);
  let dep = 0; if (!rep) { dep = 26 * P(t, 4, 2.2); SN.forEach((s, i) => dep += [22, 24, 22, 0][i] * io(P(t, s, .15))); } if (o.still) dep = 30;
  const heat = o.still || rep ? 0 : P(t, 3.8, 3) * (1 - P(t, 8.4, .9)); facets(c, heat);
  c.fillStyle = 'rgba(20,20,40,.55)'; c.fillRect(-10, FY + 40, 400, 400);
  const gapF = rep ? 44 * (1 - .82 * io(P(t, 15, 2.7))) : 46 * eb(P(t, 8.1, 1.1)), gap = o.still ? 0 : gapF;
  // parche
  if (rep) { const ax = lerp(-420, 0, io(P(t, 12.2, 1.0))), ay = lerp(150, 84, io(P(t, 13.6, .4))); c.drawImage(eroded(PAT, 0), 200, 0, 372, FH, -6 + ax, FY - FC + ay, 372, FH * .8);
    if (ax < -1) { /* borde del corte */ c.strokeStyle = '#f6f1e0'; c.lineWidth = 3; c.beginPath(); for (let i = 0; i < 12; i++) c.lineTo(366 + ax + (i % 2 ? 6 : 0), FY - FC + ay + 8 + i * 9); c.stroke(); } }
  // nuestra tela, en dos mitades
  const full = eroded(OUR, rep ? 0 : dep, o.still ? 150 : 100, 3, '#f6f1e0'), off = 200;
  if (gap < 1) c.drawImage(full, off, 0, 380, FH, -20, FY - FC, 380, FH);
  else { const lift = rep ? 0 : 9 * P(t, 8.1, 1); c.save(); c.translate(-gap, lift); c.drawImage(full, off, 0, 200, FH, -20, FY - FC, 200, FH); fray(c, 180, 1, 5, Math.min(gap * .9, 34), ...(rep ? [] : [28, 5])); c.restore(); c.save(); c.translate(gap, lift); c.drawImage(full, off + 200, 0, 200, FH, 180, FY - FC, 200, FH); fray(c, 180, -1, 60, Math.min(gap * .9, 34), ...(rep ? [] : [28, 5])); c.restore(); }
  // la otra tela, que roza
  if (!rep && !o.still) { const dx = Math.sin((t - 3.5) / .78 * TAU) * 34 * (1 - P(t, 8.1, .4)), up = 230 * io(P(t, 8.3, .8)), d2 = dep * .22; c.save(); c.translate(180 + dx, 186 - up); c.scale(1, -1); c.drawImage(eroded(TOP, d2, 90, 41, '#a4cbee'), 170, 0, 420, FH, -210, -FC, 420, FH); c.restore(); }
  // fibras que saltan
  if (!rep && !o.still) for (let i = 0; i < 90; i++) { const b = 4 + rnd(i) * 5.2, a = t - b; if (a < 0 || a > 1.1) continue; const sd = rnd(i + 5) - .5, x = 180 + sd * 130 + sd * 190 * a, y = 262 + dep * .5 - 70 * a * rnd(i + 9) + 150 * a * a; c.save(); c.translate(x, y); c.rotate(i + a * 6); c.strokeStyle = INK; c.lineWidth = 5; c.beginPath(); c.moveTo(-6, 0); c.quadraticCurveTo(0, -6, 6, 0); c.stroke(); c.strokeStyle = ['#f6f1e0', '#6fa6dd', '#f5c531'][i % 3]; c.lineWidth = 2.5; c.stroke(); c.restore(); }
  if (!o.still) SN.forEach((s, i) => { const a = (t - s) / .2; if (a < 0 || a > 1) return; const y = 285 + i * 18; c.strokeStyle = i % 2 ? '#ffe37a' : '#ffffff'; c.lineWidth = 5; for (let k = 0; k < 9; k++) { const g = k / 9 * TAU; c.beginPath(); c.moveTo(180 + Math.cos(g) * (14 + 40 * a), y + Math.sin(g) * (14 + 40 * a)); c.lineTo(180 + Math.cos(g) * (26 + 66 * a), y + Math.sin(g) * (26 + 66 * a)); c.stroke(); } });
  // zurcido
  if (rep && t > 14.8) { const n = 10, u = P(t, 15, 2.7) * n, pt = i => [70 + i * 22, i % 2 ? FY + 128 : FY - 66], k = Math.min(n - 1, Math.floor(u)), f = u >= n ? 1 : u - k; const pts = []; for (let i = 0; i <= k; i++) pts.push(pt(i)); const a = pt(k), b = pt(k + 1), tip = [lerp(a[0], b[0], f), lerp(a[1], b[1], f)]; pts.push(tip);
    c.lineJoin = 'round'; for (const [w, col] of [[9, INK], [5, '#6fa6dd'], [1.5, '#a4cbee']]) { c.beginPath(); pts.forEach(p => c.lineTo(p[0], p[1])); c.strokeStyle = col; c.lineWidth = w; c.stroke(); }
    if (t < 17.75) { const d = Math.atan2(b[1] - a[1], b[0] - a[0]); c.save(); c.translate(tip[0], tip[1]); c.rotate(d); poly(c, [[-14, -5], [40, -4], [66, 0], [40, 4], [-14, 5]], '#d6dee4', INK, 3); c.fillStyle = '#ffffff'; c.fillRect(-8, -2, 46, 2); c.fillStyle = INK; c.fillRect(-10, -1, 9, 3); c.restore(); } }
  c.setTransform(1, 0, 0, 1, 0, 0);
}
// ---------- sastrería ----------
function local(c, t) { c.setTransform(1, 0, 0, 1, 0, 0); street(c, 3, 0); c.fillStyle = '#d9c9a4'; c.fillRect(18, 130, 324, 330); c.strokeStyle = INK; c.lineWidth = 4; c.strokeRect(18, 130, 324, 330); c.fillStyle = '#b39f78'; for (let i = 0; i < 40; i++) c.fillRect(24 + rnd(i) * 300, 250 + rnd(i + 50) * 200, 14, 5);
  c.fillStyle = '#22508c'; c.fillRect(28, 142, 304, 72); c.strokeRect(28, 142, 304, 72); c.strokeStyle = '#f5c531'; c.lineWidth = 2; c.setLineDash([6, 4]); c.strokeRect(34, 148, 292, 60); c.setLineDash([]);
  for (let i = 0; i < 10; i++) { const x = 20 + i * 32; poly(c, [[x, 220], [x + 32, 220], [x + 32, 252], [x + 16, 264], [x, 252]], i % 2 ? '#f6f1e0' : '#b8431f', INK, 2); }
  c.fillStyle = '#1f2140'; c.fillRect(34, 276, 292, 150); c.fillStyle = '#5a3626'; c.fillRect(34, 276, 292, 8); const g = c.createLinearGradient(0, 284, 0, 426); g.addColorStop(0, '#8a5638'); g.addColorStop(1, '#d8a04a'); c.fillStyle = g; c.fillRect(38, 284, 284, 138);
  for (let i = 0; i < 9; i++) { c.fillStyle = ['#e8692b', '#55aba0', '#f5c531', '#8a5a9a', '#4583c8'][i % 5]; c.fillRect(48 + i * 31, 290, 12, 18); c.fillStyle = '#5a3626'; c.fillRect(45 + i * 31, 287, 18, 3); c.fillRect(45 + i * 31, 308, 18, 3); }
  c.save(); c.beginPath(); c.rect(38, 284, 284, 138); c.clip(); c.imageSmoothingQuality = 'high'; [['mar', 88], ['son', 272], ['anc', 180]].forEach(([k, x], i) => { const s = k === 'anc' ? 112 : 100, y = 424 - s * 1.12 + Math.round(Math.sin(t * 5 + i * 2) * 1.5) + 90 * (1 - eb(P(t, 23.1 + i * .15, .4))); c.drawImage(IMG[k], x - s / 2, y, s, s * 1.278); }); c.restore();
  c.strokeStyle = INK; c.lineWidth = 4; c.strokeRect(36, 282, 288, 142); c.fillStyle = '#5a3626'; c.fillRect(28, 424, 304, 12); }
// ---------- montaje ----------
const cA = mk(), cB = mk();
const zoom = (t, a, d, s0, s1) => Math.exp(lerp(Math.log(s0), Math.log(s1), io(P(t, a, d))));
window.render = t => {
  let b = null, m = 0; const calleA = { walk: 1, s: zoom(t, 2.0, 1.4, 1, 9), worn: P(t, .5, 2) };
  if (t < 3.45) { calle(cA, t, calleA); if (t > 3.05) { corte(cB, t); b = cB; m = P(t, 3.05, .38); } }
  else if (t < 9.7) corte(cA, t);
  else if (t < 12) { const h = { s: t < 11.2 ? zoom(t, 9.7, 1.0, 9, 2.1) : zoom(t, 11.2, .8, 2.1, 9), hole: 1, worn: .8 }; calle(cA, t, h); if (t < 10.05) { corte(cB, t); b = cB; m = 1 - P(t, 9.7, .35); } if (t > 11.7) { corte(cB, t); b = cB; m = P(t, 11.7, .3); } }
  else if (t < 17.95) corte(cA, t);
  else if (t < 23) { const h = { walk: t > 18.7, s: zoom(t, 17.95, 1.0, 9, 1.25), fixed: t < 20.5, worn: t < 20.5 ? 0 : 1 }; if (t >= 20.4) h.s = zoom(t, 20.4, .4, 1.25, 1); calle(cA, t, h); if (t < 18.3) { corte(cB, t); b = cB; m = 1 - P(t, 17.95, .35); }
    if (t > 20.6) { corte(cB, t, { still: 1 }); const r = 128 * eb(P(t, 20.6, .35)), y = 334; cA.fillStyle = INK; cA.beginPath(); cA.arc(180, y, r + 9, 0, TAU); cA.fill(); cA.fillStyle = '#f5c531'; cA.beginPath(); cA.arc(180, y, r + 5, 0, TAU); cA.fill(); cA.save(); cA.beginPath(); cA.arc(180, y, Math.max(0, r), 0, TAU); cA.clip(); cA.drawImage(cB.canvas, 0, 0); cA.restore(); }
    if (t > 22.75) { local(cB, t); b = cB; m = P(t, 22.75, .25); } }
  else local(cA, t);
  flush(cA, b, m);
  const Y = '#f5c531', C = '#f6f1e0';
  if (t < 2.5) { txt('ASÍ SE MUERE', 180, 136, 24, C, { b: 3 }); if (t >= 0) txt('UN JEAN', 180, 170, 40, Y, { b: 4 }); }
  label(t, 3.6, 5.6, [['TELA CONTRA TELA', C]], 66); label(t, 5.7, 7.0, [['SE ADELGAZA', C]], 66); label(t, 7.0, 8.1, [['LOS HILOS', C], ['SE REVIENTAN', Y]], 56); label(t, 8.15, 9.8, [['SE ABRE', Y, 32]], 62);
  label(t, 10.2, 11.5, [['TIENE', C, 24], ['ARREGLO', Y, 32]]); label(t, 12.1, 14.7, [['REFUERZO', Y, 24], ['POR DENTRO', C]]); label(t, 14.85, 17.9, [['ZURCIDO', Y, 24], ['HILO DEL MISMO TONO', C, 14]]);
  label(t, 18.5, 20.4, [['CASI NO', C, 24], ['SE NOTA', Y, 24]]); label(t, 20.6, 22.8, [['TELA DELGADITA', C], ['¡TRÁELO YA!', Y, 24]], 134);
  if (t > 22.98) { txt('SASTRERÍA', 180, 154, 16, C, { b: 0 }); txt('MARÍA C', 180, 182, 24, Y, { b: 0 }); }
  label(t, 25.75, 99, [['COMPÁRTELO', Y, 32]], 72); if (t > 26.4) txt('@sastreenvigado', 180, 441, 12, C);
  rbox(t, 11.9, 14.65, 'anc', 'DON ANCÍZAR', 'corta el refuerzo'); rbox(t, 14.8, 17.9, 'mar', 'MARÍA', 'zurce el roto');
  caps(t);
};
const _r = window.render; window.render = undefined;
Promise.all([ready, document.fonts.load('16px PX', 'ÁÍa')]).then(() => { ports(); _r(0); window.render = _r; });
