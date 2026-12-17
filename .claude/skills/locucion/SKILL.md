---
name: locucion
description: Genera la locución en español con ElevenLabs y saca los tiempos por palabra para sincronizar la animación. Úsala en todo video del repo antes de renderizar.
---

# Locución sincronizada

Los videos de este repo siempre llevan voz. Flujo:

1. **Guion**: 20-30 s, frases cortas, por escenas. Español neutro de Medellín. Sin datos de residentes.
2. **Voz**: usar `creative_list_voices` (ElevenLabs MCP) y elegir una voz clara en español; decir cuál se eligió. Si el usuario ya fijó una voz, está en `salidas/voz.txt`.
3. **Generar**: `creative_generate_speech` con **una sola toma** (generations_count 1). Gasta créditos del usuario en ElevenLabs: nunca repetir una generación para "reintentar". Esperar con `creative_get_flow_run_status` hasta que termine y descargar el audio a `salidas/<video>/voz.mp3`. Descargar con `fallback_download_url` (storage.googleapis.com) **copiada completa, sin quitar parámetros**: el host elevenlabsusercontent.com está bloqueado en la red de la sesión.
4. **Tiempos**: el resultado de `creative_get_flow_run_status` de la generación ya trae `words` con `start`/`end` por palabra: usarlo directamente (no hace falta transcribir ni gastar más). Solo si no vienen, transcribir el audio (`creative_transcribe_audio`, con marcas por palabra) y guardar `salidas/<video>/timings.json`:
   ```json
   { "duration": 24.2, "words": [{"w":"Bajar","s":0.30,"e":0.62}] }
   ```
   Si la transcripción no trae palabras con tiempo, usar `ffprobe` para la duración y repartir las escenas por la longitud de cada frase.
5. **Escena**: el HTML lee `timings.json` y anima cada elemento en el segundo de la palabra clave (`s`).
6. **Render**: `node tools/render.mjs salidas/<video>/escena.html salidas/<video>/voz.mp3 salidas/<video>/video.mp4`.
7. Verificar con `ffprobe` (1080x1920, duración ≈ audio).

Alternativa sin créditos: renderizar sin audio (`voz.mp3` omitido) con subtítulos y que el usuario grabe su voz.
