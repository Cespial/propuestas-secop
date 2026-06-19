---
name: pp-equipo
description: "Análisis de brecha de perfiles y generación de CV-anexos para la convocatoria: extrae el equipo mínimo exigido por el pliego (rol, pregrado, posgrado, años de experiencia, certificaciones por cada perfil), lo verifica rol-por-rol contra el requisito EXACTO de los perfiles del proponente seleccionado y sus CVs reales, marca cada rol como cubierto/parcial/faltante con rutas de cierre, genera los CV en el formato exacto que pida el pliego, y arma el set de equipo adicional que maximiza el puntaje. Úsala para responder \\\\\\\"¿tenemos el equipo o qué perfiles nos faltan?\\\\\\\", \\\\\\\"genera los CV en el formato del anexo\\\\\\\" y \\\\\\\"¿qué perfiles extra nos suman puntos?\\\\\\\"."
---

# pp-equipo — Brecha de equipo, CV-anexos y puntaje de equipo (Paso 5 · F2)

Análisis de brecha de perfiles. Operacionaliza PLAYBOOK §4.2 (decisiones bloqueantes)
y el bloque E de la matriz de auditoría (PLAYBOOK §10).
Lee siempre primero `references/SPEC.md` (contrato de carpetas, fases y salidas).

El análisis de brecha corre contra `perfiles-equipo.template.md` + el roster del proponente
elegido (la ficha de la(s) empresa(s) que recomendó `pp-proponente`), no contra un equipo de
consorcio fijo.

Responde tres preguntas encadenadas:
1. **¿Tenemos el equipo mínimo o qué perfiles nos faltan, y cómo los cerramos antes del cierre?**
2. **¿Cómo quedan los CV en el formato EXACTO que pide el pliego, a partir de los CVs reales?**
3. **¿Qué equipo adicional / sobre-calificado nos suma puntos por encima del mínimo?**

## Insumos que LEE

- `00-estado/ESTADO.md` — fase actual, deadline absoluto, figura del proponente, P0 abiertos.
- `02-investigacion/00_ANALISIS_ESTRATEGICO.md` — equipo mínimo ya extraído en la lectura forense.
- `01-pliego/` — pliego, anexo técnico, adendas y **formatos/anexos de hoja de vida**: extrae los
  requisitos literales del equipo mínimo (no la ficha resumida) y el **formato exacto de CV** que
  exige la entidad. Las adendas suelen modificar perfiles y formatos.
- `$PLUGIN/references/perfiles-equipo.template.md` — plantilla del inventario de perfiles y CVs por
  empresa + mapa de roles típicos. El inventario real del proponente elegido se llena desde los
  perfiles de la(s) empresa(s) del roster.
- `$PLUGIN/references/roster/<empresa>.md` — ficha de capacidades de la(s) empresa(s) del proponente
  seleccionado (para validar qué parte aporta cada perfil). Usa `references/ficha-empresa.template.md`
  como referencia de estructura cuando falte una ficha.
- `$PLUGIN/references/puntaje-formulas.md` — factores de puntaje; familia "Equipo de trabajo
  adicional / sobre-calificado" (§2) y "punto marginal más barato" (§6).
- `02-investigacion/12_MODELO_PUNTAJE.md` (si `pp-puntaje` ya corrió) — pesos del pliego y puntaje
  proyectado, para coordinar el aporte del equipo adicional.
- **CVs reales** del historial `<ruta de convocatorias del usuario>` (fuente primaria, no inventar):
  - Hojas de vida de los perfiles de la(s) empresa(s) del roster del proponente elegido, en sus
    versiones más recientes (PDF/DOCX), bajo la carpeta de anexos de hojas de vida de la entidad.
  - Busca variantes adicionales: `find <ruta de convocatorias del usuario> -iname "*<apellido>*" -o -iname "*cv*"`.

## Salidas que ESCRIBE

