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
const at0 = (w, n = 0) => WORDS.filter(x => x.w.replace(/[.,:]/g, '') === w)[n].s, I = '#15110d';
const t2 = at0('Guardamos') - .15, t3 = at0('Cuando') - .15, t4 = at0('Don') - .15, t5 = at0('Su') - .13, tA = at0('avisa') - .1, t6 = at0('Así') - .15, t7 = at0('Tu') - .15, t8 = at0('Comparte') - .15;
const capY = t => t < t2 ? 1560 : t < t4 ? 1530 : t < t6 ? 1235 : t < t7 ? 1560 : 1130;
const at = (el, o, tr) => { el.style.opacity = o; if (tr !== undefined) el.style.transform = tr; };
const q = (g, s) => g.querySelector(s), qa = (g, s) => [...g.querySelectorAll(s)], A = (e, k, v) => e.setAttribute(k, v);
const half = (col, r0, r1) => `<g fill="${col}">${Array.from({ length: 27 * 15 }, (_, i) => { const r = Math.floor(i / 15), c = i % 15; return `<circle cx="${c * 76 + (r % 2 ? 38 : 0)}" cy="${r * 74}" r="${(r0 + (r1 - r0) * r / 26).toFixed(1)}"/>`; }).join('')}</g>`;
const bar = `<div class="bar"><i><svg style="position:absolute;inset:8px" width="30" height="30" viewBox="0 0 24 24" fill="none" stroke="#fff" stroke-width="2"><circle cx="6" cy="6" r="3"/><circle cx="6" cy="18" r="3"/><path d="M20 4 8.1 15.9M14.5 14.5 20 20M8.1 8.1 12 12"/></svg></i>Sastrería María C</div>`;
const phone = (sc, x, y, body, s = 1) => html(sc, `<div class="ph" style="left:${x}px;top:${y}px;transform-origin:50% 50%"><div class="in">${bar}${body}</div></div>`);
// S1 gancho
const S1 = scene('#e8692b', 0, t2); svgel(S1, half('#d2571d', 6, 32));
const s1a = html(S1, `<div class="pop" style="top:190px;font-size:158px">NO ERES<br><span style="color:#ffd34d">UN NÚMERO</span></div>`);
const tk = svgel(S1, `<g class="a"><path d="M-330,-210 H330 V-60 A60,60 0 0 0 330,60 V210 H-330 V60 A60,60 0 0 0 -330,-60Z" fill="#fffaf2" stroke="${I}" stroke-width="16" stroke-linejoin="round"/><text y="-110" text-anchor="middle" font-family="Inter" font-weight="800" font-size="40" letter-spacing="8" fill="#8d9299">TURNO</text><text y="120" text-anchor="middle" font-family="Inter Display" font-weight="900" font-size="230" letter-spacing="-8" fill="${I}">047</text></g><g class="b"><path d="M-330,-210 H330 V-60 A60,60 0 0 0 330,60 V210 H-330 V60 A60,60 0 0 0 -330,-60Z" fill="#ffd34d" stroke="${I}" stroke-width="16" stroke-linejoin="round"/><text y="-90" text-anchor="middle" font-family="Inter" font-weight="800" font-size="46" letter-spacing="2" fill="#6a4a34">Te conocemos,</text><text y="90" text-anchor="middle" font-family="Inter Display" font-weight="900" font-size="160" letter-spacing="-6" fill="${I}">Carlos</text></g><path class="x" d="M-300,170 L300,-170" stroke="#d8342b" stroke-width="34" stroke-linecap="round" stroke-dasharray="700"/>`);
// S2 ficha del cliente
const S2 = scene('#2f8f83', t2, t3, 540, 960); dots(S2, 'rgba(255,255,255,.07)');
html(S2, `<div class="pop" style="top:120px;font-size:92px;letter-spacing:-3px">TODO EN <span style="color:#ffd34d">NUESTRA APP</span></div>`);
const p2 = phone(S2, 220, 300, `<h2>Carlos</h2><div class="c m"><div class="hi"></div><h3>Medidas · Pantalón</h3>${[['Cintura', 84], ['Cadera', 100], ['Largo', 102], ['Bota', 19]].map(([a, b]) => `<div class="r"><span>${a}</span><b data-v="${b}"></b></div>`).join('')}</div><div class="c p"><div class="hi"></div><h3>Preferencias</h3><div class="r"><span>Notas</span><b>Le gusta el paño</b></div><div class="r"><span>Ajuste</span><b>Cómodo</b></div></div><div class="c o"><div class="hi"></div><h3>Órdenes</h3><div class="r"><b>#118 · Entregada</b><span>Ruedo</span></div></div>`);
const s2t = [['TUS MEDIDAS', 610, 440, '#e8692b', -4], ['TU TELA', 720, 850, '#8a5a9a', 4], ['TU HISTORIAL', 620, 1070, '#15110d', -3]].map(([a, x, y, c, r]) => { const e = html(S2, `<div class="tagx" style="left:${x}px;top:${y}px;background:${c};font-size:46px">${a}</div>`); e.dataset.r = r; return e; });
// S3 fecha
const S3 = scene('#ffd34d', t3, t4); svgel(S3, half('#f2a53a', 6, 32));
const s3h = html(S3, `<div class="pop" style="top:120px;font-size:104px;letter-spacing:-4px">TE DAMOS <span style="color:#ff8a4c">FECHA</span></div>`);
const p3 = phone(S3, 220, 300, `<h2>Orden #124</h2><div class="c"><div class="r"><span>Prenda</span><b>Pantalón</b></div><div class="r"><span>Trabajo</span><b>Subir ruedo</b></div></div><div class="c e"><div class="hi"></div><h3>Entrega</h3><div style="font:700 62px PF;color:#a16207">Jueves</div></div><div class="c">${['Recibida', 'En confección', 'En prueba', 'Lista'].map(x => `<div class="st"><u>✓</u><span>${x}</span></div>`).join('')}</div>`);
const s3s = html(S3, `<div style="position:absolute;left:250px;top:940px;width:580px;text-align:center;border:16px solid #15803d;border-radius:34px;color:#15803d;background:rgba(255,250,242,.94);font:900 104px/1.35 'Inter Display';letter-spacing:-3px">CUMPLIDA</div>`);
// S4 don Ancízar
const S4 = scene('#143a6b', t4, t5);
svgel(S4, `<g stroke="#fff">${Array.from({ length: 28 }, (_, i) => `<path d="M${i * 40},0 V1920" opacity="${i % 5 ? .07 : .18}" stroke-width="2"/>`).join('')}${Array.from({ length: 49 }, (_, i) => `<path d="M0,${i * 40} H1080" opacity="${i % 5 ? .07 : .18}" stroke-width="2"/>`).join('')}</g>`);
html(S4, `<div class="chip" style="top:130px;background:#0d2a50;box-shadow:none;border:4px solid #8fc3ff"><small style="color:#ffd34d">EL SASTRE</small><b style="color:#fff">Don Ancízar</b></div>`);
const s4g = svgel(S4, `<path class="pat" d="M330,400 H700 L740,1090 H560 L515,640 L470,1090 H290Z" fill="rgba(255,255,255,.07)" stroke="#fff" stroke-width="7" stroke-dasharray="2900" stroke-linejoin="round"/><g class="mm" stroke="#ffd34d" stroke-width="8" fill="none" stroke-linecap="round"><path d="M330,365 H700 M356,343 L330,365 L356,387 M674,343 L700,365 L674,387"/></g><path class="cut" d="M262,380 V1110 H575 L515,700 L455,1110 M262,380 H768 V1110 H575" stroke="#ff8a4c" stroke-width="9" stroke-dasharray="26 18" fill="none"/>`);
const s4c = ['Mide', 'Traza', 'Corta'].map((x, i) => html(S4, `<div class="tagx" style="left:800px;top:${470 + i * 170}px;background:${['#ffd34d', '#fffaf2', '#ff8a4c'][i]};color:#15110d;font-size:62px">${x}</div>`));
const b4 = addBust(S4.s, 'anc', 540, 2020, 1.12);
// S5 Santiago
const S5 = scene('#f3dcea', t5, t6, 540, 1500); dots(S5, 'rgba(138,90,154,.1)');
const p5 = phone(S5, 60, 60, `<h2>Agenda</h2><div class="c"><h3>Martes · horas libres</h3><div class="sl">${['9:00 a. m.', '9:30 a. m.', '10:30 a. m.', '11:00 a. m.', '2:00 p. m.', '3:30 p. m.'].map((h, i) => `<div class="h${i}">${h}</div>`).join('')}</div></div><div class="c cf"><span class="et ok">Confirmada</span><div class="r" style="margin-top:12px"><b>Carlos · Medidas</b><span>10:30</span></div></div>`);
const s5w = html(S5, `<div class="wa" style="left:400px;top:620px"><small>WHATSAPP</small>Hola Carlos, su orden #124 está <b>lista para recoger</b> en Sastrería María C.</div>`);
const s5c = html(S5, `<div class="chip" style="left:auto;right:50px;top:150px"><small>SU HIJO</small><b>Santiago</b></div>`);
const b5 = addBust(S5.s, 'son', 560, 2060, 1.08);
// S6
const S6 = scene('#e8692b', t6, t7, 860, 960); svgel(S6, half('#d2571d', 6, 32));
const s6t = html(S6, `<div class="pop" style="top:210px;font-size:138px">SIN PERDER<br><span style="color:#ffd34d">TIEMPO</span></div>`);
const s6c = ['Medidas guardadas', 'Fecha clara', 'Aviso por WhatsApp'].map((x, i) => html(S6, `<div class="ck" style="top:${640 + i * 240}px"><i>✓</i>${x}</div>`));
// S7
const S7 = scene('#2f8f83', t7, t8, 540, 1500); dots(S7, 'rgba(255,255,255,.08)');
const c7 = html(S7, `<div class="card" style="top:280px"><div style="font:800 34px Inter;letter-spacing:6px;color:#e8692b">SASTRERÍA</div><div style="font:900 170px/1 'Inter Display';letter-spacing:-6px;color:#15110d;margin-top:22px">MARÍA C</div><div class="ta" style="display:inline-block;font:900 52px 'Inter Display';color:#fff;background:#15110d;border-radius:20px;padding:14px 34px;margin-top:34px">Ahora con app propia</div><div style="font:700 44px PF;color:#a16207;margin-top:28px">Tu ropa, siempre a tu medida</div></div>`);
const trio = sc => [addBust(sc.s, 'mar', 220, 1990, 1.0), addBust(sc.s, 'son', 860, 1990, 1.0), addBust(sc.s, 'anc', 540, 2005, 1.14)], b7 = trio(S7);
// S8
const S8 = scene('#ffd34d', t8, 60, 860, 1700); svgel(S8, half('#f2a53a', 6, 34));
const c8 = html(S8, `<div class="card" style="top:250px;background:#15110d"><div style="font:800 46px/1.2 Inter;color:#fffaf2">¿Alguien necesita<br>su ropa a tiempo?</div></div>`);
const d8 = html(S8, `<div class="pop" style="top:610px;font-size:170px">COMPARTE<br><span style="color:#ff8a4c">ESTE VIDEO</span></div>`);
const e8 = html(S8, `<div style="position:absolute;left:0;right:0;top:990px;text-align:center;font:900 46px 'Inter Display';color:#15110d">Sastrería María C · @sastreenvigado</div>`), b8 = trio(S8);
const SC = [S1, S2, S3, S4, S5, S6, S7, S8], up = (t, a) => (1 - eo(P(t, a, .4))) * 650;
window.render = function (t) {
  SC.forEach((s, i) => { const on = t >= s.t0 && t < s.t1 + .5; s.d.style.display = on ? 'block' : 'none'; s.d.style.zIndex = i + 1; const u = eo(P(t, s.t0, .45)); s.d.style.clipPath = i === 0 || u >= 1 ? 'none' : i === 3 ? `inset(0 0 ${100 - 100 * u}% 0)` : i === 2 ? `polygon(0 0,${u * 150}% 0,${u * 150 - 50}% 100%,0 100%)` : `circle(${u * 2300}px at ${s.cx}px ${s.cy}px)`; });
  const f = eo(P(t, 2.3, .45)), k = Math.cos(f * Math.PI); at(s1a, 1, `scale(${lerp(.86, 1, pop(t, 0, .4))}) rotate(-2deg)`); A(tk, 'transform', `translate(540,960) rotate(${3 * Math.sin(t * 3)}) scale(${Math.max(.03, Math.abs(k)) * 1.2},1.2)`); q(tk, '.a').style.display = k > 0 ? '' : 'none'; q(tk, '.b').style.display = k > 0 ? 'none' : ''; const xx = P(t, 1.7, .3); A(q(tk, '.x'), 'stroke-dashoffset', 700 * (1 - xx)); q(tk, '.x').style.opacity = xx > 0 && k > 0 ? 1 : 0;
  { const T = [at0('medidas') - .15, at0('tela') - .1, at0('último') - .1], z = pop(t, t2 + .1, .45); at(p2, 1, `translateY(${(1 - z) * 900}px) rotate(${lerp(6, 0, z)}deg)`); qa(p2, '[data-v]').forEach((e, i) => e.textContent = Math.round(e.dataset.v * eo(P(t, T[0] - .35 + i * .1, .5))) + ' cm');
    ['.m', '.p', '.o'].forEach((c, i) => { const e = q(p2, c), on = P(t, T[i], .15) * (i < 2 ? 1 - P(t, T[i + 1], .15) : 1); q(e, '.hi').style.opacity = on; e.style.transform = `scale(${1 + .035 * on})`; e.style.opacity = i ? Math.max(.25, P(t, T[i] - .1, .2)) : 1; }); s2t.forEach((e, i) => at(e, P(t, T[i], .1), `scale(${pop(t, T[i])}) rotate(${e.dataset.r}deg)`)); }
  { const z = pop(t, t3 + .1, .45); at(p3, 1, `translateY(${(1 - z) * 900}px)`); const a = at0('fecha'); q(p3, '.e .hi').style.opacity = P(t, a, .12); q(p3, '.e').style.transform = `scale(${1 + .06 * fade(t, a, a + .7, .2)})`; at(s3h, P(t, at0('damos'), .1), `scale(${pop(t, at0('damos'))}) rotate(-2deg)`);
    qa(p3, '.st').forEach((e, i) => { const b = P(t, a + .15 + i * .32, .15); const u = q(e, 'u'); u.style.background = b > .5 ? '#15803d' : 'transparent'; u.style.borderColor = b > .5 ? '#15803d' : '#d6d3d1'; u.style.color = b > .5 ? '#fff' : 'transparent'; e.style.color = b > .5 ? '#1c1917' : '#a8a29e'; }); const c = at0('cumple') - .05; at(s3s, P(t, c, .08), `rotate(-9deg) scale(${lerp(2.2, 1, eo(P(t, c, .22)))})`); }
  { const T = [at0('mide'), at0('traza'), at0('corta')]; q(s4g, '.mm').style.clipPath = 'none'; q(s4g, '.mm').style.opacity = P(t, T[0] - .05, .15); A(q(s4g, '.pat'), 'stroke-dashoffset', 2900 * (1 - lerp(.25 * P(t, t4 + .2, .5), 1, P(t, T[1] - .1, .6)))); q(s4g, '.cut').style.opacity = P(t, T[2] - .05, .1); A(q(s4g, '.cut'), 'stroke-dashoffset', -t * 120); s4c.forEach((e, i) => at(e, P(t, T[i] - .05, .1), `scale(${pop(t, T[i] - .05)}) rotate(${i % 2 ? 3 : -3}deg)`)); poseBust(b4, t, { dy: up(t, t4 + .1), arm: -60 + 10 * Math.sin(t * 9) }); }
  { const z = pop(t, t5 + .05, .4), w = P(t, tA, .3); at(p5, 1, `translate(${(1 - z) * -800}px,0) scale(.86)`); const h = at0('agenda') + .1, on = t > h; const e = q(p5, '.h2'); e.style.background = on ? '#1c1917' : '#fff'; e.style.color = on ? '#fff' : '#1c1917'; e.style.transform = `scale(${1 + .12 * fade(t, h, h + .4, .12)})`; at(q(p5, '.cf'), P(t, h + .3, .12), `scale(${pop(t, h + .3)})`); at(s5w, P(t, tA, .08), `scale(${pop(t, tA, .4)}) rotate(${2 * Math.sin(Math.max(0, .6 - (t - tA)) * 40) * (t < tA + .6 ? 1 : 0)}deg)`); at(s5c, P(t, t5 + .2, .1), `scale(${pop(t, t5 + .2)})`); poseBust(b5, t, { dy: up(t, t5 + .1), arm: t > tA ? -95 + 9 * Math.sin(t * 9) : -20 }); }
  { at(s6t, 1, `scale(${pop(t, t6 + .05, .4)}) rotate(-2deg)`); s6c.forEach((e, i) => at(e, P(t, t6 + .35 + i * .35, .1), `translateX(${(1 - pop(t, t6 + .35 + i * .35, .4)) * 500}px)`)); }
  b7.forEach((g, i) => poseBust(g, t, { dy: up(t, t7 + .1 + i * .08), arm: i === 2 ? -50 + 14 * Math.sin(t * 9) : 0 })); at(c7, P(t, t7 + .1, .12), `scale(${lerp(.85, 1, pop(t, t7 + .1))})`); at(q(c7, '.ta'), P(t, t7 + .6, .1), `scale(${pop(t, t7 + .6)})`);
  b8.forEach((g, i) => poseBust(g, t, { arm: i === 2 ? -50 + 14 * Math.sin(t * 9) : 0 })); at(d8, P(t, t8 + .1, .1), `scale(${lerp(1.6, 1, eo(P(t, t8 + .1, .25))) * (1 + .02 * Math.sin(t * 8))}) rotate(-3deg)`); at(c8, P(t, at0('alguien') - .1, .12), `scale(${lerp(.8, 1, pop(t, at0('alguien') - .1))})`); at(e8, P(t, t8 + .7, .2));
  caps(t); capEl.style.zIndex = 50;
};
"""
build('app-2d',CSS,S,json.load(open(H+'/timings.json'))['duration']); print('ok')
