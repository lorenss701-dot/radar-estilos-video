"""Arma escenas de sastrería (telas 3D) a partir de la base de closet-prioridades.
build(carpeta, body_html, css, tail_js, duracion). En tail_js, /*COMMON*/ inserta callouts, subtítulos y encabezados
(requiere STEPS, CALLS antes)."""
import json, os, re
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
COMMON = r"""
const svg = document.getElementById('svg'), callsEl = document.getElementById('calls');
const callEls = CALLS.map(c => { const d = document.createElement('div'); d.className = 'call ' + (c[6] || ''); callsEl.appendChild(d); const l = document.createElementNS('http://www.w3.org/2000/svg', 'line'); l.setAttribute('stroke', '#f6f1e7'); l.setAttribute('stroke-width', '3');
  const cc = document.createElementNS('http://www.w3.org/2000/svg', 'circle'); cc.setAttribute('r', '9'); cc.setAttribute('fill', c[6] === 'red' ? '#ff3b30' : c[6] === 'ok' ? '#1f9d55' : '#e8692b'); cc.setAttribute('stroke', '#f6f1e7'); cc.setAttribute('stroke-width', '4'); svg.append(l, cc); return { d, l, c: cc }; });
const CHUNKS = []; { let cur = []; WORDS.forEach((w, i) => { cur.push(w); const end = /[.,:;?]$/.test(w.w) || cur.length >= 3; if (end || i === WORDS.length - 1) { CHUNKS.push(cur); cur = []; } }); }
const disp = w => w.replace(/[.:;]$/, '');
const capEl = document.getElementById('cap'), hdr = document.getElementById('hdr'), hl = document.getElementById('hl'), ht = document.getElementById('ht');
function uiCommon(t) {
  const st = STEPS.find(s => t >= s[0] && t < s[1] + 0.05); hdr.style.opacity = st ? 1 : 0; if (st) { hl.textContent = st[2]; ht.textContent = st[3]; }
  let ch = null; for (let i = 0; i < CHUNKS.length; i++) { const c = CHUNKS[i], nx = CHUNKS[i + 1]; if (t >= c[0].s - .05 && t < (nx ? Math.min(nx[0].s - .05, c[c.length - 1].e + .6) : c[c.length - 1].e + .6)) ch = c; }
  capEl.innerHTML = ch ? ch.map(w => `<span class="${t >= w.s - .03 && t < w.e + .08 ? 'on' : ''}">${disp(w.w)}</span>`).join(' ') : '';
  const v = new THREE.Vector3(); CALLS.forEach((c, i) => { const o = fadeIO(t, c[0], c[1], .25), e = callEls[i]; e.d.style.opacity = o; e.l.style.opacity = o; e.c.style.opacity = o; if (o <= 0) return;
    v.copy(c[2]()).project(cam); const ax = (v.x + 1) / 2 * W, ay = (1 - v.y) / 2 * H; const bx2 = clamp(ax + c[4], 40, W - 520), by = clamp(ay + c[5], 400, H - 640);
    e.d.innerHTML = c[3]; e.d.style.left = bx2 + 'px'; e.d.style.top = by + 'px'; e.d.style.transform = `scale(${.85 + .15 * k(t, c[0], .3)})`;
    const lx = bx2 + e.d.offsetWidth / 2, ly = by + (by > ay ? 0 : e.d.offsetHeight); e.l.setAttribute('x1', ax); e.l.setAttribute('y1', ay); e.l.setAttribute('x2', lx); e.l.setAttribute('y2', ly); e.c.setAttribute('cx', ax); e.c.setAttribute('cy', ay); });
}
function brandShare(t, B0, S0) { const br = fadeIO(t, B0, S0, .35); document.getElementById('brand').style.opacity = br;
  ['b0', 'b1', 'b2', 'b3', 'b4', 'b5'].forEach((id, i) => { const e = document.getElementById(id); const a = k(t, B0 + i * 0.12, .3); e.style.opacity = a; e.style.transform = `translateY(${18 * (1 - a)}px)`; });
  const sh = document.getElementById('share'); sh.style.opacity = k(t, S0 + .05, .35); const s1 = document.getElementById('s1'); s1.style.transform = `scale(${1 + (t > S0 + .4 ? .04 * Math.sin((t - S0 - .4) * 8) : 0)})`; }
"""
HELP = r"""
const TICK = '<svg viewBox="0 0 24 24"><path d="M5 12.5l4.5 4.5L19 7.5" fill="none" stroke="#fff" stroke-width="3.4" stroke-linecap="round" stroke-linejoin="round"/></svg>';
const CHK = '<svg viewBox="0 0 24 24" style="width:30px;height:30px;vertical-align:-5px;margin-right:8px"><path d="M5 12.5l4.5 4.5L19 7.5" fill="none" stroke="#fff" stroke-width="3.6" stroke-linecap="round" stroke-linejoin="round"/></svg>';
function pw(t, pts) { if (t <= pts[0][0]) return pts[0].slice(1); for (let i = 1; i < pts.length; i++) if (t <= pts[i][0]) { const a = pts[i - 1], b = pts[i], x = sm((t - a[0]) / (b[0] - a[0])); return a.slice(1).map((v, j) => lerp(v, b[j + 1], x)); } return pts[pts.length - 1].slice(1); }
const tgt = new THREE.Vector3();
function camAt(t, apm = 0.6) { const [px, py, pz, tx, ty, tz, ap] = pw(t, KEYS.map(a => [a[0], ...a[1], ...a[2], a[3]])); cam.position.set(px + Math.sin(t * .5) * .01, py + Math.sin(t * .4) * .006, pz); tgt.set(tx, ty, tz); cam.lookAt(tgt); cam.updateMatrixWorld();
  bokeh.uniforms.focus.value = cam.position.distanceTo(tgt); bokeh.uniforms.aperture.value = ap * apm; }
const add = (m, cast = true, rec = true) => { m.castShadow = cast; m.receiveShadow = rec; scene.add(m); return m; };
const bx = (w, h, d, m, x, y, z, r = 0.006) => { const b = add(new THREE.Mesh(new RoundedBoxGeometry(w, h, d, 2, r), m)); b.position.set(x, y, z); return b; };
const chrome = new THREE.MeshPhysicalMaterial({ color: 0xdedede, metalness: 1, roughness: .15 });
function fabric(base, light, dark, pitch = 6, sheen = 0x888888) { const f = twill(512, pitch, base, light, dark, .05); return new THREE.MeshPhysicalMaterial({ map: tex(f.color, true), normalMap: tex(normalFromHeight(f.height, 1.6), false), normalScale: new THREE.Vector2(.7, .7), roughness: .88, sheen: .4, sheenColor: new THREE.Color(sheen), sheenRoughness: .6, vertexColors: true, side: THREE.DoubleSide }); }
"""
def build(folder, body, css, tail, dur):
    s = open(os.path.join(ROOT, 'salidas/closet-prioridades/escena.src.html')).read()
    head = s.split('// ---------------- clóset ----------------')[0]
    head = re.sub(r'<body>.*?<script type="module">', '<body>\n' + body + '\n<script type="module">', head, flags=re.S)
    head = head.replace('window.DURATION = 23.5;', f'window.DURATION = {dur};').replace('</style>', css + '</style>')
    out = head + tail.replace('/*HELP*/', HELP).replace('/*COMMON*/', COMMON) + "\nawait document.fonts.ready;\nwindow.render(0);\n</script></body></html>\n"
    d = os.path.join(ROOT, 'salidas', folder)
    open(os.path.join(d, 'escena.src.html'), 'w').write(out)
    w = json.load(open(os.path.join(d, 'timings.json')))['words']
    open(os.path.join(d, 'escena.html'), 'w').write(out.replace('__WORDS__', json.dumps(w, ensure_ascii=False)))
