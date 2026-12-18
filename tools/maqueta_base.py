"""Arma escenas de la maqueta 3D (Montesol) a partir de la base de celular-porteria.
Uso: from maqueta_base import build; build(carpeta, tail_js, outro_html, share_html, duracion)"""
import json, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def base():
    s = open(os.path.join(ROOT, 'salidas/celular-porteria/escena.src.html')).read()
    head = s.split('// visitante (ropa de calle) y anillos de alerta')[0]
    head = head.replace("box(0.05, 0.075, 0.006, std({ color: 0x5a3b26 }), -0.5, 0.04, -0.219, 0.001);",
        "const adminDoor = new THREE.Group(); adminDoor.position.set(-0.525, 0.04, -0.219); scene.add(adminDoor); { const d = new THREE.Mesh(new THREE.BoxGeometry(0.05, 0.075, 0.006), std({ color: 0x5a3b26 })); d.position.x = 0.025; d.castShadow = true; adminDoor.add(d); }")
    return head
COMMON = r"""
function placePerson(p, path, t, dt = 0.05) { const [x, z] = pw(t, path), [x2, z2] = pw(t + dt, path), [x0, z0] = pw(t - dt, path); const vx = x2 - x0, vz = z2 - z0, sp = Math.hypot(vx, vz) / (2 * dt);
  p.position.set(x, 0.006 + (sp > 0.02 ? Math.abs(Math.sin(t * 18)) * 0.003 : 0), z); if (sp > 0.02) p.userData.yaw = Math.atan2(-vz, vx); p.rotation.y = p.userData.yaw ?? -Math.PI / 2; return sp; }
function civilian(col, pants = 0x2b2f3a) { const p = person(col, col); p.children[4].visible = false; p.children[5].visible = false; p.children[0].material = std({ color: pants }); return p; }
const SKY = [[5.5, 0x0f1a2e], [6.2, 0xf0a77c], [7.5, 0xa9cbe8], [16.5, 0x9fc4e6], [17.8, 0xe6895a], [18.6, 0x2a2f55], [19.5, 0x0c1526], [24, 0x0c1526]];
const skyAt = h => { for (let i = 1; i < SKY.length; i++) if (h <= SKY[i][0]) { const a = new THREE.Color(SKY[i - 1][1]), b = new THREE.Color(SKY[i][1]); return a.lerp(b, (h - SKY[i - 1][0]) / (SKY[i][0] - SKY[i - 1][0])); } return new THREE.Color(SKY[SKY.length - 1][1]); };
function daylight(h) { const th = (h - 6) / 12 * Math.PI; const el = Math.sin(th); const night = clamp((h - 18.3) / 1.2);
  if (el > -0.05) { sun.position.set(Math.cos(th) * 3, Math.max(el, 0.06) * 3, -1.2 + 0.6 * Math.sin(th)); sun.color.setHSL(0.09, lerp(0.85, 0.05, clamp(el * 2)), lerp(0.62, 0.97, clamp(el * 1.6))); sun.intensity = 3.2 * clamp(el * 3) * (1 - night); } else sun.intensity = 0;
  const moon = clamp(night); if (moon > 0) { sun.position.set(-1.5, 2.6, 1.2); sun.color.set(0x9db8ff); sun.intensity = Math.max(sun.intensity, 0.55 * moon); }
  scene.background = skyAt(h); scene.environmentIntensity = lerp(0.55, 0.1, moon); hemi.intensity = lerp(0.6, 0.15, moon); hemi.color.copy(skyAt(h)).lerp(new THREE.Color(0xffffff), .5);
  const lit = clamp((h - 17.6) / 0.8); winMats.forEach(m => m.emissiveIntensity = 1.4 * lit); lamps.forEach(([hd, pl]) => { hd.material.emissiveIntensity = 3 * lit; pl.intensity = 0.06 * lit; }); deskLamp.material.emissiveIntensity = 2.5 * lit;
  sign.material.emissiveIntensity = .15 + .8 * lit; bloom.strength = lerp(0.18, 0.55, lit); return lit; }
const tgt = new THREE.Vector3();
function camAt(t) { const [px, py, pz, tx, ty, tz, ap] = pw(t, KEYS.map(a => [a[0], ...a[1], ...a[2], a[3]])); cam.position.set(px, py, pz); tgt.set(tx, ty, tz);
  const d = cam.position.distanceTo(tgt); cam.position.x += Math.sin(t * .6) * d * .012; cam.position.y += Math.sin(t * .45 + 1) * d * .008; cam.lookAt(tgt); cam.updateMatrixWorld();
  bokeh.uniforms.focus.value = d; bokeh.uniforms.aperture.value = ap; }
const svg = document.getElementById('svg'), callsEl = document.getElementById('calls');
const callEls = CALLS.map(c => { const d = document.createElement('div'); d.className = 'call ' + (c[6] || ''); callsEl.appendChild(d); const l = document.createElementNS('http://www.w3.org/2000/svg', 'line'); l.setAttribute('stroke', '#f6f1e7'); l.setAttribute('stroke-width', '3');
  const cc = document.createElementNS('http://www.w3.org/2000/svg', 'circle'); cc.setAttribute('r', '9'); cc.setAttribute('fill', c[6] === 'red' ? '#ff3b30' : c[6] === 'ok' ? '#1f9d55' : '#e8692b'); cc.setAttribute('stroke', '#f6f1e7'); cc.setAttribute('stroke-width', '4'); svg.append(l, cc); return { d, l, c: cc }; });
const CHUNKS = []; { let cur = []; WORDS.forEach((w, i) => { cur.push(w); const end = /[.,:;?]$/.test(w.w) || cur.length >= 3; if (end || i === WORDS.length - 1) { CHUNKS.push(cur); cur = []; } }); }
const disp = w => w.replace(/[.:;]$/, '');
const capEl = document.getElementById('cap'), hdr = document.getElementById('hdr'), hl = document.getElementById('hl'), ht = document.getElementById('ht');
const CHECK = '<svg viewBox="0 0 24 24"><path d="M5 12.5l4.5 4.5L19 7.5" fill="none" stroke="#fff" stroke-width="3.4" stroke-linecap="round" stroke-linejoin="round"/></svg>';
const panel = document.getElementById('panel'), pttl = document.getElementById('pttl'), rowsEl = document.getElementById('rows'); let curList = -1;
const proj = v => { const p = v.clone().project(cam); return [(p.x + 1) / 2 * W, (1 - p.y) / 2 * H]; };
function uiCommon(t) {
  const st = STEPS.find(s => t >= s[0] && t < s[1] + 0.05); hdr.style.opacity = st ? 1 : 0; if (st) { hl.textContent = st[2]; ht.textContent = st[3]; }
  let ch = null; for (let i = 0; i < CHUNKS.length; i++) { const c = CHUNKS[i], nx = CHUNKS[i + 1]; if (t >= c[0].s - .05 && t < (nx ? Math.min(nx[0].s - .05, c[c.length - 1].e + .6) : c[c.length - 1].e + .6)) ch = c; }
  capEl.innerHTML = ch ? ch.map(w => `<span class="${t >= w.s - .03 && t < w.e + .08 ? 'on' : ''}">${disp(w.w)}</span>`).join(' ') : '';
  const li = LISTS.findIndex(l => t >= l[0] && t < l[1]); if (li !== curList) { curList = li; if (li >= 0) { pttl.textContent = LISTS[li][2]; rowsEl.innerHTML = LISTS[li][3].map(r => `<div class="row"><div class="tick">${CHECK}</div>${r[0]}</div>`).join(''); } }
  if (li >= 0) { const L = LISTS[li]; panel.style.opacity = fadeIO(t, L[0], L[1], .3); panel.style.transform = `translateY(${30 * (1 - k(t, L[0], .3))}px)`;
    [...rowsEl.children].forEach((r, j) => { const on = t >= L[3][j][1]; r.firstChild.className = 'tick' + (on ? ' on' : ''); r.style.opacity = .35 + .65 * k(t, L[3][j][1] - .35, .3); r.firstChild.style.transform = `scale(${on ? 1 + .25 * Math.max(0, 1 - (t - L[3][j][1]) * 4) : 1})`; }); } else panel.style.opacity = 0;
  const v = new THREE.Vector3(); CALLS.forEach((c, i) => { const o = fadeIO(t, c[0], c[1], .25), e = callEls[i]; e.d.style.opacity = o; e.l.style.opacity = o; e.c.style.opacity = o; if (o <= 0) return;
    v.copy(c[2]()).project(cam); const ax = (v.x + 1) / 2 * W, ay = (1 - v.y) / 2 * H; const bx = clamp(ax + c[4], 40, W - 520), by = clamp(ay + c[5], 400, H - 700);
    e.d.innerHTML = c[3]; e.d.style.left = bx + 'px'; e.d.style.top = by + 'px'; e.d.style.transform = `scale(${.85 + .15 * k(t, c[0], .3)})`;
    const lx = bx + e.d.offsetWidth / 2, ly = by + (by > ay ? 0 : e.d.offsetHeight); e.l.setAttribute('x1', ax); e.l.setAttribute('y1', ay); e.l.setAttribute('x2', lx); e.l.setAttribute('y2', ly); e.c.setAttribute('cx', ax); e.c.setAttribute('cy', ay); });
  document.getElementById('outro').style.opacity = fadeIO(t, OUT[0], OUT[1], .35);
  const sh = document.getElementById('share'); sh.style.opacity = k(t, OUT[1] + .05, .35); const s1 = document.getElementById('s1'); s1.style.transform = `scale(${1 + (t > OUT[1] + .5 ? .04 * Math.sin((t - OUT[1] - .5) * 8) : 0)})`;
}
"""
END = "\nawait document.fonts.ready;\nwindow.render(0);\n</script></body></html>\n"
def build(folder, tail, outro, share, dur, css=''):
    head = base()
    head = head.replace("window.DURATION = 26.2;", f"window.DURATION = {dur};")
    import re
    head = '\n'.join(('<div id="outro" class="ui">' + outro + '</div>') if l.startswith('<div id="outro"') else ('<div id="share" class="ui">' + share + '</div>') if l.startswith('<div id="share"') else l for l in head.split('\n'))
    head = head.replace('</style>', css + '</style>')
    out = head + tail.replace('/*COMMON*/', COMMON) + END
    d = os.path.join(ROOT, 'salidas', folder)
    open(os.path.join(d, 'escena.src.html'), 'w').write(out)
    w = json.load(open(os.path.join(d, 'timings.json')))['words']
    open(os.path.join(d, 'escena.html'), 'w').write(out.replace('__WORDS__', json.dumps(w, ensure_ascii=False)))
