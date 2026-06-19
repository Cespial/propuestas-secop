---
name: pp-postmortem
description: "Cierra el ciclo tras conocer el resultado (adjudicación o no): analiza por qué ganamos o perdimos (puntaje obtenido vs competidores, precio, causales), captura lecciones aprendidas, y propone actualizaciones concretas al PLAYBOOK y al knowledge base del plugin para mejorar la próxima propuesta. Úsala después de cada resultado para alimentar el flywheel de aprendizaje."
---

# pp-postmortem — Aprendizaje post-resultado

Skill POST-resultado. Corre **después** del acto de adjudicación o informe final de evaluación.
Cierra el flywheel: compara lo que proyectamos contra lo que pasó, extrae lecciones, y propone
mejoras concretas al PLAYBOOK, al KB y a las skills. No reemplaza a `pp-cierre`: lo sigue.

Lee siempre primero `references/SPEC.md` (contrato de carpetas, fases y salidas).
Fuente doctrinal: `references/PLAYBOOK.md`. Estilo: `references/estilo.md`.

## Invocación — insumos mínimos

- **Resultado**: adjudicación a nuestro favor, a un tercero, declaratoria desierta, o rechazo.
- **Fuente del acto**: acto de adjudicación / informe de evaluación definitivo (ruta o URL).
  Si el usuario no la da, búscala en `01-pliego/` o pregunta UNA vez.
- **WORKSPACE**: la carpeta del proceso ya existente (resolver según `SPEC.md §1`).
- **Proponente**: la figura y la(s) empresa(s) con que nos presentamos —el proponente que
  recomendó `pp-proponente` (proponente único / consorcio / unión temporal del roster).

Si no hay resultado oficial aún, no inventes: detente y dilo. Este análisis exige el acto en firme.

## Qué LEE

- `<WORKSPACE>/00-estado/ESTADO.md` — cifras canónicas, fase, P0 que quedaron abiertos.
- Acto de adjudicación / informe final — ruta dada o `<WORKSPACE>/01-pliego/`.
- `<WORKSPACE>/02-investigacion/12_MODELO_PUNTAJE.md` — nuestra proyección: pWin, valor
  esperado del puntaje económico, punto marginal más barato, modalidad de evaluación.
- `<WORKSPACE>/02-investigacion/17_RED_TEAM.md` — causales que anticipamos y veredicto enviable.
- `<WORKSPACE>/00-estado/decisiones.md` — qué decidimos y por qué, para auditar la causa raíz.
- `$PLUGIN/references/PLAYBOOK.md` y `$PLUGIN/references/causales-rechazo.md` — para ubicar
  dónde encaja una lección nueva (regla, anti-patrón, causal recurrente).

## Qué ESCRIBE

- `<WORKSPACE>/02-investigacion/21_POSTMORTEM.md` — único entregable.
- Actualiza `<WORKSPACE>/00-estado/ESTADO.md`: fase = cerrada-postmortem, resultado, próximo paso.
- Append a `<WORKSPACE>/00-estado/decisiones.md`: una línea con resultado y fecha.

No modifica PLAYBOOK, KB ni skills directamente: solo **propone** los cambios para aprobación.

## Análisis — proyección vs realidad

Contrasta lo proyectado contra lo ocurrido. Una tabla por dimensión:

- **pWin**: ¿la probabilidad que estimamos era coherente con el desenlace? Distinguir mala
  estimación (error de proceso) de mala suerte (método de precio sorteado, desempate aleatorio).
- **Precio**: nuestro precio vs el adjudicado vs el punto marginal proyectado. ¿Dejamos puntaje
  en la mesa? ¿Quedamos por encima del óptimo? ¿El método sorteado nos favoreció o no?
- **Puntaje técnico**: obtenido vs esperado, factor por factor. ¿Qué criterio rindió menos?
- **Causales**: ¿hubo causal de rechazo que `pp-red-team` no vio? ¿Una que vimos y no cerramos?
- **Equipo y habilitantes**: ¿alguna observación de la entidad sobre perfiles, RUP o financiero?

Para cada brecha, clasifica la causa raíz: **error de proceso** (corregible, genera regla) vs
**azar** (no corregible, no genera regla) vs **dato externo** (cambió el pliego, adenda tardía).

## Lecciones aprendidas

Captura en tres cubetas, con evidencia trazable al acto (no opiniones sueltas):

- **Funcionó** — replicar. Qué movimiento concreto sumó puntaje o cerró una causal.
- **Falló** — corregir. Qué nos costó puntaje, una observación, o el proceso entero.
- **Sorprendió** — investigar. Comportamiento del cliente, del competidor o del método.

Toda lección debe ser accionable y específica. Cero generalidades de marketing.

## Cambios propuestos (para aprobación)

Propón mejoras concretas, cada una con destino exacto. No las apliques sola.

- **A `references/PLAYBOOK.md`**: nueva regla o anti-patrón redactado, con la sección destino
  (§3.3, §8 anti-patrones, etc.) y el texto sugerido literal.
- **Al KB**: capacidad, perfil o experiencia a registrar en la ficha de la empresa correspondiente
  del roster (`references/roster/<empresa>.md`) o en `references/perfiles-equipo.template.md`, o
  causal recurrente a sumar en `causales-rechazo.md`, o factor/método observado a sumar en
  `puntaje-formulas.md`. Indica el archivo y la línea a agregar.
- **A una skill**: ajuste de método (p. ej. `pp-puntaje` debe modelar tal caso, `pp-red-team`
  debe revisar tal causal). Indica la skill y el cambio.

Presenta los cambios como lista priorizada (P0/P1) y pregunta al usuario cuáles aprueba aplicar.

## Salida — `21_POSTMORTEM.md`

Estructura del documento:

1. **Resultado** — desenlace, fecha del acto, adjudicatario, puntaje propio y del ganador.
2. **Proyección vs real** — tablas por dimensión (pWin, precio, técnico, causales, equipo).
3. **Causa raíz** — por cada brecha: error de proceso / azar / dato externo.
4. **Lecciones** — funcionó / falló / sorprendió, cada una accionable.
5. **Cambios propuestos** — lista priorizada con destino exacto (PLAYBOOK / KB / skill).
6. **Memoria durable** — lecciones que trascienden este proceso, sugeridas para la memoria
   del proyecto (no escribir la memoria aquí: sugerir al usuario qué guardar).

## Reglas

- **Cero invención.** Todo número sale del acto oficial o de los dossiers; lo no confirmado va
  `[VERIFICAR]` con dueño y fecha.
- **No culpar personas.** El postmortem analiza proceso y decisiones, no individuos.
- **Distinguir señal de ruido.** Una derrota por método sorteado no es un fallo de proceso: no
  genera regla nueva. No sobreajustar el PLAYBOOK a un resultado aleatorio.
- **Solo propone.** Los cambios al PLAYBOOK/KB/skills se aprueban antes de aplicarse.
- **Estilo:** primera persona plural, frases cortas, verbo al inicio, bullets, sin emojis.
- Al cerrar, reporta al usuario el resultado en una línea y la lista de cambios propuestos.
