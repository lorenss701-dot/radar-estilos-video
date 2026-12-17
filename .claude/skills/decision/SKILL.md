---
name: decision
description: Registra la decisión de Lorens sobre un estilo (guardar, variación o descartar) en registro.md y ajusta el perfil de gustos. Uso "/decision <estilo> guardar|variacion|descartar".
---

# /decision

Argumentos: `<estilo> guardar|variacion|descartar [motivo]`.

1. Leer `registro.md`.
2. Actualizar la fila del estilo:
   - guardar → estado `guardado` (+2 a cada etiqueta); crear `.claude/skills/<estilo>/SKILL.md` si no existe, copiando la estructura de `blueprint`.
   - variacion → estado sin cambio, +1 a etiquetas, anotar la variación; presentar una variación concreta (otro ritmo, paleta o formato) con idea para cada nicho.
   - descartar → estado `descartado` (−2 a etiquetas), guardar el motivo. No volver a proponerlo.
3. Cuando se produzca un video con un estilo, sumar 1 a "Usos".
4. Recalcular y reescribir la sección "Perfil de gustos" con el top de etiquetas.
5. Commit y push. Responder en una línea qué cambió.
