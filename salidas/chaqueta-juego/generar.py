"""Genera escena.html a partir de tools/juego_base.js, tools/juego_escenarios.js, escena.js y timings.json."""
import base64, json, os
H=os.path.dirname(os.path.abspath(__file__)); R=os.path.dirname(os.path.dirname(H)); T=json.load(open(f'{H}/timings.json'))
font=base64.b64encode(open(f'{R}/salidas/jean-pixel/pixel.woff2','rb').read()).decode()
open(f'{H}/escena.html','w').write(f"""<!DOCTYPE html><html><head><meta charset="utf-8"><style>
@font-face{{font-family:PX;src:url(data:font/woff2;base64,{font})}}
*{{margin:0}}body{{width:1080px;height:1920px;overflow:hidden;background:#000}}canvas{{width:1080px;height:1920px;image-rendering:pixelated;display:block}}
</style></head><body><canvas id="c" width="180" height="320"></canvas><script>
window.DURATION={T['duration']};const WORDS={json.dumps(T['words'],ensure_ascii=False)};
{open(f'{R}/tools/juego_base.js').read()}
{open(f'{R}/tools/juego_escenarios.js').read()}
{open(f'{H}/escena.js').read()}</script></body></html>
""")
