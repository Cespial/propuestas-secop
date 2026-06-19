---
name: pp-elegibilidad
description: "Gate de elegibilidad para una convocatoria pública. Hace lectura forense del pliego (requisitos habilitantes jurídicos, financieros, técnicos, organizacionales; causales de rechazo subsanables vs no subsanables; equipo mínimo; UNSPSC; criterios de evaluación con peso) y dictamen de la figura del proponente admisible (proponente único vs consorcio vs unión temporal). Compara los habilitantes contra las capacidades reales del proponente seleccionado (roster de empresas), evalúa el Bid/No-Bid ESTRATÉGICO (fit, pWin preliminar, costo/esfuerzo vs valor, pliego sastre) y emite veredicto GO / NO-GO / GO-CONDICIONADO con nivel de confianza. Distingue elegibilidad de CUMPLIMIENTO (\\\\\\\"¿podemos legalmente?\\\\\\\") de conveniencia ESTRATÉGICA (\\\\\\\"¿deberíamos?\\\\\\\"). Úsala como PRIMER paso para responder \\\\\\\"¿podemos y nos conviene presentarnos?\\\\\\\"."
---

# pp-elegibilidad — Gate de elegibilidad

Paso 1 del pipeline (F1 Descubrimiento). Filtro duro. Si el veredicto es **NO-GO**,
el pipeline se detiene aquí. Ninguna fase posterior corre sin GO o GO-CONDICIONADO.
Lee siempre primero `references/SPEC.md` (contrato de carpetas y salidas) y `references/PLAYBOOK.md` §3.

**Corre DESPUÉS de `pp-proponente`.** La elección de DESDE QUÉ empresa (o figura:
proponente único · consorcio · unión temporal) presentarse la decide `pp-proponente`,
leyendo el roster de fichas en `references/roster/*.md`. Este gate NO re-decide la figura:
parte del proponente que recomendó `pp-proponente` y solo VALIDA su cumplimiento contra el
pliego. El antiguo "dictamen de la figura del proponente contra el consorcio" ya lo resolvió
`pp-proponente`; aquí se confirma esa figura contra los habilitantes literales y, si el pliego
la contradice, se devuelve el caso a `pp-proponente` para reconsiderar empresa/figura.

Este gate resuelve DOS preguntas distintas, nunca las confundas:

- **CUMPLIMIENTO** — ¿podemos legalmente? (habilitantes, figura jurídica, causales no salvables).
- **ESTRATÉGICO** — ¿deberíamos? (fit, pWin preliminar, costo/esfuerzo vs valor del contrato, pliego sastre).

El veredicto final integra ambas y lleva **nivel de confianza** (alta / media / baja).

## Insumos que LEE

- `00-estado/ESTADO.md` — fase, deadline absoluto, presupuesto, cifras canónicas (al empezar), y el proponente+figura que recomendó `pp-proponente`.
- `01-pliego/` — pliego oficial, anexo técnico, adendas, formatos, minuta. El pliego completo, no la ficha.
- `$PLUGIN/references/roster/<empresa>.md` — ficha de capacidades de la empresa del proponente elegido: datos legales, RUP, UNSPSC, EEFF, experiencia. Si el proponente es plural, una ficha por cada empresa del roster. La plantilla es `$PLUGIN/references/ficha-empresa.template.md`.
- `$PLUGIN/references/perfiles-equipo.template.md` — inventario de perfiles y CVs disponibles del proponente.
- `$PLUGIN/references/causales-rechazo.md` — causales recurrentes, regla subsanable vs no subsanable, checklist.
- `$PLUGIN/references/PLAYBOOK.md` — §3.1 lectura forense, §3.3 dictamen jurídico, §7 estilo, §8 anti-patrones.

## Salidas que ESCRIBE

- `02-investigacion/00_ANALISIS_ESTRATEGICO.md` — análisis forense del pliego (estructura PLAYBOOK §3.1) + checklist de causales + Bid/No-Bid estratégico.
- `02-investigacion/05_DICTAMEN_JURIDICO_PROPONENTE.md` — validación de la figura ya elegida por `pp-proponente` contra el pliego (PLAYBOOK §3.3).
- `00-estado/ESTADO.md` — actualiza veredicto, nivel de confianza, P0 abiertos, próximo paso.
- `00-estado/decisiones.md` — registra el veredicto con fecha, confianza y razón (append-only).

