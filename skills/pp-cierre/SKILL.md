---
name: pp-cierre
description: "Cierre y empaque para portal: corre las 7 capas de QA del playbook, construye el PDF/A final desde el HTML (Playwright) con QA visual página por página delegando en pdf-deliverable, finaliza la matriz de cumplimiento en Excel, recorre el checklist pre-envío (SECOP II), empaca el ZIP de entregables (solo lo cliente-facing, sin dossiers internos) y emite un resumen WhatsApp. Úsala como paso final, una vez triangulada la propuesta."
---

# pp-cierre — Paso 10 · F4 Cierre

Empaque y entrega para portal. Operacionaliza PLAYBOOK §5.1, §6 y §11.
Es el paso final del pipeline. Corre **solo** cuando la propuesta ya está triangulada
(paso 9, `pp-triangulacion`). Lee siempre primero `references/SPEC.md`.

## Al empezar

- Lee `00-estado/ESTADO.md`: confirma fase = F4, deadline absoluto, cifras canónicas, P0.
- Confirma el proponente seleccionado (figura: proponente único / consorcio / unión temporal)
  que recomendó `pp-proponente`; los datos del proponente se toman del roster
  (`references/roster/<empresa>.md`) y de `references/perfiles-equipo.template.md`.
- Lee `02-investigacion/16_TRIANGULACION.md` y `15_QA_EDITORIAL_CAPA3.md`: si hay hallazgos
  P0 abiertos, no cierres. Repórtalos al usuario primero.
- Resuelve `<id>` del proceso y `<slug>` del workspace (SPEC §1).

## Insumos que LEE

- `00-estado/ESTADO.md` — fase, cifras canónicas, P0 abiertos.
- `04-propuesta/Propuesta_<id>.html` — HTML maestro ensamblado.
- `04-propuesta/sections/*.html`, `04-propuesta/assets/diagramas/*.svg`, `04-propuesta/styles.css`.
- `03-matriz/06_MATRIZ_AUDITORIA.md` — mapeo requisito→sección y estados.
- `02-investigacion/15_QA_EDITORIAL_CAPA3.md`, `16_TRIANGULACION.md` — hallazgos pendientes.
- `references/checklist-pre-envio.md` — checklist final SECOP II.
- `scripts/build_pdf.py`, `scripts/build_docx.py`, `scripts/generar_matriz_cumplimiento.py`.
- `references/docx-convention.md` — convención del Word formal (Arial, justificado, foliado).

## Salidas que ESCRIBE

Por defecto se entregan **DOS** versiones del documento técnico (decisión de producto):

- `out/Propuesta_<id>.pdf` — **PDF de diseño** (branded, diagramas SVG), objetivo PDF/A-1b.
- `out/Propuesta_<id>.docx` — **Word formal** (Arial, justificado, interlineado 1.5, portada,
  tabla de contenido, encabezado/pie con foliado). Es el entregable editable. Siempre se genera,
  salvo que el pliego prohíba expresamente el formato editable.
- `03-matriz/Matriz_Cumplimiento_<id>.xlsx` — matriz regenerada con mapeo definitivo.
- `out/<slug>.zip` — paquete de entregables cliente-facing.
- `out/SHA256SUMS.txt` — sumas de los archivos finales.
- `05-anexos/firmar/` — ítems del checklist que quedan como acción humana.
- Actualiza `00-estado/ESTADO.md` al terminar.

## Subagentes / skills / workflows que invoca

- Workflow `workflows/qa-multicapa.js` — corre las 7 capas de QA (PLAYBOOK §6).
- Skill `pdf-deliverable` — QA visual página por página del PDF **y del DOCX** (delegado, obligatorio).

---

## 1. QA multicapa (7 capas)

Lanza el workflow sobre el documento ensamblado:

```bash
node "$PLUGIN/workflows/qa-multicapa.js" \
  --workspace "<WORKSPACE>" \
  --html "04-propuesta/Propuesta_<id>.html" \
  --matriz "03-matriz/06_MATRIZ_AUDITORIA.md"
```

Cubre las 7 capas del PLAYBOOK §6: auto-revisión, par técnico, editor jefe (capa 3),
cumplimiento (matriz), legal, visual y aprobación del representante legal. La capa 7
(firma) queda como acción humana en `05-anexos/firmar/`. Recoge el conteo de hallazgos
por prioridad antes de empacar.

## 2. Gate de gaps — bloqueante

Antes de generar cualquier entregable:

- Revisa la matriz. Si hay estado `gap`/`[X]` o quedan `[VERIFICAR]` en el HTML, **NO empaques**.
- Alerta al usuario PRIMERO con la lista exacta: requisito, sección, dueño, qué falta.
- Espera confirmación o el cierre del gap. No hay envío con habilitantes abiertos (PLAYBOOK §8).

```bash
grep -rn "\[VERIFICAR\]" "<WORKSPACE>/04-propuesta/" || echo "Sin [VERIFICAR] pendientes"
```

## 3. Build de los DOS entregables + QA visual

Ambos se generan desde el **mismo HTML maestro ensamblado**, así no hay divergencia de contenido.

**(a) PDF de diseño** — Playwright Chromium (formato Letter, márgenes por CSS):

```bash
python3 "<WORKSPACE>/scripts/build_pdf.py" \
  "<WORKSPACE>/04-propuesta/Propuesta_<id>.html" \
  "<WORKSPACE>/out/Propuesta_<id>.pdf"
```

