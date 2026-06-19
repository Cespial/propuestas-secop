---
name: pp-investigacion-profunda
description: "Investigación profunda multi-fuente y verificada de las dimensiones técnicas de la convocatoria: producto/objeto contractual (antecedentes, versiones previas, lecciones aprendidas), aliado o IES candidata (acreditaciones, grupos de investigación, EEFF, riesgos reputacionales), marco metodológico (frameworks aplicables, instrumentos, benchmarking internacional, estándares ISO/NTC) y marco normativo aplicable (leyes, decretos, sentencias, conceptos de reguladores). Delega en la skill deep-research para reportes citados. Úsala para profundizar lo que la inteligencia inicial dejó abierto."
---

# pp-investigacion-profunda — Paso 3 (F1)

Profundidad verificada sobre las dimensiones técnicas y normativas del PLAYBOOK §3.2:
(3) producto/objeto, (4) aliado/IES, (6) marco metodológico, (7) marco normativo.
Operacionaliza `references/PLAYBOOK.md`. Lee siempre primero `references/SPEC.md`.

A diferencia de `pp-inteligencia` (contexto y competencia, rápida, fan-out propio),
esta skill produce **reportes verificados multi-fuente** delegando cada dimensión en la
skill `deep-research`, que hace fan-out de búsquedas, verifica afirmaciones
adversarialmente y entrega un reporte citado.

## Cuándo usar esta skill

- Después de `pp-inteligencia`, sobre lo que la inteligencia inicial dejó abierto.
- Cuando una dimensión técnica/normativa exige fuentes verificadas (no contexto rápido).
- `pp-inteligencia` = quiénes y contra quién competimos. Esta = qué es el producto,
  qué soporta el aliado, con qué método y bajo qué normas.

## Entradas que LEE

- `00-estado/ESTADO.md` — fase actual, cifras canónicas, P0 abiertos, dimensiones marcadas abiertas.
- `01-pliego/` — pliego oficial y Anexo Técnico (objeto contractual, requisitos del aliado, marco normativo citado).
- `02-investigacion/00_ANALISIS_ESTRATEGICO.md` — comprensión del objeto y riesgos.
- `02-investigacion/01_..04_*.md` — inteligencia previa (cliente, beneficiario, competidores, decisor).
- `$PLUGIN/references/roster/<empresa>.md` — ficha de capacidades del proponente que recomendó `pp-proponente` (proponente único / consorcio / unión temporal), para contrastar al aliado/IES candidata. Si aún no existe la ficha, usa la plantilla `references/ficha-empresa.template.md`.

## Salidas que ESCRIBE (numeración SPEC)

| Dimensión PLAYBOOK §3.2 | Archivo de salida |
|---|---|
| (3) Producto / objeto contractual | `02-investigacion/07_PRODUCTO.md` |
| (4) Aliado o IES candidata | `02-investigacion/08_ALIADO_IES.md` |
| (6) Marco metodológico | `02-investigacion/09_MARCO_METODOLOGICO.md` |
| (7) Marco normativo aplicable | `02-investigacion/13_MARCO_NORMATIVO.md` |

Cada archivo es el reporte citado que devuelve `deep-research` para esa dimensión,
con fuentes (URL absoluta + fecha de consulta), hipótesis marcadas e items `[VERIFICAR]`.

## Delegación en deep-research

Para cada dimensión que requiera profundidad, invoca la skill `deep-research` con UNA
pregunta refinada y acotada (no genérica). Refina la pregunta con los datos canónicos
del proceso (convocante, objeto, presupuesto, aliado candidato). Guarda el reporte
devuelto en su archivo de salida.

### Dimensión 3 — Producto / objeto contractual → `07_PRODUCTO.md`

Pregunta a deep-research:
- Antecedentes y versiones previas del objeto en el cliente y en entidades pares.
- Problemas públicos documentados, hallazgos de control fiscal, lecciones aprendidas.
- Estado del arte del producto y referentes públicos comparables.

### Dimensión 4 — Aliado / IES candidata → `08_ALIADO_IES.md`

Pregunta a deep-research (por cada aliado/IES candidata):
- Resoluciones MEN (personería, funcionamiento, acreditación institucional y de programa).
- Facultad pertinente y grupos de investigación reconocidos por MINCIENCIAS (categoría, vigencia).
- EEFF públicos e indicadores financieros; experiencia previa con el cliente.
- Riesgos reputacionales (sanciones, investigaciones, inhabilidades, listas restrictivas).

### Dimensión 6 — Marco metodológico → `09_MARCO_METODOLOGICO.md`

Pregunta a deep-research:
- Frameworks aplicables al objeto según dominio (CIPP, Kirkpatrick, Phillips, OBE, CoI, etc.).
- Instrumentos y técnicas de validación (α de Cronbach, CVR Lawshe, W de Kendall, AFC).
- Benchmarking internacional de programas/productos análogos.
- Estándares técnicos aplicables (ISO 21001:2018, NTC 6256:2018, WCAG 2.1 AA, etc.).

### Dimensión 7 — Marco normativo aplicable → `13_MARCO_NORMATIVO.md`

Pregunta a deep-research:
- Leyes y decretos que rigen el objeto y la contratación SECOP II (Ley 80/1993, Ley 1150/2007, Decreto 1082/2015).
- Sentencias y jurisprudencia aplicable.
- Conceptos y guías de Colombia Compra Eficiente (ANCP-CCE) y del regulador sectorial; circulares vigentes.

## Subagentes y workflows

- Delega en la skill `deep-research` (una invocación por dimensión).
- Si el deep-research no está disponible o se requiere fan-out determinista de varias
  dimensiones a la vez, usa `workflows/investigacion-paralela.js` con `agentType`
  `investigador-dimension`, una dimensión por subagente, cada una a su `0N_*.md`.

## Modo express (<48h)

- Corre solo dimensión 6 (metodológico) y 7 (normativo) con deep-research acotado
  (menor número de fuentes, scope estricto al objeto del pliego).
- Omite producto (3) y aliado (4) si la inteligencia previa ya cubrió lo crítico.
- Anuncia explícitamente qué dimensiones se recortan y por qué.

## Estilo de los reportes (PLAYBOOK §7)

- Español, primera persona plural, frases cortas, verbo al inicio, bullets, sin emojis.
- Cero invención: dato no confirmado → `[VERIFICAR]` con dueño y fecha de cierre.
- Toda afirmación cuantitativa con fuente citada (URL absoluta + fecha de consulta).
- Sin nombrar competidores; lenguaje "lecciones aprendidas" / "oportunidades de mejora".

## Cierre — actualizar ESTADO.md

Al terminar, actualiza `00-estado/ESTADO.md`:
- Fase: F1 — investigación profunda completada (dimensiones 3,4,6,7).
- Hallazgos P0: riesgos del aliado/IES (acreditaciones, EEFF, reputación), brechas
  metodológicas, exigencias normativas con impacto en figura jurídica o habilitantes.
- Cifras canónicas nuevas (si aplica): resoluciones MEN, indicadores financieros del aliado.
- Próximo paso: `pp-valor-agregado` (Paso 4 / F2).
