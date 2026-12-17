# Repos de referencia para videos más realistas

Fuente: video "10 repos de GitHub para videos de estudio" (referencia 2 de Lorens). En el video se alcanzan a leer 7 de los 10 nombres; los otros no se pudieron identificar y no se inventan.
Estado "verificado" = el repo existe y responde a `git ls-remote` desde la sesión (2026-12-17). No es una auditoría de seguridad.

| Repo | Para qué sirve | Viable en Pro móvil | Estilos que mejora | Estado |
|---|---|---|---|---|
| `mrdoob/three.js` | 3D en el navegador: producto, objetos girando, escenas | Sí (HTML + WebGL, render con Chromium) | 3D, isométrico, producto | verificado |
| `pmndrs/react-three-rapier` | Física real (caída, rebote, apilado) en Three | Sí, con proyecto React | física, "satisfying" | verificado |
| `pmndrs/react-postprocessing` | Efectos de cine: bloom, viñeta, grano | Sí, con Three/React | luz de cine, glow | verificado |
| `patch-gg/pixelfx` | ~244 efectos pixel art (fuego, clima, aurora) sin dependencias | Sí (JS puro) | /minecraft, pixel | verificado |
| `librosa/librosa` | Análisis de audio: beats y energía para animar al ritmo de la voz/música | Sí (Python, pip) | locución, ritmo | verificado |
| `GA-MO/isokit` | Escenas isométricas animadas en SVG | Sí | isométrico, explainer | verificado |
| `iart-ai/explainer-video-skills` | Guion, storyboard y render de explicativos | Sí | explainer, blueprint | verificado |
| `laulauraluo/explainer-decks` | Pixel-deck e isometric block-deck en un HTML | Sí | pixel, isométrico | verificado |
| `cth9191/animate` | Estilos: papel recortado, tinta, riso, pixel, isométrico | Sí | tinta, papel, línea | verificado |
| `ahujasid/blender-mcp` | Blender controlado por IA | **No**: Lorens decidió descartarlo (2026-12-17) | — | **DESCARTADO por decisión de Lorens. No clonar ni proponer.** |
| "Lemo Opuscar" (repo 4 del video) | Escenas: faro con olas, ruta isométrica, tinta, señal de radar | Por confirmar | explainer ilustrado | **NO identificado**: Lorens debe confirmar el nombre/URL |

## Receta "realista" (probada en salidas/cambio-bolsillos-v3)
- Escena de estudio sobre mesa (tapete de corte, madera, utilería), tela con volumen (malla sobre SDF) y texturas PBR procedurales.
- Luz: `RoomEnvironment` + luz principal con sombras suaves. Mapeo ACES.
- Post: `BokehPass` (desenfoque de fondo), `UnrealBloomPass`, grano + viñeta. Todo de `mrdoob/three.js/examples/jsm`, sin React.
- Tendencias aplicadas: vista explotada con etiquetas, tipografía editorial (Inter Display), subtítulos palabra a palabra.
- Costo: render ~28 min por 25 s (CPU, sin GPU).

## Cómo se usan (regla del radar)
Antes de producir un video con un estilo, la skill clona con `--depth 1` solo los repos que ese estilo necesita, **los lee como referencia** (ejemplos, patrones, README) y adapta el código a la escena. Ver skill `referencias`.

Mapa estilo → repos:
- `/blueprint`: `iart-ai/explainer-video-skills` + `cth9191/animate` (línea técnica) + `librosa/librosa` (ritmo si hay música).
- Productos y prendas "reales" (sastrería): `mrdoob/three.js` + `pmndrs/react-postprocessing`.
- Efectos pixel: `patch-gg/pixelfx`.
- Física/satisfying: `pmndrs/react-three-rapier`.
- Isométrico (zonas de Montesol): `GA-MO/isokit`, `laulauraluo/explainer-decks`.
