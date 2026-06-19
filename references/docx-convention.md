# Convención del Word formal (`build_docx.py`)

> El documento técnico final se entrega en **dos** formatos: el **PDF de diseño** (branded,
> diagramas SVG, generado con `build_pdf.py`) y el **Word formal** editable (generado con
> `build_docx.py`). Esta es la convención del Word. Es el **default**; si el pliego exige
> otra cosa (fuente, tamaño, interlineado, tamaño de hoja), **manda el pliego** — ajusta los
> parámetros antes de construir y deja constancia en `ESTADO.md`.

## Estándar formal colombiano (default)

| Elemento | Valor por defecto | Dónde se controla |
|---|---|---|
| Tipografía cuerpo | **Arial 11** | `FONT`, estilo `Normal` |
| Títulos H1 / H2 / H3 | Arial **14 / 12 / 11**, negrita, azul institucional sobrio | `_setup_styles` |
| Alineación cuerpo | **Justificado** | `Normal` → `JUSTIFY` |
| Interlineado | **1.5** | `Normal` → `line_spacing` |
| Espaciado posterior | 6 pt | `Normal` → `space_after` |
| Tamaño de hoja | **Carta (Letter)** | `build()` (cambiar a A4 si el pliego lo pide) |
| Márgenes | **2.5 cm** los cuatro lados | `build()` |
| Idioma | **es-CO** (corrector) | `_set_lang` |
| Títulos numerados | **1, 1.1, 1.1.1** (automático) | `Builder._heading_number` |
| Figuras / tablas | leyenda numerada **«Figura N.» / «Tabla N.»** | `Builder` |

## Estructura del documento

1. **Portada** formal: entidad convocante · N° de proceso · título · objeto · proponente ·
   ciudad y fecha. (La portada de diseño del HTML **no** se usa aquí; este script arma una
   sobria.) Sin encabezado ni pie.
2. **Tabla de contenido** automática (campo `TOC`, niveles 1–3). Word la actualiza al abrir
   (o clic derecho → Actualizar campos). Sin encabezado ni pie.
3. **Cuerpo**: las `<section>` del HTML maestro, mapeadas a estilos formales.
4. **Encabezado** (desde la pág. 3): proponente (izq.) · «Proceso N°…» (der.), filete inferior.
5. **Pie** (desde la pág. 3): **«Página X de Y»** centrado (campos `PAGE`/`NUMPAGES`) y, si
   `confidencial`, una línea de reserva.

## Mapeo HTML → Word

| HTML | Word |
|---|---|
| `<section id="sNN-…">` | bloque; su `<h2>` es Título 1 |
| `h2` / `h3` / `h4` | Heading 1 / 2 / 3 numerado |
| `p` | Normal (Arial 11, justificado) |
| `.lead` | párrafo tesis (cursiva, barra lateral) |
| `ul` / `ol` | viñetas / numeración |
| `table` (con `data-caption` o `<caption>`) | tabla con encabezado sombreado + «Tabla N.» |
| `figure` / `svg` | SVG rasterizado (cairosvg) + «Figura N.» |
| `.callout` / `.evidence` / `.card--evidence` | recuadro sombreado con etiqueta |
| `.kpi` / `.kpis` | métricas en negrita |
| `.cover` / `.page-dark` | se ignora el diseño (la portada la arma el script) |

## `meta.json` (datos del proceso)

```json
{
  "entidad": "Agencia Nacional XYZ",
  "proceso": "LP-001-2026",
  "objeto": "Diseño e implementación de …",
  "proponente": "Empresa del roster S.A.S.",
  "proponente_corto": "Empresa S.A.S.",
  "ciudad": "Bogotá D.C.",
  "fecha": "19 de junio de 2026",
  "titulo": "Propuesta Técnica",
  "confidencial": true,
  "logo": "05-anexos/logo.png"
}
```

Lo que falte se rellena con `[VERIFICAR]`/placeholders o se deriva de la portada del HTML.
El `proponente` debe ser el que `pp-proponente` fijó en `00-estado/ESTADO.md`.

## Cómo adaptar a un pliego que exige otro formato

- **Times New Roman / otra fuente** → cambia `FONT` (y, si el título lleva otra, los estilos).
- **Tamaño 12 / interlineado sencillo** → `Normal.font.size` y `line_spacing` en `_setup_styles`.
- **Hoja A4** → en `build()`, `sec.page_height/width = Cm(29.7)/Cm(21)`.
- **Sin numeración de títulos** → devuelve `""` en `_heading_number`.
- **Pie distinto** (incluir n° de proceso, leyenda de la entidad) → `_header_footer`.

## Requisitos

`pip install python-docx beautifulsoup4 lxml cairosvg pillow`. Para QA visual local
(opcional): `soffice --headless --convert-to pdf` + `pdftoppm`.

## Verificación obligatoria (QA visual)

No se declara listo el DOCX sin abrirlo (o renderizarlo a PDF) y revisar página por página
vía la skill `pdf-deliverable`: cuerpo justificado y en Arial, portada/TOC/encabezado/pie
correctos, **toda figura presente** (ninguna como `[Figura N — ver versión PDF]`), tablas sin
desbordes, foliado correcto, sin viudas/huérfanas ni `[VERIFICAR]` colgantes.