## Subagentes que INVOCA

- `investigador-forense` (agentType) — extrae habilitantes literales y causales de rechazo del pliego.
- `dictaminador-juridico` (agentType) — valida la figura del proponente elegido contra el marco normativo.

Lanza ambos en paralelo (un solo bloque de llamadas). Cada prompt es autocontenido: rol,
rutas absolutas del pliego y del KB, datos críticos explícitos, formato de salida exacto.

---

## Paso 1 — Lectura forense del pliego (PLAYBOOK §3.1)

Instruye a `investigador-forense` a leer **el pliego completo** y subrayar literal:

- "cada integrante deberá …" → requisito que aplica a TODAS las partes del proponente plural.
- "será causal de rechazo …" → lista de inadmisibilidades. Cada una es un riesgo P0.
- "el proponente debe acreditar …" → habilitante. Anotar familia (jurídico/financiero/técnico/organizacional).
- Cláusula que define la **figura jurídica admisible** (proponente único · consorcio · UT · sociedad futura).
- Códigos **UNSPSC** exigidos (al menos N entre {…}) y su correspondencia con el RUP del proponente.
- **Equipo mínimo**: por rol, pregrado, posgrado, años de experiencia, certificaciones.
- **Criterios de evaluación con peso** (factor · puntaje · evidencia).
- **Plazo de ejecución del contrato** (no confundir con plazo del proceso — anti-patrón PLAYBOOK §8).
- Indicadores financieros exigidos (liquidez, endeudamiento, capital de trabajo, patrimonio).

Produce `02-investigacion/00_ANALISIS_ESTRATEGICO.md` con las secciones del PLAYBOOK §3.1:

- Resumen ejecutivo (15 líneas).
- Identidad y datos del proceso (entidad convocante, id del proceso, modalidad, presupuesto, plazos absolutos).
- Comprensión del objeto — **qué SÍ es / qué NO es**.
- Diferencias críticas vs procesos previos de la misma entidad (ej. dos procesos de la misma entidad con números de proceso distintos).
- Requisitos habilitantes por familia (jurídicos · financieros · técnicos · organizacionales).
- Estructura esperada del documento técnico.
- Criterios de evaluación con peso.
- Cronograma del proceso (fechas absolutas `YYYY-MM-DD`).
- Riesgos identificados con mitigación.
- Tesis estratégica recomendada.

Toda cifra con fuente trazable (página o cláusula del pliego). Dato no confirmado → `[VERIFICAR]` con dueño y fecha.

### Paso 1b — Lente de causales de rechazo de primer nivel

Lee `references/causales-rechazo.md`. Extrae del pliego (y sus Documentos Tipo de Colombia
Compra Eficiente) la lista **literal** de causales de rechazo e inadmisibilidad como un
**checklist explícito**, no como prosa. Confirma las causales EXACTAS contra el pliego — las
recurrentes del KB son guía, no sustituto. Para cada causal clasifícala con la regla del KB §1:

- **Subsanable** — no asigna puntaje, no mejora la oferta, llenable con documento que ya existía a la fecha de cierre. Riesgo gestionable.
- **NO subsanable** — asigna puntaje, mejora la oferta, o es el precio. No se corrige tras el cierre. **Cada causal no salvable es un riesgo P0.**

Añade al `00_ANALISIS_ESTRATEGICO.md` una tabla:
`# · causal (cita literal + cláusula) · subsanable/NO subsanable · cómo nos afecta · acción/owner · P0?`.

Las causales NO subsanables que hoy no podemos garantizar son bloqueantes y entran al veredicto
como `[X]`. Esta lente alimenta también a `pp-red-team` (paso 9b) — consistencia obligatoria.

## Paso 2 — Validación jurídica de la figura del proponente elegido (PLAYBOOK §3.3)

`pp-proponente` ya eligió empresa(s) y figura. Este paso NO re-decide: VALIDA que la figura
recomendada sobrevive a la lectura literal del pliego. Si la validación falla, devuelve el caso
a `pp-proponente` con la causa concreta. Instruye a `dictaminador-juridico` con el árbol de control:

