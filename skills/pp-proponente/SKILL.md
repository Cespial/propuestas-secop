---
name: pp-proponente
description: "Selector de proponente: leído un pliego SECOP, recomienda desde QUÉ empresa del roster y con QUÉ figura (proponente único · consorcio · unión temporal) conviene presentarse, maximizando la habilitación y la pWin. Extrae los habilitantes literales del pliego (vía investigador-forense), evalúa CADA empresa del roster rol por rol (RUP, EEFF/indicadores, experiencia en SMMLV/UNSPSC, equipo), decide si una sola empresa habilita o si hay que sumar capacidades vía consorcio/UT con la regla \\\"cada integrante\\\", y produce un ranking de figuras candidatas con pWin preliminar, plan B, porcentajes de participación sugeridos y los habilitantes que cada integrante aporta. Separa CUMPLIMIENTO (¿qué empresa habilita?) de CONVENIENCIA (¿cuál maximiza puntaje/pWin y minimiza riesgo?). Úsala como PASO 0b, ANTES de pp-elegibilidad, para fijar quién se presenta."
---

# pp-proponente — Selector de proponente

Corazón del carácter multi-empresa del plugin. Antes de evaluar cumplimiento, hay que
decidir **desde qué empresa (o figura) presentarse**. Esta skill lee el pliego y el roster
de empresas, evalúa quién habilita y quién conviene, y recomienda el proponente con su
figura jurídica. **Corre como paso 0b del pipeline, ANTES de `pp-elegibilidad`**: fija
quién se presenta; el gate solo valida ese cumplimiento contra el pliego.

Lee siempre primero `references/SPEC.md` (contrato de carpetas y salidas) y
`references/PLAYBOOK.md` §3.0 y §3.3. Resuelve `$PLUGIN` (raíz del plugin instalado) y
`<WORKSPACE>` (carpeta del proceso, SPEC.md §1). Ante conflicto, gana el PLAYBOOK.

## Doctrina: CUMPLIMIENTO vs CONVENIENCIA

Esta skill resuelve dos preguntas distintas, nunca las confundas:

- **CUMPLIMIENTO** — ¿qué empresa (o combinación) HABILITA? ¿quién acredita los habilitantes
  jurídicos, financieros, de experiencia y de equipo sin que nos rechacen? Es un filtro
  binario por habilitante: se cumple o no se cumple.
- **CONVENIENCIA** — entre las opciones que cumplen, ¿cuál MAXIMIZA el puntaje y la pWin y
  MINIMIZA el riesgo? Sumar un aliado puede habilitar pero diluir margen, complicar la
  responsabilidad solidaria, o introducir un integrante débil que arrastre el puntaje. Es
  un juicio de optimización entre alternativas viables.

Primero se determina qué figuras cumplen (cumplimiento); solo entre esas se elige la mejor
(conveniencia). Una figura que no cumple no entra al ranking aunque "convenga".

## Insumos que LEE

- `<WORKSPACE>/00-estado/ESTADO.md` — fase, deadline absoluto, presupuesto, cifras canónicas (al empezar). Aún sin proponente: esta skill lo fija.
- `<WORKSPACE>/01-pliego/` — pliego oficial, anexo técnico, adendas, formatos. El pliego completo, no la ficha resumida.
- `$PLUGIN/references/roster/*.md` — **una ficha por empresa candidata** (datos legales, RUP, UNSPSC, EEFF/indicadores, experiencia, precedentes). El ground-truth de capacidades. La plantilla es `$PLUGIN/references/ficha-empresa.template.md`.
- `$PLUGIN/references/perfiles-equipo.template.md` — inventario de perfiles y CVs disponibles por empresa, para evaluar el equipo mínimo.
- `$PLUGIN/references/secop-ii-mecanica.md` — mecánica de SECOP II: cómo opera la plataforma, registro del proponente plural, vigencia de RUP/EEFF, reglas de habilitación.
- `$PLUGIN/references/PLAYBOOK.md` — §3.0 elección del proponente, §3.1 lectura forense, §3.3 dictamen jurídico de la figura, §7 estilo, §8 anti-patrones.

Si el roster está vacío o desactualizado, dilo y deriva a `pp-kb` antes de continuar:
sin fichas reales no hay ground-truth de capacidades y la recomendación sería invención.

## Salidas que ESCRIBE

- `<WORKSPACE>/02-investigacion/00b_PROPONENTE.md` — empresa(s) y figura recomendada (único / consorcio / UT), plan B, porcentajes de participación sugeridos y los habilitantes que aporta cada integrante. Alimenta a `pp-elegibilidad`. (SPEC §2; el contrato de carpetas manda — no inventes carpetas nuevas.)
- `<WORKSPACE>/00-estado/ESTADO.md` — registra el proponente y la figura elegida, pWin preliminar, P0 abiertos, próximo paso (correr `pp-elegibilidad`).
- `<WORKSPACE>/00-estado/decisiones.md` — registra la elección con fecha `YYYY-MM-DD` y razón (append-only).

