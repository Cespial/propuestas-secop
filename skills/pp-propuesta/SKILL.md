---
name: pp-propuesta
description: "Producción del documento TÉCNICO-METODOLÓGICO ultra-exhaustivo: arma el plan editorial (índice de 18-25 secciones, tesis vinculante, 3 ejes, paleta visual diferenciada), monta la infraestructura HTML (esqueleto con una sección por página + styles.css + scripts assemble/build), y lanza una flota de redactores en paralelo por afinidad temática (cero conflictos: un archivo por sección) más un diseñador de diagramas SVG. Incluye cronograma y plan de trabajo. NO construye la oferta económica (la hace pp-economica) ni la matriz de riesgos contractuales (la hace pp-matriz). Úsala para escribir la propuesta una vez cerrados los bloqueantes P0."
---

# pp-propuesta — Producción técnico-metodológica (F3)

Paso 7 del pipeline. Corazón de la redacción (PLAYBOOK §4.3, §5).
Convierte investigación + matriz en el documento técnico-metodológico ensamblado.
Lee siempre primero `references/SPEC.md` (contrato de carpetas y salidas).

## Foco de esta skill — qué SÍ y qué NO

pp-propuesta produce el **documento técnico-metodológico**: plan editorial, infraestructura
HTML, flota de redactores, diagramas SVG y ensamblaje. Su entregable es la propuesta técnica
en `04-propuesta/` (HTML maestro + sections + diagramas).

**Cronograma y plan de trabajo SIGUEN aquí** — son parte de la narrativa técnica (secciones
de plan operativo y cierre).

NO es responsabilidad de esta skill:

- **Oferta económica** (costos, AIU/factor, precio, tope vs presupuesto, precio que maximiza
  el puntaje). La construye **`pp-economica`** (paso 7b) en `04-propuesta/economica/`. Donde la
  narrativa técnica necesite referirse al valor, **delega** y no inventa cifras de precio.
- **Matriz de riesgos contractuales** (Decreto 1082/2015, asignación contratante/contratista). La
  produce **`pp-matriz`** (paso 6). pp-propuesta solo **redacta la narrativa** del plan de
  gestión de riesgos del proyecto, **referenciando** esa matriz (no la recalcula ni la duplica).

## Gate de entrada — NO redactar con P0 abiertos

Anti-patrón duro (PLAYBOOK §8): empezar a redactar antes de cerrar la figura jurídica
del proponente y los habilitantes. Antes de lanzar la flota:

- Lee `00-estado/ESTADO.md`. Verifica veredicto **GO** o **GO-CONDICIONADO**.
- Confirma que NO quedan P0 abiertos (figura jurídica del proponente, aliado, UNSPSC, financiero, equipo).
- Confirma que `pp-proponente` ya recomendó desde qué empresa o figura (proponente único /
  consorcio / unión temporal) se presenta. Toda la narrativa se redacta en nombre del
  **proponente seleccionado**.
- Si quedan P0: DETENTE. Repórtalos al usuario y no lances redactores.

## Insumos que LEE

Rutas relativas al `<WORKSPACE>`. Todas obligatorias para calibrar la redacción:

- `00-estado/ESTADO.md` — fase, veredicto, cifras canónicas, P0, proponente seleccionado.
- `02-investigacion/00_ANALISIS_ESTRATEGICO.md` — objeto, estructura esperada, criterios.
- `02-investigacion/10_VALOR_AGREGADO.md` — tesis vinculante y 3 ejes diferenciadores.
- `02-investigacion/11_GAP_PERFILES.md` — equipo nominal disponible.
- `03-matriz/06_MATRIZ_AUDITORIA.md` — capítulos exigidos vs estado real.
- `03-matriz/` — matriz de riesgos contractuales (Dto. 1082/2015) generada por `pp-matriz`;
  insumo de SOLO LECTURA para la narrativa del plan de riesgos (no se modifica aquí).
- `$PLUGIN/references/estilo.md` — voz, vocabulario obligatorio/prohibido, cifras.
- `$PLUGIN/references/roster/<empresa>.md` (ficha de capacidades del proponente elegido, derivada
  de `references/ficha-empresa.template.md`) y `$PLUGIN/references/perfiles-equipo.template.md`
  — datos del proponente.
- `$PLUGIN/references/templates/styles.css` — design system (clases disponibles).

## Salidas que ESCRIBE