```
¿El pliego exige "cada integrante" con cualidad X (RUP, UNSPSC, acreditación, financiero)?
├── NO  → la figura plural recomendada es viable: distribuir requisitos entre partes. Confirmar % participación.
└── SÍ  → ¿alguna empresa del proponente elegido NO tiene X?
         ├── NO (todas la tienen) → figura plural recomendada confirmada.
         └── SÍ → la figura plural es INVIABLE para ese habilitante.
                  → Devolver a pp-proponente: revisar a proponente único (la empresa que SÍ cumple) + subcontrato del resto.
                  → Validar que el pliego no prohíba subcontratar el componente.
```

Analiza las cuatro rutas con marco normativo para confirmar/desafiar la recomendación:

- **Proponente único** — una sola empresa cumple todos los habilitantes; el resto vía subcontrato.
- **Consorcio** — responsabilidad solidaria; suma de capacidades; evaluación según reglas del pliego.
- **Unión temporal** — responsabilidad por aporte; sanciones individualizadas.
- **Sociedad futura / promesa** — solo si el pliego lo admite.

Marco: **Ley 80/1993** art. 7 (formas asociativas), **Ley 1150/2007**, **Decreto 1082/2015**
(reglas de habilitación y subcontratación). Citar artículos concretos (estilo PLAYBOOK §7.6).

Produce `02-investigacion/05_DICTAMEN_JURIDICO_PROPONENTE.md` con:

- Cláusula del pliego que define la figura admisible (cita literal).
- Validación de la figura recomendada por `pp-proponente` contra los habilitantes reales del proponente (tomados del roster).
- Confirmación de figura + porcentaje de participación sugerido, o señal de devolución a `pp-proponente`.
- **Plan B activable** si la ruta primaria se cae (ej. una empresa del roster no compromete, RUP sin UNSPSC).
- Borrador de cláusulas clave del acuerdo (consorcial, de unión temporal o de subcontrato).

## Paso 3 — Comparación habilitantes vs capacidades reales (CUMPLIMIENTO)

Cruza cada habilitante extraído contra el KB del proponente elegido. Tabla mínima por habilitante:
`requisito · exigencia del pliego · estado del proponente · brecha · prioridad P0/P1`.

- RUP, UNSPSC, EEFF, experiencia → `references/roster/<empresa>.md` (ficha por empresa del proponente elegido).
- Equipo mínimo → `references/perfiles-equipo.template.md` (rol por rol contra el perfil exigido).
- Marca cada habilitante `[OK]` (cumple) · `[~]` (parcial, cerrable) · `[X]` (no cumple, bloqueante).

Esto responde la pregunta de CUMPLIMIENTO: ¿podemos legalmente presentarnos sin que nos rechacen?

## Paso 4 — Bid/No-Bid ESTRATÉGICO (conveniencia)

Cumplir no es lo mismo que convenir. Aunque el cumplimiento dé verde, evalúa si **vale la pena
competir**. Añade al `00_ANALISIS_ESTRATEGICO.md` una sección "Bid/No-Bid estratégico":

- **Fit estratégico** — ¿el objeto cae en el core del proponente seleccionado? ¿suma
  referencia/portafolio? ¿abre puerta a una entidad que queremos? Alto / medio / bajo.
- **pWin preliminar (cualitativo)** — probabilidad de ganar dada la modalidad, el peso del precio
  vs técnico, nuestra experiencia comparable y los competidores probables. Alta / media / baja, con
  razón. (El modelo cuantitativo de pWin lo hace `pp-puntaje` en F2; aquí es solo un primer corte.)
- **Costo/esfuerzo de competir vs valor del contrato** — horas de propuesta, garantías (incluida la
  garantía de seriedad de la oferta), pólizas, costo de aliados, riesgo de ejecución. Compáralo
  contra el valor del contrato y el margen esperado. Si el esfuerzo no se justifica por el valor o la
  probabilidad, es señal de No-Bid.
