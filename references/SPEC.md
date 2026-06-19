# SPEC — Contrato compartido del plugin `propuestas-secop`

> Todas las skills, subagentes y workflows leen este archivo. Define la estructura
> de carpetas, el contrato de entradas/salidas por fase, el naming, y los insumos
> del knowledge base. Si una skill produce o consume un archivo, está declarado aquí.

Fuente doctrinal: `references/PLAYBOOK.md` (PLAYBOOK de propuestas públicas v1.0).
El plugin operacionaliza ese playbook. Ante conflicto, gana el PLAYBOOK.

El ground-truth de capacidades **no es un proponente fijo**: es el roster de fichas en
`references/roster/*.md` (una ficha por empresa, derivada de
`references/ficha-empresa.template.md`) más el inventario de equipo en
`references/perfiles-equipo.template.md`. El plugin elige desde QUÉ empresa o figura
(proponente único / consorcio / unión temporal) presentarse mediante la skill
`pp-proponente`, **antes** de evaluar cumplimiento. Donde este documento asuma un
proponente, se refiere al **proponente que recomendó `pp-proponente`**.

---

## 1. Workspace del proceso

Cada convocatoria vive en una carpeta de proceso. Estructura canónica (PLAYBOOK §1):

```
<WORKSPACE>/
├── 00-estado/
│   ├── ESTADO.md                # tablero vivo: fase actual, GO/NO-GO, P0 abiertos, próximos pasos
│   └── decisiones.md            # log append-only de decisiones con fecha y razón
├── 01-pliego/                   # pliego oficial, anexo técnico, adendas, formatos, ficha
├── 02-investigacion/            # dossiers numerados 00_..NN_ (uno por dimensión)
├── 03-matriz/                   # matriz de auditoría + matriz de cumplimiento (md + xlsx)
├── 04-propuesta/
│   ├── Propuesta_<id>.html      # HTML maestro (esqueleto con <section id="sNN-slug">)
│   ├── Propuesta_<id>.pdf        # salida de diseño (branded, build_pdf.py)
│   ├── Propuesta_<id>.docx       # salida Word formal (Arial/justificado/foliado, build_docx.py)
│   ├── meta.json                # datos del proceso para portada/encabezado/pie del DOCX
│   ├── sections/                # un archivo por sección: sNN-slug.html (inner HTML)
│   ├── assets/diagramas/        # SVGs DNN_slug.svg
│   └── styles.css               # copiado de references/templates/styles.css y ajustado
├── 05-anexos/                   # CVs, certificados, RUP, EEFF, garantías, cartas, manifestaciones
│   └── firmar/                  # documentos que requieren firma física/humana
├── scripts/                     # assemble.py, build_pdf.py, build_docx.py, generar_matriz_*.py (de templates/)
├── out/                         # entregables finales: PDF, DOCX, ZIP
└── README.md                    # mapa maestro: tesis vigente, decisiones P0, riesgos
```

### Resolución del WORKSPACE

1. Si el usuario da una carpeta, úsala.
2. Si está dentro de `<ruta de convocatorias del usuario>/...`, crea el proceso ahí.
3. Si no, crea `./<slug>/` en el cwd y avisa la ruta absoluta.

Naming del workspace: `<cliente>-<proyecto> (<n>) - <monto>` cuando se conoce el monto
(estilo PLAYBOOK), o `<cliente>_<id-proceso>` si no. Cliente normalizado: lowercase,
sin acentos, sin espacios → guion bajo. Ejemplo: `<entidad>_<id-proceso>`.

---

## 2. Fases y skills (pipeline)

