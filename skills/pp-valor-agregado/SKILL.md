---
name: pp-valor-agregado
description: "Define la propuesta de valor diferenciada y la solidez técnica para la convocatoria: destila 3 ejes narrativos diferenciadores (rigor metodológico, alineación institucional, capacidad técnica única) y los ancla en las capacidades reales del proponente seleccionado y de las empresas del roster. Mapea cada eje contra los criterios PUNTUABLES del pliego con PUNTOS PROYECTADOS (no solo narrativa) y alimenta el puntaje técnico de pp-puntaje. Úsala tras la inteligencia para decidir con qué ganamos antes de redactar."
---

# pp-valor-agregado — Estrategia de diferenciación (Paso 4, F1/F2)

Operacionaliza PLAYBOOK §4.3 (plan editorial · ejes diferenciadores) y §0 (vender
claridad metodológica, no marketing). Decide **con qué ganamos** antes de redactar.
Lee siempre primero `references/SPEC.md` y `references/PLAYBOOK.md`.

Regla nuclear: la diferenciación se demuestra con método y métricas, no con adjetivos.
Cada eje debe **justificar puntos del pliego**, no solo "ser diferenciador". Cero frases
vacías (`references/estilo.md`). Dato no confirmado → `[VERIFICAR]` con dueño.

## Precondición

- Requiere GO o GO-CONDICIONADO de `pp-elegibilidad`. Si no existe, DETENTE y avisa.
- Requiere la figura y empresa(s) recomendadas por `pp-proponente` (proponente único /
  consorcio / unión temporal). Trabaja sobre las capacidades del proponente seleccionado.
- Requiere los dossiers de inteligencia (Paso 2) e investigación profunda (Paso 3).

## Lee al empezar

- `00-estado/ESTADO.md` — fase, veredicto, cifras canónicas, P0 abiertos.
- `02-investigacion/00_ANALISIS_ESTRATEGICO.md` — **criterios de evaluación con peso** y tesis recomendada.
- `02-investigacion/01_..04_*.md` — cliente, beneficiario, competidores, decisor (qué valora el evaluador).
- `02-investigacion/07_..13_*.md` — metodológico, normativo, producto, aliado (evidencia profunda).
- `$PLUGIN/references/roster/<empresa>.md` — ficha de la(s) empresa(s) del proponente elegido: capacidades con métricas, RUP, precedentes. La plantilla base es `$PLUGIN/references/ficha-empresa.template.md`.
- `$PLUGIN/references/puntaje-formulas.md` — familias de factores puntuables, métodos de precio, pWin, punto marginal.

Cifras de capacidades disponibles como evidencia (del roster, `references/roster/<empresa>.md`).
Cada ficha del roster declara, según la empresa, métricas duras como:
- Productos o servicios propios con cifra dura (volumen, cobertura, casos) — `[CAMPO]`.
- Experiencia RUP — número de contratos y valor en SMMLV — `[CAMPO]`.
- Indicadores financieros (patrimonio, capital de trabajo, liquidez) — `[CAMPO]`.

Toma estos datos de la ficha de la empresa que `pp-proponente` recomendó. No inventes
cifras: si una métrica no está en la ficha, márcala `[VERIFICAR]` con dueño.

## Qué produce

### 1. Tesis vinculante

Una sola frase, **máximo 8 palabras** (PLAYBOOK §4.3). Verbo al inicio. Sin adjetivos
de marketing. Debe responder por qué nos adjudican a nosotros y no al competidor.
Esta tesis se reusa idéntica en resumen ejecutivo, carta y cierre de propuesta.

### 2. Tres ejes diferenciadores anclados a evidencia

Cada eje cita el dossier o la capacidad del roster que lo respalda. Sin evidencia no hay eje.

- **(a) Rigor metodológico** — frameworks declarados, instrumentos validados, métricas
  de validación (α de Cronbach, W de Kendall, CVR Lawshe). Ancla en `07_..13_*.md`.
- **(b) Alineación institucional** — qué valora el beneficiario y el decisor; cómo el
  enfoque encaja con su modelo/plan estratégico. Ancla en `02_..04_*.md`.
- **(c) Capacidad técnica única** — las capacidades del proponente seleccionado como
  **experiencia demostrable**, no promesa. Cada capacidad con cifra y caso. Ancla en
  `references/roster/<empresa>.md`.

### 3. Mapa eje → criterio PUNTUABLE → puntos proyectados → evidencia

El núcleo de la skill. No basta narrar la diferenciación: hay que traducir cada eje a
**puntos ganables** contra los criterios del pliego. Lee los pesos exactos de
`00_ANALISIS_ESTRATEGICO.md §criterios` y cruza con las familias de factores de
`puntaje-formulas.md §2`. Cada eje justifica puntos concretos, con la evidencia que los
sostiene. Tabla obligatoria (un renglón por criterio puntuable del pliego):

