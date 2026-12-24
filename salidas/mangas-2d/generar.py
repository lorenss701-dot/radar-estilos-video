import sys, os, json; H=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H+"/../../tools"); sys.dont_write_bytecode=True
from plano2d_base import build
CSS=r"""
.sc::before{content:"";position:absolute;inset:0;background:repeating-linear-gradient(45deg,rgba(255,255,255,.035) 0 3px,transparent 3px 7px),repeating-linear-gradient(-45deg,rgba(0,0,0,.10) 0 3px,transparent 3px 7px),repeating-linear-gradient(90deg,rgba(255,255,255,.07) 0 2px,transparent 2px 90px)}
.tz{position:absolute;inset:0}
.tt{font-family:"Inter Display","Inter";font-weight:900}
.tg{position:absolute;font:900 54px/1 "Inter Display","Inter";letter-spacing:-1.5px;padding:18px 30px;border-radius:14px 20px 12px 22px;color:#1b1b22;white-space:nowrap}
"""
S=r"""
const at0 = (w, n = 0) => WORDS.filter(x => x.w.replace(/[.,:¿?]/g, '') === w)[n].s;
const A = (e, k, v) => e.setAttribute(k, v), at = (el, o, tr) => { el.style.opacity = o; if (tr !== undefined) el.style.transform = tr; };
const t2 = at0('Don') - .15, t3 = at0('Quitamos') - .15, t4 = at0('María') - .15, t5 = at0('El') - .12, t6 = at0('En') - .15, t7 = at0('Comparte') - .15;
const capY = t => t < t2 ? 1560 : t < t5 ? 1235 : t < t6 ? 1500 : 1130;
const WH = '#f6f1e6', YE = '#ffd75e', RD = '#ff8f7a', BL = '#a5d6ff', GR = '#b4eda4';
// grano de tiza: máscara con motas
const MASK = (() => { const c = document.createElement('canvas'); c.width = c.height = 512; const x = c.getContext('2d'), d = x.createImageData(512, 512); let s = 9; const r = () => (s = (s * 16807) % 2147483647) / 2147483647; for (let i = 0; i < d.data.length; i += 4) { const v = r(); d.data[i + 3] = v < .2 ? 70 : v < .42 ? 190 : 255; } x.putImageData(d, 0, 0); return c.toDataURL(); })();
function tz(sc) { const g = document.createElementNS(NS, 'svg'); A(g, 'width', W); A(g, 'height', H); g.setAttribute('class', 'tz'); g.style.webkitMaskImage = `url(${MASK})`; g.style.maskImage = `url(${MASK})`; sc.d.appendChild(g); return g; }
// trazo que se dibuja solo: p = avance 0..1
const ln = (d, p = 1, c = WH, w = 9, x = '') => p <= 0 ? '' : `<path d="${d}" pathLength="1" fill="none" stroke="${c}" stroke-width="${w}" stroke-linecap="round" stroke-linejoin="round" stroke-dasharray="${p >= 1 ? 'none' : p + ' 2'}" ${x}/><path d="${d}" pathLength="1" fill="none" stroke="${c}" stroke-width="${w * .45}" opacity=".4" transform="translate(4,-3)" stroke-linecap="round" stroke-dasharray="${p >= 1 ? 'none' : p + ' 2'}"/>`;
const ds = (d, p, c = YE, w = 8) => p <= 0 ? '' : `<path d="${d}" fill="none" stroke="${c}" stroke-width="${w}" stroke-linecap="round" stroke-dasharray="22 18" opacity="${clamp(p * 2)}"/>`;
const tx = (x, y, s, txt, c = WH, o = '') => `<text class="tt" x="${x}" y="${y}" font-size="${s}" fill="${c}" text-anchor="middle" letter-spacing="${-s * .04}" ${o}>${txt}</text>`;
const tg = (sc, x, y, c, txt, r = -3) => { const e = html(sc, `<div style="position:absolute;left:${x}px;top:${y}px"><div class="tg" style="position:static;background:${c};transform:rotate(${r}deg)">${txt}</div></div>`); return e; };
const chip = (sc, a, b, c = YE) => { const g = tz(sc); g.innerHTML = `<text x="70" y="150" font-size="32" font-weight="800" letter-spacing="5" fill="${c}" font-family="Inter">${a}</text><text class="tt" x="66" y="232" font-size="84" letter-spacing="-3" fill="${WH}">${b}</text>` + ln('M70,262 Q300,250 560,264', 1, c, 6); return g; };
// mano colgando desde la muñeca (0,0) hacia abajo
const HAND = 'M-44,-20 L-48,40 Q-76,70 -84,120 L-92,172 Q-90,196 -70,186 L-52,130 L-54,236 Q-50,262 -32,240 L-28,166 L-24,262 Q-14,288 0,262 L2,168 L10,252 Q24,276 34,248 L28,160 L42,218 Q58,234 62,206 L52,110 Q52,60 44,-20Z';
const hand = (x, y, p, fl = '#d9a07a', k = 1) => `<g transform="translate(${x},${y}) scale(${k})"><path d="${HAND}" fill="${fl}" opacity="${.28 * p}"/>${ln(HAND, p, WH, 8)}</g>`;
// manga colgando: x centro, y0 arriba, y1 donde empieza el puño
function sleeve(x, y0, y1, p, fill, o = {}) { const a = o.a || 150, b = o.b || 108, d = `M${x - a},${y0} L${x - b},${y1} L${x + b},${y1} L${x + a},${y0}`; return `<path d="${d}Z" fill="${fill}" opacity="${p > .6 ? 1 : p / .6}"/>${ln(d, p, WH, 10)}${Array.from({ length: 7 }, (_, i) => { const u = (i + 1) / 8, yy = lerp(y0, y1, u); return p > .7 ? `<path d="M${x + b * .1},${yy} L${x + lerp(a, b, u) - 14},${yy - 46}" stroke="${BL}" stroke-width="5" opacity=".28" stroke-linecap="round"/>` : ''; }).join('')}${ln(`M${x - 24},${y1 - 8} V${y1 - 120}`, p > .9 ? 1 : 0, WH, 5)}`; }
const cuff = (x, y, p, fill, o = {}) => { const w = o.w || 122, h = o.h || 124, d = `M${x - w},${y} H${x + w} L${x + w - 4},${y + h} H${x - w + 4}Z`; return `<g transform="rotate(${o.r || 0} ${x} ${y})"><path d="${d}" fill="${fill}" opacity="${p}"/>${ln(d, p, o.c || WH, 10)}<path d="M${x - w + 14},${y + 16} H${x + w - 14} M${x - w + 16},${y + h - 16} H${x + w - 16}" stroke="${BL}" stroke-width="5" stroke-dasharray="14 10" opacity="${p}"/><g opacity="${p}"><circle cx="${x + 62}" cy="${y + h / 2}" r="17" fill="none" stroke="${YE}" stroke-width="7"/><circle cx="${x + 57}" cy="${y + h / 2}" r="3" fill="${YE}"/><circle cx="${x + 67}" cy="${y + h / 2}" r="3" fill="${YE}"/><path d="M${x - 88},${y + h / 2} h40" stroke="${YE}" stroke-width="8" stroke-linecap="round"/></g></g>`; };
const check = (x, y, p, c = GR, k = 1) => ln(`M${x - 40 * k},${y} L${x - 8 * k},${y + 34 * k} L${x + 50 * k},${y - 44 * k}`, p, c, 18 * k);
const scis = (x, y, o) => `<g transform="translate(${x},${y})"><g transform="rotate(${o})">${ln('M0,0 L150,-4 M0,0 L-70,34', 1, WH, 12)}<circle cx="-104" cy="50" r="36" fill="none" stroke="${RD}" stroke-width="13"/></g><g transform="rotate(${-o})">${ln('M0,0 L150,4 M0,0 L-70,-34', 1, WH, 12)}<circle cx="-104" cy="-50" r="36" fill="none" stroke="${RD}" stroke-width="13"/></g><circle r="8" fill="${YE}"/></g>`;
// S1
const C1 = '#1f3350', F1 = '#2f4a70', S1 = scene(C1, 0, t2), g1 = tz(S1), s1a = tg(S1, 130, 1310, YE, 'No las enrolles más', -3);
s1a.firstElementChild.style.fontSize = '84px';
// S2
const C2 = '#24483f', F2 = '#356457', S2 = scene(C2, t2, t3), g2 = tz(S2); chip(S2, 'PASO 1 · DON ANCÍZAR', 'Medir y marcar');
const s2t = tg(S2, 690, 740, YE, 'Muñeca', 3), b2 = addBust(S2.s, 'anc', 270, 1985, 1.02); S2.d.appendChild(S2.s); S2.s.style.zIndex = 3;
// S3
const C3 = '#4a2733', F3 = '#6a3a49', S3 = scene(C3, t3, t4), g3 = tz(S3); chip(S3, 'PASO 2 · EN EL TALLER', 'El mismo puño');
const s3w = [['1. Quitar', RD], ['2. Cortar', YE], ['3. Pegar', GR]].map(([x, c], i) => tg(S3, 80 + i * 320, 1390, c, x, i % 2 ? 2 : -2)), s3b = tg(S3, 700, 560, WH, 'Botón ✓', 3), s3o = tg(S3, 80, 560, WH, 'Ojal ✓', -3);
// S4
const C4 = '#3a2c55', F4 = '#54417a', S4 = scene(C4, t4, t5), g4 = tz(S4); chip(S4, 'PASO 3 · MARÍA', 'Rematar y planchar', '#e0b8f2');
const b4 = addBust(S4.s, 'mar', 800, 1985, 1.02); S4.d.appendChild(S4.s); S4.s.style.zIndex = 3;
// S5
const C5 = '#23262e', F5 = '#3d4452', S5 = scene(C5, t5, t6), g5 = tz(S5);
const s5 = [['Muy larga', RD], ['Muy corta', RD], ['Justa ✓', GR]].map(([x, c]) => tg(S5, 0, 1270, c, x, -2)); s5.forEach(e => { e.style.right = '0'; e.style.textAlign = 'center'; e.firstElementChild.style.display = 'inline-block'; e.firstElementChild.style.fontSize = '92px'; });
// S6 y S7
const S6 = scene('#24483f', t6, t7), g6 = tz(S6), trio = sc => { const b = [addBust(sc.s, 'mar', 220, 1990, 1.0), addBust(sc.s, 'son', 860, 1990, 1.0), addBust(sc.s, 'anc', 540, 2005, 1.14)]; sc.d.appendChild(sc.s); return b; }, b6 = trio(S6);
const S7 = scene('#1f3350', t7, 90), g7 = tz(S7), b7 = trio(S7);
const SC = [S1, S2, S3, S4, S5, S6, S7], up = (t, a) => (1 - eo(P(t, a, .4))) * 650;
const edge = document.createElementNS(NS, 'svg'); A(edge, 'width', W); A(edge, 'height', H); edge.style.cssText = 'position:absolute;inset:0;z-index:40'; root.appendChild(edge);
window.render = function (t) { let e = '';
  // transición: una pasada de tiza en diagonal descubre el paño siguiente
  SC.forEach((s, i) => { const on = t >= s.t0 && t < s.t1 + .45; s.d.style.display = on ? 'block' : 'none'; s.d.style.zIndex = i + 1; const u = i ? P(t, s.t0, .4) : 1, x = u * 1500; s.d.style.clipPath = u >= 1 ? 'none' : `polygon(0 0,${x}px 0,${x - 420}px 1920px,0 1920px)`; if (u > 0 && u < 1) e = `<path d="M${x},-20 L${x - 420},1940" stroke="${WH}" stroke-width="46" stroke-dasharray="90 7 160 5 60 9" opacity=".95"/><path d="M${x + 34},-20 L${x - 386},1940" stroke="${WH}" stroke-width="12" stroke-dasharray="40 26" opacity=".6"/>`; }); edge.innerHTML = e;
  const v = s => s.d.style.display !== 'none';
  if (v(S1)) { const p = eo(P(t, 0, 1.1)), h = P(t, at0('tapan') - .15, .5), n = at0('No') - .05, x = P(t, n, .35), sw = 1.2 * Math.sin(t * 2.6);
    const body = 'M372,600 L468,548 Q540,612 612,548 L708,600 L696,1200 Q540,1222 384,1200Z';
    const arm = s => { const X = v => 540 + s * v, q0 = `M${X(168)},600 L${X(330)},1040 L${X(224)},1080 L${X(160)},880`; return `<g transform="rotate(${s * -sw} ${X(168)} 600)"><g transform="translate(${X(286)},1140) rotate(${s * -20}) scale(${s * -.72},.72)" opacity="${P(t, .5, .4)}"><path d="${HAND}" fill="#d9a07a" opacity=".35"/><path d="${HAND}" fill="none" stroke="${WH}" stroke-width="9"/></g><path d="${q0}Z" fill="${F1}"/>${ln(q0, p, WH, 10)}<path d="M${X(216)},1072 L${X(338)},1026 L${X(388)},1176 L${X(262)},1222Z" fill="${F1}" opacity="${P(t, .4, .3)}"/>${ln(`M${X(216)},1072 L${X(338)},1026 L${X(388)},1176 L${X(262)},1222Z`, P(t, .4, .6), h > 0 ? RD : WH, 11)}</g>`; };
    g1.innerHTML = tx(540, 262, 150, '¿MANGAS', WH) + tx(540, 410, 150, 'LARGAS?', YE) + ln('M250,450 Q540,430 830,454', P(t, .2, .5), YE, 9) + `<path d="${body}" fill="${F1}" opacity="${p}"/>` + ln(body, p, WH, 10) + ln('M540,612 V1210', P(t, .5, .5), WH, 6) + [700, 800, 900, 1000, 1100].map((y, i) => P(t, .6 + i * .06, .1) > 0 ? `<circle cx="556" cy="${y}" r="9" fill="${YE}"/>` : '').join('') + ln('M468,548 L520,650 L540,612 L560,650 L612,548', P(t, .4, .5), WH, 9) + arm(-1) + arm(1)
      + [-1, 1].map(s => ln(`M${540 + s * 318 - 125},1150 a125,125 0 1 1 250,0 a125,125 0 1 1 -250,0`, h, RD, 9)).join('');
    at(s1a, P(t, n, .08), `scale(${lerp(1.5, 1, eo(P(t, n, .22)))})`); }
  if (v(S2)) { const p = eo(P(t, t2 + .15, .6)), m = eo(P(t, at0('mide') - .1, .9)), k = at0('marca') - .05, r = 1.4 * Math.sin(t * 2.2), wy = 780;
    g2.innerHTML = `<g transform="rotate(${r} 540 320)">${hand(540, wy, p)}${sleeve(540, 320, 790, p, F2)}${cuff(540, 790, P(t, t2 + .5, .3), F2)}</g>` + (m > 0 ? `<path d="M330,330 V${lerp(330, wy, m)}" stroke="${YE}" stroke-width="44"/>${Array.from({ length: 22 }, (_, i) => 345 + i * 20 < lerp(330, wy, m) ? `<path d="M352,${345 + i * 20} h${i % 5 ? -14 : -26}" stroke="#24483f" stroke-width="4"/>` : '').join('')}` : '') + ds(`M300,${wy} H${lerp(300, 780, P(t, k, .3))}`, P(t, k, .1), RD, 12) + ln(`M300,${wy + 124} v30 M300,${wy} v124`, 0);
    at(s2t, P(t, k + .2, .1), `scale(${pop(t, k + .2)})`); poseBust(b2, t, { dy: up(t, t2 + .1), arm: -58 + 6 * Math.sin(t * 9) }); }
  if (v(S3)) { const a = at0('Quitamos') + .1, c = at0('cortamos') - .05, z = at0('volvemos'), as = at0('Así') - .05, off = eo(P(t, a, .5)), cut = P(t, c, .75), fall = P(t, c + .75, .55), bk = eb(P(t, z, .6)), y1 = 850, y2 = 690, x = 540, cy = lerp(y1 + 170 * off, y2, clamp(bk, 0, 1.05)), stp = P(t, at0('pegar') - .05, .8), don = cut >= 1;
    const wb = u => lerp(150, 108, (u - 320) / (y1 - 320));
    g3.innerHTML = sleeve(x, 320, don ? y2 : y1, P(t, t3 + .1, .4), F3, { b: don ? wb(y2) : 108 }) + (don && fall < 1 ? `<g transform="translate(${70 * fall},${420 * fall * fall}) rotate(${16 * fall} 540 770)" opacity="${1 - fall}"><path d="M${x - wb(y2)},${y2} H${x + wb(y2)} L${x + 108},${y1} H${x - 108}Z" fill="${F3}" stroke="${RD}" stroke-width="9"/></g>` : '') + (!don ? ds(`M390,${y2} H690`, P(t, c - .1, .15), YE, 9) : '') + cuff(x, cy, 1, F3, { w: lerp(122, 128, bk), r: -5 * off * (1 - clamp(bk)) }) + (cut > 0 && cut < 1 ? scis(lerp(300, 640, cut), y2, 4 + 16 * Math.abs(Math.sin(t * 16))) : '')
      + (stp > 0 ? Array.from({ length: 12 }, (_, i) => stp * 12 > i ? `<path d="M${x - 110 + i * 20},${y2 - 12} l8,24" stroke="${GR}" stroke-width="7" stroke-linecap="round"/>` : '').join('') : '') + ln(`M${x + 24},752 a40,40 0 1 1 78,0 a40,40 0 1 1 -78,0`, P(t, at0('botón') - .1, .3), WH, 8) + ln(`M740,650 Q690,680 654,722`, P(t, at0('botón'), .25), WH, 6) + ln(`M${x - 104},752 a40,34 0 1 1 72,0 a40,34 0 1 1 -72,0`, P(t, at0('ojal') - .15, .3), WH, 8) + ln('M340,650 Q390,680 428,722', P(t, at0('ojal') - .05, .25), WH, 6);
    [a, c, z].forEach((q, i) => at(s3w[i], P(t, q, .1), `scale(${pop(t, q)})`)); const o1 = at0('botón') - .05, o2 = at0('ojal') - .1; at(s3b, P(t, o1, .1), `scale(${pop(t, o1)})`); at(s3o, P(t, o2, .1), `scale(${pop(t, o2)})`); }
  if (v(S4)) { const r = at0('remata') - .15, pl = at0('plancha') - .2, u = P(t, pl, .85), n = P(t, r, .6), ix = lerp(270, 830, u);
    g4.innerHTML = sleeve(540, 320, 860, 1, F4, { a: 190, b: 140 }) + cuff(540, 860, 1, F4, { w: 162, h: 150 }) + Array.from({ length: 15 }, (_, i) => n * 15 > i ? `<path d="M${396 + i * 20},848 l8,24" stroke="${GR}" stroke-width="7" stroke-linecap="round"/>` : '').join('') + (n > 0 && n < 1 ? ln(`M${396 + 300 * n},858 l70,-120`, 1, YE, 9) + ln(`M${396 + 300 * n + 66},748 q60,-50 120,10 t110,-20`, 1, GR, 5) : '')
      + (u > 0 ? `<g transform="translate(${ix},640)" opacity="${1 - P(t, pl + 1.1, .2)}"><path d="M-170,70 L-130,-30 Q-112,-84 -40,-84 H130 Q168,-84 174,-36 L184,70Z" fill="${C4}"/>${ln('M-170,70 L-130,-30 Q-112,-84 -40,-84 H130 Q168,-84 174,-36 L184,70Z M-50,-86 Q-42,-160 34,-160 H96 Q144,-160 144,-88', 1, RD, 12)}${[0, 1, 2].map(i => { const q = (t * 1.1 + i / 3) % 1; return `<path d="M${-90 + i * 90},${-190 - 90 * q} q22,-24 0,-48 t0,-48" fill="none" stroke="${WH}" stroke-width="8" stroke-linecap="round" opacity="${1 - q}"/>`; }).join('')}</g>` : '') + check(860, 480, P(t, pl + .85, .3), GR, 1.7);
    poseBust(b4, t, { dy: up(t, t4 + .1) }); }
  if (v(S5)) { const w = 700, a = at0('Donde') - .1, b = a + .45, c = at0('muñeca', 1) - .15, y = t < b ? lerp(w + 150, w - 210, eo(P(t, b - .1, .35))) : lerp(w - 210, w - 105, eo(P(t, c, .4))), k = 1.25;
    g5.innerHTML = tx(540, 235, 128, 'EL PUNTO JUSTO', YE) + ln('M170,275 Q540,250 910,280', P(t, t5 + .2, .4), YE, 9) + `<path d="M485,340 L488,${w} H592 L595,340Z" fill="#d9a07a" opacity=".28"/>` + ln(`M485,340 L488,${w} M595,340 L592,${w}`, 1, WH, 8) + hand(540, w + 20, eo(P(t, t5 + .1, .6)), '#d9a07a', 1.45) + sleeve(540, 330, y - 20, 1, F5) + cuff(540, y - 20, 1, F5, { c: t > c + .3 ? GR : WH }) + ds(`M250,${w + 20} H830`, P(t, c, .1), GR, 12);
    s5.forEach((e, i) => { const q = [a, b, c + .15][i], z = [b, c + .1, 99][i]; at(e, t >= q && t < z ? 1 : 0, `scale(${pop(t, q, .3)})`); }); }
  if (v(S6)) { const p = eo(P(t, t6 + .1, .7)), m = at0('atendemos') - .3; g6.innerHTML = ln('M120,300 Q540,280 960,304 Q974,560 958,850 Q540,872 122,848 Q108,560 120,300Z', p, WH, 12) + ds('M160,340 H920 V810 H160Z', P(t, t6 + .5, .2), YE, 6) + (p > .3 ? tx(540, 435, 58, 'SASTRERÍA', YE, `opacity="${P(t, t6 + .25, .2)}"`).replace(/letter-spacing="[^"]*"/, 'letter-spacing="10"') + tx(540, 640, 164, 'MARÍA C', WH, `opacity="${P(t, t6 + .35, .2)}"`) : '') + `<g opacity="${P(t, m, .2)}">${tx(540, 755, 68, 'Aquí te atendemos', GR)}</g>`; b6.forEach((g, i) => poseBust(g, t, { dy: up(t, t6 + .1 + i * .08), arm: i === 2 ? -50 + 14 * Math.sin(t * 9) : 0 })); }
  if (v(S7)) { const z = lerp(1.4, 1, eo(P(t, t7 + .1, .25))); g7.innerHTML = `<g opacity="${P(t, t7 + .5, .2)}">${tx(540, 290, 54, '¿Quién vive con las mangas enrolladas?', WH)}</g><g transform="translate(540,600) scale(${z}) rotate(-3)" opacity="${P(t, t7 + .1, .1)}">${tx(0, -40, 184, 'COMPARTE', YE)}${tx(0, 140, 176, 'ESTE VIDEO', WH)}${ln('M-420,185 Q0,160 420,190', P(t, t7 + .4, .5), YE, 11)}</g><g opacity="${P(t, t7 + .8, .2)}">${tx(540, 960, 50, 'Sastrería María C · @sastreenvigado', WH)}</g>`; b7.forEach((g, i) => poseBust(g, t, { arm: i === 2 ? -50 + 14 * Math.sin(t * 9) : 0 })); }
  caps(t); capEl.style.zIndex = 50;
};
"""
build("mangas-2d",CSS,S,json.load(open(H+"/timings.json"))["duration"]); print("ok")
