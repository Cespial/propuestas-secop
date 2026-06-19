#!/usr/bin/env python3
"""Genera el documento técnico FINAL en Word (.docx) FORMAL desde el HTML
maestro ensamblado de la propuesta — el entregable editable que acompaña al
PDF de diseño.

Estética: documento formal colombiano (no el PDF branded). Convención por
defecto (sobreescribible por el pliego vía --meta):

  - Tipografía Arial 11 cuerpo · 14/12/11 títulos H1/H2/H3.
  - Texto JUSTIFICADO, interlineado 1.5, espaciado posterior 6 pt.
  - Márgenes 2.5 cm, tamaño Carta (Letter), idioma es-CO.
  - Portada formal · Tabla de contenido automática (campo TOC, niveles 1-3).
  - Encabezado: proponente (izq) · nº de proceso (der), con filete inferior.
  - Pie de página: "Página X de Y" (campos PAGE/NUMPAGES) — NO en la portada.
  - Títulos numerados (1, 1.1, 1.1.1), figuras y tablas con leyenda numerada.

Mapeo HTML -> Word (toma el CONTENIDO semántico, no el diseño):
  <section id="sNN-..">  -> bloque con su <h2> como Título 1
  h2/h3/h4               -> Heading 1/2/3 numerados
  p                      -> Normal (Arial 11, justificado)
  .lead                  -> párrafo tesis (cursiva, destacado)
  ul/ol/li               -> viñetas / numeración
  table                  -> tabla con encabezado sombreado + leyenda "Tabla N."
  figure / svg           -> SVG rasterizado (cairosvg) centrado + leyenda "Figura N."
  .callout/.evidence     -> recuadro sombreado con etiqueta
  .kpi/.kpis             -> métricas en negrita
  .cover / .page-dark    -> se ignora el diseño; la portada la arma este script

Uso:
    python3 build_docx.py <maestro.html> [salida.docx] [--meta meta.json] [--css styles.css]

meta.json (todos opcionales; lo que falte queda como [VERIFICAR]):
    {
      "entidad": "...", "proceso": "...", "objeto": "...",
      "proponente": "...", "ciudad": "Bogotá D.C.", "fecha": "...",
      "titulo": "Propuesta Técnica", "confidencial": true,
      "logo": "ruta/logo.png"
    }

Requisitos: pip install python-docx beautifulsoup4 lxml cairosvg pillow
"""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path

from bs4 import BeautifulSoup
from docx import Document
from docx.enum.section import WD_SECTION
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_TAB_ALIGNMENT
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Cm, Pt, RGBColor, Inches

try:
    import cairosvg  # type: ignore
    _HAS_CAIRO = True
except Exception:  # pragma: no cover
    _HAS_CAIRO = False

# ----------------------------------------------------------------------------
# Paleta sobria (documento formal, no el branded del PDF)
INK = RGBColor(0x1A, 0x1A, 0x1A)
NAVY = RGBColor(0x1F, 0x33, 0x4E)
GREY = RGBColor(0x55, 0x5B, 0x63)
RULE = "BFC5CC"     # filete encabezado
TH_BG = "1F334E"    # fondo encabezado de tabla
TH_FG = RGBColor(0xFF, 0xFF, 0xFF)
BOX_BG = "F2F4F7"   # fondo de recuadro/callout
CONTENT_W_IN = 6.3  # ancho útil aprox. para figuras (Carta - márgenes)

FONT = "Arial"


# ----------------------------------------------------------------------------
# Helpers de bajo nivel (XML)
def _set_run_font(run, name=FONT, size=None, bold=None, italic=None, color=None):
    run.font.name = name
    rpr = run._element.get_or_add_rPr()
    rfonts = rpr.find(qn("w:rFonts"))
    if rfonts is None:
        rfonts = OxmlElement("w:rFonts")
        rpr.append(rfonts)
    for attr in ("w:ascii", "w:hAnsi", "w:cs"):
        rfonts.set(qn(attr), name)
    if size is not None:
        run.font.size = Pt(size)
    if bold is not None:
        run.font.bold = bold
    if italic is not None:
        run.font.italic = italic
    if color is not None:
        run.font.color.rgb = color


def _shade(element, fill):
    """Aplica sombreado de fondo a un <w:pPr> o <w:tcPr>."""
    shd = OxmlElement("w:shd")
    shd.set(qn("w:val"), "clear")
    shd.set(qn("w:color"), "auto")
    shd.set(qn("w:fill"), fill)
    element.append(shd)