- `02-investigacion/11_GAP_PERFILES.md` — análisis de brecha completo (ver estructura abajo).
- `05-anexos/CVs/` — un CV por perfil confirmado, en el **formato exacto del pliego** (un archivo
  por persona, naming `CV_<Rol>_<Apellido>.<ext>`), más `05-anexos/CVs/00_INDICE_CVs.md` que mapea
  rol → archivo → soportes pendientes (diploma, tarjeta, certificación).
- `02-investigacion/11b_EQUIPO_PUNTAJE.md` — set de equipo adicional que maximiza puntaje
  (perfiles extra, posgrados, años o certificaciones por encima del mínimo) + puntos proyectados.
- `00-estado/ESTADO.md` — actualizado: roles habilitantes faltantes como P0, puntos de equipo
  ganables, próximo paso.

No genera PDF ni entregable cliente-facing. Es dossier interno + insumos para anexos.

## Prerrequisito de gate

No corras sin **GO** o **GO-CONDICIONADO** de `pp-elegibilidad`. Si `ESTADO.md` marca NO-GO
o veredicto pendiente, DETENTE y avisa.

## Procedimiento

### 1. Extraer el equipo mínimo exigido

Del `00_ANALISIS_ESTRATEGICO.md` y, si falta detalle, del pliego en `01-pliego/`.
Por **cada rol** captura literalmente:

- Rol / cargo y cantidad de personas exigidas (ej. "1 coordinador metodológico").
- Pregrado requerido (área y nivel).
- Posgrado requerido (especialización / maestría / doctorado).
- Años de experiencia profesional **acreditable** (general y específica).
- Certificaciones obligatorias (fabricante LMS, ISO, tarjeta profesional, etc.).
- Dedicación exigida (% o tiempo completo) si el pliego la fija.
- Si el rol es **habilitante** (causal de rechazo si falta) o **puntuable** (suma en evaluación).

Marca cada requisito no confirmado en el pliego con `[VERIFICAR]` + dueño + fecha.

### 2. Mapear contra perfiles disponibles

Compara cada rol contra `references/perfiles-equipo.template.md` poblado con los perfiles de la(s)
empresa(s) del roster del proponente elegido. Para cada rol asigna un **candidato nominal** del
proponente (persona real del inventario) y evalúa el calce:

- **cubierto** — hay candidato que cumple pregrado + posgrado + años + certificaciones.
- **parcial** — hay candidato pero falta una certificación, años o título acreditable.
- **faltante** — no hay candidato en el inventario; hay que conseguirlo fuera.

No inventes personas ni títulos. Si el inventario no nombra a nadie, el rol es **faltante**,
no "parcial optimista".

### 3. Verificación rol-por-rol contra el requisito EXACTO

El calce del paso 2 se valida contra el **dato literal del CV real**, no aproximado. Por cada
rol con candidato nominal, abre su CV (paso 6 lee los PDF/DOCX reales) y verifica campo a campo:

- **Título exacto** — el pregrado del candidato es **el área exacta** que pide el pliego
  (no "afín" salvo que el pliego admita afines literalmente). "Ingeniería de Sistemas" ≠
  "Ingeniería Informática" si el pliego nombra una sola.
- **Posgrado exacto** — nivel exacto (especialización / maestría / doctorado) y área exacta.
  Una maestría no cubre un requisito de doctorado.
- **Años exactos post-tarjeta / post-grado** — cuenta los años de experiencia **desde la fecha
  que define el pliego** (expedición de tarjeta profesional, fecha de grado, o terminación de
  materias). No cuentes experiencia anterior al hito si el pliego la excluye.
- **Certificación exacta** — la certificación nombrada (fabricante LMS específico, ISO con número
  de norma, vigencia de tarjeta) coincide con la del candidato.

