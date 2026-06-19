---
name: "perfiles-equipo.template"
description: "Plantilla genérica del inventario de perfiles de equipo del roster. Tabla de personas (rol, pregrado, posgrado, años acreditables, certificaciones, empresa del roster, estado documental de CV) y mapa de roles típicos exigidos en pliegos SECOP con la regla de cierre cubierto/parcial/faltante y rutas de sourcing (vincular / aliado / ajustar figura). La lee pp-equipo para cruzar el equipo mínimo del pliego contra los perfiles disponibles; la mantiene pp-kb al ingerir hojas de vida nuevas. NO contiene personas reales: solo placeholders."
---

# Inventario de perfiles de equipo — plantilla genérica

> Plantilla del knowledge base. La instanciamos por roster, no por una persona o consorcio
> fijo. Cada fila de la tabla de personas corresponde a un perfil real de alguna empresa de
> `references/roster/<empresa>.md`. La leen `pp-equipo` (cruce del equipo mínimo del pliego
> contra perfiles disponibles, PLAYBOOK §4.2 + bloque E de la matriz) y `pp-propuesta`; la
> mantiene `pp-kb` cuando ingresan hojas de vida nuevas.
>
> **Esta es una plantilla. No contiene personas reales.** Todas las filas son placeholders
> entre `[corchetes]`. Al poblarla, reemplazamos cada placeholder con el dato literal del CV
> real (PDF/DOCX del historial), nunca aproximado. Todo dato no confirmado contra el CV va
> con `[VERIFICAR]` + dueño + fecha de cierre. Cero invención de personas, títulos, años o
> certificaciones (SPEC §6; `estilo.md`).

## Cómo se usa

1. `pp-kb` puebla la **tabla de personas** desde las hojas de vida reales de cada empresa del
   roster, una fila por perfil, con el dato literal de cada CV.
2. `pp-equipo` extrae el equipo mínimo del pliego (rol, pregrado, posgrado, años, certificaciones)
   y lo cruza, rol por rol, contra esta tabla usando el **mapa de roles típicos** de abajo.
3. Cada rol del pliego queda marcado **cubierto / parcial / faltante** según la regla de cierre.
4. Cada rol no cubierto recibe una **ruta de sourcing** (vincular / aliado / ajustar figura).
5. El resultado vive en el workspace del proceso (`02-investigacion/11_GAP_PERFILES.md`), no aquí.
   Esta plantilla es el ground-truth de perfiles disponibles, no el dossier de brecha.

## Convenciones de la plantilla

- **Una fila = un perfil real.** El `ID` es estable (P-01, P-02, …) para referenciarlo desde
  el dossier de brecha y desde los CV-anexos.
- **Años de experiencia acreditable**: cuéntalos desde el hito que define el pliego al instanciar
  (expedición de tarjeta profesional, fecha de grado o terminación de materias). En la plantilla
  guardamos la fecha-hito para poder recalcular: `[años] (desde [hito: YYYY-MM-DD])`.
- **Empresa del roster**: el nombre del archivo `roster/<empresa>.md` al que pertenece el perfil.
- **Estado documental de CV**: semáforo del soporte físico, no del calce con un pliego.
  - `en mano` — CV real disponible (PDF/DOCX) y verificado, con soportes (diplomas, tarjeta).
  - `parcial` — hay CV pero falta un soporte (diploma de posgrado, tarjeta vigente, certificación).
  - `por solicitar` — sabemos que el perfil existe pero no tenemos el CV ni los soportes.
- **Cifras** según `estilo.md`: años con dígitos; fechas en tablas `YYYY-MM-DD`.

---

## 1. Tabla de personas (inventario de perfiles)

> Una fila por perfil real del roster. Reemplaza cada placeholder con el dato literal del CV.
> No borres la fila de ejemplo: úsala como patrón y duplícala.