def _set_cell_bg(cell, fill):
    _shade(cell._tc.get_or_add_tcPr(), fill)


def _p_border(paragraph, edges=("bottom",), color=RULE, sz=6):
    pPr = paragraph._p.get_or_add_pPr()
    pbdr = OxmlElement("w:pBdr")
    for edge in edges:
        e = OxmlElement(f"w:{edge}")
        e.set(qn("w:val"), "single")
        e.set(qn("w:sz"), str(sz))
        e.set(qn("w:space"), "4")
        e.set(qn("w:color"), color)
        pbdr.append(e)
    pPr.append(pbdr)


def _box_border(paragraph, color="D5DAE0", sz=8):
    _p_border(paragraph, edges=("top", "bottom", "left", "right"), color=color, sz=sz)


def _add_field(paragraph, instr):
    """Inserta un campo de Word (PAGE, NUMPAGES, etc.)."""
    run = paragraph.add_run()
    b = OxmlElement("w:fldChar"); b.set(qn("w:fldCharType"), "begin")
    t = OxmlElement("w:instrText"); t.set(qn("xml:space"), "preserve"); t.text = f" {instr} "
    s = OxmlElement("w:fldChar"); s.set(qn("w:fldCharType"), "separate")
    e = OxmlElement("w:fldChar"); e.set(qn("w:fldCharType"), "end")
    r = run._r
    r.append(b); r.append(t); r.append(s); r.append(e)
    _set_run_font(run, size=9, color=GREY)
    return run


def _enable_update_fields(doc):
    """Hace que Word actualice los campos (TOC, NUMPAGES) al abrir."""
    settings = doc.settings.element
    if settings.find(qn("w:updateFields")) is None:
        uf = OxmlElement("w:updateFields")
        uf.set(qn("w:val"), "true")
        settings.append(uf)


def _set_lang(doc, lang="es-CO"):
    rpr = doc.styles["Normal"].element.get_or_add_rPr()
    if rpr.find(qn("w:lang")) is None:
        el = OxmlElement("w:lang")
        el.set(qn("w:val"), lang)
        rpr.append(el)


# ----------------------------------------------------------------------------
# Estilos base
def _setup_styles(doc):
    normal = doc.styles["Normal"]
    normal.font.name = FONT
    normal.font.size = Pt(11)
    normal.font.color.rgb = INK
    rpr = normal.element.get_or_add_rPr()
    rfonts = rpr.find(qn("w:rFonts"))
    if rfonts is None:
        rfonts = OxmlElement("w:rFonts")
        rpr.append(rfonts)
    for attr in ("w:ascii", "w:hAnsi", "w:cs"):
        rfonts.set(qn(attr), FONT)
    pf = normal.paragraph_format
    pf.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    pf.line_spacing = 1.5
    pf.space_after = Pt(6)
    pf.space_before = Pt(0)
    pf.widow_control = True

    sizes = {"Heading 1": 14, "Heading 2": 12, "Heading 3": 11}
    for name, sz in sizes.items():
        st = doc.styles[name]
        st.font.name = FONT
        st.font.size = Pt(sz)
        st.font.bold = True
        st.font.color.rgb = NAVY
        srpr = st.element.get_or_add_rPr()
        srf = srpr.find(qn("w:rFonts"))
        if srf is None:
            srf = OxmlElement("w:rFonts")
            srpr.append(srf)
        for attr in ("w:ascii", "w:hAnsi", "w:cs"):
            srf.set(qn(attr), FONT)
        spf = st.paragraph_format
        spf.alignment = WD_ALIGN_PARAGRAPH.LEFT
        spf.space_before = Pt(12 if name == "Heading 1" else 8)
        spf.space_after = Pt(4)
        spf.keep_with_next = True

    # Estilo de leyenda (figuras/tablas)
    try:
        cap = doc.styles["Caption"]
    except KeyError:
        cap = doc.styles.add_style("Caption", 1)
    cap.font.name = FONT
    cap.font.size = Pt(9)
    cap.font.italic = True
    cap.font.color.rgb = GREY


