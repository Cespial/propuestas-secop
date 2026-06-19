---
description: "Veredicto rápido GO/NO-GO de elegibilidad para una convocatoria, sin construir la propuesta. Lectura forense del pliego + dictamen de la figura del proponente contra las capacidades del proponente seleccionado."
argument-hint: "<fuente del pliego: URL|PDF|carpeta> [convocante] [proceso/id]"
---

Invoca la skill `pp-elegibilidad` para responder "¿podemos presentarnos?" sin correr el pipeline completo.

Insumos del usuario: $ARGUMENTS

Si no se especifica desde qué empresa presentarse, invoca primero la skill `pp-proponente` para elegir el proponente del roster (`references/roster/<empresa>.md`) y la figura admisible (proponente único / consorcio / unión temporal). Reporta cuál proponente eligió antes de emitir el veredicto.

Produce el análisis estratégico, el dictamen de la figura del proponente, y un veredicto claro **GO / NO-GO / GO-CONDICIONADO** con la causal de rechazo concreta (si NO-GO) o las condiciones P0 (si GO-CONDICIONADO). Compara los habilitantes contra las capacidades del proponente que recomendó `pp-proponente`. No avances a otras fases salvo que el usuario lo pida.