- **Pliego sastre** — busca indicios de requisitos **sospechosamente hechos a la medida** de un
  competidor: experiencia ultra-específica que pocos tienen, certificaciones de nicho, plazos o
  presupuestos que solo encajan en un incumbente, redacción que calca un proyecto previo. Reporta el
  indicio y la cláusula. **No nombres al competidor.** Un pliego sastre fuerte baja
  el pWin y puede inclinar a No-Bid aunque cumplamos.

Cierra la sección con una recomendación estratégica explícita: **BID / NO-BID / BID-CONDICIONADO**,
separada del cumplimiento. Esto responde: ¿deberíamos?

## Paso 5 — VEREDICTO (cumplimiento × conveniencia + confianza)

Integra CUMPLIMIENTO (paso 3) y conveniencia ESTRATÉGICA (paso 4). Emite uno de tres,
sin ambigüedad, y SIEMPRE con **nivel de confianza** (alta / media / baja):

- **GO** — todos los habilitantes `[OK]` o cerrables sin riesgo, figura jurídica clara y confirmada
  contra `pp-proponente`, y el Bid/No-Bid estratégico es favorable. Sin causales no subsanables abiertas.
- **GO-CONDICIONADO** — viable solo si se cierran condiciones P0 concretas (de cumplimiento o
  estratégicas, ej. confirmar aliado del roster, mitigar indicio de pliego sastre). **Lista cada condición**
  con dueño y fecha límite. El pipeline sigue solo tras confirmación del usuario.
- **NO-GO** — existe al menos un `[X]` bloqueante, una causal de rechazo NO subsanable que no
  podemos garantizar, o el caso estratégico es claramente desfavorable (esfuerzo no justificado,
  pliego sastre fuerte, pWin muy baja). **DETENTE.** Reporta la causal concreta (cláusula del
  pliego + por qué no se cumple, o la razón estratégica). No corras ninguna fase posterior.

**Nivel de confianza** — declara qué tan firme es el veredicto y por qué:

- **Alta** — pliego completo leído, habilitantes y causales confirmados contra cláusulas, KB del proponente suficiente, sin `[VERIFICAR]` bloqueantes.
- **Media** — alguna cifra o capacidad pendiente de confirmar; el veredicto se sostiene salvo que el `[VERIFICAR]` cambie.
- **Baja** — pliego incompleto, adendas pendientes, o datos críticos sin confirmar. Trátalo como provisional; lista qué cerrar para subir la confianza.

Un GO de confianza baja NO habilita redactar a ciegas: primero cierra los `[VERIFICAR]` que sostienen el veredicto.

Escribe el veredicto + nivel de confianza en `00-estado/ESTADO.md` (campo veredicto + confianza + P0 +
próximo paso) y regístralo en `00-estado/decisiones.md` con fecha `YYYY-MM-DD`, confianza y razón.

```bash
# Verificación de salidas
ls -la "<WORKSPACE>/02-investigacion/00_ANALISIS_ESTRATEGICO.md" \
       "<WORKSPACE>/02-investigacion/05_DICTAMEN_JURIDICO_PROPONENTE.md"
grep -i "veredicto\|confianza\|bid/no-bid\|causal" "<WORKSPACE>/00-estado/ESTADO.md"
```

## Reglas

- Correr DESPUÉS de `pp-proponente`: la figura ya está elegida; aquí solo se valida su cumplimiento.
- Empezar por el pliego oficial, no por la ficha resumida.
- Distinguir siempre CUMPLIMIENTO (¿podemos?) de conveniencia ESTRATÉGICA (¿deberíamos?). El veredicto integra ambas.
- El veredicto SIEMPRE lleva nivel de confianza (alta/media/baja) con su razón.
- Cada causal NO subsanable que no podamos garantizar es P0 bloqueante.
- Cero invención: NIT, cédulas, fechas, contratos no confirmados → `[VERIFICAR]` con dueño.
- Confirmar la figura jurídica contra el pliego antes de cualquier redacción; si falla, devolver a `pp-proponente` (anti-patrón PLAYBOOK §8).
- Estilo (PLAYBOOK §7): primera persona plural, frases cortas, verbo al inicio, sin emojis, sin marketing.
- No politizar ni nombrar competidores, ni siquiera al señalar pliego sastre o causales.
- Reporta el veredicto al usuario al cerrar. Si NO-GO, esa es la respuesta final.
