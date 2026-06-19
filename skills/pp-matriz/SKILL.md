---
name: pp-matriz
description: "Construye las matrices del proceso: la matriz de auditoría interna (100-150 dimensiones agrupadas en bloques A-P, cada una con estado, brecha, impacto, prioridad P0/P1/P2, owner y plan de cierre), la matriz de cumplimiento cliente-facing en Excel (cada requisito explícito del pliego mapeado a la sección de la propuesta que lo cubre y su evidencia/anexo) y la matriz de riesgos contractuales del Decreto 1082/2015 (tipificación, estimación y asignación de cada riesgo del contrato). Verifica trazabilidad bidireccional pliego↔propuesta. Úsala antes de redactar para mapear todo el alcance contra el estado real y cerrar bloqueantes."
---

# pp-matriz — Matrices de auditoría, cumplimiento y riesgos

Paso 6 del pipeline (F2 · Alineación). Operacionaliza PLAYBOOK §3.4 y §10.
Lee siempre primero `references/SPEC.md` (contrato de carpetas y salidas).

Produce tres artefactos distintos:
- **Matriz de auditoría** (interna): mapa del estado real de TODO el alcance vs. lo exigido.
  Decide qué cerramos antes de redactar. No se entrega al cliente.
- **Matriz de cumplimiento** (cliente-facing, Excel): cada requisito del pliego → sección
  de la propuesta + evidencia/anexo. Acompaña la oferta y facilita la evaluación.
- **Matriz de riesgos contractuales** (Dto. 1082/2015, CONPES 3714): tipificación,
  estimación y asignación de cada riesgo del contrato. Es un anexo obligatorio de la oferta
  y se diligencia o se acepta tal cual la publica la entidad.

Las tres son distintas y no se confunden: la de auditoría mide nuestra preparación interna;
la de cumplimiento demuestra que cubrimos cada requisito; la de riesgos asigna quién asume
cada riesgo del contrato. Es anti-patrón empezar a redactar con P0 abiertos. Esta skill los expone y escala.

## Entradas que LEE

- `00-estado/ESTADO.md` — fase actual, cifras canónicas, P0 abiertos, veredicto de elegibilidad.
- `$PLUGIN/references/matriz-auditoria-bloques.md` — bloques estándar A..P.
- `01-pliego/` — pliego oficial, Anexo Técnico, adendas, formatos (requisitos literales).
  Incluye la **matriz de riesgos publicada por la entidad** si existe (formato anexo).
- `02-investigacion/00_ANALISIS_ESTRATEGICO.md` — habilitantes y criterios extraídos.
- `02-investigacion/05_DICTAMEN_JURIDICO_PROPONENTE.md` — figura del proponente que recomendó `pp-proponente`.
- `02-investigacion/10_VALOR_AGREGADO.md` y `11_GAP_PERFILES.md` — diferenciadores y equipo.
- `$PLUGIN/references/templates/generar_matriz_cumplimiento.template.py` — generador openpyxl de ejemplo.

Si falta el veredicto GO/GO-CONDICIONADO de `pp-elegibilidad`, detente: no se construye
matriz sin gate. Si falta el pliego oficial, márcalo P0 y trabaja con `[VERIFICAR]`.

Datos del proponente: tomar del roster (`references/roster/<empresa>.md`) y de
`perfiles-equipo.template.md`, según la empresa o figura (proponente único / consorcio /
unión temporal) que recomendó `pp-proponente`.

## Salidas que ESCRIBE

- `03-matriz/06_MATRIZ_AUDITORIA.md` — matriz interna + cuadro de mando + semáforo.
- `03-matriz/Matriz_Cumplimiento_<id>.xlsx` — matriz cliente-facing multi-hoja.
- `03-matriz/Matriz_Riesgos_Dto1082.xlsx` — matriz de riesgos contractuales (`.md` si no hay openpyxl).
- `03-matriz/06_TRAZABILIDAD.md` — verificación bidireccional pliego↔propuesta + huérfanos.
- `00-estado/ESTADO.md` — actualizada con conteo, P0 escalados y próximo paso.

