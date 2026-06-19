---
name: pp-inteligencia
description: "Inteligencia de la convocatoria: investiga el marco institucional del cliente, el beneficiario técnico que recibe el producto, los competidores probables (adjudicaciones históricas en SECOP I/II, propuesta de valor, vulnerabilidades documentables) y el decisor que firma la adjudicación. Lanza un fan-out paralelo de subagentes, uno por dimensión, cada uno con fuentes citadas. Úsala tras pasar el gate de elegibilidad, para entender el terreno antes de proponer."
---

# pp-inteligencia — Inteligencia de contexto y competitiva

Paso 2 de F1 (PLAYBOOK §3.2, dimensiones 1, 2, 5, 8). Operacionaliza la investigación
paralela del terreno: quién es el cliente, quién recibe el producto, contra quién competimos
y quién firma la adjudicación. Lee siempre primero `references/SPEC.md`.

Corre **después** de `pp-elegibilidad` y solo con veredicto **GO / GO-CONDICIONADO**.
Si no hay veredicto en `00-estado/ESTADO.md`, detente y avisa: el gate jurídico va primero.
La inteligencia asume el proponente que recomendó `pp-proponente` (empresa única, consorcio
o unión temporal): contra ese proponente se calibran competidores y propuesta de valor.

## Entrada (lee antes de empezar)

- `00-estado/ESTADO.md` — fase, veredicto, proponente seleccionado, deadline absoluto, cifras canónicas, P0 abiertos.
- `02-investigacion/00_ANALISIS_ESTRATEGICO.md` — objeto, criterios de evaluación, cliente, beneficiario.
- `01-pliego/` — pliego oficial y anexo técnico (identidad del convocante y la unidad receptora).
- `$PLUGIN/references/PLAYBOOK.md` §3.2 (dimensiones) y §7 (estilo).

## Salida (escribe exactamente aquí)

| Dimensión PLAYBOOK | Archivo | Foco | Subagente |
|---|---|---|---|
| 1 · Marco institucional cliente | `02-investigacion/01_MARCO_INSTITUCIONAL.md` | historia, normativa, planes estratégicos, sistema de calidad, acuerdos vigentes | `investigador-dimension` |
| 2 · Beneficiario técnico | `02-investigacion/02_BENEFICIARIO.md` | unidad que recibe el producto, su decisor, prioridades públicas, qué valora | `investigador-dimension` |
| 5 · Inteligencia competitiva | `02-investigacion/03_COMPETIDORES.md` | adjudicaciones SECOP I/II, 3-5 competidores probables, argumentos típicos, vulnerabilidades | `analista-competitivo` |
| 8 · Inteligencia del decisor | `02-investigacion/04_DECISOR.md` | perfil de quien firma, mensajes públicos, trayectoria, conflictos a evitar | `investigador-dimension` |

Cada dossier: 300-900 líneas, fuentes citadas (URL absoluta + fecha de consulta) e
hipótesis marcadas explícitamente (`[HIPÓTESIS]`). Dato no confirmado → `[VERIFICAR]`
con dueño y fecha de cierre. Cero invención (PLAYBOOK §0, SPEC §6).

## Fan-out paralelo

Lanza `$PLUGIN/workflows/investigacion-paralela.js` con las 4 dimensiones. El workflow
corre un subagente por dimensión en paralelo (no secuencial), cada uno escribe su propio
archivo `0N_*.md` — cero conflictos de escritura.

```bash
# vía el tool Workflow; cada dimensión = un subagente autocontenido (PLAYBOOK §5.3)
node "$PLUGIN/workflows/investigacion-paralela.js" \
  --workspace "<WORKSPACE>" \
  --dims "1:01_MARCO_INSTITUCIONAL:investigador-dimension,\
2:02_BENEFICIARIO:investigador-dimension,\
5:03_COMPETIDORES:analista-competitivo,\
8:04_DECISOR:investigador-dimension"
```

Cada prompt de subagente es **autocontenido** (SPEC §4, PLAYBOOK §5.3): rutas absolutas,
identidad del convocante/beneficiario explícita, cifras canónicas copiadas desde ESTADO.md,
y las palabras prohibidas literales (§7.2). Los datos del proponente para calibrar la
inteligencia competitiva se toman del roster (`references/roster/<empresa>.md`) y de
`perfiles-equipo.template.md`.

## Qué pide cada subagente

- **Dim 1 — Marco institucional** (`investigador-dimension`): naturaleza jurídica del cliente,
  norma de creación, plan estratégico vigente con vigencia, modelo operativo/pedagógico,
  sistema de calidad (MIPG / ISO según aplique), acuerdos y resoluciones recientes.
- **Dim 2 — Beneficiario técnico** (`investigador-dimension`): la unidad concreta que recibe
  el producto (no el convocante en abstracto), su decisor nominal, sus líneas estratégicas,
  prioridades públicas declaradas y qué valora en un proveedor. Lo que valora alimenta la tesis.
- **Dim 5 — Competidores** (`analista-competitivo`): adjudicaciones históricas del mismo objeto
  en SECOP I/II (entidad, contrato, valor, adjudicatario, año), perfil de 3-5 competidores
  probables, su propuesta de valor típica y sus **vulnerabilidades documentables** (con fuente).
- **Dim 8 — Decisor** (`investigador-dimension`): perfil de quien firma la adjudicación,
  trayectoria, mensajes y publicaciones públicas, líneas que defiende, conflictos a evitar.

## Reglas sensibles

- **Confidencialidad**: `03_COMPETIDORES.md` es de uso **INTERNO**. Nunca entra al ZIP del
  cliente (SPEC §6). Sirve para calibrar la narrativa, no para citarlo.
- **Nunca nombrar al competidor** en la propuesta final, ni negativamente (PLAYBOOK §8, §7.2).
  Sus debilidades se traducen a "lecciones aprendidas" y "oportunidades de mejora".
- **No politizar** el dossier del decisor: nada de tutelas, escándalos, denuncias o nombres
  politizados (PLAYBOOK §7.2 familia "competidor/contexto sensible").
- Toda afirmación cuantitativa con fuente trazable o queda como `[VERIFICAR]`.

## Modo express (deadline <48h)

Si el deadline en ESTADO.md está a menos de 48 horas (SPEC §6):

- Prioriza **dim 5** (competidores) y **dim 2** (beneficiario): son las que más mueven la tesis.
- Acorta o **omite** dim 1 (marco institucional) y dim 8 (decisor); deja lo omitido como `[VERIFICAR]`.
- Anúncialo primero y declara explícitamente qué se recorta.

## Cierre — actualiza ESTADO.md

Al terminar, actualiza `00-estado/ESTADO.md`:

- Fase → `F1 · inteligencia completada`.
- Hallazgos **P0** de inteligencia (ej. competidor incumbente fuerte, decisor con prioridad explícita).
- Insumos para la tesis: qué valora el beneficiario, brechas del competidor a explotar.
- `[VERIFICAR]` abiertos con dueño y fecha.
- Próximo paso → `pp-investigacion-profunda` (paso 3, dimensiones de mayor profundidad).

Reporta al usuario en estilo del proponente (sin emojis, bullets, frases cortas, verbo al inicio):
las 4 salidas escritas, los 2-3 hallazgos que más cambian la estrategia, y el próximo paso.
