---
name: pp-observaciones
description: "Moldea el pliego en el periodo de observaciones al proyecto (borrador): detecta requisitos desproporcionados, ilegales o de pliego-sastre tallados a un competidor, y redacta observaciones fundamentadas que abren el espectro o nos favorecen, citando cláusula, fundamento normativo y petición concreta. Vigila las respuestas de la entidad y las adendas. Úsala antes del cierre, cuando el proceso aún está en proyecto de pliego."
---

# pp-observaciones — Moldear el pliego antes del cierre

Skill **pre-cierre**. El proceso no empieza con el pliego en firme: el proyecto de pliego
(borrador) tiene un periodo de observaciones que es palanca para abrir el espectro o
inclinar la cancha a favor del proponente seleccionado — siempre con fundamento normativo,
jamás difamando.

Resuelve `$PLUGIN` (raíz del plugin) y `<WORKSPACE>` (carpeta del proceso, `SPEC.md §1`).

El proponente desde el cual nos presentamos (proponente único / consorcio / unión temporal)
es el que recomendó `pp-proponente`. Sus capacidades salen del roster
(`references/roster/<empresa>.md`) y del inventario de equipo
(`references/perfiles-equipo.template.md`); no asumas un proponente fijo.

## Cuándo usarla

- El proceso está en **proyecto de pliego** (borrador), con periodo de observaciones abierto.
- Detectamos un requisito que nos deja fuera o nos pone en desventaja indebida.
- Queremos vigilar respuestas de la entidad y adendas antes del cierre.

Si el pliego ya está en firme y no hay periodo de observaciones abierto, dilo y detente:
esta skill no aplica. Para defender/atacar tras el cierre, usa `pp-subsanacion`.

## Qué LEE

- `$PLUGIN/references/subsanacion-observaciones.md` **§1** (doctrina de observaciones).
- `01-pliego/` — proyecto de pliego, anexo técnico, matriz de requisitos, cronograma.
- `02-investigacion/00_ANALISIS_ESTRATEGICO.md` — dónde estamos débiles, qué nos cierra.
- `02-investigacion/03_COMPETIDORES.md` — perfil de competidores y sus fortalezas.
- `references/roster/<empresa>.md` y `references/perfiles-equipo.template.md` — capacidades
  reales del proponente seleccionado (para juzgar qué requisito nos cierra y qué pedir).
- `00-estado/ESTADO.md` — fase, cifras canónicas, P0 abiertos.

## Qué ESCRIBE

- `02-investigacion/19_OBSERVACIONES_PLIEGO.md` — tabla maestra de observaciones.
- `05-anexos/firmar/Carta_observacion_<NN>.md` — cartas listas para radicar (una por
  bloque temático o una consolidada, según convenga).
- Actualiza `00-estado/ESTADO.md` (observaciones radicadas, fecha de respuesta esperada,
  adendas vigentes, P0 nuevos).

## Procedimiento

### 1. Confirmar el reloj

Lee del cronograma del proyecto de pliego: **fecha límite de observaciones** y canal de
radicación (mensaje en SECOP II, correo, portal). Plazo volátil → confírmalo contra el
pliego, nunca lo hardcodees. Si la fecha ya pasó, avisa y detente.

### 2. Diagnosticar el pliego (pliego-sastre y desproporción)

Recorre los habilitantes y criterios buscando:

- **Pliego-sastre** — requisitos tallados a un competidor:
  - Experiencia: códigos UNSPSC irrelevantes, objetos contractuales hiperespecíficos,
    umbrales de valor en SMMLV o de cantidad con cifras "exactas" que solo uno cumple.
  - Equipo: títulos o certificaciones rarísimas, años de experiencia con un piso
    sospechosamente alto, perfiles que calzan con un único proveedor.
  - Financiero: índices de liquidez/endeudamiento/capital de trabajo (RUP) excesivos
    frente al riesgo real del contrato.
  - Certificaciones de marca, normas o membresías que cierran el mercado.
- **Requisitos desproporcionados o ilegales** — exigencias sin relación con el objeto,
  garantías excesivas (garantía de seriedad de la oferta sobredimensionada), ponderaciones
  que premian factores ajenos a la calidad.
- **Plazos imposibles** — cronograma de ejecución o de presentación irreal.
- **UNSPSC irrelevantes** — clasificadores que no corresponden al objeto y nos excluyen.

Cruza cada hallazgo contra `00_ANALISIS_ESTRATEGICO.md` (¿nos cierra a nosotros, el
proponente seleccionado?) y `03_COMPETIDORES.md` (¿abre solo a uno?). Prioriza lo que nos
habilita o nos sube el puntaje.

### 3. Redactar cada observación

Una fila por observación, con cuatro piezas obligatorias:

- **Cláusula citada** — numeral exacto del proyecto de pliego.
- **Fundamento normativo** — `Ley 80/1993` (selección objetiva, pluralidad de oferentes),
  `Ley 1150/2007`, `Ley 1882/2018`, Documentos Tipo de Colombia Compra Eficiente,
  `Decreto 1082/2015`, según el caso. Cita literal del estilo (`estilo.md`). Sin adjetivar
  la norma.
- **Petición concreta** — qué pedimos cambiar y a qué valor (bajar umbral a X, ampliar
  UNSPSC a Y, ampliar plazo a Z, suprimir la certificación W, aclarar el criterio V).
- **Estado de respuesta** — pendiente / respondida / acogida / no acogida.

Tono institucional. Argumenta sobre el pliego y la evidencia pública. **Nunca** nombres al
competidor, nunca difames, nunca politices (`estilo.md`). Pide apertura y proporcionalidad,
no favores.

### 4. Generar las cartas

Carta por bloque (o consolidada) en `05-anexos/firmar/`: encabezado al proceso y entidad,
identificación del observante (figura del proponente seleccionado), una observación por
sección con su cita, fundamento y petición, cierre formal. Lista para radicar por el canal
del cronograma.

### 5. Vigilar respuestas y adendas

Tras radicar, monitorea el portal:

- **Documento de respuestas** de la entidad → registra acogida/no acogida por observación
  en la tabla.
- **Adendas** → pueden correr fechas, cambiar requisitos o el presupuesto. Cada adenda
  reabre el análisis: actualiza cifras canónicas en `ESTADO.md`, marca P0 si una adenda
  nos afecta, y descarga la adenda a `01-pliego/`.

## Salida — tabla maestra

`02-investigacion/19_OBSERVACIONES_PLIEGO.md`:

| # | Observación | Cláusula | Fundamento normativo | Petición | Respuesta entidad |
|---|---|---|---|---|---|
| 1 | … | num. X | Ley 80/1993 … | … | pendiente |

Cierra con: fecha límite de observaciones, fecha de radicación, adendas vigentes y su
efecto, y los P0 que abrió esta fase (con dueño y fecha).

## Reglas

- **Plazos volátiles** del cronograma del proceso, confirmados en runtime. Nunca hardcodear.
- **Cero invención**: requisito o cifra no confirmada → `[VERIFICAR]` con dueño y fecha.
- **Sin difamar**: observaciones a la cancha, no a personas ni competidores nombrados.
- **Archivar todo** con fecha y acuse de recibo del portal (`subsanacion-observaciones.md §3`).
- Tras radicar y tras cada adenda, **actualiza `00-estado/ESTADO.md`**.
- Esta skill **no** subsana ni observa el informe de evaluación: eso es `pp-subsanacion`.