- `02-investigacion/14_PLAN_EDITORIAL.md` — índice maestro, tesis, ejes, voz, paleta, plan QA.
- `04-propuesta/ESTRUCTURA_DOCUMENTO_TECNICO.md` — mapa sección→archivo→redactor.
- `04-propuesta/styles.css` — copiado de templates y ajustado a la paleta del proceso.
- `04-propuesta/Propuesta_<id>.html` — esqueleto maestro y, tras ensamblar, documento completo.
- `04-propuesta/sections/sNN-slug.html` — inner HTML por sección (uno por redactor).
- `04-propuesta/assets/diagramas/DNN_slug.svg` — diagramas vectoriales.

NO escribe en `04-propuesta/economica/` — ese directorio es de `pp-economica`.

## Paso 7.1 · Plan editorial PRIMERO (PLAYBOOK §4.3)

Diseñar antes de escribir una sola línea. Escribe `02-investigacion/14_PLAN_EDITORIAL.md`:

- **Índice maestro** de 18-25 secciones, con páginas estimadas por sección y `id` `sNN-slug`.
- **Tesis vinculante** — una frase, máximo 8 palabras, extraída de `10_VALOR_AGREGADO.md`.
- **3 ejes narrativos** — rigor metodológico · alineación institucional · capacidad técnica única.
- **Voz y vocabulario** — obligatorio vs prohibido, copiado literal de `references/estilo.md`.
- **Paleta diferenciada** — colores y tipografía distintos de propuestas previas al mismo cliente
  (anti-patrón §8: reusar ADN visual). Declara los hex elegidos.
- **Plan QA** — 5-7 capas (PLAYBOOK §6); marca cuáles corre `pp-pulido` y `pp-cierre`.

El índice incluye **cronograma y plan de trabajo** como secciones técnicas. NO incluye sección
de oferta económica: esa la maqueta `pp-economica` en `04-propuesta/economica/` y se referencia,
no se redacta aquí.

Deriva de ahí `04-propuesta/ESTRUCTURA_DOCUMENTO_TECNICO.md`: tabla
`id · slug · título · páginas · redactor (W1..W9) · insumos canónicos · diagramas`.

## Paso 7.2 · Infraestructura ANTES de redactar (PLAYBOOK §5.1)

Permite paralelizar sin conflictos y regenerar el PDF en segundos:

```bash
# styles.css ya copiado por el orquestador; reajusta la paleta a la del plan editorial
# (los scripts assemble.py, build_pdf.py y build_docx.py viven en <WORKSPACE>/scripts/)
ls "<WORKSPACE>/scripts/"{assemble.py,build_pdf.py,build_docx.py}
ls "<WORKSPACE>/04-propuesta/styles.css"
```

> **Doble entregable.** El mismo HTML maestro produce DOS salidas en F4 (`pp-cierre`): el
> **PDF de diseño** (`build_pdf.py`) y el **Word formal** (`build_docx.py`, Arial/justificado/
> foliado — ver `references/docx-convention.md`). Para que el Word mapee bien, **escribe HTML
> semántico**: títulos con `<h2>/<h3>`, párrafos en `<p>`, listas en `<ul>/<ol>`, tablas reales
> con `<th>` en la cabecera (y `data-caption` para la leyenda), evidencias con `.callout`/
> `.evidence`, métricas con `.kpi`, y diagramas como `<svg>` autocontenido (sin `<img>`). No
> metas contenido sustantivo dentro de imágenes: lo que quede solo en el diseño no llega al Word.
> Crea también `04-propuesta/meta.json` (entidad, proceso, objeto, proponente del `ESTADO.md`,
> ciudad, fecha, confidencial) para la portada/encabezado/pie del DOCX.

Crea `04-propuesta/Propuesta_<id>.html`: un `<section class="page" id="sNN-slug">` por
página, en el orden del índice, cada una con un comentario `<!-- [REDACTAR: ...] -->`
que describe el contenido esperado. Sin contenido aún. Los `id` deben casar con el patrón
de `assemble.py` (`s\d{2}-[a-z0-9-]+`) o el ensamblaje los ignora.

Clases del design system disponibles (no inventar otras): `.lead`, `.callout`,
`.callout.evidence`, `.callout.tech`, `.kpi-row`/`.kpi`, `.cols-2`/`.cols-3`,
`.tag` (variantes `warn`/`ok`/`tech`), `.signature` (`.name`/`.role`),
`.diagram-placeholder`, `.page-dark`.

## Paso 7.3 · Flota de redactores en paralelo (PLAYBOOK §5.2)

Lanza el workflow `workflows/redaccion-paralela.js`. Distribuye por afinidad temática,
no por número de páginas. Cero conflictos: cada redactor escribe UN archivo distinto.
Pipeline por sección: write → auto-QA (capa 1).