# ----------------------------------------------------------------------------
# Portada, TOC, encabezado/pie
def _cover(doc, meta):
    def line(text, size, bold=False, color=INK, space=6, align=WD_ALIGN_PARAGRAPH.CENTER, caps=False):
        p = doc.add_paragraph()
        p.alignment = align
        p.paragraph_format.space_after = Pt(space)
        p.paragraph_format.line_spacing = 1.15
        run = p.add_run(text.upper() if caps else text)
        _set_run_font(run, size=size, bold=bold, color=color)
        return p

    logo = meta.get("logo")
    if logo and Path(logo).exists():
        p = doc.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        try:
            p.add_run().add_picture(logo, width=Inches(2.0))
        except Exception:
            pass
        p.paragraph_format.space_after = Pt(18)
    else:
        doc.add_paragraph().paragraph_format.space_after = Pt(36)

    line(meta.get("entidad", "[ENTIDAD CONVOCANTE]"), 12, bold=True, color=NAVY, space=4, caps=True)
    line(f"Proceso N° {meta.get('proceso', '[N° PROCESO]')}", 11, color=GREY, space=30)

    doc.add_paragraph().paragraph_format.space_after = Pt(6)
    line(meta.get("titulo", "Propuesta Técnica"), 24, bold=True, color=NAVY, space=10, caps=True)
    # filete
    bar = doc.add_paragraph(); bar.alignment = WD_ALIGN_PARAGRAPH.CENTER
    _p_border(bar, edges=("bottom",), color=TH_BG, sz=18)
    bar.paragraph_format.space_after = Pt(18)

    line("Objeto:", 11, bold=True, color=GREY, space=2)
    line(meta.get("objeto", "[OBJETO DEL PROCESO]"), 12, color=INK, space=30)

    line("Presentada por:", 11, bold=True, color=GREY, space=2)
    line(meta.get("proponente", "[PROPONENTE / EMPRESA DEL ROSTER]"), 14, bold=True, color=NAVY, space=30)

    # empuja ciudad/fecha hacia abajo
    for _ in range(2):
        doc.add_paragraph().paragraph_format.space_after = Pt(18)
    line(f"{meta.get('ciudad', '[CIUDAD]')} — {meta.get('fecha', '[FECHA]')}", 11, color=GREY, space=0)

    doc.add_page_break()


def _toc(doc):
    h = doc.add_paragraph()
    r = h.add_run("Tabla de contenido")
    _set_run_font(r, size=14, bold=True, color=NAVY)
    h.paragraph_format.space_after = Pt(8)

    p = doc.add_paragraph()
    run = p.add_run()
    b = OxmlElement("w:fldChar"); b.set(qn("w:fldCharType"), "begin")
    instr = OxmlElement("w:instrText"); instr.set(qn("xml:space"), "preserve")
    instr.text = r'TOC \o "1-3" \h \z \u'
    sep = OxmlElement("w:fldChar"); sep.set(qn("w:fldCharType"), "separate")
    placeholder = OxmlElement("w:r")
    pt = OxmlElement("w:t")
    pt.text = "Haga clic derecho aquí y elija «Actualizar campos» para generar la tabla de contenido."
    placeholder.append(pt)
    end = OxmlElement("w:fldChar"); end.set(qn("w:fldCharType"), "end")
    run._r.append(b); run._r.append(instr); run._r.append(sep)
    run._r.addnext(placeholder)
    placeholder.addnext(end)
    doc.add_page_break()


def _header_footer(doc, meta):
    sec = doc.sections[0]
    sec.different_first_page_header_footer = True  # portada y TOC sin pie/encabezado de cuerpo

    # Encabezado (no en primera página)
    hp = sec.header.paragraphs[0]
    hp.text = ""
    tabw = (sec.page_width - sec.left_margin - sec.right_margin)
    hp.paragraph_format.tab_stops.add_tab_stop(tabw, WD_TAB_ALIGNMENT.RIGHT)
    r1 = hp.add_run(meta.get("proponente_corto", meta.get("proponente", "[PROPONENTE]")))
    _set_run_font(r1, size=8, color=GREY)
    r2 = hp.add_run("\tProceso " + meta.get("proceso", "[N° PROCESO]"))
    _set_run_font(r2, size=8, color=GREY)
    _p_border(hp, edges=("bottom",), color=RULE, sz=4)

    # Pie (no en primera página): Página X de Y centrado
    fp = sec.footer.paragraphs[0]
    fp.text = ""
    fp.alignment = WD_ALIGN_PARAGRAPH.CENTER
    _p_border(fp, edges=("top",), color=RULE, sz=4)
    pre = fp.add_run("Página "); _set_run_font(pre, size=9, color=GREY)
    _add_field(fp, "PAGE")
    mid = fp.add_run(" de "); _set_run_font(mid, size=9, color=GREY)
    _add_field(fp, "NUMPAGES")
    if meta.get("confidencial"):
        fp.add_run("\n")
        c = fp.add_run("Documento confidencial — uso exclusivo del proceso de selección")
        _set_run_font(c, size=7, italic=True, color=GREY)


