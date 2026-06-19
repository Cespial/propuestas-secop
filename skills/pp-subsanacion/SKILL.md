---
name: pp-subsanacion
description: "Gestiona la fase post-envío: responde requerimientos de subsanación dentro del término legal (sólo lo subsanable: lo que no asigna puntaje ni mejora la oferta; el precio no se subsana), y redacta observaciones al informe de evaluación para defender nuestro puntaje y cuestionar con fundamento la habilitación o el puntaje de competidores. Úsala cuando la entidad publica el informe de evaluación y abre traslado."
---

# pp-subsanacion — Defensa post-envío

Skill POST-envío. Corre **después** de `pp-cierre`, cuando la entidad publica el informe de
evaluación y abre el traslado. Dos frentes: subsanar lo nuestro y observar el informe.
Lee siempre primero `$PLUGIN/references/SPEC.md`.

La oferta defendida es la del **proponente seleccionado** (proponente único / consorcio / unión
temporal) que recomendó `pp-proponente` y que se cargó en SECOP II. Toda referencia a "nosotros"
o "nuestro puntaje" es la del proponente que se presentó en este proceso.

## Invocación — insumos mínimos

- **Informe de evaluación** publicado (PDF / SECOP II). Suele llegar a `01-pliego/` o por ruta dada.
- **Plazo del traslado**: fecha y hora absolutas `YYYY-MM-DD HH:MM`, días **hábiles** del
  cronograma. Plazo perentorio: vencido, se pierde el derecho. Convierte cualquier plazo relativo.
- **Lo que ya presentamos**: `04-propuesta/` y `05-anexos/` (la oferta cargada en SECOP II).

Si falta el informe o el plazo, pregunta UNA vez. No improvises el término: confírmalo contra
el cronograma del proceso o el acto que abre el traslado.

## Qué LEE

- `$PLUGIN/references/subsanacion-observaciones.md` §2 — doctrina de respuesta y observaciones.
- `$PLUGIN/references/causales-rechazo.md` §1 — frontera subsanable vs no subsanable.
- El **informe de evaluación** (requerimientos a nosotros + puntajes y habilitación de todos).
- `04-propuesta/` y `05-anexos/` — para localizar el documento que ya existía a la fecha de cierre.
- `00-estado/ESTADO.md` — cifras canónicas, figura del proponente, qué se cargó.
- Datos del proponente: tomar del roster (`references/roster/<empresa>.md`) y de
  `references/perfiles-equipo.template.md` para sustentar habilitantes ante un requerimiento.

## Qué ESCRIBE

- `02-investigacion/20_SUBSANACION.md` — bitácora única de la fase:
  - Cada requerimiento a nosotros con su respuesta y el soporte que la sustenta.
  - Observaciones propias (defensa de nuestro puntaje) y a competidores (causal + evidencia).
- Documentos listos para cargar (oficio de subsanación, escrito de observaciones), en
  `05-anexos/` o `05-anexos/firmar/` si requieren firma del representante legal.
- `00-estado/ESTADO.md` — registra la fase, el plazo duro como P0 con fecha y hora, y el cierre.

## Frente 1 · Responder requerimientos de subsanación

Regla dura (PLAYBOOK + `causales-rechazo.md` §1, en línea con el Decreto 1082/2015): solo es
subsanable lo que **ya existía a la fecha de cierre y no mejora la oferta ni asigna puntaje**.
Subsanar es **acreditar**, no **completar**.

- **Subsanable**: documento que existía y se omitió cargar o quedó ilegible; corrección de error
  formal; acreditación de un requisito habilitante (no puntuable) que ya se cumplía al cierre
  (p. ej. RUP vigente, garantía de seriedad, capacidad financiera).
- **NO subsanable**: el **precio** y todo lo **puntuable**; requisitos que nacen después del
  cierre; cambiar la oferta para mejorarla. Si el requerimiento pide algo no subsanable, no se
  responde subsanando: se observa o se asume la consecuencia.

Procedimiento:

1. Lista cada requerimiento literal del informe con su fundamento (qué falta, qué norma/cláusula).
2. Clasifica subsanable / no subsanable contra `causales-rechazo.md` §1. Marca `[VERIFICAR]`
   las dudosas con dueño.
3. Para cada subsanable, localiza en `04-propuesta/`/`05-anexos/` el soporte que prueba existencia
   a la fecha de cierre (fecha del documento, sello, radicado). Si no existía al cierre, dilo claro.
4. Redacta el oficio de respuesta: por punto, qué se acredita y con qué folio/anexo. Tono
   institucional, sin admitir incumplimientos de fondo.
5. Verifica que la respuesta entra **dentro del término** y por el canal electrónico de SECOP II.

## Frente 2 · Observaciones al informe de evaluación

Dos objetivos: defender nuestro puntaje y cuestionar con fundamento el de competidores. Tono
institucional, fundado en pliego y norma; nunca difamatorio (estilo: no nombrar para denigrar).

- **Defensa propia**: si bajaron mal nuestro puntaje o nos declararon no habilitados, observa con
  la cláusula del pliego y el folio de la oferta que prueba lo contrario. Pide reconsideración.
- **Observación a competidores** — siempre causal + evidencia verificable del propio informe o de
  fuentes públicas (SECOP, RUP, certificados):
  - Experiencia que no cumple el habilitante (objeto/UNSPSC, valor en SMMLV, vigencia, % de participación).
  - Oferta artificialmente baja: pedir requerimiento de aclaración de costos (no afirmar fraude).
  - Documentos faltantes o requisitos puntuables que pretenden subsanarse (no procede).
  - Inhabilidades, RUP desactualizado, certificaciones que no soportan el puntaje asignado.
- Cada observación cita la cláusula exacta del pliego y pide a la entidad un pronunciamiento.
  Sin adjetivos valorativos sobre el competidor; el hecho y la norma hablan.

## Salida y handoff

- Consolida todo en `02-investigacion/20_SUBSANACION.md` y deja los documentos cargables listos.
- En `00-estado/ESTADO.md`: el plazo del traslado es **P0 con fecha y hora dura**; márcalo
  cerrado solo cuando se confirme la carga en SECOP II. Registra qué se subsanó y qué se observó.
- Reporta al usuario: requerimientos respondidos, observaciones presentadas, plazo y canal.

## Reglas

- **El precio no se subsana.** Lo puntuable tampoco. Subsanar acredita lo preexistente, no mejora.
- **Plazo perentorio**: anúncialo primero; si quedan <24h, prioriza subsanación sobre observaciones.
- **Cero invención**: toda observación a competidor se apoya en evidencia citable; sin prueba, no va.
- **Tono institucional**: sin difamar, sin politizar, sin nombrar competidores para denigrar.
- **Cifras canónicas**: reusa las de `ESTADO.md`; no recalcules valores de la oferta ya enviada.
