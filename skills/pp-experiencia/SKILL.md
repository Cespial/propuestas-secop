---
name: pp-experiencia
description: "Optimiza la acreditación de experiencia habilitante: extrae el requisito del pliego (número de contratos, valor en SMMLV, objeto similar por UNSPSC, antigüedad, quién aporta en consorcio) y arma el set óptimo de contratos del proponente seleccionado (RUP, certificaciones, contratos de las empresas del roster) que cumple el umbral con margen, convirtiendo valores a SMMLV del año de cada contrato. Marca brechas y rutas de cierre. Úsala en F1/F2 porque la experiencia es el filtro que más descalifica."
---

# pp-experiencia — Acreditación de experiencia habilitante

Skill habilitante de F1/F2. La experiencia es el filtro que más descalifica: un contrato
sin UNSPSC coincidente, sin SMMLV suficiente o sin certificación verificable tumba la
oferta. Esta skill extrae el requisito literal del pliego y arma el set óptimo de
contratos del proponente seleccionado que lo cumple con margen.

Lee siempre primero `references/SPEC.md`. Resuelve `$PLUGIN` (raíz del plugin) y
`<WORKSPACE>` (carpeta del proceso, SPEC.md §1).

El proponente y su figura (proponente único / consorcio / unión temporal) ya fueron
elegidos por `pp-proponente`. El set de contratos sale del RUP y certificaciones de
la(s) empresa(s) del roster que componen el proponente elegido.

## Lee

- `$PLUGIN/references/experiencia-habilitante.md` — método de optimización (doctrina).
- `$PLUGIN/references/roster/<empresa>.md` — RUP, UNSPSC, EEFF, precedentes de cada empresa del proponente elegido.
- `<WORKSPACE>/02-investigacion/00_ANALISIS_ESTRATEGICO.md` — figura del proponente, veredicto.
- `<WORKSPACE>/01-pliego/` — pliego, anexo técnico, adendas, formatos de experiencia.
- RUP y certificaciones reales del historial de las empresas del roster:
  - RUP de cada empresa (`RUP_*.pdf`, `D-RUP-*.pdf`)
  - contratos y certificaciones, `**/A_Experiencia/`
  - <ruta de convocatorias del usuario>`/**/experiencia/`
- `<WORKSPACE>/00-estado/ESTADO.md` — al empezar (fase, figura, cifras canónicas, P0).

## Escribe

- `<WORKSPACE>/02-investigacion/18_EXPERIENCIA.md` — dossier completo (ver estructura abajo).
- Lista de certificaciones a anexar → insumo para `pp-anexos` y `<WORKSPACE>/05-anexos/`.
- Actualiza `<WORKSPACE>/00-estado/ESTADO.md`: cumple / gap. Gap habilitante = **P0**.

## Procedimiento

### 1. Extraer el requisito exacto del pliego

Del pliego y sus adendas, extrae literal (cita el numeral):

- **Número de contratos**: máximo N para acreditar, mínimo M aceptados.
- **Valor**: sumatoria ≥ X SMMLV, o cada contrato ≥ Y SMMLV. Confirma el umbral contra
  el pliego en runtime; no lo hardcodees.
- **Objeto similar**: códigos UNSPSC exigidos (clase/familia del clasificador).
- **Antigüedad / vigencia**: contratos ejecutados o terminados en los últimos N años.
- **Quién aporta en consorcio**: "al menos un integrante", sumatoria, o aporte ponderado
  por porcentaje de participación. Esto cambia toda la estrategia de selección.
- **Soporte exigido**: certificación de experiencia, acta de liquidación, inscripción RUP.

### 2. Inventariar los contratos disponibles del proponente

Una fila por contrato, con: objeto, entidad contratante, valor en COP, **valor en SMMLV
del año del contrato** (no el SMMLV actual), UNSPSC, fecha de inicio/terminación, empresa
del roster que lo aporta, soporte disponible y verificable.

Confirma el SMMLV de cada año contra fuente oficial en runtime. Marca `[VERIFICAR]` todo
valor, fecha o UNSPSC que no salga literal de un RUP o certificación. Cero invención.

### 3. Seleccionar el subconjunto óptimo

Regla: el **menor número de contratos** que cumple el umbral con margen, priorizando:

1. Objeto más afín (UNSPSC que coincida exactamente con el exigido).
2. Soporte más sólido (certificación verificable > acta > sola inscripción RUP).
3. Mayor SMMLV por contrato (menos contratos para llegar al umbral).

Descarta contratos con UNSPSC que no coincida o sin certificación verificable: suman riesgo,
no puntaje. Reporta el margen logrado (`Σ SMMLV set / umbral`).

### 4. Rutas si no alcanza

Si el proponente no cumple solo, evalúa en orden y coordina con `pp-elegibilidad`:

- **Aliado** que aporte la experiencia faltante (revisa figura del proponente).
- **Ajustar la figura** (consorcio / UT con porcentajes que permitan el aporte requerido).
- **Sumatoria de otra empresa del roster** si el pliego la permite.

Gap de experiencia habilitante sin ruta de cierre = **P0**. Puede forzar **NO-GO**: es
anti-patrón redactar con la experiencia sin cerrar. Escala a `pp-elegibilidad`.

## Estructura de `18_EXPERIENCIA.md`

1. **Requisito del pliego** — tabla con N contratos, SMMLV, UNSPSC, antigüedad, quién aporta,
   soporte. Cada fila con cita al numeral.
2. **Inventario de contratos** — tabla del proponente (objeto, COP, SMMLV del año, UNSPSC,
   fechas, empresa que aporta, soporte). Cada cifra con fuente (RUP / certificación).
3. **Set óptimo seleccionado** — contratos elegidos, conversión a SMMLV, margen vs umbral.
4. **Brecha y rutas** — qué falta, ruta de cierre propuesta, dueño y fecha.
5. **Certificaciones a anexar** — lista para `pp-anexos` y `05-anexos/`.

## Reglas

- **Conversión a SMMLV**: siempre con el SMMLV del año del contrato, confirmado en runtime.
- **Cero invención**: dato no confirmado contra RUP/certificación → `[VERIFICAR]` con dueño y fecha.
- **Cifras canónicas**: el umbral de experiencia y los SMMLV usados van en `ESTADO.md` y se reusan idénticos.
- **Confidencialidad**: este dossier es interno; no se empaca en el ZIP cliente-facing.
- Estilo: español, primera persona plural, frases cortas, bullets, sin emojis, sin marketing.