`<id>` = identificador del proceso SECOP II (ej. el número de proceso del pliego).

## 1 · Matriz de auditoría (interna)

Recorre los 16 bloques A..P de `references/matriz-auditoria-bloques.md`. Genera
100-150 dimensiones (8-12 por bloque). Para CADA dimensión, una fila con:

- **Estado**: `[OK]` cubierto · `[~]` parcial · `[X]` faltante.
- **Brecha**: qué falta exactamente para llegar a `[OK]`.
- **Impacto**: bloqueante / alto / medio / bajo (bloqueante = causal de rechazo o inadmisión).
- **Prioridad**: P0 (cierra antes de redactar) · P1 (cierra en F3) · P2 (deseable).
- **Owner**: quién lo cierra (usuario, aliado, agente, área del proponente seleccionado).
- **Plan de cierre**: acción concreta + fecha objetivo absoluta `YYYY-MM-DD`.

Estructura del archivo (un bloque por sección, tabla Markdown por bloque):

```markdown
## Bloque E · Equipo mínimo
| Dim | Dimensión | Estado | Brecha | Impacto | Prio | Owner | Plan de cierre |
|---|---|---|---|---|---|---|---|
| E-01 | Gerente de proyecto: posgrado + 5 años | [~] | Falta candidato nominal | Bloqueante | P0 | Aliado RH | Confirmar perfil · 2026-MM-DD |
```

Cierra con un **cuadro de mando**:

```markdown
## Cuadro de mando
| Métrica | Conteo |
|---|---|
| [OK] cubierto | 00 |
| [~] parcial | 00 |
| [X] faltante | 00 |
| Bloqueantes P0 abiertos | 00 |

Semáforo global: VERDE (0 P0) · AMARILLO (1-3 P0) · ROJO (≥4 P0 o causal de rechazo abierta).
```

Regla del semáforo: ROJO si existe cualquier `[X]` con impacto bloqueante sin plan de
cierre con fecha. Cada bloqueante es input para decidir: lo cubrimos, o lo justificamos
N/A con sustento antes de redactar.

## 2 · Matriz de cumplimiento (cliente-facing, Excel)

Una fila por **requisito explícito del pliego**. Columnas mínimas: id · requisito ·
norma/numeral · sección de la propuesta que lo cubre · evidencia/anexo (AX-NN) ·
estado (cumplido / parcial / gap) · observación. Hojas típicas:

- Portada y resumen · Jurídicos · Financieros · Experiencia · IES/acreditaciones ·
  Equipo mínimo · Equipo adicional (puntaje) · Documento técnico · Anexos · Cronograma ·
  Riesgos · Criterios de evaluación.

Genera el `.xlsx` usando como base `generar_matriz_cumplimiento.template.py`. Es un ejemplo
multi-hoja con openpyxl (helpers `header_row`, `write_row`, `add_status`, `add_comment`,
paleta institucional, chips de estado por color). **Adáptalo al proceso actual:**

- Reemplaza las constantes de cabecera (`PROCESO`, `ENTIDAD`, `BENEFICIARIO`, `PRESUPUESTO`,
  `PROPONENTE`, `ALIADO`, `CIERRE`) con las cifras canónicas de `ESTADO.md`.
- Reemplaza los datos (`REQ_JURIDICOS`, `REQ_EXP`, `EQUIPO_MINIMO`, `ANEXOS`, ...) con los
  requisitos reales extraídos del pliego de ESTE proceso.
- Ajusta `OUT` a `03-matriz/Matriz_Cumplimiento_<id>.xlsx` del WORKSPACE actual.
- NO copies datos de la plantilla. Esos valores son del ejemplo; sirven solo de molde.

```bash
cp "$PLUGIN/references/templates/generar_matriz_cumplimiento.template.py" "<WORKSPACE>/scripts/generar_matriz_cumplimiento.py"
# editar constantes y listas de datos para el proceso actual, luego:
python3 "<WORKSPACE>/scripts/generar_matriz_cumplimiento.py"
```

