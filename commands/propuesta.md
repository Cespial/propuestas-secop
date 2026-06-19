---
description: "Inicia el pipeline ultra-exhaustivo para presentarse a una convocatoria pública en SECOP II. Selección del proponente, gate de elegibilidad, inteligencia, investigación profunda, valor agregado, equipo, matriz, producción, triangulación y cierre."
argument-hint: "<convocante> <proceso/id> <fuente del pliego: URL|PDF|carpeta> [empresa|auto] [deadline YYYY-MM-DD]"
---

Invoca la skill `pp-licitacion` para orquestar el pipeline completo de propuesta pública en SECOP II.

Insumos del usuario: $ARGUMENTS

Pasos:
1. Lee `references/SPEC.md` del plugin para el contrato de fases y carpetas.
2. Selecciona el proponente ANTES del gate: si el argumento de empresa es `auto` o se omite, ejecuta `pp-proponente` para recomendar desde qué empresa (o figura: proponente único / consorcio / unión temporal) presentarse, eligiendo del roster de fichas en `references/roster/*.md`. Si el usuario indicó una empresa, úsala como proponente.
3. Si falta la fuente del pliego o el deadline, pregunta UNA vez antes de avanzar.
4. Si el deadline es <48h, anúncialo primero y propón ruta crítica reducida.
5. Ejecuta las fases en orden contra el proponente seleccionado, deteniéndote en el gate si `pp-elegibilidad` da NO-GO.
