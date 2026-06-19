---
name: pp-red-team
description: "Ataca la propuesta como un evaluador hostil que busca razones para rechazarla. Recorre el checklist de causales de rechazo e inadmisibilidad contra el pliego (presupuesto excedido, experiencia o capacidad financiera insuficiente, garantía de seriedad defectuosa, firmas faltantes, equipo mínimo incompleto, RUP/EEFF no vigentes, información inexacta, oferta artificialmente baja, formatos sin suscribir), clasifica cada riesgo, y emite un veredicto enviable / causal abierta antes de cerrar. Úsala como última revisión adversarial, tras el pulido y la triangulación, antes del cierre."
---

# pp-red-team — Cierre adversarial

Paso 9b (F3). Última revisión antes del cierre. Atacamos nuestra propia propuesta
como lo haría un evaluador que busca una causal para descartarnos sin leer el fondo.
El rechazo —no perder por puntaje— es la causa #1 de derrota. Lee siempre primero
`references/SPEC.md` (contrato de carpetas y salidas).

## Qué LEE (rutas exactas)

- `references/causales-rechazo.md` — fuente del checklist red-team (§3), del marco
  subsanable/no subsanable (§1) y de las causales recurrentes (§2).
- `<WORKSPACE>/00-estado/ESTADO.md` — fase, P0 abiertos, cifras canónicas. Leer al empezar.
- `<WORKSPACE>/01-pliego/` — pliego, anexo técnico, adendas, Documentos Tipo, formatos.
  Fuente única de las cláusulas exactas. Confirmar aquí cada causal en runtime.
- `<WORKSPACE>/04-propuesta/Propuesta_<id>.html` + `04-propuesta/sections/` + `04-propuesta/economica/`.
- `<WORKSPACE>/03-matriz/06_MATRIZ_AUDITORIA.md` + `Matriz_Cumplimiento.xlsx`.
- Dossiers `<WORKSPACE>/02-investigacion/` (jurídico, financiero, equipo, valor agregado).
- `<WORKSPACE>/02-investigacion/15_QA_EDITORIAL_CAPA3.md` y `16_TRIANGULACION.md` — no los duplicamos.
- Datos del proponente: tomar del roster (`references/roster/<empresa>.md` por cada empresa
  de la figura que recomendó `pp-proponente`) y de `references/perfiles-equipo.template.md`.

## Qué ESCRIBE (rutas exactas)

- `<WORKSPACE>/02-investigacion/17_RED_TEAM.md` — informe del ataque + veredicto.
- `<WORKSPACE>/00-estado/ESTADO.md` — actualizar fase, P0 y próximo paso al terminar.

## Subagentes / workflows que invoca

- `Agent` con `agentType` `triangulador` (o `general-purpose`): varios revisores hostiles
  independientes en paralelo, uno por familia de causal. Prompts autocontenidos (PLAYBOOK §5.3):
  rutas absolutas, cláusula del pliego a verificar, dato canónico explícito.
- No reusa `triangulacion-adversarial.js` (ese verifica afirmaciones, no causales de rechazo).

## Posición en el pipeline (no duplicar)

- **`pp-proponente`** ya fijó desde qué empresa o figura (proponente único / consorcio /
  unión temporal) nos presentamos. El red-team ataca ese proponente seleccionado, no uno fijo.
- **`pp-pulido`** ya pasó el lente editorial de causal de rechazo (voz, cifras, `[VERIFICAR]`).
- **`pp-triangulacion`** ya verificó datos y **vigencia normativa** (normas no derogadas).
- **`pp-red-team`** es el cierre adversarial: ¿con este paquete, hoy, nos rechazan?
  Coordina con ambos —si encuentra una norma derogada, la rebota a `pp-triangulacion`;
  si encuentra una incoherencia de cifra, la rebota a `pp-pulido`— pero no rehace su trabajo.

## Procedimiento

### 1. Confirmar causales contra el pliego (cero hardcodeo)

Las causales de `causales-rechazo.md §2` son recurrentes, no literales. Por cada una,
ubica la **cláusula exacta** en `01-pliego/` y sus adendas. Valores volátiles
—monto de garantía (10 % típico), vigencia (≥ 90 días típica), umbrales financieros,
plazo máximo, límites de páginas/tamaño/foliación, SMMLV, TRM— se leen del pliego
en runtime, nunca se asumen. Si el pliego no fija un valor, queda `[VERIFICAR]` con owner.

### 2. Recorrer el checklist red-team (`causales-rechazo.md §3`)

Por cada ítem del checklist, responde dos preguntas y deja rastro:

- **¿Esto nos saca?** sí / no / depende.
- **¿Con qué cláusula del pliego?** cita literal (numeral + página).

