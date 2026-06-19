# KB — Fuentes de oportunidades y criterios de match

> Lo consume `pp-radar`. Dónde buscar convocatorias en SECOP II y cómo decidir si encajan con el proponente seleccionado.
> URLs y estructuras cambian; confirmar el portal vigente en runtime.

## 1. Fuentes (SECOP — Colombia Compra Eficiente)

| Fuente | Qué trae | Acceso |
|---|---|---|
| SECOP II / TVEC (Colombia Compra Eficiente) | Procesos estatales electrónicos: licitación pública, concurso de méritos, selección abreviada, mínima cuantía, contratación directa | colombiacompra.gov.co / community.secop.gov.co |
| SECOP I | Procesos antiguos y algunas entidades | — |
| datos.gov.co | Datos abiertos de contratación (consulta masiva, adjudicaciones históricas) | API de datos abiertos |
| Gobernaciones y alcaldías | Procesos territoriales (publicados en SECOP II) | SECOP + sitios propios |
| SECOP — proyectos de pliego | Borradores en periodo de observaciones (oportunidad temprana) | SECOP II |

## 2. Criterios de match (¿encaja con el proponente?)

Filtrar cada oportunidad contra las capacidades del proponente que recomendó `pp-proponente` —
ficha de la empresa elegida en `references/roster/<empresa>.md` (plantilla en `references/ficha-empresa.template.md`):

- **Objeto afín:** verificar que el objeto contractual y los códigos UNSPSC del proceso sean
  compatibles con las líneas de negocio y el RUP del proponente.
- **Tamaño abordable:** presupuesto y plazo coherentes con la capacidad del proponente.
- **Habilitantes alcanzables:** experiencia (SMMLV), financieros, equipo — sin gaps insalvables. Si
  el proponente único no cubre los habilitantes, evaluar consorcio o unión temporal con empresas del roster.
- **Modalidad:** distinguir concurso de méritos (gana la calidad técnica) de licitación pública o
  selección abreviada con factor precio; según las fortalezas del proponente seleccionado.
- **Ventana de tiempo:** días al cierre suficientes para el pipeline (idealmente T-30; T-14 comprime).
- **Señal de "pliego sastre":** si parece tallado a un competidor, bajar prioridad o ir a observaciones.

## 3. Salida que produce `pp-radar`

- `02-investigacion/radar_oportunidades.md` — tabla: proceso | entidad | objeto | modalidad |
  presupuesto | cierre | match (alto/medio/bajo) | razón | acción (ir a pp-elegibilidad / observar / descartar).
- Las de match alto con cierre próximo → recomendación de lanzar `pp-elegibilidad`.
- Opcional: enlazable a `/schedule` para vigilar deadlines de procesos abiertos.
