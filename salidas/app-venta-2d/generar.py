import sys, os, json, base64; H=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H+'/../../tools'); sys.dont_write_bytecode=True
from plano2d_base import build
F=base64.b64encode(open(H+'/playfair.woff2','rb').read()).decode()
# Interfaz del celular: textos y colores tomados de la app; el cliente y los datos son ficticios.
CSS="@font-face{font-family:PF;font-weight:700;src:url(data:font/woff2;base64,"+F+")}"+r"""
.pop{position:absolute;left:0;right:0;text-align:center;font:900 124px/.98 "Inter Display","Inter";letter-spacing:-5px;color:#fff;-webkit-text-stroke:22px #15110d;paint-order:stroke fill}
.ph{position:absolute;width:640px;height:1130px;border:18px solid #15110d;border-radius:78px;background:#fafaf9;overflow:hidden;box-shadow:0 22px 0 rgba(0,0,0,.2);color:#1c1917;font-family:Inter}
.ph .in{position:absolute;left:0;right:0;top:0;padding:26px 30px}
.ph .bar{display:flex;align-items:center;gap:14px;font:700 30px PF;padding:14px 0 20px;border-bottom:2px solid #d6d3d1;margin-bottom:22px}
.ph .bar i{width:46px;height:46px;border-radius:10px;background:#1c1917;display:block;position:relative}
.ph h2{font:700 54px/1.1 PF;margin-bottom:18px}.ph h3{font:700 34px PF;margin-bottom:12px}
.ph .c{background:#fff;border:2px solid #d6d3d1;border-radius:14px;padding:22px 24px;margin-bottom:18px;position:relative}
.ph .r{display:flex;justify-content:space-between;font:500 29px/1.7 Inter;color:#57534e}.ph .r b{color:#1c1917;font-weight:700}
.ph .hi{position:absolute;inset:-7px;border:7px solid #a16207;border-radius:20px;opacity:0}
.et{display:inline-block;font:700 27px Inter;border-radius:99px;padding:8px 20px;background:#fef3c7;color:#a16207}
.et.ok{background:#dcfce7;color:#15803d}
.st{display:flex;align-items:center;gap:20px;font:600 31px Inter;height:76px;color:#57534e}.st u{width:44px;height:44px;border-radius:50%;border:4px solid #d6d3d1;display:grid;place-items:center;text-decoration:none;font:900 26px Inter;color:transparent;flex:none}
.sl{display:grid;grid-template-columns:1fr 1fr;gap:14px}.sl div{border:2px solid #d6d3d1;background:#fff;border-radius:12px;text-align:center;font:600 28px/72px Inter}
.wa{position:absolute;background:#dcf8c6;border:8px solid #15110d;border-radius:34px 34px 6px 34px;padding:26px 30px;font:600 35px/1.32 Inter;color:#15110d;width:600px;box-shadow:0 12px 0 rgba(0,0,0,.18)}
.wa small{display:block;font:800 25px Inter;color:#15803d;letter-spacing:2px;margin-bottom:8px}
.ck{position:absolute;left:130px;width:820px;background:#fffaf2;border:9px solid #15110d;border-radius:34px;padding:30px 36px;font:900 56px/1.05 "Inter Display";letter-spacing:-2px;color:#15110d;display:flex;gap:28px;align-items:center;box-shadow:0 12px 0 rgba(0,0,0,.18)}
.ck i{width:78px;height:78px;border-radius:50%;background:#15803d;color:#fff;display:grid;place-items:center;font:900 48px Inter;flex:none}
"""
S=r"""
const at0 = (w, n = 0) => WORDS.filter(x => x.w.replace(/[.,:¿?]/g, '') === w)[n].s, I = '#15110d', G = '#d9a520';
const T = ['Las', 'Con', 'Le', 'Ves', 'Y', 'La', 'Crea', 'Comparte'].map(w => at0(w) - .15);
const [t2, t3, t4, t5, t6, t7, t8, t9] = T;
const capY = t => t < t3 ? 1560 : t < t6 ? 1560 : t < t7 ? 1130 : t < t8 ? 1130 : t < t9 ? 1560 : 1130;
const at = (el, o, tr) => { el.style.opacity = o; if (tr !== undefined) el.style.transform = tr; };
const q = (g, s) => g.querySelector(s), qa = (g, s) => [...g.querySelectorAll(s)], A = (e, k, v) => e.setAttribute(k, v);
const half = (col, r0, r1) => `<g fill="${col}">${Array.from({ length: 27 * 15 }, (_, i) => { const r = Math.floor(i / 15), c = i % 15; return `<circle cx="${c * 76 + (r % 2 ? 38 : 0)}" cy="${r * 74}" r="${(r0 + (r1 - r0) * r / 26).toFixed(1)}"/>`; }).join('')}</g>`;
const bar = `<div class="bar"><i><svg style="position:absolute;inset:8px" width="30" height="30" viewBox="0 0 24 24" fill="none" stroke="#fff" stroke-width="2"><circle cx="6" cy="6" r="3"/><circle cx="6" cy="18" r="3"/><path d="M20 4 8.1 15.9M14.5 14.5 20 20M8.1 8.1 12 12"/></svg></i>Su Sastrería</div>`;
const phone = (sc, x, y, body, s = 1) => html(sc, `<div class="ph" style="left:${x}px;top:${y}px;transform-origin:50% 50%"><div class="in">${bar}${body}</div></div>`);
const trio = sc => [addBust(sc.s, 'mar', 220, 1990, 1.0), addBust(sc.s, 'son', 860, 1990, 1.0), addBust(sc.s, 'anc', 540, 2005, 1.14)];

const dark = sc => svgel(sc, `<g stroke="#a16207" stroke-width="3" opacity=".22" fill="none">${Array.from({ length: 13 }, (_, i) => `<path d="M${-900 + i * 170},1920 L${300 + i * 170},0" stroke-dasharray="26 18"/>`).join('')}</g>`);
// S1 cuaderno
const S1 = scene('#e8692b', 0, t2); svgel(S1, half('#d2571d', 6, 32));
const s1t = html(S1, `<div class="pop" style="top:170px;font-size:142px">¿TODAVÍA EN<br><span style="color:#ffd34d">CUADERNO?</span></div>`);
const scr = (x, y, s, r) => `<path transform="translate(${x},${y}) rotate(${r})" d="M0,0 q18,-26 34,0 t34,0 t34,0 t34,0 t34,0 t34,0" stroke="#2f5d8a" stroke-width="${s}" fill="none" stroke-linecap="round"/>`;
const nb = svgel(S1, `<g class="pg">${[[-430, -330, -14], [330, -380, 12], [-450, 250, 10], [360, 280, -12]].map(([x, y, r], i) => `<g class="f"><path transform="translate(${x},${y}) rotate(${r})" d="M-110,-140 H110 V140 H-110Z" fill="${i % 2 ? '#ffd34d' : '#fffaf2'}" stroke="${I}" stroke-width="10"/><g transform="translate(${x - 90},${y - 50}) rotate(${r}) scale(.8)">${scr(0, 0, 8, 0)}${scr(0, 60, 8, 0)}</g></g>`).join('')}</g><path d="M-350,-330 H-10 V330 H-350Z M10,-330 H350 V330 H10Z" fill="#fffaf2" stroke="${I}" stroke-width="14" stroke-linejoin="round"/><g stroke="#c3d3e6" stroke-width="4">${Array.from({ length: 9 }, (_, i) => `<path d="M-330,${-260 + i * 66} H-30 M30,${-260 + i * 66} H330"/>`).join('')}</g>${[-250, -118, 14, 146, 278].map((y, i) => scr(-315, y, 9, i % 2 ? 3 : -3) + scr(45, y - 40, 9, i % 2 ? -4 : 2)).join('')}<path d="M-310,-120 l190,30 M-305,-86 l170,-26 M60,90 l200,34 M64,130 l190,-46" stroke="#d8342b" stroke-width="13" stroke-linecap="round"/><circle cx="190" cy="230" r="62" fill="none" stroke="#6a4a34" stroke-width="16" opacity=".55"/><g fill="#8d9299" stroke="${I}" stroke-width="6">${[-270, -90, 90, 270].map(y => `<rect x="-34" y="${y - 12}" width="68" height="24" rx="12"/>`).join('')}</g><g class="q" font-family="Inter Display" font-weight="900" font-size="190" fill="#d8342b" stroke="${I}" stroke-width="12" paint-order="stroke"><text x="-470" y="-20">?</text><text x="380" y="20">?</text></g>`);
// S2 problemas, viñetas
const S2 = scene('#ffd34d', t2, t3, 540, 960); svgel(S2, half('#f2a53a', 6, 32));
const PN = [[90, '#7ec8c0', 'MEDIDAS PERDIDAS', `<path d="M-90,-120 H60 L90,-90 V120 H-90Z" fill="#fffaf2" stroke="${I}" stroke-width="10"/><g transform="translate(-68,-50) scale(.62)">${scr(0, 0, 11, 0)}${scr(0, 80, 11, 0)}</g><text y="105" text-anchor="middle" font-family="Inter Display" font-weight="900" font-size="120" fill="#d8342b">¿?</text>`],
 [560, '#f3dcea', 'FECHAS CRUZADAS', `<rect x="-130" y="-110" width="260" height="230" rx="18" fill="#fffaf2" stroke="${I}" stroke-width="10"/><path d="M-130,-92 q0,-18 18,-18 H112 q18,0 18,18 V-50 H-130Z" fill="#d8342b" stroke="${I}" stroke-width="10"/>${[0, 1, 2, 3, 4, 5].map(i => `<rect x="${-105 + (i % 3) * 75}" y="${-28 + Math.floor(i / 3) * 70}" width="56" height="52" rx="8" fill="${i === 4 ? '#ffd34d' : '#e3e3e0'}"/>`).join('')}<path d="M-34,40 L36,100 M36,40 L-34,100" stroke="#d8342b" stroke-width="16" stroke-linecap="round"/>`],
 [1030, '#c3d3e6', '¿QUIÉN ABONÓ?', `<rect x="-150" y="-80" width="300" height="160" rx="14" fill="#5f9e6e" stroke="${I}" stroke-width="10"/><circle r="52" fill="#fffaf2" stroke="${I}" stroke-width="9"/><text y="34" text-anchor="middle" font-family="Inter Display" font-weight="900" font-size="96" fill="${I}">$</text><text x="150" y="-50" font-family="Inter Display" font-weight="900" font-size="150" fill="#d8342b" stroke="${I}" stroke-width="10" paint-order="stroke">?</text>`]];
const pn = PN.map(([y, c, tx, art], i) => svgel(S2, `<g class="in"><path d="M-460,-200 L460,${-215 + i * 8} L450,200 L-452,${210 - i * 6}Z" fill="${c}" stroke="${I}" stroke-width="16" stroke-linejoin="round"/><g transform="translate(${i % 2 ? 250 : -260},0)">${art}</g><g font-family="Inter Display" font-weight="900" font-size="84" letter-spacing="-3" fill="#fff" stroke="${I}" stroke-width="16" paint-order="stroke" stroke-linejoin="round" text-anchor="middle">${tx.split(' ').map((l, j) => `<text x="${i % 2 ? -190 : 170}" y="${-8 + j * 88}">${l}</text>`).join('')}</g></g>`));
// S3 app
const S3 = scene('#1c1917', t3, t4, 540, 960); dark(S3);
html(S3, `<div style="position:absolute;left:0;right:0;top:110px;text-align:center;font:700 104px/1.05 PF;color:#fff">Todo en<br><span style="color:${G}">el celular</span></div>`);
const p3 = phone(S3, 220, 370, `<div class="c k0"><div class="hi"></div><h3>Clientes</h3><div class="r"><b>Carlos</b><span>3 órdenes</span></div><div class="r"><b>Ana</b><span>1 orden</span></div></div><div class="c k1"><div class="hi"></div><h3>Medidas · Pantalón</h3><div class="r"><span>Cintura</span><b>84 cm</b></div><div class="r"><span>Largo</span><b>102 cm</b></div></div><div class="c k2"><div class="hi"></div><h3>Órdenes</h3><div class="r"><b>#124 · En confección</b><span>Jue</span></div><div class="r"><b>#125 · Lista</b><span>Hoy</span></div></div>`);
// S4 whatsapp
const S4 = scene('#2f8f83', t4, t5, 540, 1500); dots(S4, 'rgba(255,255,255,.07)');
html(S4, `<div class="pop" style="top:150px;font-size:94px">AVISO CON <span style="color:#ffd34d">UN TOQUE</span></div>`);
const p4 = phone(S4, 220, 310, `<h2>Orden #125</h2><div class="c"><span class="et ok">Lista</span><div class="r" style="margin-top:14px"><span>Cliente</span><b>Carlos</b></div><div class="r"><span>Prenda</span><b>Pantalón</b></div></div><div class="bt" style="background:#1c1917;color:#fff;border-radius:14px;text-align:center;font:700 34px/96px Inter">Enviar por WhatsApp</div>`);
const s4w = html(S4, `<div class="wa" style="left:330px;top:1010px;width:680px;font-size:39px"><small>WHATSAPP</small>Hola Carlos, su orden #125 está <b>lista para recoger</b> en Su Sastrería.</div>`);
const hd = html(S4, `<svg style="position:absolute;left:0;top:0;overflow:visible" width="10" height="10"><g><path d="M-20,0 Q-20,-26 0,-26 Q20,-26 20,0 V90 L78,104 Q104,112 100,146 L86,240 H-30 L-84,140 Q-94,112 -62,108 L-20,136Z" fill="#e0a47c" stroke="${I}" stroke-width="9" stroke-linejoin="round"/></g></svg>`);
// S5 caja
const S5 = scene('#f6efe3', t5, t6, 200, 960); dots(S5, 'rgba(161,98,7,.09)');
html(S5, `<div style="position:absolute;left:0;right:0;top:130px;text-align:center;font:700 120px/1 PF;color:${I}">Caja <span style="color:#a16207">clara</span></div>`);
const p5 = phone(S5, 220, 310, `<h2>Caja del mes</h2>${[['Entró (abonos)', 2400000, '#1c1917'], ['Salió (gastos)', 900000, '#b91c1c'], ['Queda', 1500000, '#15803d']].map(([a, v, c], i) => `<div class="c m${i}"><div class="hi"></div><div class="r"><span>${a}</span></div><div data-v="${v}" style="font:700 60px PF;color:${c}"></div><div style="height:18px;border-radius:9px;background:#f5f5f4;margin-top:12px"><div class="br" data-w="${v / 24000}" style="height:18px;border-radius:9px;background:${c}"></div></div></div>`).join('')}<div style="text-align:center;font:500 25px Inter;color:#57534e">Datos de ejemplo</div>`);
// S6 equipo
const S6 = scene('#8a5a9a', t6, t7, 540, 1500); dots(S6, 'rgba(255,255,255,.08)');
html(S6, `<div class="pop" style="top:150px;font-size:132px">CADA QUIEN<br><span style="color:#ffd34d">CON SU PERMISO</span></div>`).style.fontSize = '112px';
const RL = [['Vendedor', 'Clientes y órdenes', 60, 470, '#e8692b'], ['Administrador', 'Caja, equipo y reportes', 250, 690, '#15110d'], ['Sastre', 'Medidas y órdenes', 650, 470, '#2f8f83']];
const rl = RL.map(([a, b, x, y, c]) => html(S6, `<div style="position:absolute;left:${x}px;top:${y}px;background:#fffaf2;border:9px solid ${I};border-radius:28px;padding:24px 30px;box-shadow:0 12px 0 rgba(0,0,0,.18)"><div style="font:900 60px/1 'Inter Display';letter-spacing:-2px;color:${c}">${a}</div><div style="font:700 32px Inter;color:#57534e;margin-top:10px">${b}</div></div>`));
const b6 = [addBust(S6.s, 'mar', 220, 1990, 1.0), addBust(S6.s, 'anc', 860, 1990, 1.0), addBust(S6.s, 'son', 540, 2005, 1.14)];
// S7 origen
const S7 = scene('#2f8f83', t7, t8, 540, 1500); dots(S7, 'rgba(255,255,255,.08)');
const s7 = svgel(S7, `<path d="M130,420 H950 V1060 H130Z" fill="#fffaf2" stroke="${I}" stroke-width="16"/><g>${Array.from({ length: 8 }, (_, i) => `<path d="M${100 + i * 110},420 h110 v110 a55,55 0 0 1 -110,0Z" fill="${i % 2 ? '#fffaf2' : '#e8692b'}" stroke="${I}" stroke-width="12"/>`).join('')}</g><rect x="150" y="250" width="780" height="180" rx="26" fill="${I}"/><text x="540" y="372" text-anchor="middle" font-family="PF" font-weight="700" font-size="88" fill="#fffaf2">Sastrería María C</text><rect x="200" y="660" width="330" height="320" fill="#7ec8c0" stroke="${I}" stroke-width="12"/><path d="M290,720 h150 l24,90 h-36 v150 h-126 v-150 h-36Z" fill="#345f8c" stroke="${I}" stroke-width="9"/><rect x="640" y="640" width="230" height="420" fill="#6a4a34" stroke="${I}" stroke-width="12"/><circle cx="840" cy="860" r="14" fill="#ffd34d"/>`);
const s7e = html(S7, `<div class="tagx" style="left:560px;top:520px;background:#d8342b;font-size:64px">ENVIGADO</div>`), b7 = trio(S7);
// S8 cuenta
const S8 = scene('#1c1917', t8, t9, 540, 960); dark(S8);
const s8 = html(S8, `<div style="position:absolute;left:70px;right:70px;top:270px;text-align:center"><div style="width:150px;height:150px;border-radius:36px;background:${G};margin:0 auto 44px;display:grid;place-items:center"><svg style="position:static" width="92" height="92" viewBox="0 0 24 24" fill="none" stroke="#1c1917" stroke-width="2"><circle cx="6" cy="6" r="3"/><circle cx="6" cy="18" r="3"/><path d="M20 4 8.1 15.9M14.5 14.5 20 20M8.1 8.1 12 12"/></svg></div><div style="font:700 96px/1.1 PF;color:#fff">El oficio a la medida, la administración también.</div></div>`);
const s8b = html(S8, `<div style="position:absolute;left:150px;right:150px;top:930px;background:#fff;border-radius:26px;text-align:center;font:800 64px/150px Inter;color:#1c1917">Crear cuenta</div>`);
const s8u = html(S8, `<div style="position:absolute;left:0;right:0;top:1160px;text-align:center;font:800 56px Inter;color:${G}">sastreria-saas.vercel.app</div>`);
const s8o = html(S8, `<div class="tagx" style="left:290px;top:1290px;background:#15803d;font-size:58px">Primera orden ✓</div>`);
// S9
const S9 = scene('#ffd34d', t9, 90, 860, 1700); svgel(S9, half('#f2a53a', 6, 34));
const c9 = html(S9, `<div class="card" style="top:250px;background:#15110d"><div style="font:800 46px/1.2 Inter;color:#fffaf2">¿Conoces a un sastre<br>que todavía use cuaderno?</div></div>`), d9 = html(S9, `<div class="pop" style="top:610px;font-size:170px">COMPARTE<br><span style="color:#ff8a4c">ESTE VIDEO</span></div>`), e9 = html(S9, `<div style="position:absolute;left:0;right:0;top:990px;text-align:center;font:900 50px 'Inter Display';color:#15110d">sastreria-saas.vercel.app</div>`), b9 = trio(S9);
const SC = [S1, S2, S3, S4, S5, S6, S7, S8, S9], up = (t, a) => (1 - eo(P(t, a, .4))) * 650;
const pesos = n => '$ ' + (Math.round(n / 1000) * 1000).toString().replace(/\B(?=(\d{3})+(?!\d))/g, '.');
window.render = function (t) {
  SC.forEach((s, i) => { const on = t >= s.t0 && t < s.t1 + .5; s.d.style.display = on ? 'block' : 'none'; s.d.style.zIndex = i + 1; const u = eo(P(t, s.t0, .45)); s.d.style.clipPath = i === 0 || u >= 1 ? 'none' : i === 2 || i === 7 ? `inset(${100 - 100 * u}% 0 0 0)` : i === 4 ? `polygon(0 0,${u * 150}% 0,${u * 150 - 50}% 100%,0 100%)` : `circle(${u * 2300}px at ${s.cx}px ${s.cy}px)`; });
  at(s1t, P(t, 0, .01), `scale(${lerp(.86, 1, pop(t, 0, .4))}) rotate(-2deg)`); A(nb, 'transform', `translate(540,960) rotate(${2.5 * Math.sin(t * 2.4)}) scale(${lerp(.8, 1.05, pop(t, .1, .45))})`); qa(nb, '.f').forEach((f, i) => A(f, 'transform', `translate(${10 * Math.sin(t * 3 + i * 2)},${16 * Math.cos(t * 2.6 + i)}) rotate(${4 * Math.sin(t * 3 + i)})`)); q(nb, '.q').style.opacity = P(t, at0('todavía'), .1);
  { const K = [at0('medidas') - .2, at0('fechas') - .2, at0('nadie') - .2]; pn.forEach((g, i) => { const z = pop(t, K[i], .35); A(g, 'transform', `translate(${540 + (1 - z) * (i % 2 ? 1100 : -1100)},${330 + i * 460}) rotate(${(i % 2 ? 1.5 : -1.5) + (t < K[i] + .7 ? Math.sin(t * 45) * 1.2 * (1 - P(t, K[i] + .2, .5)) : 0)})`); }); }
  { const z = pop(t, t3 + .1, .45); at(p3, 1, `translateY(${(1 - z) * 1000}px)`); const K = [at0('clientes') - .1, at0('medidas', 1) - .1, at0('órdenes') - .1]; K.forEach((k, i) => { const e = q(p3, '.k' + i), on = P(t, k, .12) * (i < 2 ? 1 - P(t, K[i + 1], .12) : 1); q(e, '.hi').style.opacity = on; e.style.opacity = Math.max(.25, P(t, k - .05, .15)); e.style.transform = `scale(${1 + .035 * on})`; }); }
  { const z = pop(t, t4 + .05, .4), k = at0('WhatsApp') - .25, pr = fade(t, k, k + .3, .1); at(p4, 1, `translateY(${(1 - z) * 1000}px)`); q(p4, '.bt').style.transform = `scale(${1 - .06 * pr})`; q(p4, '.bt').style.background = pr > .4 ? '#15803d' : '#1c1917'; const m = eo(P(t, t4 + .3, .6)); at(hd, 1 - P(t, k + .5, .2), `translate(${lerp(1150, 640, m)}px,${lerp(1500, 860, m) - 14 * pr}px)`); at(s4w, P(t, k + .3, .08), `scale(${pop(t, k + .3, .4)})`); }
  { const z = pop(t, t5 + .05, .4), K = [at0('caja') - .1, at0('gastos') - .15, at0('ganancia') - .15]; at(p5, 1, `translateY(${(1 - z) * 1000}px)`); K.forEach((k, i) => { const e = q(p5, '.m' + i), u = eo(P(t, k, .6)), on = P(t, k, .12) * (i < 2 ? 1 - P(t, K[i + 1], .12) : 1); q(e, '.hi').style.opacity = on; e.style.opacity = Math.max(.3, P(t, k, .12)); q(e, '[data-v]').textContent = pesos(q(e, '[data-v]').dataset.v * u); q(e, '.br').style.width = q(e, '.br').dataset.w * u + '%'; }); }
  { b6.forEach((g, i) => poseBust(g, t, { dy: up(t, t6 + .05 + i * .08) })); const k = at0('equipo') - .3; rl.forEach((e, i) => { const a = k + [0, .7, .35][i]; at(e, P(t, a, .1), `scale(${pop(t, a)}) rotate(${[-3, 0, 3][i]}deg)`); }); }
  { b7.forEach((g, i) => poseBust(g, t, { dy: up(t, t7 + .1 + i * .08), arm: i === 2 ? -50 + 14 * Math.sin(t * 9) : 0 })); A(s7, 'transform', `translate(540,1060) scale(1,${pop(t, t7 + .05, .45)}) translate(-540,-1060)`); const k = at0('Envigado') - .1; at(s7e, P(t, k, .1), `scale(${pop(t, k)}) rotate(-5deg)`); }
  { at(s8, P(t, t8 + .05, .2), `translateY(${(1 - eo(P(t, t8 + .05, .4))) * 80}px)`); const k = at0('cuenta') - .3; at(s8b, P(t, t8 + .3, .15), `scale(${pop(t, t8 + .3) * (1 - .07 * fade(t, k, k + .3, .1))})`); s8b.style.background = t > k + .15 ? G : '#fff'; at(s8u, P(t, t8 + .5, .2)); const o = at0('primera') - .1; at(s8o, P(t, o, .1), `scale(${pop(t, o)}) rotate(-3deg)`); }
  b9.forEach((g, i) => poseBust(g, t, { arm: i === 2 ? -50 + 14 * Math.sin(t * 9) : 0 })); at(d9, P(t, t9 + .1, .1), `scale(${lerp(1.6, 1, eo(P(t, t9 + .1, .25))) * (1 + .02 * Math.sin(t * 8))}) rotate(-3deg)`); at(c9, P(t, t9 + .7, .12), `scale(${lerp(.8, 1, pop(t, t9 + .7))})`); at(e9, P(t, t9 + .9, .2));
  caps(t); capEl.style.zIndex = 50;
};
"""
build('app-venta-2d',CSS,S,json.load(open(H+'/timings.json'))['duration']); print('ok')
