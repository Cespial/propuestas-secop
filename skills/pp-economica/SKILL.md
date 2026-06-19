---
name: pp-economica
description: "Construye la propuesta económica de una convocatoria: modela costos por perfil-mes y reembolsables, aplica factor multiplicador o AIU (Administración/Imprevistos/Utilidad), incorpora impuestos y deducciones (IVA, retenciones, ICA, estampillas territoriales, pólizas), convierte umbrales en SMMLV/TRM con valores vigentes confirmados en runtime, verifica que la oferta no supere el presupuesto oficial y fija el precio que maximiza el puntaje económico esperado sin sacrificar la utilidad mínima. Úsala para todo proceso donde el precio puntúe o se exija oferta económica."
---

# pp-economica — Propuesta económica (paso 7b, F3)

Construye la oferta económica: costea, modela impuestos y deducciones, fija el precio
óptimo contra el tope y contra el puntaje. Operacionaliza `references/PLAYBOOK.md` §4.
Lee siempre primero `references/SPEC.md` (contrato de carpetas y salidas).

El proponente desde el que se costea (proponente único / consorcio / unión temporal) es
**el que recomendó pp-proponente**. Toma los datos del proponente del roster
(`references/roster/<empresa>.md`, una ficha por empresa, según la plantilla
`references/ficha-empresa.template.md`) y de `references/perfiles-equipo.template.md`.

## Insumos que LEE (rutas exactas)

- `00-estado/ESTADO.md` — fase, presupuesto oficial, cifras canónicas, P0 abiertos.
- `$PLUGIN/references/economia-aiu-impuestos.md` — costeo, FM/AIU, impuestos, neto.
- `$PLUGIN/references/puntaje-formulas.md` — modalidad, métodos de precio, piso de baja.
- `02-investigacion/12_MODELO_PUNTAJE.md` — precio objetivo, valor esperado del puntaje
  económico sobre métodos sorteados, piso de oferta artificialmente baja.
- `01-pliego/` — presupuesto oficial, lugar de ejecución, régimen tributario del objeto.
- `02-investigacion/11_GAP_PERFILES.md` — perfiles, dedicación y meses para costear personal.

## Salidas que ESCRIBE (rutas exactas)

- `04-propuesta/economica/desglose_costos.xlsx` — costos por perfil-mes + reembolsables
  + impuestos/deducciones (openpyxl; respaldo pandas/CSV si openpyxl no está disponible).
- `04-propuesta/economica/modelo_economico.md` — supuestos, FM o AIU, neto tras
  deducciones, margen real, % del tope, sensibilidad de precio.
- `00-estado/ESTADO.md` — cifras económicas canónicas: valor de oferta, utilidad real,
  % del tope, fase y próximo paso.

No invoca subagentes ni workflows. Usa WebSearch para confirmar valores volátiles.

## Gate de entrada

- **Sin presupuesto oficial confirmado, DETENTE.** Pide el tope al usuario o extráelo del
  pliego. No inventes el presupuesto: exceder el tope es causal de rechazo y no se puede
  modelar el margen ni el % del tope sin él. Marca el dato faltante como P0 en ESTADO.md.

## Paso 0 — ¿el precio puntúa?

Confirma la modalidad ANTES de modelar (ver `puntaje-formulas.md` §1):

- **Concurso de méritos** (consultoría, Dto. 1082): el precio normalmente **NO puntúa**.
  Estrategia: oferta técnica fuerte; el valor se negocia con el primero en orden de
  elegibilidad. Aquí la económica solo asegura que el costeo cubre el alcance con margen y
  no supera el tope. No malgastes esfuerzo optimizando el precio.
- **Licitación pública / selección abreviada / mínima cuantía:** el precio **SÍ puntúa** con
  fórmula sorteada. El precio se optimiza contra el puntaje esperado (paso 4).

## Paso 1 — Estructura de costos

Elige el esquema que pida el pliego (`economia-aiu-impuestos.md` §2):

- **Esquema A — costos directos + factor multiplicador** (consultoría):
  `Σ(tarifa mensual × dedicación % × meses) por perfil × FM + reembolsables`.
  FM cubre prestaciones, overhead y utilidad; típico 1,8–2,5 (confirmar contra sector y
  pliego). Reembolsables al costo, sin utilidad. Desglosa el FM cuando se pueda.