Cada verificación produce un veredicto duro: **cumple / no cumple / [VERIFICAR]** (cuando el CV
no trae el dato y hay que pedir el soporte). Un rol solo es **cubierto** si los cuatro campos
cumplen. Si uno no cumple, es **parcial** (o **faltante** si el incumplimiento es del título base).
Anota el requisito exacto y el dato real lado a lado: esa es la evidencia de la matriz (bloque E).

### 4. Escribir `02-investigacion/11_GAP_PERFILES.md`

Estructura:

```markdown
# Brecha de equipo — <proceso>

## Cuadro de mando
- Roles exigidos: N · cubiertos: X · parciales: Y · faltantes: Z
- Roles habilitantes faltantes (P0): <lista>
- Certificaciones pendientes de anexar: <conteo>

## Tabla de brecha por rol

| Rol exigido | Requisito EXACTO (pregrado · posgrado · años post-hito · certificación) | Candidato nominal | Dato real del CV (título · posgrado · años · cert.) | Estado | Soporte pendiente | Ruta de cierre |
|---|---|---|---|---|---|---|
| Coordinador metodológico | … | … | … | cubierto/parcial/faltante | … | … |

## Plan de sourcing (roles parciales y faltantes)
- Por cada rol no cubierto: ruta elegida, dueño, fecha de cierre, plan B.

## Anexos a preparar (para 05-anexos/CVs/)
- CVs requeridos · diplomas · certificaciones específicas por rol.
```

Aplica el estilo editorial del plugin: frases cortas, verbo al inicio, sin marketing, cifras
concretas. Cifras canónicas (años de experiencia, número de perfiles) idénticas a las de `ESTADO.md`.

### 5. Rutas de cierre para roles no cubiertos

Para cada rol **parcial** o **faltante**, propón una de estas rutas (PLAYBOOK §4.2, §8):

- **(a) Vincular / contratar** — perfil externo a vincular al proponente con carta de compromiso.
- **(b) Aliado IES** — el rol lo aporta una universidad aliada (investigadores, grupos
  reconocidos). Verifica que el aliado exista en la investigación.
- **(c) Ajustar figura del proponente** — si el pliego exige "cada integrante" con una cualidad
  que el proponente no tiene, la figura puede tener que cambiar. **Coordina con `pp-proponente` y
  `pp-elegibilidad`**: esto reabre la elección de figura y el dictamen jurídico, y es P0 absoluto.

Cada ruta lleva dueño y fecha de cierre. Sin dueño no es plan.

### 6. Generar los CV-anexos en el formato EXACTO del pliego

Para cada perfil **cubierto** o **parcial** que se vaya a presentar:

1. **Identifica el formato exigido.** Busca en `01-pliego/` el formato/anexo de hoja de vida
   (ej. "Formato N — Hoja de Vida del Personal", anexo MGA). Captura literalmente sus campos,
   orden, encabezados y la forma de declarar experiencia (tabla de proyectos con fechas, entidad,
   objeto, valor). Si el pliego NO fija formato, usa el formato institucional en
   `references/templates/` o un CV cronológico estándar, y anótalo.
2. **Toma los datos de los CVs reales** (los PDF/DOCX del historial — lee cada uno antes de
   transcribir). Mapea los datos reales (estudios, fechas de grado, tarjeta, experiencia con
   fechas y entidades) a los campos del formato del pliego. **Cero invención**: cualquier dato
   que el CV real no traiga va `[VERIFICAR]` con dueño, nunca rellenado.
3. **Escribe un archivo por persona** en `05-anexos/CVs/` con naming `CV_<Rol>_<Apellido>.<ext>`,
   respetando exactamente la estructura del formato del pliego. Si el pliego pide firma o foto,
   el archivo queda como borrador para `05-anexos/firmar/` y se marca en el índice.
4. **Escribe `05-anexos/CVs/00_INDICE_CVs.md`**: tabla rol → persona → archivo CV → soportes que
   deben anexarse (diploma pregrado/posgrado, tarjeta profesional vigente, certificación) →
   estado del soporte (en mano / [VERIFICAR] / por solicitar).