# ----------------------------------------------------------------------------
# Mapeo de contenido HTML -> Word
class Builder:
    def __init__(self, doc, css_vars):
        self.doc = doc
        self.css_vars = css_vars
        self.h1 = self.h2 = self.h3 = 0
        self.fig = 0
        self.tab = 0
        self.figs_ok = 0
        self.figs_fail = 0

    # --- numeración de títulos ---
    def _heading_number(self, level):
        if level == 1:
            self.h1 += 1; self.h2 = 0; self.h3 = 0
            return f"{self.h1}. "
        if level == 2:
            self.h2 += 1; self.h3 = 0
            return f"{self.h1}.{self.h2} "
        self.h3 += 1
        return f"{self.h1}.{self.h2}.{self.h3} "

    def add_heading(self, text, level):
        p = self.doc.add_paragraph(style=f"Heading {level}")
        num = self._heading_number(level)
        run = p.add_run(num + text.strip())
        return p

    def add_para(self, node, style="Normal"):
        p = self.doc.add_paragraph(style=style)
        self._inline(node, p)
        return p

    def _inline(self, node, p):
        """Vuelca el texto inline de un nodo respetando strong/em/code/br."""
        from bs4 import NavigableString
        for child in node.children:
            if isinstance(child, NavigableString):
                txt = re.sub(r"\s+", " ", str(child))
                if txt:
                    _set_run_font(p.add_run(txt))
            elif child.name in ("strong", "b"):
                r = p.add_run(child.get_text()); _set_run_font(r, bold=True)
            elif child.name in ("em", "i"):
                r = p.add_run(child.get_text()); _set_run_font(r, italic=True)
            elif child.name == "code":
                r = p.add_run(child.get_text()); _set_run_font(r, name="Consolas")
            elif child.name == "br":
                p.add_run().add_break()
            elif child.name == "a":
                r = p.add_run(child.get_text()); _set_run_font(r, color=NAVY)
            else:
                t = child.get_text(" ", strip=True)
                if t:
                    _set_run_font(p.add_run(t))

    def add_lead(self, node):
        p = self.doc.add_paragraph()
        p.paragraph_format.space_before = Pt(2)
        p.paragraph_format.space_after = Pt(10)
        p.paragraph_format.left_indent = Cm(0.4)
        _p_border(p, edges=("left",), color=TH_BG, sz=18)
        for child in node.children:
            pass
        run_text = node.get_text(" ", strip=True)
        r = p.add_run(run_text)
        _set_run_font(r, size=11.5, italic=True, color=NAVY)
        return p

    def add_list(self, node, ordered=False):
        style = "List Number" if ordered else "List Bullet"
        for li in node.find_all("li", recursive=False):
            try:
                p = self.doc.add_paragraph(style=style)
            except KeyError:
                p = self.doc.add_paragraph()
                p.add_run("• ")
            p.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
            self._inline(li, p)

    def add_callout(self, node, label="Nota"):
        text = node.get_text(" ", strip=True)
        tbl = self.doc.add_table(rows=1, cols=1)
        tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
        cell = tbl.cell(0, 0)
        _set_cell_bg(cell, BOX_BG)
        cell.paragraphs[0].text = ""
        lp = cell.paragraphs[0]
        lr = lp.add_run(f"{label}: ")
        _set_run_font(lr, bold=True, size=10, color=NAVY)
        tr = lp.add_run(text)
        _set_run_font(tr, size=10, color=INK)
        lp.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
        self.doc.add_paragraph().paragraph_format.space_after = Pt(4)

    def add_kpis(self, node):
        items = []
        for k in node.select(".kpi"):
            num = k.select_one(".kpi-num")
            lab = k.select_one(".kpi-label")
            if num:
                items.append((num.get_text(" ", strip=True),
                              lab.get_text(" ", strip=True) if lab else ""))
        if not items:
            return
        for num, lab in items:
            p = self.doc.add_paragraph()
            p.paragraph_format.space_after = Pt(2)
            rn = p.add_run(num + "  "); _set_run_font(rn, bold=True, size=12, color=NAVY)
            rl = p.add_run(lab); _set_run_font(rl, size=10, color=GREY)

    def add_table(self, node):
        rows = node.find_all("tr")
        if not rows:
            return
        ncol = max(len(r.find_all(["td", "th"])) for r in rows)
        # leyenda
        cap = node.get("data-caption") or (node.find("caption").get_text(strip=True) if node.find("caption") else None)
        self.tab += 1
        cp = self.doc.add_paragraph(style="Caption")
        cr = cp.add_run(f"Tabla {self.tab}." + (f" {cap}" if cap else ""))
        _set_run_font(cr, size=9, italic=True, color=GREY)

        tbl = self.doc.add_table(rows=0, cols=ncol)
        tbl.style = "Table Grid"
        tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
        for ri, tr in enumerate(rows):
            cells = tr.find_all(["td", "th"])
            row = tbl.add_row().cells
            is_head = (ri == 0 and tr.find("th") is not None) or all(c.name == "th" for c in cells)
            for ci in range(ncol):
                cell = row[ci]
                txt = cells[ci].get_text(" ", strip=True) if ci < len(cells) else ""
                cell.paragraphs[0].text = ""
                run = cell.paragraphs[0].add_run(txt)
                cell.paragraphs[0].alignment = WD_ALIGN_PARAGRAPH.LEFT
                if is_head:
                    _set_cell_bg(cell, TH_BG)
                    _set_run_font(run, size=9.5, bold=True, color=TH_FG)
                else:
                    _set_run_font(run, size=9.5, color=INK)
        self.doc.add_paragraph().paragraph_format.space_after = Pt(4)

    def add_figure(self, svg_tag, caption=None):
        self.fig += 1
        png = None
        if _HAS_CAIRO:
            try:
                svg_str = self._resolve_css_vars(str(svg_tag))
                png = cairosvg.svg2png(bytestring=svg_str.encode("utf-8"),
                                       output_width=1600, background_color="white")
            except Exception:
                png = None
        if png:
            from io import BytesIO
            p = self.doc.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.CENTER
            try:
                p.add_run().add_picture(BytesIO(png), width=Inches(CONTENT_W_IN))
                self.figs_ok += 1
            except Exception:
                self._figure_placeholder()
        else:
            self._figure_placeholder()
        cp = self.doc.add_paragraph(style="Caption")
        cp.alignment = WD_ALIGN_PARAGRAPH.CENTER
        cr = cp.add_run(f"Figura {self.fig}." + (f" {caption}" if caption else ""))
        _set_run_font(cr, size=9, italic=True, color=GREY)

    def _figure_placeholder(self):
        self.figs_fail += 1
        p = self.doc.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        _box_border(p)
        r = p.add_run(f"[Figura {self.fig} — ver versión PDF de diseño]")
        _set_run_font(r, italic=True, size=10, color=GREY)

    def _resolve_css_vars(self, svg_str):
        """Sustituye var(--x) por su valor de :root para que cairosvg pinte colores."""
        if "var(--" not in svg_str or not self.css_vars:
            return svg_str
        def repl(m):
            name = m.group(1).strip()
            default = m.group(2)
            return self.css_vars.get(name, (default.strip() if default else "#333"))
        return re.sub(r"var\(\s*(--[\w-]+)\s*(?:,([^)]*))?\)", repl, svg_str)

    # --- recorrido principal de una sección ---
    def walk(self, container):
        from bs4 import NavigableString
        for el in container.children:
            if isinstance(el, NavigableString):
                continue
            cls = set(el.get("class", []))
            name = el.name
            if name in ("h1", "h2"):
                self.add_heading(el.get_text(" ", strip=True), 1)
            elif name == "h3":
                self.add_heading(el.get_text(" ", strip=True), 2)
            elif name == "h4":
                self.add_heading(el.get_text(" ", strip=True), 3)
            elif "lead" in cls:
                self.add_lead(el)
            elif "kpis" in cls or "kpi-row" in cls:
                self.add_kpis(el)
            elif cls & {"callout", "evidence", "card--evidence"}:
                label = "Evidencia" if (cls & {"evidence", "card--evidence"}) else "Nota"
                self.add_callout(el, label=label)
            elif name == "table":
                self.add_table(el)
            elif name in ("ul", "ol"):
                self.add_list(el, ordered=(name == "ol"))
            elif name in ("figure", "svg") or el.find("svg"):
                svg = el if name == "svg" else el.find("svg")
                capnode = el.find("figcaption")
                cap = capnode.get_text(" ", strip=True) if capnode else None
                if svg is not None:
                    self.add_figure(svg, cap)
            elif name == "p":
                if el.get_text(strip=True):
                    self.add_para(el)
            elif name in ("section", "div", "article"):
                self.walk(el)  # recursión en contenedores
            else:
                txt = el.get_text(" ", strip=True)
                if txt:
                    self.add_para(el)


