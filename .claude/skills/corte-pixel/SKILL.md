---
name: corte-pixel
description: Video 9:16 en pixel art con corte por dentro - la cámara entra hasta las capas del material, se daña paso a paso, se arregla y vuelve a la vista general. Uso "/corte-pixel <tema>".
---

# /corte-pixel <tema>

Estilo: lienzo de 360x640 ampliado x3 sin suavizado, paleta fija con tramado Bayer, contorno oscuro grueso, rótulos de 2 a 4 palabras en fuente pixel y zoom continuo de lo general a lo microscópico.

## Pasos
1. Guion en 5 tramos: gancho "Así se muere…", entrada de cámara, daño en 3 o 4 golpes, arreglo, salida y cierre.
2. Voz y `timings.json` con la skill `locucion`. Dejar silencios de 1 a 2,5 s en el daño para los efectos.
3. Copiar `salidas/jean-pixel/` (`voz.py`, `escena.js`, `generar.py`) y adaptar. `flush()` cuantiza y hace la disolución tramada; `corte()` dibuja las capas; `calle()` la vista general.
4. Reglas: todo es función pura de `t`; textos entre y=60 y y=505 del lienzo (los botones de Instagram tapan más abajo); no poner un rótulo que contradiga la voz.
5. `python3 generar.py` y render por tramos en paralelo con `T0` y `DURATION`; unir con ffmpeg y verificar con `ffprobe`.

## Historia de cliente (la versión que más gustó)
Copiar `salidas/chaqueta-pixel/`: el cliente cuenta en primera persona el problema, los intentos fallidos, la visita y el resultado; Alvaro cierra. Personaje dibujado, un corte por dentro para el daño y otro para el arreglo. Ayudas en `tools/pixel_escenas.js`. Terminar con "Historia recreada".

## Ideas por nicho (sin datos de residentes)
- Sastrería: botón que se afloja, cremallera que se desdienta, ruedo que se deshilacha.
- Montesol: bajante que se tapa con aceite de cocina, humedad que entra por una fisura.