| ID | Nombre | Rol / cargo habitual | Pregrado (área exacta) | Posgrado (nivel · área) | Años exp. acreditable (desde hito) | Certificaciones | Empresa del roster | Estado documental CV | Ruta del CV / soportes |
|---|---|---|---|---|---|---|---|---|---|
| P-01 | `[Nombre Apellido]` | `[rol p. ej. Director de proyecto]` | `[p. ej. Ingeniería de Sistemas]` | `[Maestría · Gestión de Proyectos]` | `[N] (desde tarjeta: [YYYY-MM-DD])` | `[PMP, ISO 27001, …]` | `[empresa-a]` | `[en mano / parcial / por solicitar]` | `[ruta absoluta al PDF / [VERIFICAR] diploma posgrado]` |
| P-02 | `[Nombre Apellido]` | `[líder metodológico]` | `[área exacta]` | `[Especialización / Maestría / Doctorado · área]` | `[N] (desde grado: [YYYY-MM-DD])` | `[…]` | `[empresa-b]` | `[…]` | `[…]` |
| P-03 | `[Nombre Apellido]` | `[especialista jurídico]` | `[Derecho]` | `[Maestría · Derecho Administrativo]` | `[N] (desde tarjeta: [YYYY-MM-DD])` | `[tarjeta profesional vigente]` | `[empresa-a]` | `[…]` | `[…]` |
| P-04 | `[Nombre Apellido]` | `[arquitecto / científico de datos]` | `[Ingeniería / Estadística]` | `[Maestría · Ciencia de Datos]` | `[N] (desde grado: [YYYY-MM-DD])` | `[cloud, ML, …]` | `[empresa-b]` | `[…]` | `[…]` |
| P-05 | `[Nombre Apellido]` | `[QA / control de calidad]` | `[área exacta]` | `[nivel · área]` | `[N] (desde hito: [YYYY-MM-DD])` | `[ISTQB, ISO 9001, …]` | `[empresa-a]` | `[…]` | `[…]` |
| … | `[…]` | `[…]` | `[…]` | `[…]` | `[…]` | `[…]` | `[…]` | `[…]` | `[…]` |

### Notas por perfil (opcional)

> Para cada perfil que lo requiera, una línea con el matiz que no cabe en la tabla:
> sobre-calificación que puntúa, certificación próxima a vencer, dedicación comprometida en
> otro proceso, dato pendiente de soporte.

- `P-01` — `[p. ej. posgrado superior al mínimo típico → suma en "equipo sobre-calificado"; verificar vigencia PMP]`
- `P-0N` — `[…]`

---

## 2. Mapa de roles típicos exigidos en pliegos SECOP

> Catálogo de los roles que los pliegos SECOP suelen exigir como equipo mínimo, con el
> requisito orientativo y el perfil candidato del inventario. **El requisito literal SIEMPRE
> manda el pliego del proceso**: esta columna es solo una guía para el cruce, no el requisito
> real. Al instanciar, `pp-equipo` reemplaza la guía con el requisito EXACTO del pliego.

| Rol típico | Requisito orientativo (pregrado · posgrado · años · certificación) | ¿Habilitante o puntuable? | Candidato del inventario (ID) | Estado | Regla de cierre aplicada |
|---|---|---|---|---|---|
| Director / Gerente de proyecto | `[posgrado en gerencia · ≥ N años · PMP]` | `[habilitante]` | `[P-01]` | `[cubierto / parcial / faltante]` | `[ver §3]` |
| Líder / Coordinador metodológico | `[maestría afín · ≥ N años en proyectos similares]` | `[habilitante / puntuable]` | `[P-02]` | `[…]` | `[…]` |
| Especialista jurídico | `[Derecho · posgrado en Derecho Público · tarjeta vigente · ≥ N años]` | `[habilitante]` | `[P-03]` | `[…]` | `[…]` |
| Arquitecto / Científico de datos | `[Ingeniería/Estadística · maestría en datos · ≥ N años · cert. cloud/ML]` | `[habilitante / puntuable]` | `[P-04]` | `[…]` | `[…]` |
| Especialista QA / Control de calidad | `[posgrado en calidad · ISTQB/ISO 9001 · ≥ N años]` | `[habilitante]` | `[P-05]` | `[…]` | `[…]` |
| Especialista en seguridad de la información | `[cert. ISO 27001 / CISSP · ≥ N años]` | `[puntuable]` | `[ID o —]` | `[…]` | `[…]` |
| Analista funcional / de procesos | `[posgrado afín · ≥ N años]` | `[habilitante]` | `[ID o —]` | `[…]` | `[…]` |
| Especialista financiero / económico | `[posgrado en finanzas · ≥ N años]` | `[habilitante / puntuable]` | `[ID o —]` | `[…]` | `[…]` |
| Profesional de apoyo / soporte | `[pregrado afín · ≥ N años]` | `[habilitante]` | `[ID o —]` | `[…]` | `[…]` |
| `[otro rol del pliego]` | `[requisito literal del pliego]` | `[…]` | `[ID o —]` | `[…]` | `[…]` |

> Roles que un pliego puede agregar: experto en el dominio técnico del objeto (salud, ambiental,
> educación, infraestructura), especialista en gestión documental, comunicador / pedagógico,
> SIG/geomática, especialista en interoperabilidad. Agrega una fila por cada rol que el pliego
> exija y no esté arriba.