| # | Fase PLAYBOOK | Skill | Entrada | Salida principal |
|---|---|---|---|---|
| 0 | Orquestación | `pp-licitacion` | fuente del pliego, deadline | dirige todas las fases; mantiene `00-estado/ESTADO.md` |
| 0b | Selección del proponente | `pp-proponente` | roster + figura del pliego | `02-investigacion/00b_PROPONENTE.md` (empresa(s) del roster y figura recomendada: único / consorcio / UT) |
| 1 | F1 Descubrimiento — gate | `pp-elegibilidad` | pliego + proponente elegido | `02-investigacion/00_ANALISIS_ESTRATEGICO.md` + `05_DICTAMEN_JURIDICO_PROPONENTE.md` + veredicto **GO / NO-GO / GO-CONDICIONADO** |
| 2 | F1 — inteligencia | `pp-inteligencia` | pliego, análisis estratégico | `02-investigacion/01_..04_*.md` (cliente, beneficiario, competidores, decisor) |
| 3 | F1 — investigación profunda | `pp-investigacion-profunda` | dimensiones abiertas | `02-investigacion/07_..13_*.md` (metodológico, normativo, producto, aliado) vía `/deep-research` |
| 4 | F1/F2 — valor agregado | `pp-valor-agregado` | inteligencia + KB capacidades | `02-investigacion/10_VALOR_AGREGADO.md` (ejes diferenciadores mapeados a criterios puntuables con puntos proyectados) |
| 4b | F2 — puntaje y pWin | `pp-puntaje` | criterios del pliego + competidores + valor agregado | `02-investigacion/12_MODELO_PUNTAJE.md` (modalidad, factores, valor esperado del puntaje económico, pWin, punto marginal más barato) |
| 5 | F2 — equipo | `pp-equipo` | equipo mínimo del pliego + KB perfiles + CVs reales | `02-investigacion/11_GAP_PERFILES.md` + CV-anexos generados + puntaje por equipo adicional |
| 6 | F2 — matriz | `pp-matriz` | pliego + todo lo anterior | `03-matriz/06_MATRIZ_AUDITORIA.md` + `03-matriz/Matriz_Cumplimiento.xlsx` + matriz de riesgos Dto. 1082 |
| 7 | F3 — producción | `pp-propuesta` | matriz + investigación + plan editorial | `04-propuesta/` completa (HTML maestro + sections + diagramas). Delega la económica en `pp-economica` |
| 7b | F3 — económica | `pp-economica` | presupuesto oficial + costos + modelo de puntaje | `04-propuesta/economica/` (desglose_costos.xlsx + modelo_economico.md); precio óptimo vs tope y vs puntaje |
| 8 | F3 — pulido | `pp-pulido` | propuesta ensamblada | `02-investigacion/15_QA_EDITORIAL_CAPA3.md` + correcciones (incluye lente de causal de rechazo) |
| 9 | F3 — triangulación | `pp-triangulacion` | propuesta + dossiers | `02-investigacion/16_TRIANGULACION.md` (datos + conclusiones + vigencia normativa) |
| 9b | F3 — red-team | `pp-red-team` | propuesta + pliego + causales | `02-investigacion/17_RED_TEAM.md` (evaluador hostil: ¿nos rechazan? veredicto enviable/causal abierta) |
| 10 | F4 — cierre | `pp-cierre` | propuesta final | `out/` (PDF/A de diseño + DOCX Word formal + ZIP) + checklist pre-envío + resumen WhatsApp |

Las skills son invocables sueltas o vía el orquestador. Cada una **lee `00-estado/ESTADO.md`
al empezar y lo actualiza al terminar** (fase, hallazgos P0, próximo paso).

### Regla de gating dura

`pp-proponente` fija quién se presenta; `pp-elegibilidad` produce el veredicto. Si es
**NO-GO**, el pipeline se detiene y se reporta al usuario con la causal de rechazo
concreta. Ninguna fase posterior corre sin un GO o GO-CONDICIONADO explícito. (PLAYBOOK
§3.3, §8 anti-patrón "empezar a redactar antes de cerrar la figura jurídica".)

### Skills del ciclo extendido (fuera del pipeline lineal)