- **Esquema B — AIU** (obra y algunos servicios):
  `Costo directo + A (5–15 %) + I (1–5 %) + U (5–10 %)`. En servicios gravados con AIU el
  IVA suele liquidarse solo sobre la U (art. 462-1 E.T.); en consultoría pura, sobre el total.
  Confirmar el régimen del objeto.

Costea el personal desde `11_GAP_PERFILES.md` (perfil, dedicación, meses).

## Paso 2 — Impuestos y deducciones (modelar el NETO, no el bruto)

Modela TODAS las deducciones aplicables al lugar de ejecución (`economia-aiu-impuestos.md`
§3). No asumas tarifas: confírmalas en runtime contra Estatuto Tributario, ordenanza
departamental y acuerdo municipal del sitio de ejecución, y el pliego.

- IVA · retención en la fuente (renta) · reteIVA · ICA y reteICA (acuerdo municipal) ·
  estampillas territoriales (pro-universidad, pro-cultura, pro-adulto mayor, pro-hospital;
  pueden acumular 5–10 % en contratación departamental/municipal) · contribución especial
  de obra pública (Ley 1106, 5 %, si el objeto aplica) · GMF (4×1000) · primas de pólizas.
- Cálculo: `Ingreso neto = Valor oferta − IVA trasladado − Σ deducciones del pago`.
- **Advertencia crítica:** una utilidad nominal positiva puede quedar **negativa** tras
  estampillas y retenciones. Costea sobre el valor que efectivamente se recibe.
- Todo valor no confirmado → `[VERIFICAR]` con dueño y fecha de cierre.

## Paso 3 — SMMLV y TRM (fetch en runtime, nunca hardcodear)

- **SMMLV:** usa el del año del proceso (decreto de salario mínimo). Confírmalo vía
  WebSearch contra fuente oficial y márcalo con fecha de consulta. Muchos umbrales del
  pliego van en SMMLV.
- **TRM (USD/COP):** para sorteos de fórmula que se liquiden contra TRM. Usa la TRM
  oficial del día (Banco de la República / Superfinanciera). Marca fecha. `[VERIFICAR]`.

## Paso 4 — Precio óptimo (solo si el precio puntúa)

Coordina con `12_MODELO_PUNTAJE.md`:

- Toma el **precio objetivo** = el que maximiza el **valor esperado del puntaje económico
  sobre los métodos sorteados** (media aritmética, media alta, geométrica, menor valor, TRM).
  Casi nunca conviene la oferta más baja posible (solo gana "menor valor" y arriesga baja).
- Verifica tres restricciones simultáneas:
  1. **Tope:** la oferta NUNCA supera el presupuesto oficial. Deja margen de seguridad.
  2. **Utilidad mínima:** el neto tras deducciones respeta el margen mínimo del proponente.
  3. **Piso de oferta artificialmente baja:** la oferta no cae bajo el umbral del pliego.
- Si el precio objetivo del puntaje viola (2) o (3), reporta el conflicto a `pp-puntaje`,
  reajusta y documenta el trade-off (puntos cedidos vs utilidad/seguridad).

## Paso 5 — Construir las salidas

- `desglose_costos.xlsx` con openpyxl: hojas de personal (perfil-mes), reembolsables,
  impuestos/deducciones y resumen (valor oferta, neto, margen, % del tope). Si openpyxl
  falla, genera CSVs con pandas y déjalo anotado.
- `modelo_economico.md`: supuestos, esquema (FM o AIU) desglosado, tabla de deducciones con
  tarifas y fuente/fecha, ingreso neto, margen real, valor de oferta, % del tope, y tabla de
  sensibilidad (oferta vs puntaje esperado vs margen).

## Cierre — actualizar ESTADO.md

Escribe como cifras canónicas: **valor de oferta**, **utilidad real (neta)**, **% del tope**.
Registra fase, P0 que queden (ej. tarifa de estampilla pendiente de confirmar) y próximo paso.
Reporta al usuario en bullets, sin emojis, con las cifras canónicas y los `[VERIFICAR]` abiertos.