### Export de respaldo (sin openpyxl)

Si `openpyxl` no está disponible, genera el Excel desde CSV:

```bash
python3 -c "import pandas as pd; pd.read_csv('03-matriz/cumplimiento.csv').to_excel('03-matriz/Matriz_Cumplimiento_<id>.xlsx', index=False)"
# alternativa con pandoc si tampoco hay pandas:
pandoc -o "03-matriz/Matriz_Cumplimiento_<id>.xlsx" "03-matriz/cumplimiento.csv"
```

El respaldo pierde el formato multi-hoja y los chips de color; úsalo solo si no hay otra vía
y deja `[VERIFICAR]` indicando que falta el formateo institucional.

## 3 · Matriz de riesgos contractuales (Dto. 1082/2015, CONPES 3714)

Distinta de la auditoría interna y de la de cumplimiento. Es el **anexo de riesgos
previsibles del contrato** que exige el Decreto 1082/2015 (art. 2.2.1.1.1.6.3) bajo la
metodología del CONPES 3714. Si la entidad publicó su propia matriz, la diligenciamos o
aceptamos según el pliego; si no, la construimos y la radicamos.

Una fila por **riesgo del contrato**. Columnas obligatorias:

- **No.** — consecutivo del riesgo.
- **Clase** — general (de la actividad) o específica (del objeto contractual).
- **Fuente** — interna (de las partes) o externa (del entorno).
- **Etapa** — planeación / selección / contratación / ejecución / liquidación.
- **Tipo** — económico · social/político · operacional · financiero · regulatorio ·
  de la naturaleza · ambiental · tecnológico (tipificación CONPES 3714).
- **Descripción** — qué evento riesgoso es, redactado como hecho previsible concreto.
- **Consecuencia** — efecto sobre el objeto, el plazo o el equilibrio económico.
- **Probabilidad** — 1 raro · 2 improbable · 3 posible · 4 probable · 5 casi cierto.
- **Impacto** — 1 insignificante · 2 menor · 3 moderado · 4 mayor · 5 catastrófico.
- **Valoración** — probabilidad × impacto → categoría (baja / media / alta / extrema).
- **Asignación** — quién asume el riesgo: **entidad** / **contratista** / **compartido**.
  Es la columna decisiva; debe quedar explícita por cada riesgo.
- **Tratamiento** — evitar / mitigar / transferir / asumir + medida concreta.
- **Responsable del tratamiento** y **monitoreo** — quién y con qué frecuencia.

NO hardcodear la escala ni los rangos de valoración (probabilidad×impacto) ni las
categorías: confírmalos contra la matriz/metodología que publique la entidad en el pliego.
Si la entidad fija sus propios niveles, prevalecen los del pliego. Marca `[VERIFICAR]` en
cualquier umbral o categoría que no esté en el pliego.

Estructura del archivo (cuando se genera `.md` por falta de openpyxl):

```markdown
## Matriz de riesgos contractuales · Dto. 1082/2015 — CONPES 3714
| No. | Clase | Fuente | Etapa | Tipo | Descripción | Consecuencia | Prob | Imp | Valoración | Asignación | Tratamiento | Responsable | Monitoreo |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | Específica | Externa | Ejecución | Regulatorio | Cambio normativo que altera el alcance | Reproceso, mayor plazo | 3 | 4 | Alta | Compartido | Mitigar: cláusula de revisión | Supervisor | Mensual |
```

Genera el `.xlsx` con openpyxl (misma paleta institucional que la de cumplimiento):

```bash
python3 "<WORKSPACE>/scripts/generar_matriz_riesgos.py"   # adaptado del generador openpyxl
# respaldo sin openpyxl → .md (tabla anterior) o CSV→xlsx como en §2
```

Reglas:
- Toda asignación queda justificada: el riesgo lo asume quien mejor lo controla (CONPES 3714).
- Riesgo de valoración alta/extrema asignado al contratista que no esté contemplado en el
  precio o en el AIU es un hallazgo P0 → escálalo a `pp-economica` y a la auditoría.
