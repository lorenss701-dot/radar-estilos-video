"""Base del estilo plano 2D de la sastrería (personajes, escenas, subtítulos).
Uso: from plano2d_base import build; build(carpeta, css, escenas_js, duracion)
escenas_js define las escenas, capY(t), window.render(t) y llama caps(t)."""
import json, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CSS = r"""
*{margin:0;padding:0;box-sizing:border-box}
html,body{width:1080px;height:1920px;overflow:hidden;background:#f6efe3;font-family:"Inter",sans-serif}
.sc{position:absolute;inset:0;overflow:hidden}
.sc svg{position:absolute;inset:0}
.chip{position:absolute;left:70px;top:150px;background:#fff;border-radius:26px;padding:20px 30px;box-shadow:0 10px 0 rgba(0,0,0,.12)}
.chip small{display:block;font:800 26px "Inter";letter-spacing:4px;color:#e8692b}
.chip b{display:block;font:900 64px/1.05 "Inter Display","Inter";color:#15110d;letter-spacing:-1.5px}
#cap{position:absolute;left:60px;right:60px;top:1100px;text-align:center;z-index:50;font:900 66px/1.25 "Inter Display","Inter";letter-spacing:-1px}
#cap span{display:inline-block;background:#fffaf2;color:#15110d;padding:4px 16px;margin:6px 4px;border-radius:16px;box-shadow:0 6px 0 rgba(0,0,0,.18)}
#cap span.on{background:#15110d;color:#ffd34d}
.big{position:absolute;left:0;right:0;text-align:center;font:900 120px/1 "Inter Display","Inter";letter-spacing:-4px;color:#fff}
.tagx{position:absolute;padding:14px 24px;border-radius:22px;font:900 50px/1 "Inter Display","Inter";color:#fff;text-align:center;box-shadow:0 8px 0 rgba(0,0,0,.18);white-space:nowrap}
.tagx small{display:block;font:800 22px "Inter";letter-spacing:3px;margin-bottom:6px;opacity:.9}
.card{position:absolute;left:90px;right:90px;background:#fffaf2;border-radius:44px;text-align:center;padding:46px 30px;box-shadow:0 14px 0 rgba(0,0,0,.15)}
"""
JS = r"""const W = 1080, H = 1920;
const clamp = (x, a = 0, b = 1) => Math.min(b, Math.max(a, x));
const lerp = (a, b, u) => a + (b - a) * u;
const eo = u => 1 - Math.pow(1 - u, 3);
const eb = u => { const c = 1.9; return 1 + (c + 1) * Math.pow(u - 1, 3) + c * Math.pow(u - 1, 2); };
const P = (t, a, d) => clamp((t - a) / d);
const pop = (t, a, d = .35) => eb(P(t, a, d));
const fade = (t, a, b, d = .25) => P(t, a, d) * (1 - P(t, b - d, d));
const NS = 'http://www.w3.org/2000/svg';
// ---------------- personajes (busto plano) ----------------
function bust(kind) {
  const skin = { anc: '#d9a07a', mar: '#e3ad86', son: '#e0a47c' }[kind], skinD = '#b97f5c', ink = '#2a1d16';
  let back = '', top = '', torso = '', extra = '';
  if (kind === 'anc') {
    torso = `<path d="M-175,0 L-175,-200 Q-175,-330 -50,-330 L50,-330 Q175,-330 175,-200 L175,0Z" fill="#c3d3e6"/>
      <path d="M-175,0 L-175,-200 Q-175,-318 -70,-326 L-8,-170 L8,-170 L70,-326 Q175,-318 175,-200 L175,0Z" fill="#6a4a34"/>
      <path d="M-60,-330 Q-40,-200 -42,0" stroke="#f2c230" stroke-width="24" fill="none" stroke-linecap="round"/><path d="M60,-330 Q40,-200 42,0" stroke="#f2c230" stroke-width="24" fill="none" stroke-linecap="round"/>
      ${[0,1,2,3,4,5].map(i => `<rect x="-50" y="${-300 + i * 48}" width="10" height="4" fill="#2a1d16" opacity=".5"/><rect x="40" y="${-300 + i * 48}" width="10" height="4" fill="#2a1d16" opacity=".5"/>`).join('')}
      <circle cx="0" cy="-130" r="9" fill="#e8d9bf"/><circle cx="0" cy="-80" r="9" fill="#e8d9bf"/>`;
    back = `<ellipse cx="-96" cy="-500" rx="26" ry="52" fill="#1c1714"/><ellipse cx="96" cy="-500" rx="26" ry="52" fill="#1c1714"/>`;
    top = `<path d="M-106,-480 Q-112,-588 0,-596 Q112,-588 106,-480 Q96,-540 40,-548 Q0,-532 -40,-548 Q-96,-540 -106,-480Z" fill="#1c1714"/>`;
    extra = `<g fill="none" stroke="#2a1d16" stroke-width="7"><circle cx="-40" cy="-482" r="31"/><circle cx="40" cy="-482" r="31"/><path d="M-9,-484 Q0,-492 9,-484"/></g>`;
  } else if (kind === 'mar') {
    back = `<path d="M-128,-300 Q-150,-470 -100,-560 Q0,-630 100,-560 Q150,-470 128,-300 Q60,-280 0,-290 Q-60,-280 -128,-300Z" fill="#3a2418"/>`;
    torso = `<path d="M-170,0 L-170,-200 Q-170,-325 -50,-325 L50,-325 Q170,-325 170,-200 L170,0Z" fill="#8a5a9a"/>
      <path d="M-55,-325 L0,-260 L55,-325Z" fill="#a679b5"/><circle cx="0" cy="-200" r="8" fill="#f3e6f6"/><circle cx="0" cy="-140" r="8" fill="#f3e6f6"/>`;
    top = `<path d="M-108,-475 Q-100,-590 0,-592 Q100,-590 108,-475 Q60,-540 -20,-520 Q-70,-505 -108,-475Z" fill="#3a2418"/>`;
    extra = `<circle cx="-104" cy="-430" r="11" fill="#e0b24a"/><circle cx="104" cy="-430" r="11" fill="#e0b24a"/>`;
  } else {
    torso = `<path d="M-170,0 L-170,-200 Q-170,-325 -50,-325 L50,-325 Q170,-325 170,-200 L170,0Z" fill="#e8692b"/>
      <path d="M-48,-325 Q0,-285 48,-325" stroke="#c9541f" stroke-width="12" fill="none"/><rect x="60" y="-230" width="58" height="60" rx="10" fill="#c9541f"/>`;
    extra = `<path d="M-104,-470 Q-104,-350 0,-342 Q104,-350 104,-470 Q92,-420 60,-404 Q30,-392 0,-394 Q-30,-392 -60,-404 Q-92,-420 -104,-470Z" fill="#2e2018"/><path d="M-40,-426 Q0,-440 40,-426" stroke="#2e2018" stroke-width="12" fill="none" stroke-linecap="round"/>`;
    top = [[-80,-545],[-40,-575],[5,-585],[50,-572],[85,-540],[-100,-505],[100,-505],[-20,-560],[30,-560]].map(([x,y]) => `<circle cx="${x}" cy="${y}" r="40" fill="#2e2018"/>`).join('');
  }
  const lips = kind === 'mar' ? '#b8434f' : ink;
  return `<g class="bust">${back}
    <rect x="-34" y="-390" width="68" height="80" rx="20" fill="${skinD}"/>
    ${torso}
    <circle cx="-103" cy="-462" r="24" fill="${skinD}"/><circle cx="103" cy="-462" r="24" fill="${skinD}"/>
    <ellipse cx="0" cy="-470" rx="104" ry="118" fill="${skin}"/>
    ${top}
    <circle cx="-62" cy="-430" r="20" fill="#f08a7a" opacity=".35"/><circle cx="62" cy="-430" r="20" fill="#f08a7a" opacity=".35"/>
    <g class="eyes"><ellipse cx="-38" cy="-482" rx="10" ry="12" fill="${ink}"/><ellipse cx="38" cy="-482" rx="10" ry="12" fill="${ink}"/></g>
    <path d="M-56,-522 Q-38,-532 -20,-522 M20,-522 Q38,-532 56,-522" stroke="${ink}" stroke-width="8" fill="none" stroke-linecap="round"/>
    <path d="M-12,-462 Q0,-440 12,-462" stroke="${skinD}" stroke-width="8" fill="none" stroke-linecap="round"/>
    <path class="mouth" d="M-34,-414 Q0,-386 34,-414" stroke="${lips}" stroke-width="9" fill="none" stroke-linecap="round"/>
    ${extra}
    <g class="arm"><path d="M150,-270 Q210,-180 200,-60" stroke="${kind === 'anc' ? '#c3d3e6' : kind === 'mar' ? '#8a5a9a' : '#e8692b'}" stroke-width="64" fill="none" stroke-linecap="round"/><circle cx="200" cy="-50" r="38" fill="${skin}"/></g>
  </g>`;
}
function addBust(svg, kind, x, y, s) { const g = document.createElementNS(NS, 'g'); g.innerHTML = bust(kind); svg.appendChild(g); g.dataset.x = x; g.dataset.y = y; g.dataset.s = s; return g; }
function poseBust(g, t, o = {}) { const x = +g.dataset.x, y = +g.dataset.y, s = +g.dataset.s * (o.sc ?? 1);
  const bob = Math.sin(t * 2.4 + x) * 4; g.setAttribute('transform', `translate(${x + (o.dx || 0)},${y + bob + (o.dy || 0)}) scale(${s})`);
  const bl = ((t * 0.7 + x * 0.001) % 1) < 0.04 ? 0.1 : 1; g.querySelector('.eyes').setAttribute('transform', `translate(0,${-482 * (1 - bl)}) scale(1,${bl})`);
  const arm = g.querySelector('.arm'); arm.setAttribute('transform', `rotate(${o.arm || 0} 150 -270)`); }
// ---------------- escenas ----------------
const root = document.getElementById('root');
function scene(bg, t0, t1, cx = 540, cy = 960) { const d = document.createElement('div'); d.className = 'sc'; d.style.background = bg; root.appendChild(d); const s = document.createElementNS(NS, 'svg'); s.setAttribute('width', W); s.setAttribute('height', H); s.setAttribute('viewBox', `0 0 ${W} ${H}`); d.appendChild(s); return { d, s, t0, t1, cx, cy }; }
const html = (sc, h) => { const e = document.createElement('div'); e.innerHTML = h; const n = e.firstElementChild; sc.d.appendChild(n); return n; };
const svgel = (sc, h) => { const g = document.createElementNS(NS, 'g'); g.innerHTML = h; sc.s.appendChild(g); return g; };
const dots = (sc, col) => svgel(sc, Array.from({ length: 40 }, (_, i) => `<circle cx="${(i * 233) % 1080}" cy="${(i * 397) % 1920}" r="${6 + (i % 3) * 4}" fill="${col}"/>`).join(''));
"""
CAPS = r"""
const CH = []; { let cur = []; WORDS.forEach((w, i) => { cur.push(w); if (/[.,:;?]$/.test(w.w) || cur.length >= 3 || i === WORDS.length - 1) { CH.push(cur); cur = []; } }); }
const capEl = document.getElementById('cap');
function caps(t) { let ch = null; for (let i = 0; i < CH.length; i++) { const c = CH[i], nx = CH[i + 1]; if (t >= c[0].s - .05 && t < (nx ? Math.min(nx[0].s - .05, c[c.length - 1].e + .6) : c[c.length - 1].e + .6)) ch = c; }
  capEl.innerHTML = ch ? ch.map(w => `<span class="${t >= w.s - .03 && t < w.e + .08 ? 'on' : ''}">${w.w.replace(/[.:;]$/, '')}</span>`).join(' ') : ''; capEl.style.top = capY(t) + 'px'; }
"""
def build(folder, css, scenes, dur):
    d = os.path.join(ROOT, 'salidas', folder)
    words = json.load(open(os.path.join(d, 'timings.json')))['words']
    html = ('<!DOCTYPE html><html><head><meta charset="utf-8"><style>' + CSS + css + '</style></head><body>\n<div id="root"></div><div id="cap"></div>\n<script>\nwindow.DURATION = %s;\nconst WORDS = ' % dur
            + json.dumps(words, ensure_ascii=False) + ';\n' + JS + CAPS + scenes + '\ndocument.fonts.ready.then(() => window.render(0));\n</script></body></html>\n')
    open(os.path.join(d, 'escena.html'), 'w').write(html)
