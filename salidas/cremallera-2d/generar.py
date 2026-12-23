import sys, os; H=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H+'/../../tools'); sys.dont_write_bytecode=True
from plano2d_base import build
CSS=r"""
.pop{position:absolute;left:0;right:0;text-align:center;font:900 124px/.98 "Inter Display","Inter";letter-spacing:-5px;color:#fff;-webkit-text-stroke:22px #15110d;paint-order:stroke fill}
"""
S=r"""
const at0 = (w, n = 0) => WORDS.filter(x => x.w.replace(/[.,:]/g, '') === w)[n].s;
const tB = at0('No') - .12, tD = at0('Don') - .15, t1 = at0('Primero') - .15, tY = at0('y') , t2 = at0('Luego') - .15, tM = at0('a'), t3 = at0('Lo') - .15, tR = at0('reforzamos'), tL = at0('Y') - .12, tE = at0('En') - .15, tC = at0('Comparte') - .15;
const capY = t => t < tB ? 1500 : t < tD ? 1500 : t < tL ? 1235 : t < tE ? 1560 : 1130;
const I = '#15110d', q = (g, s) => g.querySelector(s), A = (e, k, v) => e.setAttribute(k, v);
const at = (el, o, tr) => { el.style.opacity = o; if (tr !== undefined) el.style.transform = tr; };
const T = (x, y, s, txt, fill, o = '') => `<text x="${x}" y="${y}" font-size="${s}" fill="${fill}" font-family="Inter Display, Inter" font-weight="900" ${o}>${txt}</text>`;
const half = (col, r0, r1) => `<g fill="${col}">${Array.from({ length: 27 * 15 }, (_, i) => { const r = Math.floor(i / 15), c = i % 15; return `<circle cx="${c * 76 + (r % 2 ? 38 : 0)}" cy="${r * 74}" r="${(r0 + (r1 - r0) * r / 26).toFixed(1)}"/>`; }).join('')}</g>`;
const star = (n, R, r) => 'M' + Array.from({ length: n * 2 }, (_, i) => { const a = i / (n * 2) * Math.PI * 2 - Math.PI / 2, k = i % 2 ? r : R * (i % 4 ? 1 : 1.08); return `${(Math.cos(a) * k * 1.35).toFixed(0)},${(Math.sin(a) * k).toFixed(0)}`; }).join(' L') + 'Z';
// cremallera centrada en x=0, de y=0 (arriba) a y=L; s = posición del carrito; encima queda abierta
function zip(L, s, o = {}) {
  const { col = '#2f5d8a', open = .22, tooth = '#f2c230', miss = [], w = 62, k = 1, jit = 0, wire = false } = o; const off = y => y < s ? Math.min(120, (s - y) * open) : 0;
  const ys = Array.from({ length: 13 }, (_, i) => L * i / 12).concat(s > 0 && s < L ? [s] : []).sort((a, b) => a - b); let h = '';
  for (const d of [-1, 1]) { const inn = ys.map(y => `${(d * off(y)).toFixed(1)},${y.toFixed(1)}`), ou = ys.slice().reverse().map(y => `${(d * (off(y) + w)).toFixed(1)},${y.toFixed(1)}`);
    h += `<path d="M${inn.concat(ou).join(' L')}Z" fill="${wire ? 'rgba(255,255,255,.08)' : col}" stroke="${wire ? '#fff' : I}" stroke-width="${wire ? 5 : 8}" stroke-linejoin="round"/>`; }
  const st = 17 * k; let i = 0; for (let y = 14; y < L - 14; y += st, i++) { const d = i % 2 ? 1 : -1; if (miss.includes(i)) continue; const x = d * (off(y) + (y < s ? 4 : 0));
    h += `<rect x="${(x - (d > 0 ? 8 : 22) * k).toFixed(1)}" y="${(y - 6 * k).toFixed(1)}" width="${30 * k}" height="${11 * k}" rx="4" fill="${wire ? 'none' : tooth}" stroke="${wire ? '#fff' : I}" stroke-width="${wire ? 3 : 4}"/>`; }
  h += `<rect x="-30" y="${L - 14}" width="60" height="20" rx="6" fill="${wire ? 'none' : '#c9ced2'}" stroke="${wire ? '#fff' : I}" stroke-width="6"/>`;
  h += `<g transform="translate(${jit},${s}) rotate(${jit * .8})"><path d="M-36,-34 L36,-34 L24,34 L-24,34Z" fill="${wire ? '#143a6b' : '#c9ced2'}" stroke="${wire ? '#fff' : I}" stroke-width="8" stroke-linejoin="round"/><path d="M-13,0 L13,0 L18,92 Q0,112 -18,92Z" fill="${wire ? '#143a6b' : '#e6eaec'}" stroke="${wire ? '#fff' : I}" stroke-width="7" stroke-linejoin="round"/><circle cx="0" cy="78" r="8" fill="${wire ? '#fff' : I}"/></g>`;
  return h; }
// pantalón extendido: cintura en y=0
const pants = `<path d="M-300,0 L300,0 L352,900 L60,900 L0,560 L-60,900 L-352,900Z" fill="#3e72a6" stroke="${I}" stroke-width="13" stroke-linejoin="round"/><path d="M-302,0 L302,0 L308,76 L-308,76Z" fill="#345f8c" stroke="${I}" stroke-width="12" stroke-linejoin="round"/><g fill="#345f8c" stroke="${I}" stroke-width="8"><rect x="-222" y="-14" width="34" height="104" rx="8"/><rect x="188" y="-14" width="34" height="104" rx="8"/></g><path d="M-306,120 Q-206,230 -150,82 M306,120 Q206,230 150,82" stroke="#e8a23a" stroke-width="7" stroke-dasharray="18 12" fill="none"/><path d="M-292,180 L-330,890 M292,180 L330,890" stroke="#2a5580" stroke-width="8"/><path d="M0,520 V556" stroke="#2a5580" stroke-width="8"/>`;
const btn = `<circle cx="0" cy="38" r="25" fill="#f2c230" stroke="${I}" stroke-width="8"/><circle cx="0" cy="38" r="9" fill="${I}"/>`;
const chalkT = `<path d="M-26,-34 L26,-34 L34,20 Q0,42 -34,20Z" fill="#fffaf2" stroke="${I}" stroke-width="6" stroke-linejoin="round"/>`;
const scis = `<g><path class="b1" d="M0,-8 L150,-6 L156,2 L0,12Z" fill="#c9ced2" stroke="${I}" stroke-width="5"/><path class="b2" d="M0,8 L150,6 L156,-2 L0,-12Z" fill="#e6eaec" stroke="${I}" stroke-width="5"/><g class="h1"><path d="M0,0 L-60,30" stroke="#d8342b" stroke-width="20"/><ellipse cx="-104" cy="50" rx="48" ry="34" fill="none" stroke="#d8342b" stroke-width="20"/></g><g class="h2"><path d="M0,0 L-60,-30" stroke="#d8342b" stroke-width="20"/><ellipse cx="-104" cy="-50" rx="48" ry="34" fill="none" stroke="#d8342b" stroke-width="20"/></g><circle r="10" fill="${I}"/></g>`;
const MISS = [9, 10, 11, 14, 15];
// S1 cómic
const S1 = scene('#7ec8c0', 0, tB);
svgel(S1, half('#5fb0a8', 6, 34));
svgel(S1, `<defs><clipPath id="pn"><path d="M70,470 L1012,430 L996,1440 L92,1456Z"/></clipPath></defs><g clip-path="url(#pn)"><rect width="1080" height="1920" fill="#ffd34d"/><g stroke="#fffaf2" stroke-width="26" opacity=".6">${Array.from({ length: 30 }, (_, i) => { const c = Math.cos(i / 30 * 6.283), s = Math.sin(i / 30 * 6.283); return `<path d="M${540 + c * 380},${960 + s * 420} L${540 + c * 1300},${960 + s * 1300}"/>`; }).join('')}</g><g transform="translate(540,560)">${pants}<g transform="translate(0,84)" id="z1"></g>${btn}</g><g id="ar" stroke="${I}" stroke-width="12" fill="none" stroke-linecap="round"><path d="M430,820 l-46,-20 M424,870 h-52 M650,820 l46,-20 M656,870 h52"/></g></g><path d="M70,470 L1012,430 L996,1440 L92,1456Z" fill="none" stroke="${I}" stroke-width="18" stroke-linejoin="round"/>`);
const s1t = html(S1, `<div class="pop" style="top:170px">¿SE DAÑÓ LA<br><span style="color:#ff8a4c">CREMALLERA?</span></div>`);
const s1b = svgel(S1, `<path d="${star(13, 170, 118)}" fill="#d8342b" stroke="${I}" stroke-width="14" stroke-linejoin="round"/>${T(0, -6, 74, '¡SE', '#fff', 'text-anchor="middle" letter-spacing="-2"')}${T(0, 62, 74, 'TRABA!', '#fff', 'text-anchor="middle" letter-spacing="-2"')}`);
// S2 lupa
const S2 = scene('#e8692b', tB, tD, 540, 900); dots(S2, 'rgba(255,255,255,.09)');
svgel(S2, `<defs><clipPath id="lc"><circle id="lcc" r="290"/></clipPath></defs><g transform="translate(540,300)"><path d="M-380,-400 H-46 V1900 H-380Z M46,-400 H380 V1900 H46Z" fill="#3e72a6" stroke="${I}" stroke-width="10"/><g>${zip(800, 60, { miss: MISS.concat(MISS.map(x => x + 14)) })}</g></g>`);
const lens = svgel(S2, `<g clip-path="url(#lc)"><rect width="1080" height="1920" fill="#3e72a6"/><g id="lz"></g></g><circle class="rim" r="290" fill="none" stroke="${I}" stroke-width="52"/><circle class="rim" r="290" fill="none" stroke="#f2c230" stroke-width="30"/><path class="rim" d="M212,212 L400,400" stroke="${I}" stroke-width="86" stroke-linecap="round"/><path class="rim" d="M226,226 L396,396" stroke="#6a4a34" stroke-width="58" stroke-linecap="round"/><path class="rim" d="M-200,-120 Q-160,-200 -80,-226" stroke="#fff" stroke-width="18" fill="none" stroke-linecap="round" opacity=".7"/>`);
const s2a = html(S2, `<div class="tagx" style="left:90px;top:330px;background:#15110d;color:#ffd34d;font-size:58px"><small>MIRA CON LUPA</small>Dientes dañados</div>`);
const s2b = html(S2, `<div class="pop" style="top:1300px;font-size:116px;color:#ffd34d">¡TIENE ARREGLO!</div>`);
// S3 don Ancízar y cremalleras
const S3 = scene('#2f8f83', tD, t1, 540, 1500); dots(S3, 'rgba(255,255,255,.07)');
svgel(S3, `<rect x="0" y="330" width="1080" height="26" fill="#6a4a34" stroke="${I}" stroke-width="7"/>`);
const COL = ['#d8342b', '#2f5d8a', '#15110d', '#8a5a9a', '#6a7f3a'], hang = COL.map((c, i) => svgel(S3, ''));
const s3t = html(S3, `<div class="chip" style="top:120px"><small>DON ANCÍZAR</small><b>Cambia cremalleras</b></div>`);
const b3 = addBust(S3.s, 'anc', 540, 2050, 1.12);
// S4 abrir y sacar
const S4 = scene('#f6efe3', t1, t2, 180, 1500); dots(S4, 'rgba(232,105,43,.07)');
const s4 = svgel(S4, `<g transform="translate(540,330)"><g class="old"></g><g class="pl"><path d="M-330,-420 H-34 V700 H-330Z" fill="#3e72a6" stroke="${I}" stroke-width="9"/></g><g class="pr"><path d="M34,-420 H330 V700 H34Z" fill="#3e72a6" stroke="${I}" stroke-width="9"/></g><g class="st"></g><g class="rip"><path d="M0,0 L10,-60" stroke="#c9ced2" stroke-width="12" stroke-linecap="round"/><path d="M0,0 L-16,-26" stroke="#c9ced2" stroke-width="9" stroke-linecap="round"/><circle cx="-16" cy="-26" r="8" fill="#d8342b"/><path d="M10,-60 L34,-200" stroke="${I}" stroke-width="40" stroke-linecap="round"/><path d="M11,-64 L33,-197" stroke="#e8692b" stroke-width="26" stroke-linecap="round"/></g></g>`);
html(S4, `<div class="chip" style="top:120px"><small>PASO 1 · DON ANCÍZAR</small><b>Abrir y sacar</b></div>`);
const s4t = html(S4, `<div class="tagx" style="left:500px;top:1085px;background:#d8342b;font-size:50px">La dañada, afuera</div>`);
const b4 = addBust(S4.s, 'anc', 270, 1985, 1.02);
// S5 plano: a la medida
const S5 = scene('#143a6b', t2, t3);
svgel(S5, `<g stroke="#fff">${Array.from({ length: 28 }, (_, i) => `<path d="M${i * 40},0 V1920" opacity="${i % 5 ? .07 : .18}" stroke-width="2"/>`).join('')}${Array.from({ length: 49 }, (_, i) => `<path d="M0,${i * 40} H1080" opacity="${i % 5 ? .07 : .18}" stroke-width="2"/>`).join('')}</g>`);
const ZL = 560;
const s5 = svgel(S5, `<g class="ref" transform="translate(290,400)" opacity=".75">${zip(ZL, 40, { wire: true, miss: MISS })}</g>${T(290, 372, 34, 'VIEJA', '#8fc3ff', 'text-anchor="middle"')}<g class="nw"></g>${T(690, 372, 34, 'NUEVA', '#ffd34d', 'text-anchor="middle"')}<g stroke="#8fc3ff" stroke-width="4" stroke-dasharray="10 10"><path class="g1" d="M180,400 H860"/><path class="g2" d="M180,${400 + ZL} H860"/></g><g class="dim" stroke="#ffd34d" stroke-width="8" fill="none" stroke-linecap="round"><path d="M880,408 V${392 + ZL} M858,434 L880,406 L902,434 M858,${366 + ZL} L880,${394 + ZL} L902,${366 + ZL}"/></g><g class="sc">${scis}</g>`);
html(S5, `<div class="chip" style="top:120px;background:#0d2a50;box-shadow:none;border:4px solid #8fc3ff"><small style="color:#ffd34d">PASO 2 · PLANO</small><b style="color:#fff">Cortar a la medida</b></div>`);
const s5t = html(S5, `<div class="tagx" style="left:360px;top:1090px;background:#ffd34d;color:#15110d;font-size:58px">Mismo largo ✓</div>`);
const b5 = addBust(S5.s, 'anc', 640, 1985, 1.02);
// S6 coser
const S6 = scene('#f3dcea', t3, tL, 540, 950); dots(S6, 'rgba(138,90,154,.09)');
const stL = Array.from({ length: 22 }, (_, i) => 20 + i * 27);
const s6 = svgel(S6, `<g transform="translate(540,330)"><g>${zip(600, 20, { col: '#4f86bd' })}</g><path d="M-330,-420 H-34 V700 H-330Z M34,-420 H330 V700 H34Z" fill="#3e72a6" stroke="${I}" stroke-width="9"/><g class="sw" fill="#ffd34d">${stL.map(y => `<rect x="-58" y="${y}" width="10" height="18" rx="4"/>`).join('')}${stL.slice().reverse().map(y => `<rect x="48" y="${y}" width="10" height="18" rx="4"/>`).join('')}</g><g class="rm">${[[-54, 14], [54, 14], [-54, 612], [54, 612]].map(([x, y]) => `<g data-x="${x}" data-y="${y}"><path d="M-32,-12 L-24,12 L-16,-12 L-8,12 L0,-12 L8,12 L16,-12 L24,12 L32,-12" stroke="#d8342b" stroke-width="9" fill="none" stroke-linejoin="round"/><circle r="56" fill="none" stroke="#d8342b" stroke-width="8" stroke-dasharray="14 10"/></g>`).join('')}</g><g class="nd"><path d="M0,0 L-7,-90 L7,-90Z" fill="#e6eaec" stroke="${I}" stroke-width="4"/><rect x="-20" y="-190" width="40" height="104" rx="10" fill="#8a5a9a" stroke="${I}" stroke-width="5"/><path d="M-12,-26 v40 M12,-26 v40" stroke="${I}" stroke-width="10" stroke-linecap="round"/></g></g>`);
html(S6, `<div class="chip" style="top:120px"><small style="color:#8a5a9a">PASO 3 · MARÍA</small><b>Coser y reforzar</b></div>`);
const s6t = html(S6, `<div class="tagx" style="left:80px;top:1085px;background:#d8342b;font-size:54px">Esquinas reforzadas ✓</div>`);
const b6 = addBust(S6.s, 'mar', 810, 1985, 1.02);
// S7 como nuevo
const S7 = scene('#ffd34d', tL, tE); svgel(S7, half('#f2a53a', 6, 32));
const s7 = svgel(S7, `<g class="p"><g>${pants}<g transform="translate(0,84)" class="z"></g>${btn}</g></g><g class="spk" fill="#fffaf2" stroke="${I}" stroke-width="6">${[[150, 640], [930, 600], [110, 1040], [970, 1010], [540, 1290]].map(([x, y]) => `<path data-b="translate(${x},${y})" d="M0,-56 L13,-13 L56,0 L13,13 L0,56 L-13,13 L-56,0 L-13,-13Z"/>`).join('')}</g>`);
const s7t = html(S7, `<div class="pop" style="top:200px;font-size:128px">¡COMO <span style="color:#ff8a4c">NUEVO!</span></div>`);
// S8 marca
const S8 = scene('#2f8f83', tE, tC, 540, 1500); dots(S8, 'rgba(255,255,255,.08)');
const c8 = html(S8, `<div class="card" style="top:270px"><div style="font:800 32px Inter;letter-spacing:6px;color:#e8692b">SASTRERÍA</div><div style="font:900 170px/1 'Inter Display';letter-spacing:-6px;color:#15110d;margin-top:22px">MARÍA C</div><svg class="zz" style="position:static;display:block;margin:26px auto 24px" width="700" height="100"></svg><div class="ta" style="display:inline-block;font:900 52px 'Inter Display';color:#fff;background:#e8692b;border-radius:20px;padding:12px 32px">Aquí te atendemos</div></div>`);
const b8 = [addBust(S8.s, 'mar', 220, 1990, 1.0), addBust(S8.s, 'son', 860, 1990, 1.0), addBust(S8.s, 'anc', 540, 2005, 1.14)];
// S9 compartir
const S9 = scene('#ffd34d', tC, 60, 860, 1700); svgel(S9, half('#f2a53a', 6, 34));
const c9 = html(S9, `<div class="card" style="top:250px;background:#15110d"><div style="font:800 46px/1.2 Inter;color:#fffaf2">¿Alguien tiene ropa guardada<br>por la cremallera?</div></div>`);
const d9 = html(S9, `<div class="pop" style="top:610px;font-size:170px">COMPARTE<br><span style="color:#ff8a4c">ESTE VIDEO</span></div>`);
const e9 = html(S9, `<div style="position:absolute;left:0;right:0;top:990px;text-align:center;font:900 46px 'Inter Display';color:#15110d">Sastrería María C · @sastreenvigado</div>`);
const b9 = [addBust(S9.s, 'mar', 220, 1990, 1.0), addBust(S9.s, 'son', 860, 1990, 1.0), addBust(S9.s, 'anc', 540, 2005, 1.14)];
const SC = [S1, S2, S3, S4, S5, S6, S7, S8, S9];
const up = (t, a) => (1 - eo(P(t, a, .4))) * 650;
window.render = function (t) {
  SC.forEach((s, i) => { const on = t >= s.t0 && t < s.t1 + .5; s.d.style.display = on ? 'block' : 'none'; s.d.style.zIndex = i + 1; const u = eo(P(t, s.t0, .45)), z = P(t, s.t0, .42);
    // transición de cremallera (dos hojas que se abren) para S3 y S7
    s.d.style.clipPath = i === 0 ? 'none' : (i === 2 || i === 6) ? (z >= 1 ? 'none' : `polygon(${540 - 2600 * z}px 0, ${540 + 2600 * z}px 0, 540px ${3600 * z}px)`) : i === 4 ? `inset(0 0 ${100 - 100 * P(t, s.t0, .4)}% 0)` : `circle(${u * 2300}px at ${s.cx}px ${s.cy}px)`; });
  if (t < tB + .5) {
    const sh = 8 * Math.sin(t * 46) * (Math.sin(t * 5) > -.2 ? 1 : 0); q(S1.s, '#z1').innerHTML = zip(430, 210 + 26 * Math.sin(t * 7), { miss: MISS, open: .34, jit: sh });
    q(S1.s, '#ar').style.opacity = Math.sin(t * 14) > 0 ? 1 : 0; at(s1t, 1, `scale(${lerp(.86, 1, pop(t, 0, .4))}) rotate(-2deg)`); A(s1b, 'transform', `translate(806,1265) rotate(${-9 + 3 * Math.sin(t * 9)}) scale(${pop(t, .55, .4)})`); }
  if (S2.d.style.display !== 'none') { const u = eo(P(t, tB + .1, .9)), x = lerp(900, 540, u), y = lerp(380, 790, u) + 10 * Math.sin(t * 3); A(q(S2.s, '#lcc'), 'cx', x); A(q(S2.s, '#lcc'), 'cy', y);
    const k = 2.3; A(q(S2.s, '#lz'), 'transform', `translate(${x + (540 - x) * k},${y + (300 - y) * k}) scale(${k})`); if (!q(S2.s, '#lz').innerHTML) q(S2.s, '#lz').innerHTML = zip(800, 60, { miss: MISS.concat(MISS.map(x => x + 14)) }) + `<path d="M-900,-400 H-46 V1300 H-900Z M46,-400 H900 V1300 H46Z" fill="#3e72a6" stroke="${I}" stroke-width="6"/>`;
    lens.querySelectorAll('.rim').forEach(e => A(e, 'transform', `translate(${x},${y})`)); at(s2a, P(t, tB + .45, .1), `scale(${pop(t, tB + .45)}) rotate(-3deg)`); const a = at0('tiene'); at(s2b, P(t, a, .08), `scale(${lerp(1.7, 1, eo(P(t, a, .22)))}) rotate(-3deg)`); }
  if (S3.d.style.display !== 'none') { hang.forEach((g, i) => { const a = tD + .15 + i * .09, d = eb(P(t, a, .4)); A(g, 'transform', `translate(${150 + i * 195},${lerp(-700, 350, d)}) rotate(${4 * Math.sin(t * 2.6 + i)})`); g.innerHTML = zip(620, 40 + 420 * (0.5 - .5 * Math.cos(Math.max(0, t - at0('cambia')) * 4 + i * .3 * (t > at0('cambia') ? 1 : 0))), { col: COL[i], open: .1, w: 46, k: 1 }); });
    poseBust(b3, t, { dy: up(t, tD + .1), arm: t > at0('cambia') - .1 ? -95 + 10 * Math.sin(t * 9) : 0 }); at(s3t, P(t, tD + .2, .12), `scale(${pop(t, tD + .2)})`); }
  if (S4.d.style.display !== 'none') { const a = at0('abrimos') - .1, u = P(t, a, tY - a), sp = eo(P(t, tY - .1, .35)), o = P(t, tY + .1, .75), oo = o * o; 
    q(s4, '.st').innerHTML = Array.from({ length: 22 }, (_, i) => { const y = 20 + i * 29, c = u * 22 > i, v = clamp((u * 22 - i) / 5); return [-1, 1].map(d => c ? (v < 1 ? `<rect x="${d * (56 + 90 * v) - 5}" y="${y - 70 * v + 110 * v * v}" width="10" height="18" rx="4" fill="#e8a23a" opacity="${1 - v}" transform="rotate(${d * 160 * v} ${d * (56 + 90 * v)} ${y})"/>` : '') : `<rect x="${d * 56 - 5}" y="${y}" width="10" height="18" rx="4" fill="#ffd34d"/>`).join(''); }).join('');
    A(q(s4, '.rip'), 'transform', `translate(${56 + 6 * Math.sin(t * 40)},${20 + 630 * u})`); q(s4, '.rip').style.opacity = fade(t, a - .25, tY + .1, .12);
    A(q(s4, '.pl'), 'transform', `translate(${-60 * sp},0)`); A(q(s4, '.pr'), 'transform', `translate(${60 * sp},0)`); if (!q(s4, '.old').innerHTML) q(s4, '.old').innerHTML = zip(620, 60, { miss: MISS }); s4.firstElementChild[o > 0 ? 'appendChild' : 'prepend'](q(s4, '.old')); A(q(s4, '.old'), 'transform', `translate(${430 * oo},${-60 * Math.sin(o * 3.14) + 60 * oo}) rotate(${26 * oo} 0 300)`);
    const d = at0('dañada'); at(s4t, P(t, d, .1), `scale(${pop(t, d)}) rotate(-3deg)`); poseBust(b4, t, { dy: up(t, t1 + .1), arm: -58 + 6 * Math.sin(t * 9) }); }
  if (S5.d.style.display !== 'none') { const c = at0('cortamos'), k = P(t, c, .5), dr = P(t, c + .42, .45), slide = eo(P(t, t2 + .1, .4)), y2 = 400 + ZL; 
    q(s5, '.nw').innerHTML = `<g transform="translate(690,${lerp(1500, 400, slide)})">${zip(dr > 0 ? ZL : ZL + 130, 40, { col: '#4f86bd' })}</g>` + (dr > 0 && dr < 1 ? `<g transform="translate(${690 + 60 * dr},${y2 + 500 * dr * dr}) rotate(${40 * dr})">${`<path d="M-62,0 H62 V130 H-62Z" fill="#4f86bd" stroke="${I}" stroke-width="8"/>`}</g>` : '');
    A(q(s5, '.sc'), 'transform', `translate(${lerp(470, 720, k)},${y2 + 4})`); q(s5, '.sc').style.opacity = fade(t, c - .2, c + .7, .1); const o = Math.abs(Math.sin(t * 17)) * 15; A(q(s5, '.b1'), 'transform', `rotate(${o})`); A(q(s5, '.h2'), 'transform', `rotate(${o * .7})`); A(q(s5, '.b2'), 'transform', `rotate(${-o})`); A(q(s5, '.h1'), 'transform', `rotate(${-o * .7})`);
    q(s5, '.dim').style.opacity = P(t, tM - .05, .15); at(s5t, P(t, tM + .05, .1), `scale(${pop(t, tM + .05)}) rotate(-3deg)`); poseBust(b5, t, { dy: up(t, t2 + .1), arm: -20 + 5 * Math.sin(t * 5) }); }
  if (S6.d.style.display !== 'none') { const a = at0('cosemos') - .1, u = P(t, a, tR - a - .15), n = u * 44; q(s6, '.sw').querySelectorAll('rect').forEach((r, i) => r.style.opacity = n > i + .5 ? 1 : 0); const L = n < 22, y = L ? 20 + n * 27 : 20 + (44 - n) * 27; A(q(s6, '.nd'), 'transform', `translate(${L ? -53 : 53},${y - 24 * Math.abs(Math.sin(t * 28))})`); q(s6, '.nd').style.opacity = fade(t, a - .2, tR + .05, .12);
    q(s6, '.rm').childNodes.forEach((g, i) => { const b = tR + .1 + i * .2; A(g, 'transform', `translate(${g.dataset.x},${g.dataset.y}) scale(${pop(t, b, .3)})`); q(g, 'circle').style.opacity = 1 - P(t, b + .45, .25); }); const e = at0('esquinas'); at(s6t, P(t, e, .1), `scale(${pop(t, e)}) rotate(-3deg)`); poseBust(b6, t, { dy: up(t, t3 + .1), arm: 0 }); }
  if (S7.d.style.display !== 'none') { const s = t < 16.6 ? lerp(395, 0, eo(P(t, 15.85, .42))) : 0; q(s7, '.z').innerHTML = zip(430, s + 30, { open: .34, col: '#4f86bd' }); A(q(s7, '.p'), 'transform', `translate(540,${470 - 22 * Math.abs(Math.sin(P(t, 16.35, .9) * 6.283))})`); s7.querySelectorAll('.spk path').forEach((p, i) => A(p, 'transform', `${p.dataset.b} scale(${pop(t, 16.3 + i * .09) * (1 + .15 * Math.sin(t * 8 + i))})`)); at(s7t, P(t, at0('como') - .1, .08), `scale(${lerp(1.6, 1, eo(P(t, at0('como') - .1, .25)))}) rotate(-3deg)`); }
  if (S8.d.style.display !== 'none') { b8.forEach((g, i) => poseBust(g, t, { dy: up(t, tE + .1 + i * .1), arm: i === 2 && t > tE + .6 ? -50 + 14 * Math.sin(t * 9) : 0 })); at(c8, P(t, tE + .15, .12), `scale(${lerp(.85, 1, pop(t, tE + .15))})`); const x = eo(P(t, tE + .5, .9)); q(c8, '.zz').innerHTML = `<g transform="translate(${10},50) rotate(-90) scale(.62)"><g transform="rotate(0)">${zip(1090, 1040 * x + 20, { open: 0, col: '#e8692b' })}</g></g>`; at(q(c8, '.ta'), P(t, at0('te', 1), .1), `scale(${pop(t, at0('te', 1))})`); }
  if (S9.d.style.display !== 'none') { b9.forEach((g, i) => poseBust(g, t, { arm: i === 2 ? -50 + 14 * Math.sin(t * 9) : 0 })); at(d9, P(t, tC + .1, .1), `scale(${lerp(1.6, 1, eo(P(t, tC + .1, .25))) * (1 + .02 * Math.sin(t * 8))}) rotate(-3deg)`); at(c9, P(t, at0('alguien') - .1, .12), `scale(${lerp(.8, 1, pop(t, at0('alguien') - .1))})`); at(e9, P(t, tC + .7, .2)); }
  caps(t); capEl.style.zIndex = 50;
};
"""
import json
build('cremallera-2d',CSS,S,json.load(open(H+'/timings.json'))['duration']); print('ok')