---

## 3. Regla de cierre: cubierto / parcial / faltante

> La aplica `pp-equipo` rol por rol, validando contra el dato literal del CV (no aproximado).
> Un rol solo es **cubierto** si los cuatro campos del requisito del pliego se cumplen.

- **cubierto** — hay candidato del inventario que cumple, campo por campo, el requisito EXACTO
  del pliego: pregrado (área exacta), posgrado (nivel + área exactos), años acreditables desde el
  hito que fija el pliego, y todas las certificaciones obligatorias. CV `en mano` con soportes.
- **parcial** — hay candidato pero falta una pieza: una certificación, años por debajo del umbral,
  un soporte sin anexar (diploma de posgrado, tarjeta vigente), o un posgrado de nivel inferior al
  exigido. Es cerrable con una ruta de sourcing antes del cierre.
- **faltante** — no hay candidato en el inventario, o el incumplimiento es del **título base**
  (el pregrado no es el área exacta que exige el pliego, sin afines admitidos). No es "parcial
  optimista": si nadie del inventario califica, es faltante y hay que conseguirlo fuera.

Reglas duras del cruce (PLAYBOOK §4.2; pp-equipo §3):

- "Ingeniería de Sistemas" ≠ "Ingeniería Informática" si el pliego nombra una sola y no admite afines.
- Una maestría no cubre un requisito de doctorado.
- Los años se cuentan **desde el hito del pliego**; no se cuenta experiencia anterior al hito si el
  pliego la excluye.
- Dato que el CV real no trae → `[VERIFICAR]` con dueño y fecha, nunca rellenado.

---

## 4. Rutas de sourcing (para roles parciales y faltantes)

> Por cada rol marcado **parcial** o **faltante**, elegimos una ruta. Cada ruta lleva dueño y
> fecha de cierre: sin dueño no es plan. Todo **rol habilitante faltante** es **P0** (causal de
> rechazo si no se cierra) y se escala a `00-estado/ESTADO.md`.

- **(a) Vincular / contratar** — perfil externo a vincular al proponente con carta de compromiso
  de dedicación. Aplica cuando el rol existe en el mercado y el plazo permite formalizarlo.
- **(b) Aliado** — el rol lo aporta una empresa o IES aliada (investigadores, grupos reconocidos,
  un perfil de otra ficha del roster). Verifica que el aliado exista y que su perfil esté en este
  inventario o en su propia ficha antes de comprometerlo.
- **(c) Ajustar la figura del proponente** — si el pliego exige que **cada integrante** tenga una
  cualidad que el proponente no reúne, la figura (proponente único / consorcio / unión temporal)
  puede tener que cambiar. Reabre el dictamen jurídico: **coordina con `pp-proponente` y
  `pp-elegibilidad`**. Es P0 absoluto.

| Rol no cubierto | Estado | Brecha concreta | Ruta elegida (a/b/c) | Quién la aporta | Dueño | Fecha de cierre | Plan B |
|---|---|---|---|---|---|---|---|
| `[rol del pliego]` | `[parcial / faltante]` | `[falta cert. X / faltan N años / sin candidato]` | `[a / b / c]` | `[empresa / aliado / nuevo]` | `[dueño]` | `[YYYY-MM-DD]` | `[…]` |
| `[…]` | `[…]` | `[…]` | `[…]` | `[…]` | `[…]` | `[…]` | `[…]` |

---

## 5. Cuadro de mando del inventario (resumen)

> Se actualiza al poblar la plantilla. Cifras canónicas idénticas a las del dossier de brecha.

- Perfiles en inventario: `[N]` · con CV `en mano`: `[X]` · `parcial`: `[Y]` · `por solicitar`: `[Z]`.
- Empresas del roster representadas: `[lista de roster/<empresa>.md]`.
- Roles típicos con candidato cubierto: `[lista]`.
- Roles típicos sin candidato (faltantes recurrentes): `[lista]`.
- Soportes documentales pendientes (diplomas, tarjetas, certificaciones): `[conteo]`.
- Perfiles sobre-calificados que pueden sumar en "equipo adicional / puntuable": `[lista de IDs]`.

---

> **Recordatorio de confidencialidad (SPEC §6).** Los datos de los perfiles son internos del
> proponente. No van en archivos que se empacan para el cliente; el ZIP final solo lleva los
> CV-anexos en el formato del pliego, no este inventario. La mantiene `pp-kb`; la consumen
> `pp-equipo` y `pp-propuesta`.