| Redactor | Foco | Secciones típicas |
|---|---|---|
| W1 | Apertura | Portada · Carta · Resumen ejecutivo · Comprensión del objeto |
| W2 | Producto | Modelo del cliente · Matriz hallazgo→decisión · Arquitectura del producto |
| W3 | Jurídico-institucional | Perfil del proponente · Experiencia y capacidad técnica |
| W4 | Metodológico | Framework propio · Plan de análisis y triangulación |
| W5 | Plan operativo | Instrumentos · Plan de campo · Muestreo · Ética · Cronograma · Plan de trabajo |
| W6 | Tecnología | Arquitectura técnica · Diferenciadores tech · Transferencia |
| W7 | Equipo | Equipo extendido · Grupos de investigación |
| W8 | Calidad/Gobernanza | Calidad institucional · Plan de riesgos (narra la matriz de pp-matriz) · PI · Confidencialidad · Gobernanza |
| W9 | Cierre | Cronograma · Manifestaciones formales · Anexo de soportes |

Cada redactor escribe `inner HTML` (sin tags `<section>`) a `sections/sNN-slug.html`.
El subagente usado es `agents/redactor-tecnico`.

Ningún redactor escribe la oferta económica: si una sección remite al precio, inserta un
`[VERIFICAR: precio definido por pp-economica]` y no inventa cifras.

### Prompt de cada redactor — autocontenido (PLAYBOOK §5.3, §13)

El subagente no comparte memoria con el padre. Cada prompt incluye:

- **Rol y misión** — qué secciones redacta y por qué.
- **Insumos canónicos con rutas absolutas** — los `02-investigacion/*.md` que debe leer.
  Para el plan de riesgos, también la matriz de riesgos contractuales de `03-matriz/`.
- **Datos críticos explícitos** — cifras canónicas (presupuesto, SMMLV, plazos, universos),
  fechas absolutas, nombres, resoluciones. Copiados de `ESTADO.md`, idénticos en todo el doc.
  Los datos del proponente (razón social, NIT, RUP, equipo) se toman del roster
  (`references/roster/<empresa>.md`) y de `perfiles-equipo.template.md`, no se inventan.
- **Voz y palabras prohibidas literales** — de `references/estilo.md` (sin "transformación
  disruptiva", sin nombrar competidores, sin frases de marketing, sin emojis).
- **CSS disponible** — la lista de clases del Paso 7.2; prohíbe inventar clases.
- **Leer el esqueleto HTML antes** de escribir, para que los headers casen.

### Reglas de oro por sección (PLAYBOOK §13)

- Abre con `.lead` que enuncia la tesis local.
- Cierra con `.callout.evidence` que resume el aporte verificable.
- Cada cifra trazable a una fuente; lo no confirmado va con tag `[VERIFICAR]` visible.
- Marca `<div class="diagram-placeholder" data-diagram="DNN_slug">` donde irá un SVG.

## Paso 7.4 · Diagramas SVG

Tras la redacción, lanza el subagente `agents/disenador-diagramas`:

- Genera SVGs vectoriales (4-15 KB cada uno, sin imágenes embebidas, sin scripts).
- Paleta y tipografía consistentes con `04-propuesta/styles.css`.
- Salida `04-propuesta/assets/diagramas/DNN_slug.svg`.
- Inyecta cada SVG reemplazando el `.diagram-placeholder` correspondiente en su sección.

## Paso 7.5 · Ensamblaje

```bash
python3 "<WORKSPACE>/scripts/assemble.py" "<WORKSPACE>/04-propuesta/Propuesta_<id>.html"
```

Reemplaza el inner HTML de cada `<section id="sNN-slug">` con su archivo en `sections/`.
Las secciones sin archivo conservan el placeholder `[REDACTAR: ...]` (build parcial).
No genera el PDF aquí — eso lo hace `pp-cierre` con `build_pdf.py` tras el QA.

## Cierre — actualiza ESTADO.md

Al terminar, refleja en `00-estado/ESTADO.md`:

- Fase: F3 Producción — propuesta técnica ensamblada (PDF pendiente de QA).
- Hallazgos P0: secciones aún sin redactar, `[VERIFICAR]` abiertos, diagramas faltantes,
  oferta económica pendiente (responsabilidad de `pp-economica`).
- Cifras canónicas usadas (confirmar que coinciden con la matriz).
- Próximo paso: `pp-economica` (oferta económica, paso 7b) y luego `pp-pulido` (QA capa 3).