| Skill | Momento | Entrada | Salida |
|---|---|---|---|
| `pp-radar` | antes del pipeline | fuentes + perfil del roster | `02-investigacion/radar_oportunidades.md` (match + acción) |
| `pp-experiencia` | F1/F2 (habilitante) | requisito de experiencia + RUP/certificaciones | `02-investigacion/18_EXPERIENCIA.md` (set óptimo de contratos en SMMLV) |
| `pp-anexos` | F3/F4 | catálogo + KB + formatos del pliego | `05-anexos/<AX-NN>_*.{docx,pdf}` + `00_INDICE_ANEXOS.md` |
| `pp-observaciones` | proyecto de pliego | borrador del pliego | `02-investigacion/19_OBSERVACIONES_PLIEGO.md` + cartas |
| `pp-subsanacion` | post-envío | informe de evaluación | `02-investigacion/20_SUBSANACION.md` + documentos a cargar |
| `pp-postmortem` | post-resultado | acto de adjudicación + proyecciones | `02-investigacion/21_POSTMORTEM.md` + cambios propuestos |
| `pp-kb` | mantenimiento | RUP/EEFF/CV nuevos | edita `references/roster/<empresa>.md` y `references/perfiles-equipo.template.md` (no usa workspace) |

---

## 3. Workflows (fan-out determinista)

Viven en `workflows/` y se invocan vía el tool Workflow:

| Workflow | Usado por | Qué hace |
|---|---|---|
| `investigacion-paralela.js` | `pp-inteligencia`, `pp-investigacion-profunda` | lanza N dimensiones del PLAYBOOK §3.2 en paralelo, una por subagente, cada una a su `0N_*.md` con fuentes citadas |
| `redaccion-paralela.js` | `pp-propuesta` | flota de redactores por afinidad temática (PLAYBOOK §5.2), pipeline write→QA por sección; cero conflictos de escritura (un archivo por sección) |
| `triangulacion-adversarial.js` | `pp-triangulacion` | extrae afirmaciones cuantitativas y conclusiones; N escépticos por afirmación intentan refutar; marca confirmado/refutado/`[VERIFICAR]` |
| `qa-multicapa.js` | `pp-cierre`, `pp-pulido` | corre las 7 capas de QA del PLAYBOOK §6 sobre el documento ensamblado |

---

## 4. Subagentes (`agents/`)

| Agente | Rol | Usado en |
|---|---|---|
| `investigador-forense` | lee el pliego completo, extrae habilitantes literales y causales de rechazo | elegibilidad, matriz |
| `dictaminador-juridico` | decide figura del proponente (único/consorcio/UT) con marco normativo | proponente, elegibilidad |
| `analista-competitivo` | adjudicaciones históricas SECOP I/II, perfil de competidores | inteligencia |
| `investigador-dimension` | dossier profundo de una dimensión con fuentes citadas | inteligencia, investigación profunda |
| `redactor-tecnico` | redacta secciones HTML según convenciones de estilo | propuesta |
| `disenador-diagramas` | genera SVGs vectoriales consistentes con el CSS | propuesta |
| `editor-jefe` | QA capa 3: coherencia, voz, cifras canónicas, `[VERIFICAR]` | pulido |
| `triangulador` | verifica adversarialmente una afirmación o conclusión | triangulación |

Los workflows pueden usar estos tipos vía `agentType`. Cada prompt es autocontenido
(PLAYBOOK §5.3): rutas absolutas, datos críticos explícitos, palabras prohibidas literales.

---

## 5. Knowledge base (`references/`)