- No inventar riesgos genéricos de relleno: cada uno debe ser previsible y trazable al objeto.

## 4 · Coherencia entre las matrices

- Todo requisito de la matriz de cumplimiento que esté en `gap` debe existir como `[X]`
  o `[~]` con prioridad en la matriz de auditoría. Las dos no se contradicen.
- Todo riesgo de valoración alta/extrema asignado al contratista debe tener correlato en la
  auditoría (bloque de riesgos) y en la económica (cubierto por precio/AIU o escalado P0).
- Toda cifra (presupuesto, SMMLV, umbrales financieros, plazos) viene de las cifras
  canónicas de `ESTADO.md`. Una sola fuente de verdad; idénticas en los tres artefactos.
- Cada `gap` queda con owner y fecha de cierre, o con justificación N/A documentada.

## 5 · Trazabilidad bidireccional pliego↔propuesta

No basta verificar que cada requisito del pliego tiene cobertura. Verifica los dos sentidos
y reporta huérfanos en `03-matriz/06_TRAZABILIDAD.md`:

- **Pliego → propuesta** (cobertura): cada requisito explícito del pliego mapea a una
  sección de la propuesta y a una evidencia/anexo. Huérfano = requisito sin respaldo →
  hallazgo `[X]` en auditoría, candidato a P0 (puede ser causal de rechazo).
- **Propuesta → pliego** (respaldo): cada afirmación, sección, anexo y compromiso de la
  propuesta debe responder a un requisito del pliego o a una evidencia real. Huérfano =
  contenido sin sustento (afirmación sin evidencia, anexo que nadie pidió ni respalda,
  promesa no exigible) → revísalo: o se respalda, o se recorta. Relleno sin respaldo es
  riesgo de credibilidad y de inconsistencia ante el evaluador.

En esta fase la propuesta aún no existe; deja el armazón de trazabilidad listo (los
requisitos del pliego enumerados con su id y la sección prevista) para que `pp-pulido` y
`pp-red-team` lo cierren contra la propuesta ya redactada. Reporta:

```markdown
## Trazabilidad bidireccional
### Huérfanos pliego→propuesta (requisitos sin cobertura)
| Req id | Requisito | Estado | Prio |
|---|---|---|---|
### Huérfanos propuesta→pliego (contenido sin respaldo)
| Sección/Anexo | Afirmación o compromiso | Por qué es huérfano | Acción |
|---|---|---|---|

Conteo: requisitos del pliego 00 · cubiertos 00 · huérfanos→ 00 · huérfanos← 00.
```

Regla: cero huérfanos en sentido pliego→propuesta antes de enviar (cualquiera abierto es P0).
Los huérfanos propuesta→pliego se resuelven recortando o respaldando, nunca se ignoran.

## Cierre — actualizar estado

Al terminar, actualiza `00-estado/ESTADO.md`:

- Fase: F2 · matriz completada (auditoría + cumplimiento + riesgos Dto. 1082 + trazabilidad).
- Conteo OK/parcial/faltante y semáforo global.
- Riesgos de valoración alta/extrema asignados al contratista (y si están cubiertos).
- Conteo de huérfanos en ambos sentidos de la trazabilidad.
- Lista de P0 abiertos (escalados desde la auditoría) con owner y fecha.
- Próximo paso: cerrar P0 antes de `pp-propuesta`; no redactar con bloqueantes abiertos.

Registra en `00-estado/decisiones.md` toda decisión de cubrir vs. justificar N/A un gap,
toda asignación de riesgo discutible, y todo huérfano recortado, con fecha y razón.

## Estilo (PLAYBOOK §7 + references/estilo.md)

Primera persona plural. Frases cortas. Verbo al inicio. Bullets. Sin emojis. Sin marketing.
Métricas concretas. Dato no confirmado → `[VERIFICAR]` con owner y fecha de cierre.