**(b) Word formal** — `build_docx.py` (Arial, justificado, portada, TOC, encabezado/pie con
foliado). Pásale un `meta.json` con los datos del proceso para portada/encabezado/pie:

```bash
python3 "<WORKSPACE>/scripts/build_docx.py" \
  "<WORKSPACE>/04-propuesta/Propuesta_<id>.html" \
  "<WORKSPACE>/out/Propuesta_<id>.docx" \
  --meta "<WORKSPACE>/04-propuesta/meta.json" \
  --css  "<WORKSPACE>/04-propuesta/styles.css"
```

`meta.json`: `entidad`, `proceso`, `objeto`, `proponente` (del proponente que fijó
`pp-proponente` en `ESTADO.md`), `ciudad`, `fecha`, `confidencial`, `logo` (opcional).
La convención de formato y cómo sobreescribirla por exigencia del pliego están en
`references/docx-convention.md`. Si el pliego exige fuente/tamaño/interlineado distintos
(p. ej. Times 12 o A4), ajústalos ahí antes de construir.

- **Delega el QA visual en la skill `pdf-deliverable`** para **ambos** archivos: revisión
  página por página de overflows, viudas/huérfanas, typos, fechas, foliación, que el cuerpo
  vaya **justificado** y en **Arial**, que portada/TOC/encabezado/pie estén correctos, y que
  **toda figura del PDF aparezca también en el DOCX** (no como placeholder). No declares
  ningún archivo listo sin esa pasada.
- Tras abrir el DOCX en Word, **actualizar los campos** (TOC y «Página X de Y») con `Ctrl+E`
  → o clic derecho → Actualizar campos. El documento ya pide la actualización al abrir.
- Objetivo **PDF/A-1b** para el PDF cargado a SECOP II.
- Si el QA visual encuentra defectos: corrige en `sections/`, reensambla y reconstruye **los dos**.

## 4. Matriz de cumplimiento final (Excel)

Regenera la matriz con el mapeo definitivo requisito→sección (página del PDF):

```bash
python3 "<WORKSPACE>/scripts/generar_matriz_cumplimiento.py" \
  --salida "<WORKSPACE>/03-matriz/Matriz_Cumplimiento_<id>.xlsx"
```

Cada requisito habilitante y de evaluación queda mapeado a su sección y página, con estado
`cubierto`. Cuenta `X de N requisitos cubiertos` para el resumen final.

## 5. Checklist pre-envío

Recorre `references/checklist-pre-envio.md` ítem por ítem (habilitantes jurídicos,
financieros, técnicos; documento técnico; QA; carga SECOP II):

- Marca cada ítem cubierto contra el contenido real del workspace.
- Los ítems no aplicables: justifícalos como N/A explícito.
- Los que requieren mano humana (garantía de seriedad, cartas con membrete, manifestaciones,
  firma del representante legal) quedan listados como acción pendiente y, si hay plantilla,
  copiados a `05-anexos/firmar/`.

## 6. ZIP de entregables — solo cliente-facing

Empaca **únicamente** lo que se carga al portal:

```bash
cd "<WORKSPACE>/out" && zip -j "<slug>.zip" \
  "Propuesta_<id>.pdf" \
  "../03-matriz/Matriz_Cumplimiento_<id>.xlsx" \
  "Propuesta_<id>.docx" 2>/dev/null
# + anexos requeridos por el pliego desde 05-anexos/
```

- **NUNCA** incluyas dossiers internos: `02-investigacion/*`, dossier de competidores,
  inteligencia del decisor, notas de estrategia (SPEC §6 confidencialidad).
- Solo PDF (diseño), DOCX (Word formal), matriz Excel y los anexos exigidos por el pliego.
- Naming con la fecha del deadline (`YYYY-MM-DD`) en el `<slug>` si ayuda a versionar.

## 7. Sumas SHA-256

Registra la integridad de los archivos finales:

```bash
cd "<WORKSPACE>/out" && shasum -a 256 *.pdf *.docx *.zip > SHA256SUMS.txt 2>/dev/null
shasum -a 256 "<WORKSPACE>/03-matriz/Matriz_Cumplimiento_<id>.xlsx" >> "<WORKSPACE>/out/SHA256SUMS.txt"
```

## 8. Resumen WhatsApp (imprimir, no a archivo)

Emite al usuario, en texto plano, sin emojis decorativos:

- **Cliente / proceso**: convocante + id.
- **Proponente**: figura y empresa(s) del roster con que nos presentamos.
- **ZIP**: ruta absoluta del paquete.
- **Deadline**: fecha absoluta `YYYY-MM-DD` + hora de cierre.
- **Diferenciador**: la tesis en una frase.
- **Cobertura**: `X de N requisitos cubiertos`.
- **Gaps**: `[VERIFICAR]` o gaps residuales (idealmente cero tras el gate).
- **Próximo paso**: firmas pendientes en `05-anexos/firmar/` y carga preliminar SECOP II T-1.

## Al terminar

Actualiza `00-estado/ESTADO.md`: fase = F4 cerrada, ruta del ZIP y del PDF, conteo de
cobertura, sumas SHA-256 registradas, acciones humanas pendientes (firmas), próximo paso
(carga preliminar SECOP II T-1, envío final mínimo 4 h antes del cierre).
