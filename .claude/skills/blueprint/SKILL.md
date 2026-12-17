---
name: blueprint
description: Video 9:16 estilo plano técnico (blueprint): líneas blancas sobre azul que se dibujan, cotas que aparecen y revelación final, con locución sincronizada. Uso "/blueprint <tema>".
---

# /blueprint <tema>

Estilo: fondo azul `#0b3a6e` con cuadrícula tenue, trazos blancos `#e8f1ff`, fuente monoespaciada, cotas con flechas, cierre con titular grande.

## Pasos
0. Correr la skill `referencias` con `/blueprint` para clonar y leer los repos de referencia (explainer-video-skills, animate; librosa si hay música).
1. Escribir el guion (skill `locucion`) con 4-6 escenas: gancho, dibujo del plano, 2-3 cotas/medidas, resultado, cierre.
2. Generar voz y `timings.json` (skill `locucion`).
3. Copiar `ejemplos/blueprint.html` a `salidas/<video>/escena.html` y adaptar: `LINES` (trazos SVG con `at` en segundos tomados de `timings.json`), `LABELS` (cotas) y `TITLE`.
4. Reglas de la escena: toda animación es función pura de `t` (`window.render(t)`), nada de `setTimeout`/CSS animations, para que el render sea determinista.
5. Renderizar con `tools/render.mjs` y verificar.

## Ideas por nicho (sin datos de residentes)
- Sastrería: patrón de pantalón, cota "−3 cm" del ruedo, revelación del antes/después real.
- Montesol: plano esquemático de zonas comunes con la ruta de aseo del día y su hora por zona.