Cubre como mínimo: oferta ≤ presupuesto con todos los impuestos (IVA, AIU); experiencia
(objeto, valor en SMMLV, vigencia, UNSPSC) por contrato acreditado; capacidad financiera con
indicadores reales vs umbral; equipo mínimo rol por rol (título, posgrado, años,
certificación exactos); garantía de seriedad (monto, vigencia, tomador = el proponente
seleccionado con el NIT correcto de cada empresa de la figura, amparos); figura del proponente
coherente con la cláusula; documento consorcial / de unión temporal firmado con % y
representante; firmas del representante legal con facultad suficiente; formatos oficiales
suscritos; manifestaciones legales (inhabilidades, incompatibilidades, SARLAFT/OFAC/ONU,
multas/sanciones); RUP vigente, en firme, con UNSPSC exigido; EEFF firmados + dictamen +
notas + certificación; seguridad social y parafiscales al día; cero información inexacta o
inconsistente; cero lenguaje que condicione la oferta; oferta no artificialmente baja (piso
justificado); plazo ofrecido ≤ plazo máximo; límites formales (páginas, tamaño, foliación,
índice, PDF/A).

### 3. Clasificar cada riesgo

Para cada hallazgo: riesgo **alto / medio / bajo**, con evidencia (qué documento, qué
cláusula) y **acción correctiva + owner + fecha**.

- **Riesgo alto** = causal de rechazo abierta si no se corrige antes del cierre.
- **Riesgo medio** = subsanable, pero solo si la entidad lo requiere; mitigar antes de enviar.
- **Riesgo bajo** = observación de forma, sin causal.

### 4. Distinguir subsanable vs no subsanable (`causales-rechazo.md §1`)

Marca cada hallazgo con su categoría jurídica (Ley 1150/2007 art. 5 par. 1, Ley 1882/2018,
Documentos Tipo):

- **Subsanable**: lo que no asigna puntaje ni mejora la oferta (habilitantes y forma).
  Aun subsanable, no entregarlo a tiempo → rechazo: trátalo como riesgo, no como descartado.
- **NO subsanable**: lo que asigna puntaje, lo que mejora la oferta y **el precio**.
  Un defecto aquí es automáticamente riesgo **alto** → P0 que bloquea el cierre.

### 5. Lanzar revisores hostiles en paralelo

Despacha varios `Agent` independientes, cada uno con un mandato adversarial sobre una familia:

- **Jurídico/financiero** — figura del proponente, garantía, manifestaciones, capacidad
  financiera, RUP, EEFF, inhabilidades, listas restrictivas.
- **Experiencia/equipo** — contratos acreditados, equipo mínimo rol por rol, certificaciones.
- **Económico/formal** — tope presupuestal, impuestos, oferta artificialmente baja, errores
  aritméticos, plazo de ejecución.
- **Documental** — formatos suscritos, firmas y facultades, foliación, índice, PDF/A,
  límites de páginas/tamaño, consistencia entre documentos.

Cada agente devuelve hallazgos con cláusula citada y severidad. **Consolida por
mayoría/severidad**: si un revisor marca riesgo alto, prevalece sobre los que lo bajan;
en empate de severidad media, lo deja como medio con nota del disenso.

### 6. Emitir veredicto y escribir el informe

Escribe `02-investigacion/17_RED_TEAM.md` con una tabla:

```
| Causal / ítem | Riesgo | Subsanable | Cláusula | Evidencia | Acción correctiva | Owner |
```

Cierra con un bloque **VEREDICTO**:

- `ENVIABLE` — ninguna causal de riesgo alto abierta. Riesgos medios/bajos listados con su mitigación.
- `CAUSAL ABIERTA` — al menos un riesgo alto sin resolver. Lista cada causal abierta, su cláusula
  y qué falta para cerrarla.

### 7. Actualizar estado y bloquear el cierre si hace falta

Refleja en `00-estado/ESTADO.md`:

- Fase: red-team ejecutado; fecha.
- **Toda causal de riesgo alto → P0 que BLOQUEA el cierre** hasta resolverse.
- Próximo paso: `pp-cierre` solo si el veredicto es `ENVIABLE`.

`pp-cierre` no debe empacar con una causal de riesgo alto abierta. Si quedan P0,
el próximo paso es corregirlos (con su owner) y volver a correr el red-team sobre lo tocado.

## Reglas

- **Cero invención.** Toda causal se confirma contra el pliego; lo no confirmado va `[VERIFICAR]`
  con owner y fecha.
- **Postura hostil, no complaciente.** Ante la duda entre subsanable y no subsanable, asume lo peor
  y eleva la severidad.
- **Estilo** (`references/estilo.md`): español, primera persona plural, frases cortas,
  verbo al inicio, bullets, sin emojis, sin frases vacías, métricas concretas.
