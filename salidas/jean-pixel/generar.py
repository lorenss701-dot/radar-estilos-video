"""Genera escena.html (corte por dentro en pixel art, 360x640 ampliado x3)."""
import base64, json, os, re
H=os.path.dirname(os.path.abspath(__file__)); R=os.path.dirname(os.path.dirname(H))
import sys; sys.path.insert(0,os.path.join(R,'tools')); import plano2d_base as P
bust=re.search(r"function bust\(kind\).*?\n}\n",P.JS,re.S).group(0)
font=base64.b64encode(open(f'{H}/pixel.woff2','rb').read()).decode()
words=json.load(open(f'{H}/timings.json'))['words']; js=open(f'{H}/escena.js').read()
open(f'{H}/escena.html','w').write(f"""<!DOCTYPE html><html><head><meta charset="utf-8"><style>
@font-face{{font-family:PX;src:url(data:font/woff2;base64,{font})}}
*{{margin:0}}body{{width:1080px;height:1920px;overflow:hidden;background:#000}}canvas{{width:1080px;height:1920px;image-rendering:pixelated;display:block}}
</style></head><body><canvas id="c" width="360" height="640"></canvas><script>
const WORDS={json.dumps(words,ensure_ascii=False)};
{bust}
{js}</script></body></html>
""")
