---
name: pp-kb
description: "Mantiene vivo el knowledge base del plugin: ingiere documentos nuevos de cada empresa del roster (RUP, estados financieros, certificaciones, hojas de vida) y actualiza las fichas en references/roster/ y perfiles-equipo.template.md, recalculando los indicadores financieros (liquidez, endeudamiento, capital de trabajo) con cifras reales y cerrando los marcadores [VERIFICAR]. Úsala periódicamente o cuando lleguen documentos nuevos, para que elegibilidad, experiencia, equipo y económica trabajen sobre datos frescos."
---

# pp-kb — Mantenimiento del knowledge base (flywheel)

Skill **transversal de mantenimiento**. No corre una convocatoria: actualiza el cerebro
del plugin con el que todas las fases trabajan. Cada cierre de licitación deja documentos
nuevos de las empresas del roster (RUP renovado, EEFF firmados, certificaciones, CVs). Esta
skill los ingiere y refresca el KB para que `pp-elegibilidad`, `pp-valor-agregado`, `pp-equipo`
y `pp-economica` dejen de operar sobre `[VERIFICAR]` y usen cifras reales.

Lee `references/SPEC.md §5` (tabla del knowledge base). Opera sobre el plugin, **no** sobre
un workspace de proceso: no toca `00-estado/ESTADO.md` ni ninguna carpeta de convocatoria.

El ground-truth de capacidades **no** es un proponente fijo: es el roster de fichas en
`references/roster/*.md` (una ficha por empresa) más la plantilla
`references/ficha-empresa.template.md`. El inventario de equipo vive en
`references/perfiles-equipo.template.md`. Quién se presenta —y bajo qué figura (proponente
único / consorcio / unión temporal)— lo decide la skill `pp-proponente` ANTES de evaluar
cumplimiento; esta skill solo mantiene fresco el dato de cada empresa por separado.

## Qué LEE

- `$PLUGIN/references/roster/*.md` — fichas de cada empresa (datos legales y financieros).
- `$PLUGIN/references/ficha-empresa.template.md` — plantilla para dar de alta una empresa nueva.
- `$PLUGIN/references/perfiles-equipo.template.md` — inventario de perfiles y CVs por empresa.
- Documentos nuevos a ingerir, desde:
  - la ruta que dé el usuario, o
  - `<ruta de convocatorias del usuario>` (PDFs/DOCX: RUP, EEFF, certificados de existencia, CVs).

## Qué ESCRIBE

- Edita **en sitio** la ficha de la empresa correspondiente en `$PLUGIN/references/roster/<empresa>.md`
  (creándola desde `ficha-empresa.template.md` si la empresa es nueva en el roster).
- Edita **en sitio** `$PLUGIN/references/perfiles-equipo.template.md`.
- Devuelve un **resumen de cambios** (qué `[VERIFICAR]` se cerró, con qué fuente).

No crea archivos de proceso. No genera `.md` de reporte: el resumen va en tu respuesta.

## Ingesta de documentos

Resuelve la ruta de origen y lista los documentos. Extrae texto según el formato:

```bash
# PDF (texto seleccionable)
pdftotext -layout "<doc>.pdf" - 2>/dev/null
# PDF escaneado o tablas complejas → usa Read (visión) página por página
# DOCX
textutil -convert txt -stdout "<doc>.docx" 2>/dev/null   # macOS
pandoc "<doc>.docx" -t plain 2>/dev/null                  # alternativa
```

Para EEFF en PDF con tablas, prefiere `Read` (visión) sobre el extractor de texto: los
estados financieros mal tabulados producen cifras corruptas en texto plano.

## Datos a extraer y dónde van

A la ficha de cada empresa del roster (`references/roster/<empresa>.md`):

- NIT, matrícula mercantil, fecha de constitución, rep. legal, domicilio.
- RUP: n.º de contratos, SMMLV acumulados, códigos UNSPSC registrados.
- N.º de empleados (de certificado laboral, EEFF o cámara de comercio).
- Estados financieros: activo corriente (AC), pasivo corriente (PC), activo total,
  pasivo total, patrimonio. Anota el corte (ej. dic-2024) y la fuente firmada.

A `perfiles-equipo.template.md`:

- Personas reales con título, experiencia, certificaciones y CV disponible, asociadas a la
  empresa del roster que las aporta.
- Marca qué CV ya existe en archivo y dónde, para anexarlo en `05-anexos/` en cierre.

## Recálculo de indicadores financieros

Con cifras del documento (nunca estimadas), recalcula y registra la fórmula:

- **Liquidez (razón corriente)** = AC / PC
- **Endeudamiento** = Pasivo total / Activo total
- **Capital de trabajo** = AC − PC

Cada indicador se escribe con: valor, fórmula, **corte de los EEFF**, y **fuente**
(nombre del documento + página). Ejemplo de línea en el KB:

```
- Liquidez: 2,34 (AC 1.170M / PC 500M) — EEFF dic-2024, p. 3, firmados por contador y rep. legal
```

Estas cifras alimentan directamente el indicador habilitante financiero que pide cada
pliego (`pp-elegibilidad`, `pp-economica`). Por eso deben ser exactas y trazables.

## Reglas de honestidad (cero invención)

- Cierra un `[VERIFICAR]` **solo con evidencia en el documento**. Sin documento, sigue `[VERIFICAR]`.
- Si un dato no aparece en ningún archivo ingerido (típico: n.º de empleados),
  **déjalo `[VERIFICAR]`** y dilo en el resumen como acción humana pendiente
  (pedir certificado laboral, solicitar EEFF firmados, etc.).
- No promedies ni interpoles cifras financieras. Si los EEFF son de un corte viejo,
  consérvalo con su fecha y marca que conviene actualizar al último corte.
- No borres datos previos sin reemplazo verificado. Versiona: anota fecha de actualización
  y reemplaza el valor antiguo solo si el nuevo documento es más reciente y firmado.
- No inventes datos de empresas: usa `[VERIFICAR]`/`[CAMPO]` para todo lo no documentado.

## Resumen de cambios (salida)

Devuelve, en estilo de bullets, frases cortas, sin emojis:

- Empresa(s) del roster afectada(s).
- Documentos ingeridos (nombre + tipo + corte/fecha).
- `[VERIFICAR]` cerrados, con la fuente que los cerró.
- `[VERIFICAR]` que siguen abiertos y la acción humana que los cerraría.
- Indicadores financieros recalculados (valor + corte).
- Rutas absolutas de los archivos del KB editados.

## Cuándo usarla

- Tras cada cierre de convocatoria (llegan RUP/EEFF/CVs nuevos).
- Periódicamente, al renovar el RUP o publicar EEFF del nuevo año.
- Al dar de alta una empresa nueva en el roster.
- Antes de un gate de elegibilidad importante, para no entrar con datos viejos.
