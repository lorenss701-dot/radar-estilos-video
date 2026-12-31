---
name: juego-retro
description: Video 9:16 como videojuego de 8 bits con píxel grande - niveles, barra de vida, vidas, GAME OVER, objeto secreto y personajes cuadrados. Uso "/juego-retro <tema>".
---

# /juego-retro <tema>

Estilo: lienzo real de 180x320 ampliado x6, solo rectángulos enteros, contorno automático de 1 píxel, marcador arriba, mosaico entre escenas y música de 8 bits original.

## Pasos
1. Guion en primera persona contado como partida: nivel 1 (cómo empezó), nivel 2 (el problema y 3 intentos fallidos), GAME OVER, menú de decisión, nivel 3 (la sastrería), objeto secreto (el arreglo), victoria y cierre.
2. Voces y tiempos con la skill `locucion`: cliente y cierre de Alvaro. `unir.py` las junta y agrega pausas.
3. Copiar `salidas/chaqueta-juego/` y adaptar `escena.js`. Bases: `tools/juego_base.js` (`sprite`, `txt`, `bar`, `panel`, `npc`, `face`, `caps`, `mosaic`) y `tools/juego_escenarios.js` (`town`, `room`, `shop`, `dialog`, `heart`, `coin`, `big`).
4. Reglas: todo es función pura de `t`; textos entre y=30 e y=265; título de 16 px a y=65 o menos para no tapar la cabeza; máximo 11 letras por título de 16 px y 13 en los diálogos.
5. `python3 audio.py voz.mp3`, `python3 generar.py`, render por tramos en paralelo y verificar con `ffprobe`.

Usar personajes y música propios, nunca de juegos reales.
