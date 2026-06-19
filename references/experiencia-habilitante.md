# KB — Experiencia habilitante: acreditación y optimización

> Lo consume `pp-experiencia`. La experiencia es el filtro que más descalifica. Metodología
> para armar el set óptimo de contratos del proponente seleccionado que acredita el requisito del
> pliego. El proponente (empresa o figura: proponente único / consorcio / unión temporal) es el que
> recomendó `pp-proponente` antes de evaluar cumplimiento.

## 1. Qué exige típicamente el pliego

- **Número de contratos** (ej. máximo N contratos para acreditar).
- **Valor** en SMMLV (sumatoria ≥ X SMMLV, o cada contrato ≥ Y SMMLV).
- **Objeto similar / relacionado** (códigos UNSPSC exigidos; clases del clasificador).
- **Vigencia / antigüedad** (contratos ejecutados/terminados en los últimos N años).
- **Quién aporta** en consorcio o unión temporal: a veces "al menos un integrante", a veces
  sumatoria ponderada por porcentaje de participación.
- **Soporte:** certificación de experiencia o acta de liquidación + inscripción en RUP
  (Decreto 1082/2015).

## 2. Insumos del proponente

- RUP del proponente (UNSPSC y contratos): ficha de la empresa en
  `references/roster/<empresa>.md` + RUP reales en el historial del usuario
  (`<ruta de convocatorias del usuario>/.../RUP_*.pdf`, `D-RUP-*.pdf`).
- Certificaciones de experiencia y contratos: en `<ruta de convocatorias del usuario>/**/bid-experiencia/`,
  `**/A_Experiencia/`, actas de liquidación y certificaciones de entidades contratantes, etc.
- Si el proponente es consorcio o unión temporal, agregar las fichas de cada integrante del roster
  (`references/roster/<empresa>.md`) según lo que permita el pliego sumar.

## 3. Método de optimización

1. Extraer del pliego el requisito exacto (N contratos, SMMLV, UNSPSC, antigüedad, quién aporta).
2. Inventariar los contratos disponibles del proponente con: objeto, valor (convertir a SMMLV del
   año del contrato), UNSPSC, fechas, entidad contratante, soporte disponible.
3. **Seleccionar el subconjunto óptimo**: el menor número de contratos que cumple el umbral con
   margen, priorizando los de objeto más afín y soporte más sólido. Evitar contratos con UNSPSC que
   no coincida o sin certificación verificable.
4. Verificar la **conversión a SMMLV** con el SMMLV del año de cada contrato (no el actual).
5. Si el proponente no alcanza solo: rutas (a) aliado o integrante adicional que aporte experiencia,
   (b) ajustar la figura del proponente (proponente único → consorcio / unión temporal),
   (c) contratos de otro integrante si el pliego permite sumatoria.
6. Marcar gaps: si falta experiencia y no hay ruta, es P0 que puede ser NO-GO (coordina con pp-elegibilidad).

## 4. Salidas que produce `pp-experiencia`

- `02-investigacion/18_EXPERIENCIA.md` — requisito del pliego, inventario de contratos, set óptimo
  seleccionado con conversión a SMMLV, brecha y rutas. Toda cifra con fuente (RUP/certificación).
- Lista de certificaciones a anexar → insumo para `pp-anexos` (formato de experiencia) y `05-anexos/`.
- Gap de experiencia → `00-estado/ESTADO.md` (P0 si es habilitante).