```markdown
| Eje | Criterio del pliego (peso máx.) | Puntos proyectados (base) | Evidencia anclada |
|---|---|---|---|
| (a) Rigor + (c) Capacidad | Calidad técnica / metodología (40) | 36–40 | [precedente del roster] |
| (c) Capacidad única        | Experiencia adicional (30)         | 24–30 | RUP [N] contratos / [SMMLV] |
| (a) Rigor metodológico     | Equipo sobre-calificado (20)       | 14–18 | perfiles 11_GAP (Paso 5) |
| —                          | Económico (10)                     | [pp-puntaje] | precio (fuera de alcance aquí) |
```

Reglas de la tabla:
- **Pesos exactos en runtime**: no hardcodear 40/30/20/10. Confirmar contra el pliego.
  Si un peso no está confirmado, márcalo `[VERIFICAR]` y deja el renglón.
- **Puntos proyectados, no peso máximo**: proyecta un rango realista (no el techo) según
  la fortaleza de la evidencia. Justifica el rango en una línea bajo la tabla.
- **Económico**: no se modela aquí. Si la modalidad es concurso de méritos, el precio NO
  puntúa (`puntaje-formulas.md §1`): la estrategia es 100 % técnica y todos los puntos
  vienen de los ejes. Anótalo.
- **Cobertura total**: verifica que **todo criterio con peso** quede cubierto por al menos
  un eje. Criterio sin eje = brecha P0: márcala y propón cómo se cubre o escálala a
  `pp-equipo`/`pp-matriz`. Puntos proyectados sin evidencia = `[VERIFICAR]`, no se suman.

### 4. Solidez técnica argumentada con cifras

Párrafo por capacidad del proponente relevante al objeto: qué resuelve, cifra dura,
transferibilidad al contrato. Sin "IA mágica", sin "innovación disruptiva" (prohibidos
en `estilo.md`).

## Coordinación con pp-puntaje (Paso 4b)

`pp-valor-agregado` es el **insumo del puntaje técnico** de `pp-puntaje`. La tabla del §3
es la entrada directa de `02-investigacion/12_MODELO_PUNTAJE.md`:

- Los **puntos proyectados (base)** de cada eje alimentan el puntaje técnico esperado
  nuestro, que `pp-puntaje` usa en el modelo de pWin (`puntaje-formulas.md §5`).
- `pp-puntaje` no remodela la narrativa: toma estos puntos por criterio, los suma al
  puntaje económico esperado y produce el rango pesimista/base/optimista.
- Si un eje no mapea a ningún criterio puntuable, **no aporta puntos**: o se reubica a un
  criterio real, o se documenta como diferenciador cualitativo (desempate / valoración
  subjetiva del evaluador), no como puntaje proyectado.
- El **punto marginal más barato** (`puntaje-formulas.md §6`) se prioriza aquí: señala qué
  eje sube más puntos con menor esfuerzo (ej. anexar un CV con posgrado ya disponible,
  acreditar un contrato extra del RUP) y devuélvelo como insumo a `pp-puntaje` y `pp-equipo`.

Regla de consistencia: los puntos por criterio en `10_VALOR_AGREGADO.md` y en
`12_MODELO_PUNTAJE.md` deben coincidir. Si `pp-puntaje` ajusta un rango, vuelve la cifra
canónica a `ESTADO.md` para que ambos archivos la reusen idéntica.

## Escribe

- `02-investigacion/10_VALOR_AGREGADO.md` con: tesis vinculante · los 3 ejes con su
  evidencia · mapa eje→criterio puntuable→puntos proyectados→evidencia · solidez técnica
  con cifras · puntaje técnico proyectado total (insumo para `pp-puntaje`) · inventario `[VERIFICAR]`.

Estructura sugerida del archivo:

```markdown
# 10 · Valor agregado y estrategia de diferenciación
## Tesis vinculante        (1 frase, ≤ 8 palabras)
## Eje A · Rigor metodológico        (qué + evidencia citada)
## Eje B · Alineación institucional  (qué + evidencia citada)
## Eje C · Capacidad técnica única   (capacidades del proponente con cifras)
## Mapa eje → criterio → puntos      (tabla; cobertura de todo criterio con peso; puntos proyectados)
## Puntaje técnico proyectado        (suma base; insumo directo de 12_MODELO_PUNTAJE.md)
## Solidez técnica                   (un bloque por capacidad relevante)
## [VERIFICAR] pendientes             (dato · dueño · fecha de cierre)
```

## Actualiza al terminar

`00-estado/ESTADO.md`:
- Fase → "F2 · valor agregado cerrado".
- Tesis vinculante en cifras/decisiones canónicas (fuente de verdad única).
- **Puntaje técnico proyectado (base)** como cifra canónica para `pp-puntaje`.
- P0 nuevos: criterios sin cobertura, `[VERIFICAR]` de pesos del pliego o cifras de capacidad/RUP.
- Próximo paso → `pp-puntaje` (Paso 4b, modela pWin con este puntaje técnico) y luego
  `pp-equipo` (Paso 5, brecha de perfiles).

## No invoca subagentes

Es síntesis sobre dossiers ya producidos. No lanza workflows ni `agents/`. Si detecta una
dimensión sin investigar que sostiene un eje, lo marca como brecha y la devuelve a
`pp-investigacion-profunda`; no inventa la evidencia ni los puntos.