Las personas con CV real disponible son las del inventario de perfiles de la(s) empresa(s) del
roster del proponente elegido (confirmar contra el archivo del CV antes de usar). Para cualquier
perfil que no tenga hoja de vida real en el roster, el CV es **faltante** hasta que exista.

### 7. Puntaje por equipo adicional / sobre-calificado

Lee `references/puntaje-formulas.md` (familia "Equipo de trabajo adicional / sobre-calificado",
§2, y "punto marginal más barato", §6) y, si existe, `02-investigacion/12_MODELO_PUNTAJE.md`.

1. **Identifica dónde el pliego da puntos por encima del mínimo** — perfiles extra no exigidos
   como habilitantes, posgrados de nivel superior al mínimo, años de experiencia adicionales,
   o certificaciones que puntúan. Captura el peso EXACTO y el tope de puntos de cada renglón
   contra el pliego (no hardcodear pesos; confirmarlos en runtime).
2. **Arma el set que maximiza puntaje** — cruza esos renglones contra los perfiles reales del
   proponente (incluido lo que ya aparece sobre-calificado en los CVs: una maestría que el rol no
   exigía, años extra ya acreditables, una certificación vigente). Prioriza por **punto marginal
   más barato**: primero los puntos que ya tenemos en mano sin costo (un CV con posgrado ya
   disponible), después los que requieren conseguir o vincular un perfil.
3. **Escribe `02-investigacion/11b_EQUIPO_PUNTAJE.md`**: tabla renglón puntuable → peso del pliego
   → perfil que lo aporta → puntos proyectados → costo/esfuerzo → estado; y el total de puntos de
   equipo ganables (rango si hay incertidumbre). **Coordina con `pp-puntaje`**: este total alimenta
   el puntaje técnico de `12_MODELO_PUNTAJE.md` y la pWin; no dupliques el modelo, aporta el insumo.

No reclames puntos que no podamos acreditar con soporte. Punto sin soporte → `[VERIFICAR]`, no se
suma al proyectado base.

### 8. Escalar P0 y actualizar estado

- Todo **rol habilitante faltante** es **P0**: causal de rechazo si no se cierra.
- Refléjalos en `00-estado/ESTADO.md` (sección P0) con su ruta de cierre y dueño.
- Si alguna ruta es la (c), marca en `ESTADO.md` que `pp-proponente` y `pp-elegibilidad` deben
  revalidar la figura.
- Registra en `ESTADO.md` los puntos de equipo ganables y cuáles ya están en mano vs por conseguir.
- Actualiza fase, hallazgos P0 y próximo paso (típicamente `pp-matriz`, que consume este dossier
  en el bloque E; y `pp-puntaje`, que integra `11b_EQUIPO_PUNTAJE.md`).

## Anexos para 05-anexos/

Lista explícita de lo que habrá que anexar al cierre (alimenta `checklist-pre-envio.md`):

- CVs del equipo mínimo en el formato del pliego (generados en `05-anexos/CVs/`, uno por rol).
- Diplomas de pregrado y posgrado por cada perfil.
- Certificaciones técnicas de los perfiles que las exigen.
- Tarjetas profesionales y vigencias (donde aplique).
- Cartas de compromiso de perfiles a vincular (ruta a).
- Certificación de fabricante LMS u otras técnicas, si el rol las requiere.
- CVs de los perfiles adicionales que suman puntaje (set del paso 7).

## Reporte al usuario

Cierra con bullets: roles exigidos vs cubiertos vs faltantes, verificación rol-por-rol contra el
requisito exacto, CVs generados en `05-anexos/CVs/`, puntos de equipo adicional ganables (en mano
vs por conseguir), P0 nuevos, ruta de cierre recomendada por rol faltante, y si se debe revalidar
la figura del proponente.