| Archivo | Contenido | Quién lo lee |
|---|---|---|
| `PLAYBOOK.md` | doctrina completa (4 fases, estilo, anti-patrones, checklist) | todas |
| `ficha-empresa.template.md` | plantilla de ficha de capacidades de una empresa (datos legales, RUP, EEFF, precedentes); se instancia en `roster/<empresa>.md` | proponente, kb |
| `roster/<empresa>.md` | ficha de capacidades real de cada empresa candidata a proponente | proponente, elegibilidad, valor-agregado, equipo, propuesta |
| `perfiles-equipo.template.md` | inventario de perfiles y CVs disponibles por empresa | equipo, propuesta |
| `estilo.md` | convenciones de escritura (voz, vocabulario, cifras, ortotipografía) | propuesta, pulido |
| `checklist-pre-envio.md` | checklist final pre-envío SECOP II | cierre |
| `matriz-auditoria-bloques.md` | bloques estándar A..P de la matriz de auditoría | matriz |
| `economia-aiu-impuestos.md` | costeo, AIU, impuestos, estampillas, SMMLV/TRM (valores volátiles en runtime) | economica |
| `puntaje-formulas.md` | factores de puntaje, métodos de precio sorteados, pWin, punto marginal | puntaje, valor-agregado, economica |
| `causales-rechazo.md` | subsanable vs no subsanable, causales recurrentes, checklist red-team | red-team, elegibilidad |
| `experiencia-habilitante.md` | método para acreditar y optimizar experiencia (SMMLV, UNSPSC) | experiencia |
| `anexos-catalogo.md` | catálogo de anexos y formatos (SECOP II), firmables, exemplars | anexos |
| `subsanacion-observaciones.md` | observaciones al pliego (pre) y subsanación/observaciones al informe (post) | observaciones, subsanacion |
| `fuentes-oportunidades.md` | portales de oportunidades y criterios de match | radar |
| `templates/styles.css` | design system institucional (componentes .lead/.callout/.kpi/...) | propuesta |
| `templates/assemble.py` | ensamblador de secciones HTML | propuesta, cierre |
| `templates/build_pdf.py` | render HTML → PDF de diseño (Playwright, Letter) | cierre |
| `templates/build_docx.py` | render HTML → Word formal (Arial/justificado/portada/TOC/foliado) | cierre |
| `docx-convention.md` | convención del Word formal y cómo adaptarla al pliego | cierre |
| `templates/generar_matriz_cumplimiento.template.py` | plantilla de generador openpyxl multi-hoja (sin datos de proceso/empresa hardcodeados) | matriz |

`$PLUGIN` en este documento = ruta raíz del plugin instalado. En las skills, resuelve
las rutas de `references/` relativas al directorio del plugin.

**Datos del proponente: tomar del roster (`references/roster/<empresa>.md`) y de
`perfiles-equipo.template.md`.** No hardcodear datos de ninguna empresa en las skills;
todo dato no confirmado va con `[VERIFICAR]`/`[CAMPO]`.

---

## 6. Convenciones transversales

- **Fechas absolutas** `YYYY-MM-DD`. Convertir todo deadline relativo antes de empezar.
- **Cero invención.** Dato no confirmado → tag `[VERIFICAR]` con dueño y fecha de cierre.
- **Fuentes citadas** en todo dossier (URL absoluta + fecha de consulta).
- **Cifras canónicas**: una sola fuente de verdad por cifra (presupuesto, SMMLV, plazos).
  Declararlas en `00-estado/ESTADO.md` y reusarlas idénticas en todo el documento.
- **Estilo institucional** (PLAYBOOK §7 + `estilo.md`): primera persona plural, frases cortas,
  verbo al inicio, sin emojis, sin frases vacías, sin nombrar competidores.
- **Confidencialidad**: datos internos del proponente seleccionado no van en archivos que se
  empacan para el cliente. El ZIP final solo lleva entregables, no dossiers internos.
- **No `.md` como entregable cliente-facing.** Siempre PDF (y DOCX si lo piden).
- **Deadline <48h**: anunciar primero, proponer ruta crítica reducida (saltar dimensiones
  de menor peso, narrativa más corta) y avisar explícitamente qué se recorta.
