import sys; sys.path.insert(0, __import__('os').path.join(__import__('os').path.dirname(__import__('os').path.abspath(__file__)), '../../tools'))
from plano2d_base import build
CSS=r"""
.pop{position:absolute;left:0;right:0;text-align:center;font:900 124px/.98 "Inter Display","Inter";letter-spacing:-5px;color:#fff;-webkit-text-stroke:22px #15110d;paint-order:stroke fill}
.bp{font-family:"DejaVu Sans Mono",monospace}
"""
S=r"""
const capY = t => t < 3.75 ? 1500 : t < 14.42 ? 1235 : t < 17.05 ? 1500 : t < 22.0 ? 1130 : 1130;
const T = (x, y, s, txt, fill, o = '') => `<text x="${x}" y="${y}" font-size="${s}" fill="${fill}" font-family="Inter Display, Inter" font-weight="900" ${o}>${txt}</text>`;
const half = (id, col, r0, r1) => `<g fill="${col}">${Array.from({ length: 27 * 15 }, (_, i) => { const r = Math.floor(i / 15), c = i % 15; return `<circle cx="${c * 76 + (r % 2 ? 38 : 0)}" cy="${r * 74}" r="${(r0 + (r1 - r0) * r / 26).toFixed(1)}"/>`; }).join('')}</g>`;
const star = (n, R, r) => 'M' + Array.from({ length: n * 2 }, (_, i) => { const a = i / (n * 2) * Math.PI * 2 - Math.PI / 2, q = (i % 2 ? r : R) * (i % 4 ? 1 : 1.08); return `${(Math.cos(a) * q * 1.35).toFixed(0)},${(Math.sin(a) * q).toFixed(0)}`; }).join(' L') + 'Z';
// piernas del cliente: cintura en y=0, piso en y=900
function legs(long, c = '#3e72a6', d = '#2f5d8a', ln = '#15110d') {
  const one = s => { const sh = `<g class="shoe"><path d="M${s * 30},840 Q${s * 30},800 ${s * 90},806 L${s * 150},812 Q${s * 250},830 ${s * 262},884 L${s * 30},884Z" fill="#fffaf2" stroke="${ln}" stroke-width="10" stroke-linejoin="round"/><path d="M${s * 26},884 L${s * 266},884 L${s * 262},906 L${s * 30},906Z" fill="#e8692b" stroke="${ln}" stroke-width="10" stroke-linejoin="round"/><path d="M${s * 110},826 l${s * 16},26 M${s * 140},830 l${s * 14},24" stroke="${ln}" stroke-width="8" stroke-linecap="round"/></g>`;
    const hem = long ? 780 : 818, L = `<path d="M${s * 14},190 L${s * 205},60 L${s * 196},${hem} L${s * 26},${hem}Z" fill="${c}" stroke="${ln}" stroke-width="10" stroke-linejoin="round"/><path d="M${s * 176},150 L${s * 170},${hem - 10}" stroke="${d}" stroke-width="6" stroke-dasharray="20 14"/>`;
    const b = long ? [[770, 118, 34], [812, 134, 36], [858, 156, 42]].map(([y, w, h], i) => `<ellipse cx="${s * (112 + i * 10)}" cy="${y}" rx="${w}" ry="${h}" fill="${i % 2 ? d : c}" stroke="${ln}" stroke-width="10"/>`).join('') + `<path d="M${s * 40},880 Q${s * 130},906 ${s * 262},880" stroke="#e8a23a" stroke-width="7" stroke-dasharray="16 11" fill="none"/>`
      : `<path d="M${s * 28},790 L${s * 194},790" stroke="#e8a23a" stroke-width="7" stroke-dasharray="16 11"/>`;
    return `<g class="lg">${sh}${L}${b}</g>`; };
  return `<g class="legs"><path d="M-190,-160 L190,-160 L204,20 L-204,20Z" fill="#fffaf2" stroke="${ln}" stroke-width="10"/>${one(-1)}${one(1)}<path d="M-206,0 L206,0 L212,120 Q100,190 0,240 Q-100,190 -212,120Z" fill="${c}" stroke="${ln}" stroke-width="10" stroke-linejoin="round"/><path d="M-206,0 L206,0 L208,48 L-208,48Z" fill="#6a4a34" stroke="${ln}" stroke-width="10"/><rect x="-32" y="-6" width="64" height="60" rx="10" fill="#f2c230" stroke="${ln}" stroke-width="9"/><path d="M0,60 L0,230" stroke="${d}" stroke-width="8"/><path d="M-196,70 Q-150,120 -96,60 M196,70 Q150,120 96,60" stroke="${d}" stroke-width="8" fill="none"/></g>`; }
// pierna extendida en la mesa: ruedo viejo 1040, largo final 860, corte 950
const HEM = 1040, FIN = 860, CUT = 950;
const lp = (y0, y1) => `M${350 - 0},${y0} L${730},${y0} L${730},${y1} L${350},${y1}Z`;
const leg = `<path d="${lp(-40, CUT)}" fill="#3e72a6"/><path d="M690,-40 L690,${CUT}" stroke="#2a5580" stroke-width="8"/><path d="M674,-40 L674,${CUT}" stroke="#e8a23a" stroke-width="6" stroke-dasharray="20 14"/><path d="M540,-40 L540,${FIN}" stroke="#5b8dbf" stroke-width="6" opacity=".6"/>`;
const strip = `<path d="${lp(CUT, HEM)}" fill="#3e72a6"/><path d="M690,${CUT} L690,${HEM}" stroke="#2a5580" stroke-width="8"/><path d="M352,${HEM - 34} L728,${HEM - 34}" stroke="#e8a23a" stroke-width="7" stroke-dasharray="18 12"/>`;
const chalkT = `<path d="M-26,-34 L26,-34 L34,20 Q0,42 -34,20Z" fill="#fffaf2" stroke="#15110d" stroke-width="6" stroke-linejoin="round"/>`;
const scis = `<g><path class="b1" d="M0,-8 L150,-6 L156,2 L0,12Z" fill="#c9ced2" stroke="#15110d" stroke-width="5"/><path class="b2" d="M0,8 L150,6 L156,-2 L0,-12Z" fill="#e6eaec" stroke="#15110d" stroke-width="5"/><g class="h1"><path d="M0,0 L-60,30" stroke="#d8342b" stroke-width="20"/><ellipse cx="-104" cy="50" rx="48" ry="34" fill="none" stroke="#d8342b" stroke-width="20"/></g><g class="h2"><path d="M0,0 L-60,-30" stroke="#d8342b" stroke-width="20"/><ellipse cx="-104" cy="-50" rx="48" ry="34" fill="none" stroke="#d8342b" stroke-width="20"/></g><circle r="10" fill="#15110d"/></g>`;
// S1 viñeta de cómic
const S1 = scene('#ffd34d', 0, 3.85);
svgel(S1, half('a', '#f2a53a', 6, 34));
svgel(S1, `<defs><clipPath id="pn"><path d="M80,452 L1010,420 L992,1430 L96,1450Z"/></clipPath></defs><g clip-path="url(#pn)"><rect width="1080" height="1920" fill="#7ec8c0"/><g stroke="#fffaf2" stroke-width="26" opacity=".45">${Array.from({ length: 30 }, (_, i) => `<path d="M${540 + Math.cos(i / 30 * 6.283) * 330},${900 + Math.sin(i / 30 * 6.283) * 360} L${540 + Math.cos(i / 30 * 6.283) * 1200},${900 + Math.sin(i / 30 * 6.283) * 1200}"/>`).join('')}</g><path d="M0,1330 L1080,1318 L1080,1600 L0,1600Z" fill="#c98f5a"/><path d="M0,1330 L1080,1318" stroke="#15110d" stroke-width="10"/><g id="w1">${legs(true)}</g><g id="dust" fill="#fffaf2" stroke="#15110d" stroke-width="7"></g></g><path d="M80,452 L1010,420 L992,1430 L96,1450Z" fill="none" stroke="#15110d" stroke-width="18" stroke-linejoin="round"/>`);
const s1t = html(S1, `<div class="pop" style="top:160px">¿TE ARRASTRA<br><span style="color:#ff8a4c">EL PANTALÓN?</span></div>`);
const s1b = svgel(S1, `<path d="${star(13, 175, 122)}" fill="#d8342b" stroke="#15110d" stroke-width="14" stroke-linejoin="round"/>${T(0, -8, 74, '¡MUY', '#fff', 'text-anchor="middle" letter-spacing="-2"')}${T(0, 62, 74, 'LARGO!', '#fff', 'text-anchor="middle" letter-spacing="-2"')}`);
const w1 = S1.s.querySelector('#w1'), dust = S1.s.querySelector('#dust');
// S2 marcar
const S2 = scene('#f6efe3', 3.85, 6.4, 180, 1500); dots(S2, 'rgba(232,105,43,.07)');
const s2 = svgel(S2, `<g class="lift">${leg}${strip}</g><path class="ck" d="M335,${HEM} L745,${HEM}" stroke="#e8692b" stroke-width="12" stroke-dasharray="26 16" stroke-linecap="round"/><g class="ct">${chalkT}</g>`);
html(S2, `<div class="chip" style="top:170px"><small>PASO 1 · DON ANCÍZAR</small><b>Marcar</b></div>`);
const s2g = html(S2, `<div class="tagx" style="left:560px;top:1085px;background:#e8692b;font-size:46px"><small>AQUÍ ESTÁ</small>El ruedo actual</div>`);
const b2 = addBust(S2.s, 'anc', 270, 1985, 1.02);
// S3 plano técnico
const S3 = scene('#143a6b', 6.4, 11.15);
svgel(S3, `<g stroke="#fff">${Array.from({ length: 28 }, (_, i) => `<path d="M${i * 40},0 V1920" opacity="${i % 5 ? .07 : .18}" stroke-width="2"/>`).join('')}${Array.from({ length: 49 }, (_, i) => `<path d="M0,${i * 40} H1080" opacity="${i % 5 ? .07 : .18}" stroke-width="2"/>`).join('')}</g>`);
const s3 = svgel(S3, `<path d="M350,-40 V${HEM} H730 V-40" fill="rgba(255,255,255,.06)" stroke="#fff" stroke-width="7"/><path d="M674,-40 V${HEM}" stroke="#fff" stroke-width="4" stroke-dasharray="16 12" opacity=".7"/><path d="M352,${HEM - 34} H728" stroke="#fff" stroke-width="4" stroke-dasharray="16 12" opacity=".7"/>
 <path d="M200,${HEM} H880" stroke="#8fc3ff" stroke-width="4" stroke-dasharray="10 10"/>
 <g class="rul"><rect x="800" y="${FIN - 70}" width="96" height="${HEM - FIN + 70}" rx="10" fill="#f2c230"/>${Array.from({ length: 31 }, (_, i) => `<path d="M800,${HEM - i * 6} h${i % 10 ? (i % 5 ? 18 : 30) : 46}" stroke="#15110d" stroke-width="${i % 10 ? 2 : 5}"/>`).join('')}${[0, 1, 2, 3].map(i => T(858, HEM - i * 60 + (i ? 11 : -4), 32, i, '#15110d')).join('')}</g>
 <g class="dim" stroke="#ffd34d" stroke-width="8" fill="none" stroke-linecap="round"><path class="dl"/><path class="da"/><path d="M256,${HEM} H300"/></g>
 <g class="fl"><path class="flp" d="M320,${FIN} H760" stroke="#ffd34d" stroke-width="11" stroke-dasharray="440" /></g><g class="cl"><path class="clp" d="M320,${CUT} H760" stroke="#ff8a4c" stroke-width="9" stroke-dasharray="440"/></g>
 <g class="flt"><rect x="380" y="${FIN - 72}" width="290" height="54" rx="12" fill="#ffd34d"/>${T(525, FIN - 32, 34, 'LARGO FINAL', '#15110d', 'text-anchor="middle"')}</g><g class="clt"><rect x="380" y="${CUT + 14}" width="290" height="50" rx="12" fill="#ff8a4c"/>${T(525, CUT + 50, 30, 'CORTE + DOBLEZ', '#15110d', 'text-anchor="middle"')}</g><g class="ct">${chalkT}</g>`);
html(S3, `<div class="chip" style="top:170px;background:#0d2a50;box-shadow:none;border:4px solid #8fc3ff"><small style="color:#ffd34d">PASO 2 · PLANO</small><b style="color:#fff">Medir y trazar</b></div>`);
const s3n = html(S3, `<div style="position:absolute;left:0;width:320px;top:560px;text-align:center;font:900 190px/1 'Inter Display';letter-spacing:-8px;color:#ffd34d"><span></span><div style="font:800 54px Inter;letter-spacing:0;color:#fff">cm</div></div>`);
const scan = svgel(S3, `<rect x="0" y="0" width="1080" height="10" fill="#8fc3ff"/><rect x="0" y="-60" width="1080" height="60" fill="#8fc3ff" opacity=".2"/>`);
const b3 = addBust(S3.s, 'anc', 640, 1985, 1.02);
// S4 cortar y coser
const S4 = scene('#2f8f83', 11.15, 14.45, 540, 950); dots(S4, 'rgba(255,255,255,.07)');
const s4 = svgel(S4, `<g>${leg}</g><g class="st">${strip}</g><path class="line" d="M335,${CUT} H745" stroke="#fffaf2" stroke-width="8" stroke-dasharray="20 14"/><g class="fold"><rect x="350" y="${FIN}" width="380" height="${CUT - FIN}" fill="#2f5d8a"/></g><rect class="done" x="350" y="${FIN - 6}" width="380" height="8" fill="#2a5580"/><g class="sw" fill="#ffd34d">${Array.from({ length: 15 }, (_, i) => `<rect x="${360 + i * 25}" y="${FIN - 52}" width="16" height="9" rx="4"/>`).join('')}</g><g class="nd"><path d="M0,0 L-7,-90 L7,-90Z" fill="#e6eaec" stroke="#15110d" stroke-width="4"/><rect x="-20" y="-190" width="40" height="104" rx="10" fill="#8a5a9a" stroke="#15110d" stroke-width="5"/><path d="M-46,8 h34 M12,8 h34" stroke="#15110d" stroke-width="12" stroke-linecap="round"/></g><g class="sc">${scis}</g>`);
html(S4, `<div class="chip" style="top:170px"><small style="color:#8a5a9a">PASO 3 · MARÍA</small><b>Cortar y coser</b></div>`);
const s4m = html(S4, `<div class="tagx" style="left:60px;top:560px;background:#ffd34d;color:#15110d;font-size:90px;letter-spacing:-3px">−3 cm</div>`);
const s4d = html(S4, `<div class="tagx" style="left:270px;top:1040px;background:#15110d;color:#ffd34d;font-size:68px;letter-spacing:-2px">A TU MEDIDA ✓</div>`);
const b4 = addBust(S4.s, 'mar', 800, 1985, 1.02);
// S5 antes y después
const S5 = scene('#8d9299', 14.45, 17.1);
svgel(S5, half('b', '#7b8087', 4, 26)); svgel(S5, `<path d="M0,1330 H1080 V1920 H0Z" fill="#6c7076"/><path d="M0,1330 H1080" stroke="#15110d" stroke-width="10"/><g transform="translate(540,432)">${legs(true, '#7f8a96', '#666f7a')}</g>`);
const s5a = document.createElement('div'); s5a.className = 'sc'; s5a.style.background = '#ffd34d'; S5.d.appendChild(s5a); const s5s = document.createElementNS(NS, 'svg'); s5s.setAttribute('width', W); s5s.setAttribute('height', H); s5a.appendChild(s5s);
s5s.innerHTML = half('c', '#f2a53a', 6, 32) + `<path d="M0,1330 H1080 V1920 H0Z" fill="#e8692b"/><path d="M0,1330 H1080" stroke="#15110d" stroke-width="10"/><g class="af" transform="translate(540,432)">${legs(false)}</g><g class="spk" fill="#fffaf2" stroke="#15110d" stroke-width="6">${[[190, 760], [900, 700], [170, 1120], [930, 1090], [860, 1250]].map(([x, y]) => `<path transform="translate(${x},${y})" d="M0,-56 L13,-13 L56,0 L13,13 L0,56 L-13,13 L-56,0 L-13,-13Z"/>`).join('')}</g>`;
const bar = html(S5, `<div style="position:absolute;top:0;bottom:0;width:18px;background:#15110d"></div>`);
const s5x = html(S5, `<div class="pop" style="top:200px;font-size:150px;color:#e8e8e8">ANTES</div>`), s5y = html(S5, `<div class="pop" style="top:200px;font-size:150px;color:#fff">DESPUÉS</div>`);
// S6 marca
const S6 = scene('#2f8f83', 17.1, 22.1, 540, 1500); dots(S6, 'rgba(255,255,255,.08)');
const c6 = html(S6, `<div class="card" style="top:230px"><div style="font:800 32px Inter;letter-spacing:6px;color:#e8692b">EL SASTRE</div><div style="font:900 108px/1 'Inter Display';letter-spacing:-4px;color:#15110d;margin:8px 0 22px">DON ANCÍZAR</div><div class="hr" style="height:6px;background:repeating-linear-gradient(90deg,#15110d 0 24px,transparent 24px 38px);margin:0 60px 26px"></div><div class="mc"><div style="font:800 32px Inter;letter-spacing:6px;color:#e8692b">SASTRERÍA</div><div style="font:900 150px/1 'Inter Display';letter-spacing:-5px;color:#15110d;margin-top:26px">MARÍA C</div></div><div class="ta" style="display:inline-block;font:900 48px 'Inter Display';color:#fff;background:#e8692b;border-radius:20px;padding:10px 30px;margin-top:22px">Aquí te atendemos</div></div>`);
const b6 = [addBust(S6.s, 'mar', 220, 1970, 1.0), addBust(S6.s, 'son', 860, 1970, 1.0), addBust(S6.s, 'anc', 540, 1985, 1.14)];
// S7 compartir
const S7 = scene('#ffd34d', 22.1, 27, 860, 1700); svgel(S7, half('d', '#f2a53a', 6, 34));
const c7 = html(S7, `<div class="card" style="top:250px;background:#15110d;transform-origin:50% 50%"><div style="font:800 46px/1.2 Inter;color:#fffaf2">¿Conoces a alguien<br>que arrastra el pantalón?</div></div>`);
const c8 = html(S7, `<div class="pop" style="top:610px;font-size:170px;color:#fff">COMPARTE<br><span style="color:#ff8a4c">ESTE VIDEO</span></div>`);
const c9 = html(S7, `<div style="position:absolute;left:0;right:0;top:990px;text-align:center;font:900 46px 'Inter Display';color:#15110d">Sastrería María C · @sastreenvigado</div>`);
const b7 = [addBust(S7.s, 'mar', 220, 1970, 1.0), addBust(S7.s, 'son', 860, 1970, 1.0), addBust(S7.s, 'anc', 540, 1985, 1.14)];
const SC = [S1, S2, S3, S4, S5, S6, S7];
const at = (el, o, tr) => { el.style.opacity = o; if (tr !== undefined) el.style.transform = tr; };
const q = (g, s) => g.querySelector(s), A = (e, k, v) => e.setAttribute(k, v);
const walk = (g, t, amp) => g.querySelectorAll('.lg').forEach((l, i) => A(l, 'transform', `translate(0,${-amp * Math.max(0, Math.sin(t * 7 + i * Math.PI))})`));
window.render = function (t) {
  SC.forEach((s, i) => { const on = t >= s.t0 && t < s.t1 + .5; s.d.style.display = on ? 'block' : 'none'; s.d.style.zIndex = i + 1; const u = eo(P(t, s.t0, .45));
    s.d.style.clipPath = i === 0 ? 'none' : i === 2 ? `inset(0 0 ${100 - 100 * P(t, s.t0, .5)}% 0)` : i === 4 ? `polygon(0 0,${u * 150}% 0,${u * 150 - 50}% 100%,0 100%)` : `circle(${u * 2300}px at ${s.cx}px ${s.cy}px)`; });
  // S1
  at(s1t, 1, `scale(${lerp(.86, 1, pop(t, 0, .4))}) rotate(-2deg)`);
  const st = Math.sin(t * 7); A(w1, 'transform', `translate(${540 + 10 * st},${432 - 8 * Math.abs(st)}) rotate(${1.6 * st} 0 900)`); walk(w1, t, 46);
  dust.innerHTML = [0, 1, 2, 3].map(i => { const u = (t * 1.3 + i / 4) % 1, s = i % 2 ? 1 : -1; return `<circle cx="${540 + s * (270 + u * 130)}" cy="${1300 - u * 60}" r="${14 + 26 * u}" opacity="${1 - u}"/>`; }).join('');
  A(s1b, 'transform', `translate(800,1235) rotate(${-9 + 3 * Math.sin(t * 9)}) scale(${pop(t, 1.05, .4)})`);
  // S2
  poseBust(b2, t, { dy: (1 - pop(t, 3.95, .45)) * 600, arm: t < 5.9 ? -58 + 5 * Math.sin(t * 9) : -35 });
  const m = eo(P(t, 4.6, 1.0)); q(s2, '.ck').style.clipPath = `inset(-20px ${100 - 100 * m}% -20px 0)`; A(q(s2, '.ct'), 'transform', `translate(${335 + 410 * m},${HEM - 14 - 26 * (1 - P(t, 4.4, .2))}) rotate(14)`); q(s2, '.ct').style.opacity = fade(t, 4.3, 6.2, .15);
  A(q(s2, '.lift'), 'transform', `translate(0,${-900 * (1 - eo(P(t, 3.95, .45)))})`);
  at(s2g, P(t, 5.1, .15), `scale(${pop(t, 5.1)}) rotate(-3deg)`);
  // S3
  A(scan, 'transform', `translate(0,${1920 * P(t, 6.4, .5)})`); scan.style.opacity = 1 - P(t, 6.85, .1);
  poseBust(b3, t, { dy: (1 - pop(t, 6.7, .45)) * 600, arm: -20 + 5 * Math.sin(t * 5) });
  const ru = eo(P(t, 7.05, .4)); A(q(s3, '.rul'), 'transform', `translate(${400 * (1 - ru)},0)`);
  const v = eo(P(t, 7.6, .85)), y = HEM - (HEM - FIN) * v; A(q(s3, '.dl'), 'd', `M278,${HEM} V${y}`); A(q(s3, '.da'), 'd', `M256,${y + 26} L278,${y} L300,${y + 26}`); q(s3, '.dim').style.opacity = P(t, 7.5, .1);
  q(s3n, 'span').textContent = Math.round(v * 3); at(s3n, P(t, 7.5, .15), `scale(${pop(t, 7.5) * (1 + .12 * fade(t, 8.2, 8.5, .1))})`);
  const f = eo(P(t, 9.15, .65)), c = eo(P(t, 10.0, .65)); A(q(s3, '.flp'), 'stroke-dashoffset', 440 * (1 - f)); A(q(s3, '.clp'), 'stroke-dashoffset', 440 * (1 - c)); q(s3, '.fl').style.opacity = f > 0 ? 1 : 0; q(s3, '.cl').style.opacity = c > 0 ? 1 : 0;
  A(q(s3, '.ct'), 'transform', t < 9.95 ? `translate(${320 + 440 * f},${FIN - 12}) rotate(14)` : `translate(${320 + 440 * c},${CUT - 12}) rotate(14)`); q(s3, '.ct').style.opacity = fade(t, 9.0, 10.9, .12);
  q(s3, '.flt').style.opacity = P(t, 9.6, .15); q(s3, '.clt').style.opacity = P(t, 10.4, .15);
  // S4
  poseBust(b4, t, { dy: (1 - pop(t, 11.3, .4)) * 600 }); 
  const k = P(t, 11.35, .75), sx = lerp(180, 640, k); A(q(s4, '.sc'), 'transform', `translate(${sx},${CUT})`); q(s4, '.sc').style.opacity = 1 - P(t, 12.12, .12);
  const o = Math.abs(Math.sin(t * 15)) * 15; A(q(s4, '.b1'), 'transform', `rotate(${o})`); A(q(s4, '.h2'), 'transform', `rotate(${o * .7})`); A(q(s4, '.b2'), 'transform', `rotate(${-o})`); A(q(s4, '.h1'), 'transform', `rotate(${-o * .7})`);
  const dr = P(t, 12.1, .5); A(q(s4, '.st'), 'transform', `translate(${-60 * dr},${900 * dr * dr}) rotate(${-24 * dr} 540 ${CUT})`); q(s4, '.line').style.opacity = 1 - P(t, 12.0, .15);
  // doblez: el sobrante sube por detrás del largo final
  const fo = eo(P(t, 12.3, .4)); s4.firstElementChild.style.clipPath = `inset(-60px 0 0 0)`; [...s4.firstElementChild.querySelectorAll('path')].forEach(p => {}); q(s4, '.fold').style.display = 'none';
  s4.firstElementChild.firstElementChild.setAttribute('d', lp(-40, lerp(CUT, FIN, fo))); [1, 2].forEach(i => A(s4.firstElementChild.children[i], 'd', `M${i === 1 ? 690 : 674},-40 V${lerp(CUT, FIN, fo)}`)); q(s4, '.done').style.opacity = P(t, 12.65, .1);
  const sw = P(t, 12.7, .75); q(s4, '.sw').querySelectorAll('rect').forEach((r, i) => r.style.opacity = sw * 15 > i + .5 ? 1 : 0); A(q(s4, '.nd'), 'transform', `translate(${365 + 360 * sw},${FIN - 48 - 26 * Math.abs(Math.sin(t * 26))})`); q(s4, '.nd').style.opacity = fade(t, 12.55, 13.6, .1);
  at(s4m, P(t, 11.25, .1), `scale(${pop(t, 11.25)}) rotate(-6deg)`); at(s4d, P(t, 13.4, .1), `scale(${lerp(1.9, 1, eo(P(t, 13.4, .22)))}) rotate(-3deg)`);
  // S5
  const w = eo(P(t, 15.12, .55)), xx = 1080 * w; s5a.style.clipPath = `polygon(0 0,${xx}px 0,${xx}px 100%,0 100%)`; bar.style.left = xx - 9 + 'px'; bar.style.opacity = w > 0 && w < 1 ? 1 : 0;
  at(s5x, 1 - P(t, 15.12, .15), `scale(${pop(t, 14.55)}) rotate(-3deg)`); at(s5y, P(t, 15.16, .1), `scale(${pop(t, 15.2)}) rotate(-3deg)`);
  A(q(s5s, '.af'), 'transform', `translate(540,${432 - 26 * Math.abs(Math.sin(P(t, 15.5, 1.2) * Math.PI * 2))})`);
  s5s.querySelectorAll('.spk path').forEach((p, i) => { const b = p.dataset.b || (p.dataset.b = p.getAttribute('transform')); A(p, 'transform', `${b} scale(${pop(t, 15.6 + i * .1) * (1 + .15 * Math.sin(t * 8 + i))})`); });
  // S6
  b6.forEach((g, i) => poseBust(g, t, { dy: (1 - pop(t, 17.25 + i * .12, .45)) * 700, arm: i === 2 && t > 17.7 && t < 19.4 ? -50 + 14 * Math.sin(t * 9) : 0 }));
  at(c6, P(t, 17.35, .15), `scale(${lerp(.85, 1, pop(t, 17.35))})`); q(c6, '.hr').style.clipPath = `inset(0 ${100 - 100 * P(t, 18.6, .6)}% 0 0)`; at(q(c6, '.mc'), P(t, 19.35, .15), `scale(${lerp(.8, 1, pop(t, 19.35))})`); at(q(c6, '.ta'), P(t, 20.9, .15), `scale(${pop(t, 20.9)})`);
  // S7
  b7.forEach((g, i) => poseBust(g, t, { arm: i === 2 && t > 24.7 ? -50 + 14 * Math.sin(t * 9) : 0 }));
  at(c7, P(t, 22.4, .15), `scale(${lerp(.8, 1, pop(t, 22.4))})`); at(c8, P(t, 24.7, .1), `scale(${lerp(1.6, 1, eo(P(t, 24.7, .25))) * (1 + .03 * Math.sin(t * 8))}) rotate(-3deg)`); at(c9, P(t, 25.2, .2));
  caps(t); capEl.style.zIndex = 50;
};
"""
build('ruedo-2d',CSS,S,26.7); print('ok')
