---
name: radar
description: Busca estilos nuevos de video/animación por código con tracción, filtra los viables en Claude Pro móvil y presenta 1 hallazgo aplicado a Sastrería y Montesol. Úsala al pedir "radar", "estilo nuevo" o desde la tarea programada.
---

# /radar

Modo normal: presentar 1 hallazgo. Modo automático (tarea programada): si no hay estilo realmente nuevo, **terminar sin mensaje**.

## Pasos
1. Leer `CLAUDE.md` y `registro.md` (estilos ya vistos, pendientes y perfil de gustos).
2. Lanzar **3 subagentes en paralelo** (si no hay Agent tool, hacer 3 búsquedas web seguidas), cada uno con WebSearch:
   - A: tendencias en TikTok/Reels/Shorts de animación hecha por código y motion graphics.
   - B: repos y skills de GitHub (Remotion, Claude Code skills, motion-skills) con estilos nuevos.
   - C: X, Reddit, YouTube: creadores mostrando estilos hechos con Claude/código.
   Cada uno devuelve máx. 5 candidatos con: nombre, descripción, URL de evidencia, señal de tracción (o "sin métricas") y viabilidad en Claude Pro (HTML/SVG/Canvas/Remotion; sin herramientas de pago).
3. Descartar candidatos que ya están en `registro.md` (cualquier estado) salvo evolución clara, y los no viables en Pro.
4. Puntuar por el perfil de gustos de `registro.md` y por encaje con los dos nichos. Elegir 1.
5. En "Cómo replicarlo" indicar **qué repos de `repos.md` se clonarían** para ese estilo (o proponer 1-2 repos nuevos, verificados con `git ls-remote`).
6. Presentar en el formato de `CLAUDE.md` (4 bloques, corto, móvil). Incluir idea 9:16 con **guion de locución de ~25 s** en una línea.
7. Registrar el estilo como `propuesto` en `registro.md`, commit y push.
8. Si no hay nada nuevo: en modo automático no escribir nada; en modo manual decir "Sin estilos nuevos hoy" y ofrecer una variación de un estilo guardado.

## Reglas
- Ser honesto sobre evidencia de viralidad.
- Nada de datos de residentes en las ideas.