# ----------------------------------------------------------------------------
def _parse_css_vars(css_path):
    vars_ = {}
    if not css_path or not Path(css_path).exists():
        return vars_
    css = Path(css_path).read_text(encoding="utf-8", errors="ignore")
    m = re.search(r":root\s*\{(.*?)\}", css, re.DOTALL)
    if m:
        for name, val in re.findall(r"(--[\w-]+)\s*:\s*([^;]+);", m.group(1)):
            vars_[name.strip()] = val.strip()
    return vars_


def _derive_meta_from_html(soup, meta):
    """Rellena meta faltante leyendo la portada de diseño del HTML."""
    def grab(sel):
        el = soup.select_one(sel)
        return el.get_text(" ", strip=True) if el else None
    meta.setdefault("titulo", grab(".cover-title") or "Propuesta Técnica")
    meta.setdefault("objeto", grab(".cover-sub") or "[OBJETO DEL PROCESO]")
    return meta


def build(master: Path, out: Path, meta: dict, css_path: Path | None):
    soup = BeautifulSoup(master.read_text(encoding="utf-8"), "lxml")
    meta = _derive_meta_from_html(soup, dict(meta))
    css_vars = _parse_css_vars(css_path)

    doc = Document()
    sec = doc.sections[0]
    sec.page_height, sec.page_width = Inches(11), Inches(8.5)  # Carta
    for side in ("top_margin", "bottom_margin", "left_margin", "right_margin"):
        setattr(sec, side, Cm(2.5))

    _setup_styles(doc)
    _set_lang(doc)
    _cover(doc, meta)
    _toc(doc)
    _header_footer(doc, meta)

    builder = Builder(doc, css_vars)
    sections = soup.find_all("section")
    targets = sections if sections else [soup.body or soup]
    for s in targets:
        if "cover" in set(s.get("class", [])):
            continue  # la portada de diseño no va al Word formal
        builder.walk(s)

    # propiedades del documento
    cp = doc.core_properties
    cp.title = meta.get("titulo", "Propuesta Técnica")
    cp.author = meta.get("proponente", "Proponente")
    cp.subject = f"Proceso {meta.get('proceso', '')} — {meta.get('entidad', '')}".strip(" —")
    cp.category = "Propuesta SECOP II"
    cp.comments = "Generado por el plugin propuestas-secop (build_docx.py)."

    _enable_update_fields(doc)
    doc.save(str(out))
    print(f"DOCX generado: {out}")
    print(f"  Títulos: {builder.h1} H1 · figuras: {builder.figs_ok} ok / {builder.figs_fail} placeholder · tablas: {builder.tab}")
    if builder.figs_fail:
        print("  WARN: algunas figuras no se rasterizaron; revisa cairosvg o el SVG. Quedaron como placeholder.")


def _load_meta(argv):
    meta, css, positional = {}, None, []
    i = 0
    while i < len(argv):
        a = argv[i]
        if a == "--meta":
            i += 1; meta = json.loads(Path(argv[i]).read_text(encoding="utf-8"))
        elif a == "--css":
            i += 1; css = argv[i]
        else:
            positional.append(a)
        i += 1
    return meta, css, positional


def main():
    meta, css, pos = _load_meta(sys.argv[1:])
    if not pos:
        raise SystemExit("Uso: python3 build_docx.py <maestro.html> [salida.docx] [--meta meta.json] [--css styles.css]")
    master = Path(pos[0])
    out = Path(pos[1]) if len(pos) > 1 else master.with_suffix(".docx")
    if css is None:
        cand = master.parent / "styles.css"
        css = str(cand) if cand.exists() else str(Path(__file__).parent / "styles.css")
    build(master, out, meta, css)


if __name__ == "__main__":
    main()
