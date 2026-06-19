---
name: pp-radar
description: "Rastrea oportunidades de convocatorias en SECOP II (Colombia Compra Eficiente, datos.gov.co, gobernaciones y alcaldías) y las filtra contra el perfil del proponente seleccionado: objeto afín, tamaño abordable, habilitantes alcanzables, modalidad y ventana de tiempo. Detecta señales de pliego-sastre. Devuelve una lista priorizada con match alto/medio/bajo y recomienda cuáles llevar al gate de elegibilidad. Úsala para pasar de reactivo a un pipeline de oportunidades."
---

# pp-radar — Rastreo y filtro de oportunidades

Skill transversal **pre-pipeline** (sourcing). No es parte de la secuencia lineal de
`pp-licitacion`: se corre suelta, bajo demanda o de forma periódica, para alimentar el
embudo. Su salida (match alto + cierre próximo) es la entrada natural de `pp-elegibilidad`.

Antes de filtrar, define **desde qué proponente** se evalúa (empresa, consorcio o unión
temporal) con `pp-proponente`. Si ya hay una recomendación, filtra contra ese proponente;
si no, barre contra el roster completo y marca, por oportunidad, qué empresa(s) calzan mejor.

Lee siempre primero:
- `$PLUGIN/references/fuentes-oportunidades.md` — dónde buscar y criterios de match.
- `$PLUGIN/references/roster/` — fichas de capacidades, una por empresa (ver
  `$PLUGIN/references/ficha-empresa.template.md`), perfil contra el que se filtra (objeto,
  RUP/UNSPSC, tamaño, habilitantes, precedentes).

`$PLUGIN` = raíz del plugin instalado. No requiere workspace de proceso; si lo hay, escribe ahí.

## Invocación — insumos

Funciona sin parámetros (barrido general). Acepta acotar el rastreo:
- **Foco temático**: el objeto afín de las empresas del roster (capacidades del proponente).
- **Fuentes**: subconjunto de la tabla del KB (p. ej. solo SECOP II + datos.gov.co).
- **Ventana**: días al cierre mínimos a considerar (por defecto, ignorar lo ya vencido).
- **Geografía**: Colombia — SECOP II, gobernaciones, alcaldías y sus sitios propios.

Si no se acota, barre las fuentes principales del KB con el foco temático del proponente.

## Paso 1 — Buscar en las fuentes

Confirma el **portal vigente en runtime** (URLs y estructuras cambian; el KB lo advierte).
Para cada fuente del KB, usa `WebSearch`/`WebFetch`:

- **SECOP II / TVEC** (colombiacompra.gov.co, community.secop.gov.co): procesos abiertos por
  objeto y UNSPSC. Incluir **proyectos de pliego** en observaciones (oportunidad temprana).
- **datos.gov.co**: API de datos abiertos para consulta masiva y adjudicaciones históricas.
- **Gobernaciones y alcaldías**: procesos territoriales (SECOP II + sitios propios).

Registra por hallazgo: proceso/id, entidad, objeto, modalidad, presupuesto, **cierre absoluto
`YYYY-MM-DD`**, y la **URL + fecha de consulta**. Convierte cualquier cierre relativo a fecha
absoluta. Cero invención: dato ausente → `[VERIFICAR]`.

## Paso 2 — Filtrar contra el perfil del proponente

Aplica los criterios de match del KB. Para cada oportunidad evalúa contra la(s) ficha(s) del
roster del proponente seleccionado:

- **Objeto afín** — cruzar el objeto del proceso con las capacidades del proponente declaradas
  en su ficha del roster (`references/roster/<empresa>.md`), como evidencia de capacidad.
- **UNSPSC compatibles** con el RUP del proponente (contratos / SMMLV registrados según ficha).
- **Tamaño abordable** — presupuesto y plazo coherentes con la capacidad del proponente.
- **Habilitantes alcanzables** — experiencia (SMMLV), financieros, equipo: sin gaps insalvables.
- **Modalidad** — distinguir entre **licitación pública**, **selección abreviada**, **concurso
  de méritos**, **mínima cuantía** y **contratación directa**; preferir **concurso de méritos**
  (gana la calidad técnica) sobre menor precio puro.
- **Ventana de tiempo** — días al cierre suficientes para el pipeline (ideal T-30; T-14 comprime).
- **Señal de pliego-sastre** — requisitos hiperespecíficos tallados a un competidor (experiencia
  idéntica a un único proveedor, plazos imposibles para terceros, marcas implícitas). Si se detecta:
  bajar prioridad o canalizar a observaciones al proyecto de pliego.

Asigna match **alto / medio / bajo** con una **razón** trazable (qué criterio decide). Si el
barrido es contra el roster completo, indica también qué empresa(s) o figura del proponente calza.

## Paso 3 — Escribir el radar

Escribe la tabla priorizada (alto → bajo, y dentro de cada banda por cierre más próximo) en:

- `<WORKSPACE>/02-investigacion/radar_oportunidades.md` si hay workspace de proceso.
- `./radar_oportunidades.md` (cwd) si no hay workspace; avisa la ruta absoluta.

Si el archivo existe, **fusiona**: actualiza procesos ya listados (no dupliques) y conserva las
notas de decisión previas.

Columnas exactas:

```
| proceso | entidad | objeto | modalidad | presupuesto | cierre | match | razón | acción |
```

`acción` ∈ { **ir a pp-elegibilidad** · **observar** (vigilar / mandar observaciones) · **descartar** }.
Incluye URL + fecha de consulta por fila. Estilo del proponente: frases cortas, verbo al inicio, sin emojis.

## Paso 4 — Recomendar y (opcional) vigilar

- **Match alto + cierre próximo** → recomienda lanzar **`pp-elegibilidad`** sobre ese proceso
  (que abre workspace y corre el gate GO/NO-GO). Da el id y la fuente del pliego.
- **Match medio / pliego-sastre** → recomienda **observar**: vigilar adendas o enviar observaciones
  al proyecto de pliego.
- **Match bajo** → descartar, con la razón registrada para no reanalizarlo.
- **Opcional**: sugiere `/schedule` para vigilar deadlines de los procesos abiertos y reejecutar
  `pp-radar` de forma periódica (de reactivo a pipeline de oportunidades).

## Reglas

- **Confirmar portal vigente en runtime**; nunca hardcodear URLs ni valores/plazos volátiles.
- **Cero invención**: presupuesto, cierre o acceso no confirmado → `[VERIFICAR]`, no estimación.
- **No decide GO/NO-GO**: eso es de `pp-elegibilidad`. `pp-radar` solo prioriza y deriva.
- **No actualiza `00-estado/ESTADO.md`** (no hay proceso aún), salvo que ya corra dentro de uno.
- Reporta al usuario un resumen: cuántas oportunidades por banda y cuáles llevar al gate.