## Subagentes que INVOCA

- `investigador-forense` (agentType) — lee el pliego completo y extrae los habilitantes literales (jurídicos, financieros, de experiencia, de equipo, UNSPSC), las causales de rechazo y la cláusula que define la figura jurídica admisible.
- `dictaminador-juridico` (agentType) — decide la viabilidad de cada figura (único / consorcio / UT) contra el marco normativo y la regla "cada integrante".

Lánzalos en paralelo (un solo bloque de llamadas) cuando ambos puedan trabajar a la vez.
Cada prompt es autocontenido: rol, rutas absolutas del pliego y del roster, datos críticos
explícitos, formato de salida exacto (PLAYBOOK §5.3).

---

## Algoritmo

### Paso 1 — Extraer los habilitantes del pliego

Instruye a `investigador-forense` a leer **el pliego completo** y devolver, literal y con
cita al numeral, la malla de habilitantes que cualquier proponente debe satisfacer:

- **Jurídicos** — existencia y representación, RUP vigente, capacidad para contratar, ausencia de inhabilidades.
- **Financieros** — indicadores exigidos (liquidez, endeudamiento, razón de cobertura de intereses, capital de trabajo, patrimonio) con su umbral exacto.
- **Experiencia** — número de contratos, valor en SMMLV, objeto similar por **UNSPSC**, antigüedad, soporte exigido.
- **Equipo mínimo** — por rol: pregrado, posgrado, años de experiencia, certificaciones.
- **Figura jurídica admisible** — cláusula que define proponente único · consorcio · UT · sociedad futura, y si admite miembros heterogéneos.
- **Regla de aporte en proponente plural** — busca literal "cada integrante deberá…" (requisito que aplica a TODAS las partes) vs sumatoria o aporte ponderado por porcentaje de participación. Esto cambia toda la decisión.

Toda cifra con fuente trazable (numeral o cláusula). Dato no confirmado → `[VERIFICAR]`.

### Paso 2 — Evaluar CADA empresa del roster, rol por rol

Para **cada** `references/roster/<empresa>.md`, cruza la empresa contra la malla de
habilitantes. Una tabla por familia, marcando cada celda:

- `[OK]` — la empresa cumple por sí sola.
- `[~]` — parcial / cerrable (ej. RUP sin un UNSPSC, indicador justo en el límite).
- `[X]` — no cumple.

Familias a evaluar por empresa:

1. **Jurídico/organizacional** — RUP vigente, objeto social compatible, sin inhabilidades.
2. **Financiero** — calcula cada indicador exigido con las cifras reales de los EEFF de la ficha y compáralo contra el umbral del pliego. Reporta el valor obtenido, no solo OK/X.
3. **Experiencia (SMMLV/UNSPSC)** — qué contratos del RUP/certificaciones de la empresa cubren el objeto exigido, convertidos a SMMLV del año del contrato. Margen vs umbral. (Coordina con `pp-experiencia` para el set fino.)
4. **Equipo** — qué roles del equipo mínimo cubre la empresa con perfiles reales de `perfiles-equipo.template.md`.

Cierra con un **perfil de habilitación por empresa**: qué aporta sola, qué le falta.

### Paso 3 — ¿Una sola empresa habilita, o hay que sumar?

Con los perfiles del paso 2, decide la composición. Aplica la regla "cada integrante" del
PLAYBOOK §3.3 vía `dictaminador-juridico`:

```
¿Alguna empresa del roster cumple SOLA todos los habilitantes (todos [OK] o cerrables sin riesgo)?
├── SÍ → PROPONENTE ÚNICO es candidato fuerte. El resto del roster puede entrar vía
│        subcontrato si suma valor (validar que el pliego no lo prohíba).
└── NO → hay que SUMAR capacidades. ¿El pliego permite consorcio/UT con miembros heterogéneos?
         ├── NO → no hay figura plural viable: replantear (¿hay aliado externo? ¿se cae el proceso?).
         └── SÍ → para cada habilitante, ¿el pliego dice "cada integrante deberá X"?
                  ├── SÍ (cada integrante) → TODA empresa que entre al plural debe tener X.
                  │        Una empresa sin X NO puede integrar el plural para ese habilitante.
                  │        → si solo una la tiene, vuelve a PROPONENTE ÚNICO + subcontrato del resto.
                  └── NO (sumatoria / aporte ponderado) → arma la combinación mínima de empresas
                           cuyas capacidades sumadas cubren el habilitante.
```

Consorcio vs UT entre las plurales viables:

- **Consorcio** — responsabilidad solidaria; capacidades se suman; sanciones afectan a todos.
- **Unión temporal** — responsabilidad por el aporte declarado; sanciones individualizadas. Suele convenir cuando un integrante aporta poco y quiere acotar su exposición.

### Paso 4 — Ranking de figuras candidatas con pWin preliminar

Lista las figuras que CUMPLEN (paso 3) y ordénalas por CONVENIENCIA. Una fila por figura
candidata:

`figura · empresas e integrantes · % participación sugerido · habilitantes que cierra · margen financiero/experiencia · riesgos (responsabilidad, integrante débil, dilución) · pWin preliminar`

La **pWin preliminar** es cualitativa (alta / media / baja, con razón): considera cuánto
margen deja sobre los habilitantes, qué tanto puntaje técnico habilita la combinación
(experiencia, equipo, valor agregado) y el riesgo de la estructura. El modelo cuantitativo
de pWin lo hace `pp-puntaje` en F2; aquí es un primer corte para ordenar opciones.

Criterios de desempate por conveniencia:

1. **Mayor margen de habilitación** — la figura que cumple con más holgura (menos `[~]`, menos riesgo de quedar inhabilitado).
2. **Mayor puntaje técnico habilitado** — la combinación que suma más experiencia/equipo puntuable.
3. **Menor riesgo estructural** — menos integrantes, responsabilidad acotada, sin integrante que arrastre.
4. **Mejor margen económico** — menos dilución de utilidad entre partes.

### Paso 5 — Recomendación + plan B

Elige la figura tope del ranking como **recomendación primaria** y la segunda como
**plan B activable** (qué la dispara: un integrante que no compromete, un RUP sin un UNSPSC,
un indicador financiero que no se confirma). Para la figura recomendada, fija:

- Empresa(s) e integrantes, con su rol en el proponente.
- **Porcentaje de participación sugerido** por integrante (en consorcio/UT), coherente con el aporte de habilitantes y el reparto de riesgo/margen.
- **Habilitantes que aporta cada integrante** — tabla integrante → habilitantes que cierra.
- Condiciones P0 para confirmar la figura (carta de compromiso del aliado, vigencia de RUP/EEFF, etc.).

---

## Estructura de `00b_PROPONENTE.md`

1. **Resumen ejecutivo** — empresa(s) y figura recomendada, en una frase, con pWin preliminar.
2. **Malla de habilitantes del pliego** — tabla por familia con cita al numeral.
3. **Evaluación del roster** — un perfil de habilitación por empresa (paso 2), con los indicadores financieros calculados.
4. **Decisión de composición** — el árbol del paso 3 resuelto: una empresa o suma; figura admisible.
5. **Ranking de figuras candidatas** — tabla del paso 4 con pWin preliminar.
6. **Recomendación primaria** — figura, integrantes, % de participación, habilitantes que aporta cada integrante, condiciones P0.
7. **Plan B activable** — figura alterna y qué la dispara.
8. **Entrega a `pp-elegibilidad`** — qué debe validar el gate contra el pliego.

## Reglas

- **Corre ANTES de `pp-elegibilidad`.** Esta skill elige el proponente; el gate valida su cumplimiento. No empieces ninguna redacción ni evaluación de cumplimiento sin la figura fijada (anti-patrón PLAYBOOK §8: "redactar antes de cerrar la figura jurídica").
- **Roster = ground-truth.** Toda capacidad sale de `references/roster/<empresa>.md` y `perfiles-equipo.template.md`. No hardcodees datos de ninguna empresa; dato no confirmado → `[VERIFICAR]` con dueño y fecha. Si el roster está vacío, deriva a `pp-kb`.
- **Regla "cada integrante" antes de proponer plural.** Si el pliego exige una cualidad a cada integrante y solo una empresa la tiene, la única vía es proponente único + subcontrato. No propongas un consorcio que el pliego inhabilitaría.
- **Separa cumplimiento de conveniencia.** Primero qué figuras habilitan; solo entre esas, cuál conviene. Una figura que no cumple no entra al ranking.
- **SMMLV del año del contrato** para experiencia; **indicadores financieros calculados** con las cifras reales de la ficha contra el umbral del pliego. Confirma SMMLV/umbrales en runtime.
- **Contrato de carpetas (SPEC.md).** Salida en `02-investigacion/00b_PROPONENTE.md`; pliego en `01-pliego/`; estado en `00-estado/`. No inventes carpetas.
- **Confidencialidad.** Este dossier es interno; no se empaca en el ZIP cliente-facing.
- **Estilo (PLAYBOOK §7):** español, primera persona plural, frases cortas, verbo al inicio, sin emojis, sin marketing, sin nombrar competidores.
- Al cerrar, actualiza `ESTADO.md` y `decisiones.md`, y reporta al usuario la figura recomendada con su pWin preliminar y el próximo paso (`pp-elegibilidad`).
