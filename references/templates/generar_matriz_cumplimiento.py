#!/usr/bin/env python3
"""
Genera la matriz exhaustiva de cumplimiento de una convocatoria SECOP II.

Plantilla agnóstica de empresa: los datos del proceso y del proponente NO van
hardcodeados. El proponente lo elige la skill pp-proponente (proponente único /
consorcio / unión temporal) ANTES de evaluar el cumplimiento, y sus capacidades
salen del roster de fichas en references/roster/<empresa>.md (una ficha por
empresa) más la plantilla references/ficha-empresa.template.md; el inventario de
equipo sale de references/perfiles-equipo.template.md.

Reemplace los marcadores [VERIFICAR]/[CAMPO] con los datos reales del proceso y
del proponente seleccionado antes de ejecutar.

Salida:
  <ruta de convocatorias del usuario>/<proceso>/03-matriz/Matriz_Cumplimiento_<proceso>.xlsx

Hojas:
  00 · Portada y resumen ejecutivo
  01 · Requisitos jurídicos
  02 · Requisitos financieros
  03 · Requisitos técnicos — Experiencia
  04 · Requisitos técnicos — capacidad institucional y acreditaciones
  05 · Equipo mínimo
  06 · Equipo adicional (puntaje)
  07 · Documento técnico-metodológico
  08 · Anexos y formatos
  09 · Cronograma interno
  10 · Matriz de riesgos
  11 · Criterios de evaluación (placeholder)
"""

from datetime import date
from pathlib import Path

from openpyxl import Workbook
from openpyxl.comments import Comment
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
from openpyxl.utils import get_column_letter
from openpyxl.worksheet.worksheet import Worksheet

# Rutas — reemplazar con la ruta real de convocatorias del usuario y el proceso.
BASE = Path("[VERIFICAR — ruta de convocatorias del usuario]/[CAMPO — proceso]")
OUT = BASE / "03-matriz" / "Matriz_Cumplimiento_[CAMPO — proceso].xlsx"

FECHA_DOC = "[CAMPO — fecha del documento]"
CIERRE = "[CAMPO — fecha y hora de cierre SECOP II]"
PROCESO = "[CAMPO — número de proceso]"
ENTIDAD = "[CAMPO — entidad contratante]"
BENEFICIARIO = "[CAMPO — beneficiario técnico]"
PRESUPUESTO = "[CAMPO — presupuesto oficial en COP y SMMLV]"
MODALIDAD = "[CAMPO — modalidad SECOP II (licitación pública / selección abreviada / concurso de méritos / mínima cuantía / contratación directa)]"
PROPONENTE = "[CAMPO — proponente recomendado por pp-proponente (único / consorcio / unión temporal)]"
ALIADO = "[CAMPO — aliado(s) o integrante(s) del roster, si aplica]"
PLAN_B = "[CAMPO — figura alterna del proponente, si aplica]"

# ------------------------ Paleta y estilos ------------------------

TEAL = "1B6B6D"
TEAL_DARK = "155556"
TEAL_LIGHT = "E8F4F4"
INK = "1A1A1A"
BODY = "3D3D3D"
MUTED = "5F5F5B"
BORDER = "E5E5E0"
BG_ALT = "F2F1EE"
WHITE = "FFFFFF"
RED = "B91C1C"
AMBER = "B45309"
GREEN = "065F46"
GREY = "6B7280"

THIN = Side(border_style="thin", color=BORDER)
ALL_BORDER = Border(left=THIN, right=THIN, top=THIN, bottom=THIN)


def ftitle(size: int = 18) -> Font:
    return Font(name="Calibri", size=size, bold=True, color=INK)


def fhead() -> Font:
    return Font(name="Calibri", size=10, bold=True, color=WHITE)


def fbody(bold: bool = False, color: str = BODY, size: int = 10) -> Font:
    return Font(name="Calibri", size=size, bold=bold, color=color)


def fmono(color: str = MUTED, size: int = 9, bold: bool = False) -> Font:
    return Font(name="Consolas", size=size, color=color, bold=bold)


def fill(hex_color: str) -> PatternFill:
    return PatternFill("solid", fgColor=hex_color)


def header_row(ws: Worksheet, row: int, cols: list, widths: list):
    for i, (label, w) in enumerate(zip(cols, widths), start=1):
        cell = ws.cell(row=row, column=i, value=label)
        cell.font = fhead()
        cell.fill = fill(TEAL)
        cell.alignment = Alignment(horizontal="left", vertical="center", wrap_text=True)
        cell.border = ALL_BORDER
        ws.column_dimensions[get_column_letter(i)].width = w
    ws.row_dimensions[row].height = 30


def write_row(ws: Worksheet, row: int, values: list, alt: bool = False):
    bg = BG_ALT if alt else WHITE
    for i, v in enumerate(values, start=1):
        cell = ws.cell(row=row, column=i, value=v)
        cell.font = fbody()
        cell.fill = fill(bg)
        cell.alignment = Alignment(horizontal="left", vertical="top", wrap_text=True)
        cell.border = ALL_BORDER


def status_palette(text: str):
    """Devuelve (bg, fg) para el chip de estado."""
    t = (text or "").lower()
    if t in ("verde",) or "ok" in t or "cumple" in t or "completo" in t or "firmado" in t:
        return ("DCFCE7", GREEN)
    if (
        t in ("amarillo",)
        or "curso" in t
        or "progres" in t
        or "verificar" in t
        or "pend" in t
        or "tramite" in t
        or "trámite" in t
        or "diseño" in t
        or "borrador" in t
    ):
        return ("FEF3C7", AMBER)
    if (
        t in ("rojo",)
        or "no cumple" in t
        or "brecha" in t
        or "crítico" in t
        or "critico" in t
        or "bloque" in t
        or "faltante" in t
        or "no inicia" in t
    ):
        return ("FEE2E2", RED)
    if t in ("gris",) or "no aplica" in t or "n/a" in t:
        return ("E5E7EB", GREY)
    return (TEAL_LIGHT, TEAL_DARK)


def add_status(ws: Worksheet, row: int, col: int, text: str):
    cell = ws.cell(row=row, column=col, value=text)
    bg, fg = status_palette(text)
    cell.fill = fill(bg)
    cell.font = Font(name="Calibri", size=10, bold=True, color=fg)
    cell.alignment = Alignment(horizontal="center", vertical="center", wrap_text=True)
    cell.border = ALL_BORDER


def add_comment(ws: Worksheet, row: int, col: int, text: str, author: str = "Ing. Propuestas"):
    cell = ws.cell(row=row, column=col)
    cell.comment = Comment(text, author)


def title_block(ws: Worksheet, row: int, title: str, subtitle: str = ""):
    ws.cell(row=row, column=1, value=title).font = ftitle(20)
    ws.cell(row=row, column=1).alignment = Alignment(vertical="center")
    ws.row_dimensions[row].height = 32
    if subtitle:
        ws.cell(row=row + 1, column=1, value=subtitle).font = fmono(MUTED, 10)
        ws.cell(row=row + 1, column=1).alignment = Alignment(vertical="center")
        ws.row_dimensions[row + 1].height = 18
    # Banner del proceso
    ws.cell(row=row + 2, column=1, value=f"Proceso {PROCESO}  ·  Cierre {CIERRE}  ·  Documento {FECHA_DOC}").font = fmono(TEAL_DARK, 9, bold=True)
    ws.row_dimensions[row + 2].height = 16


def section_label(ws: Worksheet, row: int, label: str):
    cell = ws.cell(row=row, column=1, value=label.upper())
    cell.font = Font(name="Consolas", size=10, bold=True, color=TEAL)
    cell.alignment = Alignment(vertical="center")
    ws.row_dimensions[row].height = 22


# ============================================================================
#                              DATOS DE LA MATRIZ
# ============================================================================
#
# Las listas siguientes son PLANTILLAS. Cada una trae una fila-ejemplo con
# marcadores [CAMPO]/[VERIFICAR] que ilustran la aridad de la tupla esperada por
# las funciones de hoja. Duplique la fila por cada requisito real del pliego y
# llene los datos del proponente seleccionado (roster/<empresa>.md) y del
# inventario de perfiles (perfiles-equipo.template.md).

# ---------- 01 · Requisitos jurídicos (capacidad jurídica) ----------
REQ_JURIDICOS = [
    # id, requisito, norma/numeral, responsable, evidencia, fecha_objetivo, estado, observacion
    ("RJ-01", "[CAMPO — requisito jurídico habilitante del pliego]",
     "[CAMPO — norma / numeral del pliego]",
     "[CAMPO — responsable (proponente seleccionado)]",
     "[CAMPO — evidencia esperada]",
     "[CAMPO — fecha objetivo]", "Pendiente",
     "[CAMPO — observación / ruta de cierre]"),
    # Requisitos jurídicos típicos a verificar contra el pliego:
    #   documento de identidad del representante legal; existencia y representación
    #   legal vigente; objeto social pertinente; RUP vigente y en firme
    #   (Decreto 1082/2015, UNSPSC); autorización del órgano competente para
    #   ofertar; carta de presentación firmada; poder especial si se delega;
    #   manifestación de no inhabilidades/incompatibilidades (Ley 80/1993,
    #   Ley 1474/2011); manifestación SARLAFT / listas restrictivas; pago de
    #   aportes SSI y parafiscales (Ley 789/2002 art. 50); revisor fiscal
    #   certificado JCC (Ley 43/1990); documento de constitución del proponente
    #   plural (consorcio / unión temporal) si aplica; garantía de seriedad de la
    #   oferta (Decreto 1082/2015 art. 2.2.1.2.3.1.6); anexo técnico oficial
    #   suscrito; compromiso de confidencialidad (Ley 1581/2012).
]

# ---------- 02 · Requisitos financieros ----------
REQ_FINANCIEROS = [
    # id, indicador, formula, umbral, responsable, evidencia, estado, observacion
    ("RF-01", "Índice de liquidez",
     "Activo corriente / Pasivo corriente",
     "[CAMPO — umbral exigido por el pliego]",
     "[CAMPO — responsable financiero del proponente]",
     "EEFF firmados por revisor fiscal + cálculo",
     "Pendiente",
     "[CAMPO — observación]"),
    ("RF-02", "Índice de endeudamiento",
     "Pasivo total / Activo total",
     "[CAMPO — umbral exigido por el pliego]",
     "[CAMPO — responsable financiero del proponente]",
     "EEFF firmados",
     "Pendiente",
     "[CAMPO — observación]"),
    ("RF-03", "Capital de trabajo (COP)",
     "Activo corriente − Pasivo corriente",
     "[CAMPO — umbral exigido (% del presupuesto)]",
     "[CAMPO — responsable financiero del proponente]",
     "EEFF firmados",
     "Pendiente",
     "[CAMPO — observación]"),
    ("RF-04", "Estados financieros + revisor fiscal certificado JCC",
     "EEFF NIIF firmados por contador y revisor fiscal con tarjeta profesional vigente",
     "Documento físico + certificación",
     "[CAMPO — revisor fiscal del proponente]",
     "EEFF firmados + tarjeta profesional + certificación JCC",
     "Pendiente",
     "Soporte obligatorio anexo a los indicadores."),
]

# Plantilla cálculo. En proponente plural (consorcio / unión temporal) los
# indicadores se ponderan por % de participación de cada integrante del roster.
FINANCIERO_TEMPLATE = [
    ("Liquidez", "[CAMPO — umbral]", "", "", ""),
    ("Endeudamiento", "[CAMPO — umbral]", "", "", ""),
    ("Capital de trabajo", "[CAMPO — umbral (% × presupuesto)]", "", "", ""),
    ("Patrimonio", "Referencia adicional", "", "", ""),
]

# ---------- 03 · Requisitos técnicos — Experiencia ----------
REQ_EXP = [
    ("RT-01", "[CAMPO — número de contratos y suma mínima en SMMLV exigida]",
     "[CAMPO — numeral del pliego · requisitos técnicos]",
     "[CAMPO — regla de sumatoria en SMMLV]",
     "[CAMPO — responsable (proponente)]",
     "Certificaciones cliente + contratos firmados",
     "Pendiente",
     "[CAMPO — observación · BLOQUEANTE si la experiencia es el filtro]"),
    ("RT-02", "[CAMPO — número mínimo de contratos con UNSPSC vigentes]",
     "Pliego · Codificación UNSPSC",
     "[CAMPO — códigos UNSPSC válidos del proceso]",
     "[CAMPO — responsable (proponente)]",
     "RUP del proponente con UNSPSC y contratos inscritos",
     "Pendiente",
     "[CAMPO — observación]"),
    ("RT-03", "[CAMPO — contrato cualitativo #1 (objeto similar)]",
     "Pliego · cualitativo crítico",
     "[CAMPO — objeto que debe acreditar el contrato]",
     "[CAMPO — quién lo aporta en el proponente]",
     "Certificación cliente con descripción detallada + contrato",
     "Crítico",
     "[CAMPO — observación]"),
    ("RT-04", "[CAMPO — contrato cualitativo #2 (objeto similar)]",
     "Pliego · cualitativo crítico",
     "[CAMPO — objeto que debe acreditar el contrato]",
     "[CAMPO — quién lo aporta en el proponente]",
     "Certificación cliente + contrato",
     "Crítico",
     "[CAMPO — observación]"),
    ("RT-05", "[CAMPO — contrato cualitativo #3 (objeto similar)]",
     "Pliego · cualitativo crítico",
     "[CAMPO — objeto que debe acreditar el contrato]",
     "[CAMPO — quién lo aporta en el proponente]",
     "Certificación cliente + contrato",
     "Crítico",
     "[CAMPO — observación · evaluar figura alterna si falta]"),
    ("RT-06", "Certificaciones de cumplimiento — ejecución a satisfacción y sin terminación anticipada",
     "Pliego · Requisitos técnicos",
     "Cada certificación debe atestiguar cumplimiento a satisfacción",
     "[CAMPO — responsable (proponente)]",
     "Carta de certificación firmada por contratante con datos completos",
     "Pendiente",
     "Si falta el atestado de 'a satisfacción', el contrato no se computa."),
    ("RT-07", "Tamaño empresarial / MiPyme — puntaje adicional",
     "Pliego · Ley 590/2000 · Decreto 957/2019",
     "Certificación de tamaño",
     "[CAMPO — responsable (proponente)]",
     "Certificación de tamaño empresarial firmada",
     "Por definir",
     "[CAMPO — verificar si alguna empresa del roster es MiPyme y suma puntaje]"),
]

# Plantilla de contratos (en blanco para llenar — N filas según el pliego)
CONTRATOS_TEMPLATE = [
    ("1", "", "", "", "", "", "", "", ""),
    ("2", "", "", "", "", "", "", "", ""),
    ("3", "", "", "", "", "", "", "", ""),
    ("4", "", "", "", "", "", "", "", ""),
]

# ---------- 04 · Requisitos técnicos — capacidad institucional y acreditaciones ----------
REQ_IES = [
    ("RTE-01", "[CAMPO — requisito de capacidad institucional / acreditación exigido]",
     "[CAMPO — numeral del pliego · requisitos específicos]",
     "[CAMPO — responsable (proponente)]",
     "[CAMPO — evidencia (resolución / certificado / acreditación)]",
     "[CAMPO — fecha objetivo]", "Pendiente",
     "[CAMPO — observación]"),
    ("RTE-02", "[CAMPO — segundo requisito específico]",
     "[CAMPO — norma aplicable]",
     "[CAMPO — responsable (proponente)]",
     "[CAMPO — evidencia]",
     "[CAMPO — fecha objetivo]", "Pendiente",
     "[CAMPO — observación]"),
    ("RTE-03", "[CAMPO — acreditación / certificación de calidad vigente]",
     "[CAMPO — norma / acuerdo aplicable]",
     "[CAMPO — responsable (proponente)]",
     "[CAMPO — resolución / certificado vigente]",
     "[CAMPO — fecha objetivo]", "Verificar",
     "[CAMPO — verificar vigencia y anexar copia]"),
    ("RTE-04", "[CAMPO — acreditación específica del objeto contractual]",
     "[CAMPO — norma aplicable]",
     "[CAMPO — responsable (proponente)]",
     "[CAMPO — resolución / certificado vigente]",
     "[CAMPO — fecha objetivo]", "Verificar",
     "[CAMPO — verificar vigencia y anexar copia]"),
    ("RTE-05", "Anexo Técnico oficial suscrito por representante legal",
     "Pliego · Anexo Técnico SECOP II",
     "[CAMPO — representante legal del proponente]",
     "Anexo Técnico firmado y devuelto en formato oficial",
     "[CAMPO — fecha objetivo]", "Pendiente",
     "Depende de descarga oficial del Anexo Técnico (P0)."),
    ("RTE-06", "[CAMPO — requisito de investigación / grupos reconocidos, si aplica]",
     "[CAMPO — acreditación específica para perfiles del equipo]",
     "[CAMPO — responsable (proponente)]",
     "[CAMPO — certificación + soportes]",
     "[CAMPO — fecha objetivo]", "Crítico",
     "[CAMPO — BLOQUEANTE si el pliego exige perfiles con acreditación especial]"),
    ("RTE-07", "Documento técnico-metodológico del objeto contractual",
     "Pliego · Anexo Técnico",
     "[CAMPO — equipo redactor]",
     "[CAMPO — extensión / formato exigido]",
     "[CAMPO — fecha objetivo]", "En diseño",
     "Eje vertebral de la propuesta técnica."),
    ("RTE-08", "[CAMPO — articulación con sistemas / estándares exigidos por el cliente]",
     "[CAMPO — obligación específica del pliego]",
     "[CAMPO — equipo redactor]",
     "[CAMPO — capítulo dedicado + mapeo de entregables]",
     "[CAMPO — fecha objetivo]", "Pendiente",
     "[CAMPO — investigar estándares / normas internas del cliente]"),
    ("RTE-09", "[CAMPO — alineación con marco metodológico / modelo del cliente]",
     "[CAMPO — obligación específica del pliego]",
     "[CAMPO — equipo redactor]",
     "[CAMPO — capítulo dedicado con citas y mapeo]",
     "[CAMPO — fecha objetivo]", "En diseño",
     "[CAMPO — observación]"),
]

# ---------- 05 · Equipo mínimo ----------
# Inventario de perfiles: references/perfiles-equipo.template.md
EQUIPO_MINIMO = [
    # id, rol, perfil_pliego, candidato, pregrado, posgrado, exp_general, exp_especifica, acred_especial, cv_estado, estado
    ("EQ-01", "[CAMPO — rol del perfil mínimo]",
     "[CAMPO — perfil exacto exigido por el pliego]",
     "",
     "[CAMPO — pregrado exigido]",
     "[CAMPO — posgrado exigido]",
     "[CAMPO — años de experiencia general]",
     "[CAMPO — experiencia específica exigida]",
     "[CAMPO — Sí/No acreditación especial]",
     "Pendiente",
     "Crítico"),
    # Duplique esta fila por cada perfil del equipo mínimo. Marque en la columna
    # 'acreditación especial' (índice 8) "Sí" cuando el pliego exija una
    # certificación / grupo reconocido para ese rol; la hoja lo resalta en rojo.
]

# ---------- 06 · Equipo adicional (puntaje) ----------
EQUIPO_ADICIONAL = [
    ("EA-01", "[CAMPO — rol adicional propuesto]",
     "[CAMPO — perfil clave que aporta puntaje]",
     "[CAMPO — empresa del roster que lo aporta]",
     "[CAMPO — candidato propuesto]",
     "[CAMPO — aporte estratégico al objeto]", "Pendiente"),
    # Duplique por cada perfil adicional que sume puntaje en la evaluación.
]

# ---------- 07 · Documento técnico-metodológico ----------
DOCUMENTO_TECNICO = [
    # id, capitulo, contenido, paginas, redactor, revisor, estado, fecha
    ("DT-01", "01. Resumen ejecutivo y comprensión del encargo",
     "[CAMPO — tesis vinculante · ejes diferenciadores · arquitectura del proponente · valor agregado]",
     "1-2", "[CAMPO — redactor]", "Director propuesta",
     "En diseño", "[CAMPO — fecha objetivo]"),
    ("DT-02", "[CAMPO — capítulo del marco metodológico del cliente]",
     "[CAMPO — contenido]",
     "1-2", "[CAMPO — redactor]", "[CAMPO — revisor]",
     "En diseño", "[CAMPO — fecha objetivo]"),
    ("DT-03", "[CAMPO — capítulo de marco metodológico técnico]",
     "[CAMPO — contenido (frameworks, instrumentos, validación)]",
     "3-4", "[CAMPO — redactor]", "[CAMPO — revisor]",
     "En diseño", "[CAMPO — fecha objetivo]"),
    ("DT-04", "[CAMPO — capítulo de plan de trabajo / instrumentos]",
     "[CAMPO — contenido]",
     "2", "[CAMPO — redactor]", "[CAMPO — revisor]",
     "En diseño", "[CAMPO — fecha objetivo]"),
    ("DT-05", "[CAMPO — capítulo de análisis de hallazgos esperados]",
     "[CAMPO — contenido]",
     "2", "[CAMPO — redactor]", "[CAMPO — revisor]",
     "En diseño", "[CAMPO — fecha objetivo]"),
    ("DT-06", "[CAMPO — capítulo de diseño / propuesta de solución]",
     "[CAMPO — contenido]",
     "2-3", "[CAMPO — redactor]", "[CAMPO — revisor]",
     "En diseño", "[CAMPO — fecha objetivo]"),
    ("DT-07", "[CAMPO — capítulo de tecnología y gobernanza del proponente]",
     "[CAMPO — contenido (capacidades técnicas del proponente, gobernanza, cumplimiento)]",
     "1-2", "[CAMPO — redactor]", "[CAMPO — Líder TIC]",
     "En diseño", "[CAMPO — fecha objetivo]"),
    ("DT-08", "[CAMPO — capítulo de articulación con sistemas del cliente]",
     "[CAMPO — contenido]",
     "1-2", "[CAMPO — redactor]", "Calidad",
     "Pendiente", "[CAMPO — fecha objetivo]"),
    ("DT-09", "[CAMPO — capítulo de investigación / valor académico, si aplica]",
     "[CAMPO — contenido]",
     "1-2", "[CAMPO — redactor]", "[CAMPO — revisor]",
     "Pendiente", "[CAMPO — fecha objetivo]"),
    ("DT-10", "10. Equipo y gobierno del proyecto",
     "[CAMPO — perfiles mínimos · equipo adicional · organigrama · comités · matriz FTE · inhabilidades]",
     "1-2", "Director propuesta", "Director propuesta",
     "En diseño", "[CAMPO — fecha objetivo]"),
    ("DT-11", "11. Transferencia de conocimiento al cliente",
     "[CAMPO — kit · formación · manuales · capacidades instaladas]",
     "1", "[CAMPO — redactor]", "Director propuesta",
     "En diseño", "[CAMPO — fecha objetivo]"),
    ("DT-12", "12. Aseguramiento de calidad y propiedad intelectual",
     "[CAMPO — estándares ISO/NTC aplicables · derechos de autor · integridad]",
     "1", "[CAMPO — redactor]", "Calidad",
     "En diseño", "[CAMPO — fecha objetivo]"),
    ("DT-13", "13. Soporte técnico / PQRS",
     "[CAMPO — mesa de servicio · SLA · canales · escalación · informes]",
     "1", "[CAMPO — redactor]", "[CAMPO — Líder TIC]",
     "Pendiente", "[CAMPO — fecha objetivo]"),
    ("DT-14", "14. Cronograma, hitos y entregables",
     "[CAMPO — fases · Gantt · productos por fase · aprobadores]",
     "1-2", "Director propuesta", "Director propuesta",
     "En diseño", "[CAMPO — fecha objetivo]"),
    ("DT-15", "15. Riesgos del proyecto, mitigaciones y cierre",
     "[CAMPO — riesgos contractuales · figura alterna · cláusulas de salida · sostenibilidad]",
     "1", "[CAMPO — redactor]", "Jurídico",
     "Pendiente", "[CAMPO — fecha objetivo]"),
]

# ---------- 08 · Anexos y formatos (SECOP II) ----------
ANEXOS = [
    # id, anexo, origen, responsable, formato, plazo, estado, notas
    ("AX-01", "Carta de presentación de la oferta",
     "Pliego · Formato oficial SECOP II",
     "[CAMPO — representante legal del proponente]", "PDF firma digital",
     "[CAMPO — plazo]", "Pendiente",
     "Usar formato exacto del pliego. Vigencia ≥ 90 días."),
    ("AX-02", "Manifestación de no inhabilidades e incompatibilidades",
     "Pliego · Ley 80/1993 art. 8 · Ley 1474/2011",
     "[CAMPO — proponente] + cada miembro del equipo", "PDF firmado",
     "[CAMPO — plazo]", "Pendiente",
     "Una por cada miembro del equipo mínimo y adicional."),
    ("AX-03", "Manifestación SARLAFT y listas restrictivas",
     "Pliego · SARLAFT",
     "[CAMPO — área de cumplimiento del proponente]", "PDF firmado",
     "[CAMPO — plazo]", "Pendiente",
     "Incluir consulta efectiva OFAC/ONU/PEP."),
    ("AX-04", "Garantía de seriedad de la oferta",
     "Pliego · Decreto 1082/2015 art. 2.2.1.2.3.1.6",
     "[CAMPO — tesorería del proponente]", "Póliza aseguradora",
     "[CAMPO — plazo]", "Pendiente",
     "[CAMPO — % del presupuesto · vigencia · beneficiario (entidad)]."),
    ("AX-05", "Documento de constitución del proponente plural (consorcio / unión temporal)",
     "Decreto 1082/2015 · figura del proponente",
     "[CAMPO — integrantes del roster]", "Documento firmado",
     "[CAMPO — plazo]", "Pendiente",
     "Solo si pp-proponente recomienda consorcio o unión temporal; en proponente único no aplica."),
    ("AX-06", "CVs equipo mínimo + diplomas + certificaciones laborales",
     "Pliego · Equipo mínimo",
     "Director propuesta + RH del proponente", "PDF por persona",
     "[CAMPO — plazo]", "Pendiente",
     "Carpeta por perfil con todos los soportes."),
    ("AX-07", "CVs equipo adicional + soportes",
     "Pliego · Equipo adicional (puntaje)",
     "Director propuesta + RH del proponente", "PDF por persona",
     "[CAMPO — plazo]", "Pendiente",
     "Perfiles adicionales para sumar puntaje."),
    ("AX-08", "[CAMPO — certificaciones de acreditación especial de perfiles, si aplica]",
     "Pliego · perfiles del equipo",
     "[CAMPO — responsable (proponente)]", "Certificación oficial + soportes",
     "[CAMPO — plazo]", "Crítico",
     "[CAMPO — BLOQUEANTE si el pliego exige perfiles con acreditación especial]."),
    ("AX-09", "[CAMPO — certificación técnica específica de perfil, si aplica]",
     "Pliego · perfil técnico",
     "[CAMPO — responsable (proponente)]", "Certificado de fabricante / acreditación",
     "[CAMPO — plazo]", "Crítico",
     "Verificar certificaciones vigentes."),
    ("AX-10", "Certificaciones de experiencia — contratos aportados",
     "Pliego · Experiencia habilitante",
     "[CAMPO — contratación del proponente]", "Certificación cliente firmada",
     "[CAMPO — plazo]", "Pendiente",
     "Debe constar UNSPSC, monto, plazo, ejecución a satisfacción."),
    ("AX-11", "Contratos firmados — contratos aportados",
     "Pliego · Experiencia habilitante",
     "[CAMPO — contratación del proponente]", "PDF de cada contrato",
     "[CAMPO — plazo]", "Pendiente",
     "Aportar también acta de inicio y acta de liquidación si aplica."),
    ("AX-12", "RUP del proponente vigente y en firme",
     "Pliego · Decreto 1082/2015",
     "[CAMPO — contratación del proponente]", "Certificado RUP",
     "[CAMPO — plazo]", "Pendiente",
     "[CAMPO — confirmar UNSPSC exigidos por el proceso]."),
    ("AX-13", "[CAMPO — certificado de existencia y representación legal]",
     "Pliego · Decreto 1082/2015",
     "[CAMPO — responsable (proponente)]", "PDF certificado",
     "[CAMPO — plazo]", "Pendiente",
     ""),
    ("AX-14", "[CAMPO — autorización del órgano competente para ofertar]",
     "Pliego · estatutos del proponente",
     "[CAMPO — responsable (proponente)]", "Acta firmada",
     "[CAMPO — plazo]", "Pendiente",
     ""),
    ("AX-15", "[CAMPO — acreditación / certificación de calidad vigente]",
     "Pliego · requisitos específicos",
     "[CAMPO — responsable (proponente)]", "PDF resolución / certificado",
     "[CAMPO — plazo]", "Verificar",
     "[CAMPO — vigencia]."),
    ("AX-16", "[CAMPO — segunda acreditación específica, si aplica]",
     "Pliego · requisitos específicos",
     "[CAMPO — responsable (proponente)]", "PDF resolución / certificado",
     "[CAMPO — plazo]", "Verificar",
     "[CAMPO — vigencia]."),
    ("AX-17", "EEFF firmados por revisor fiscal",
     "Pliego · Requisitos financieros",
     "[CAMPO — área administrativa del proponente]", "PDF EEFF + dictamen",
     "[CAMPO — plazo]", "Pendiente",
     "[CAMPO — BLOQUEANTE · verificar capital de trabajo]."),
    ("AX-18", "Tarjeta profesional revisor fiscal + certificación JCC vigente",
     "Pliego · Ley 43/1990",
     "[CAMPO — revisor fiscal del proponente]", "PDF tarjeta + cert. JCC",
     "[CAMPO — plazo]", "Pendiente",
     ""),
    ("AX-19", "Certificación pago SSI y parafiscales — últimos 6 meses",
     "Pliego · Ley 789/2002 art. 50",
     "[CAMPO — revisor fiscal del proponente]", "Certificación firmada",
     "[CAMPO — plazo]", "Pendiente",
     ""),
    ("AX-20", "[CAMPO — acta del órgano competente autorizando presentación]",
     "Pliego · estatutos del proponente",
     "[CAMPO — responsable (proponente)]", "Acta firmada",
     "[CAMPO — plazo]", "Pendiente",
     ""),
    ("AX-21", "Anexo Técnico oficial suscrito",
     "Pliego · Anexo Técnico SECOP II",
     "[CAMPO — representante legal del proponente]", "PDF firmado",
     "[CAMPO — plazo]", "Pendiente",
     "Depende de descarga del pliego."),
    ("AX-22", "Compromiso de confidencialidad y manejo de datos personales",
     "Ley 1581/2012",
     "[CAMPO — proponente] + equipo", "PDF firmado por persona",
     "[CAMPO — plazo]", "Pendiente",
     "Para todos los integrantes del proyecto."),
    ("AX-23", "[CAMPO — anexo visual / mockups diferenciadores, si aplica]",
     "Diferenciador competitivo · documento técnico",
     "[CAMPO — equipo de diseño del proponente]", "Imágenes anexas / link",
     "[CAMPO — plazo]", "Pendiente",
     "Anexo visual del documento técnico-metodológico."),
    ("AX-24", "Matriz de cumplimiento del proponente (este documento)",
     "Buena práctica · facilita evaluación",
     "Director propuesta", "Excel + PDF",
     "[CAMPO — plazo]", "En curso",
     "Versionar y archivar versión final."),
    ("AX-25", "Documento técnico-metodológico",
     "Pliego · obligación específica",
     "Equipo redactor", "PDF firmado por representante legal",
     "[CAMPO — plazo]", "En diseño",
     "Pieza central de la propuesta."),
    ("AX-26", "[CAMPO — política / anexo de cumplimiento del proponente, si aplica]",
     "Diferenciador · cumplimiento",
     "[CAMPO — responsable (proponente)]", "PDF",
     "[CAMPO — plazo]", "Pendiente",
     "Adjuntar como anexo técnico."),
    ("AX-27", "[CAMPO — formato de consentimiento informado, si el objeto lo requiere]",
     "Ley 1581/2012",
     "[CAMPO — responsable (proponente)] + Jurídico", "PDF formato",
     "[CAMPO — plazo]", "Pendiente",
     "Si el objeto contractual recoge datos personales."),
]

# ---------- 09 · Cronograma interno (día a día) ----------
CRONOGRAMA = [
    # fecha, hito, responsable, entregable, prioridad
    ("[CAMPO — fecha]", "Cierre matriz de auditoría · asignación de tareas",
     "Director propuesta",
     "Matriz de auditoría + asignaciones", "P0"),
    ("[CAMPO — fecha]", "Descarga pliego oficial + Anexo Técnico + adendas + minuta + formatos",
     "Usuario (cuenta SECOP II)",
     "Carpeta `01-pliego/` con archivos oficiales", "P0"),
    ("[CAMPO — fecha]", "Selección de la figura del proponente (pp-proponente)",
     "Director propuesta",
     "Proponente recomendado (único / consorcio / unión temporal)", "P0"),
    ("[CAMPO — fecha]", "Auditar RUP del proponente contra los UNSPSC del proceso",
     "[CAMPO — contratación del proponente]",
     "Resultado de auditoría RUP", "P0"),
    ("[CAMPO — fecha]", "Comprometer los perfiles del equipo mínimo",
     "Director propuesta + proponente",
     "Cartas de compromiso firmadas", "P0"),
    ("[CAMPO — fecha]", "Definir contratos a aportar + obtener certificaciones",
     "[CAMPO — contratación del proponente]",
     "Carpeta con contratos + certificaciones", "P0"),
    ("[CAMPO — fecha]", "Recopilar CVs de los perfiles + diplomas + certificaciones",
     "Director propuesta",
     "Carpetas anexos `05-anexos/CVs/`", "P0"),
    ("[CAMPO — fecha]", "V1 documento técnico-metodológico",
     "Equipo redactor",
     "Borrador 1", "P1"),
    ("[CAMPO — fecha]", "Cálculo financiero del proponente · validar indicadores",
     "[CAMPO — área administrativa del proponente]",
     "Hoja de cálculo con ratios", "P0"),
    ("[CAMPO — fecha]", "Solicitar póliza de seriedad de la oferta",
     "[CAMPO — tesorería del proponente]",
     "Solicitud emitida a aseguradora", "P0"),
    ("[CAMPO — fecha]", "Validación jurídica completa de requisitos habilitantes",
     "[CAMPO — jurídico del proponente]",
     "Checklist firmado", "P0"),
    ("[CAMPO — fecha]", "QA editorial · revisión ortotipográfica · paleta visual",
     "Equipo redactor + diseñador",
     "Versión maquetada", "P1"),
    ("[CAMPO — fecha]", "Contratar póliza · recibir póliza emitida",
     "[CAMPO — tesorería del proponente]",
     "Póliza recibida", "P0"),
    ("[CAMPO — fecha]", "Cargue en SECOP II · estructura de carpetas final",
     "Líder cargue",
     "Oferta cargada", "P0"),
    ("[CAMPO — fecha]", "QA final · revisión de cargue · checklist firmado",
     "Director propuesta",
     "Checklist final firmado", "P0"),
    ("[CAMPO — fecha de cierre]", "Cierre SECOP II",
     "—",
     "Oferta consolidada", "P0"),
]

# ---------- 10 · Matriz de riesgos del proponente ----------
RIESGOS = [
    # id, riesgo, probabilidad, impacto, mitigacion, plan_b, owner, estado
    ("R-01", "[CAMPO — riesgo: el proponente seleccionado no confirma a tiempo]",
     "Media", "Bloqueante",
     "[CAMPO — mitigación]",
     "[CAMPO — figura alterna del proponente]",
     "Director propuesta", "Abierto"),
    ("R-02", "[CAMPO — riesgo: perfiles con acreditación especial no se consiguen]",
     "Media", "Bloqueante",
     "[CAMPO — mitigación · candidatos en paralelo]",
     "[CAMPO — figura alterna]",
     "[CAMPO — responsable (proponente)]", "Abierto"),
    ("R-03", "[CAMPO — riesgo: indicadores financieros no cumplen umbrales]",
     "Baja", "Bloqueante",
     "[CAMPO — mitigación]",
     "[CAMPO — proponente plural mejora capacidad financiera]",
     "[CAMPO — área administrativa del proponente]", "Abierto"),
    ("R-04", "[CAMPO — riesgo: RUP sin los UNSPSC vigentes del proceso]",
     "Media", "Alto",
     "Auditoría RUP urgente; si falta, actualizar RUP (2-3 semanas).",
     "[CAMPO — sumar contratos vía sustitución]",
     "[CAMPO — contratación del proponente]", "Abierto"),
    ("R-05", "[CAMPO — riesgo: falta un contrato cualitativo de experiencia]",
     "Media", "Bloqueante",
     "Inventario completo de contratos del proponente.",
     "[CAMPO — figura alterna para aportar contrato]",
     "[CAMPO — contratación del proponente]", "Abierto"),
    ("R-06", "[CAMPO — riesgo: perfil técnico sin certificación vigente]",
     "Media", "Bloqueante",
     "Identificar candidatos del roster con la certificación.",
     "Renovar/obtener certificación si hay tiempo.",
     "Director propuesta + proponente", "Abierto"),
    ("R-07", "Anexo Técnico oficial no se descarga a tiempo o cambia maquetación",
     "Baja", "Alto",
     "Descarga temprana; monitoreo diario de adendas en SECOP II.",
     "Maquetación flexible; QA T-2 días contra Anexo Técnico definitivo.",
     "Usuario", "Abierto"),
    ("R-08", "Pliego oficial revela criterios de evaluación distintos a los estimados",
     "Media", "Alto",
     "Descarga con análisis inmediato; matriz de criterios mapeada al documento técnico.",
     "Refactorizar capítulos del documento técnico para optimizar puntaje.",
     "[CAMPO — responsable]", "Abierto"),
    ("R-09", "Garantía de seriedad no se emite a tiempo",
     "Baja", "Bloqueante",
     "Solicitar póliza con antelación; verificar cupo asegurador del proponente.",
     "Tener aseguradora alterna identificada.",
     "[CAMPO — tesorería del proponente]", "Abierto"),
    ("R-10", "[CAMPO — riesgo: competidor objeta la habilitación del proponente]",
     "Media", "Medio-alto",
     "[CAMPO — documentar capacidad real del proponente]",
     "Memorial de respuesta a observaciones listo (≤48h).",
     "Director propuesta + Jurídico", "Abierto"),
    ("R-11", "Falla en cargue SECOP II en T-0",
     "Media", "Alto",
     "Cargue 24-48 horas antes del cierre; certificado digital probado; oferta lista en T-2.",
     "Soporte técnico Colombia Compra Eficiente con caso abierto.",
     "Líder cargue", "Abierto"),
    ("R-12", "Evaluador percibe texto reciclado de otra propuesta",
     "Media", "Alto",
     "Diferenciar maquetación, paleta, ADN narrativo, equipo expuesto.",
     "QA editorial con revisor independiente.",
     "Equipo redactor", "Abierto"),
    ("R-13", "[CAMPO — riesgo: acuerdo entre integrantes del proponente plural se cae]",
     "Baja", "Alto",
     "Avanzar negociación desde la semana 1; borrador firmable T-7.",
     "Carta de intención firmada si el documento definitivo se firma post-cierre.",
     "Reps. legales", "Abierto"),
]

# ---------- 11 · Criterios de evaluación (placeholder) ----------
CRITERIOS_PLACEHOLDER = [
    ("CE-01", "Factor experiencia adicional", "Puntaje", "Por definir tras pliego oficial",
     "Plantilla a llenar tras descarga del pliego", "[CAMPO — responsable]"),
    ("CE-02", "Factor equipo adicional", "Puntaje", "Por definir tras pliego oficial",
     "Plantilla a llenar tras descarga del pliego", "[CAMPO — responsable]"),
    ("CE-03", "Factor documento técnico-metodológico", "Criterios y rúbrica", "Por definir tras pliego oficial",
     "Crítico para optimización. Mapear capítulos a sub-criterios.", "[CAMPO — responsable]"),
    ("CE-04", "Factor equidad de género / MiPyme / origen nacional", "Puntaje", "Por definir",
     "Confirmar aplicabilidad según la figura del proponente.", "[CAMPO — responsable]"),
    ("CE-05", "Reglas de empate y desempate", "Procedimiento", "Por definir",
     "Mecanismo de desempate por puntaje, género y MiPyme.", "[CAMPO — responsable]"),
]


# ============================================================================
#                                  HOJAS
# ============================================================================

def hoja_portada(wb: Workbook):
    ws = wb.create_sheet("00 · Portada", 0)
    title_block(
        ws, 1,
        f"MATRIZ DE CUMPLIMIENTO — {PROCESO}",
        "Objeto del proceso · entidad contratante · proponente seleccionado",
    )

    # Ficha del proceso
    section_label(ws, 5, "01 — Ficha del proceso")
    rows = [
        ("Proceso", PROCESO),
        ("Entidad", ENTIDAD),
        ("Beneficiario", BENEFICIARIO),
        ("Objeto", "[CAMPO — objeto contractual del proceso SECOP II]"),
        ("Presupuesto", PRESUPUESTO),
        ("Cierre", CIERRE),
        ("Modalidad", MODALIDAD),
        ("Proponente", PROPONENTE),
        ("Aliado(s) / integrante(s)", ALIADO),
        ("Figura alterna", PLAN_B),
        ("Documento", f"Versión 1.0 · {FECHA_DOC}"),
    ]
    for i, (k, v) in enumerate(rows, start=6):
        ws.cell(row=i, column=1, value=k).font = fbody(bold=True, color=INK)
        ws.cell(row=i, column=1).fill = fill(BG_ALT)
        ws.cell(row=i, column=1).alignment = Alignment(vertical="top", wrap_text=True)
        ws.cell(row=i, column=1).border = ALL_BORDER
        cell = ws.cell(row=i, column=2, value=v)
        cell.font = fbody()
        cell.alignment = Alignment(vertical="top", wrap_text=True)
        cell.border = ALL_BORDER
        ws.row_dimensions[i].height = 30
    ws.column_dimensions["A"].width = 26
    ws.column_dimensions["B"].width = 110

    # Arquitectura del proponente
    base = 6 + len(rows) + 1
    section_label(ws, base, "02 — Arquitectura del proponente")
    ws.merge_cells(start_row=base + 1, start_column=1, end_row=base + 1, end_column=2)
    cell = ws.cell(
        row=base + 1, column=1,
        value=(
            "La figura del proponente la recomienda la skill pp-proponente antes de evaluar el cumplimiento: "
            "proponente único, consorcio o unión temporal, según las capacidades del roster (references/roster/<empresa>.md).\n"
            "Los datos de cada empresa del proponente se toman del roster y del inventario de perfiles "
            "(references/perfiles-equipo.template.md).\n"
            "Verifique que cada integrante de un proponente plural cumpla los requisitos que el pliego exige a los integrantes."
        ),
    )
    cell.font = fbody()
    cell.alignment = Alignment(vertical="top", wrap_text=True)
    cell.fill = fill(TEAL_LIGHT)
    cell.border = ALL_BORDER
    ws.row_dimensions[base + 1].height = 90

    # Estado consolidado por bloque
    section_label(ws, base + 3, "03 — Estado consolidado por bloque")
    header_row(
        ws, base + 4,
        ["Bloque", "Total ítems", "OK", "En curso", "Crítico / Pendiente", "Avance", "Semáforo"],
        [44, 10, 8, 10, 16, 12, 12],
    )

    bloques = [
        ("Jurídicos", len(REQ_JURIDICOS), 0, 1, len(REQ_JURIDICOS) - 1, "10%", "Rojo"),
        ("Financieros", len(REQ_FINANCIEROS), 0, 0, len(REQ_FINANCIEROS), "5%", "Rojo"),
        ("Técnicos — Experiencia", len(REQ_EXP), 0, 1, len(REQ_EXP) - 1, "10%", "Rojo"),
        ("Técnicos — capacidad institucional y acreditaciones", len(REQ_IES), 2, 2, len(REQ_IES) - 4, "25%", "Amarillo"),
        ("Equipo mínimo", len(EQUIPO_MINIMO), 0, 0, len(EQUIPO_MINIMO), "0%", "Rojo"),
        ("Equipo adicional", len(EQUIPO_ADICIONAL), 0, 0, len(EQUIPO_ADICIONAL), "0%", "Rojo"),
        ("Documento técnico-metodológico", len(DOCUMENTO_TECNICO), 0, len(DOCUMENTO_TECNICO) - 4, 4, "30%", "Amarillo"),
        ("Anexos y formatos", len(ANEXOS), 2, 1, len(ANEXOS) - 3, "10%", "Rojo"),
        ("Cronograma interno", len(CRONOGRAMA), 1, 0, len(CRONOGRAMA) - 1, "5%", "Amarillo"),
        ("Riesgos", len(RIESGOS), 0, 0, len(RIESGOS), "30%", "Amarillo"),
    ]
    for i, b in enumerate(bloques):
        for j, v in enumerate(b[:6]):
            cell = ws.cell(row=base + 5 + i, column=j + 1, value=v)
            cell.font = fbody()
            align_h = "left" if j == 0 else "center"
            cell.alignment = Alignment(vertical="center", horizontal=align_h, wrap_text=True)
            cell.border = ALL_BORDER
        add_status(ws, base + 5 + i, 7, b[6])
        ws.row_dimensions[base + 5 + i].height = 22

    # Notas finales
    notas_row = base + 5 + len(bloques) + 2
    section_label(ws, notas_row, "04 — Convenciones de semáforo")
    leyendas = [
        ("Verde", "OK / cumple / firmado / completo"),
        ("Amarillo", "En curso / verificar / pendiente menor / en diseño"),
        ("Rojo", "Crítico / bloqueante / no inicia / faltante"),
        ("Gris", "No aplica / por definir tras pliego oficial"),
    ]
    for i, (estado, desc) in enumerate(leyendas):
        add_status(ws, notas_row + 1 + i, 1, estado)
        cell = ws.cell(row=notas_row + 1 + i, column=2, value=desc)
        cell.font = fbody()
        cell.alignment = Alignment(vertical="center", wrap_text=True)
        cell.border = ALL_BORDER
        ws.row_dimensions[notas_row + 1 + i].height = 20


def hoja_juridicos(wb: Workbook):
    ws = wb.create_sheet("01 · Jurídicos")
    title_block(ws, 1, "Requisitos jurídicos habilitantes", "Bloque 1 — Capacidad jurídica del proponente y documentos legales")
    header_row(
        ws, 5,
        ["#", "Requisito", "Norma / Numeral pliego", "Responsable", "Evidencia esperada", "Fecha objetivo", "Estado", "Observaciones"],
        [10, 38, 28, 22, 36, 14, 14, 40],
    )
    for i, r in enumerate(REQ_JURIDICOS):
        # cols 1..6 + estado + observación
        write_row(ws, 6 + i, list(r[:6]), alt=(i % 2 == 1))
        add_status(ws, 6 + i, 7, r[6])
        cell = ws.cell(row=6 + i, column=8, value=r[7])
        cell.font = fbody()
        cell.alignment = Alignment(vertical="top", wrap_text=True)
        cell.border = ALL_BORDER
        cell.fill = fill(BG_ALT if i % 2 == 1 else WHITE)
        ws.row_dimensions[6 + i].height = 60
    ws.freeze_panes = "B6"


def hoja_financieros(wb: Workbook):
    ws = wb.create_sheet("02 · Financieros")
    title_block(ws, 1, "Requisitos financieros", "Bloque 2 — Indicadores financieros del proponente seleccionado")
    header_row(
        ws, 5,
        ["#", "Indicador", "Fórmula", "Umbral exigido", "Responsable", "Evidencia esperada", "Estado", "Observaciones"],
        [10, 28, 32, 32, 22, 36, 14, 40],
    )
    for i, r in enumerate(REQ_FINANCIEROS):
        write_row(ws, 6 + i, list(r[:6]), alt=(i % 2 == 1))
        add_status(ws, 6 + i, 7, r[6])
        cell = ws.cell(row=6 + i, column=8, value=r[7])
        cell.font = fbody()
        cell.alignment = Alignment(vertical="top", wrap_text=True)
        cell.border = ALL_BORDER
        cell.fill = fill(BG_ALT if i % 2 == 1 else WHITE)
        ws.row_dimensions[6 + i].height = 60

    # Plantilla de cálculo
    base = 6 + len(REQ_FINANCIEROS) + 2
    section_label(ws, base, "Plantilla de cálculo — proponente seleccionado")
    header_row(
        ws, base + 1,
        ["Indicador", "Umbral", "Valor año 1", "Valor año 2", "¿Cumple?"],
        [28, 36, 24, 24, 14],
    )
    for i, fila in enumerate(FINANCIERO_TEMPLATE):
        write_row(ws, base + 2 + i, list(fila), alt=(i % 2 == 1))
        ws.row_dimensions[base + 2 + i].height = 26

    # Nota
    note_row = base + 2 + len(FINANCIERO_TEMPLATE) + 1
    ws.merge_cells(start_row=note_row, start_column=1, end_row=note_row, end_column=5)
    cell = ws.cell(
        row=note_row, column=1,
        value=(
            "Nota: en proponente único no hay ponderación por % de participación. "
            "Si pp-proponente recomienda consorcio o unión temporal, añadir una columna por integrante del roster "
            "con su % de participación y ponderar los indicadores. "
            "Solicitar EEFF firmados y dictamen del revisor fiscal según el cronograma."
        ),
    )
    cell.font = fmono(MUTED, 9)
    cell.alignment = Alignment(vertical="center", wrap_text=True)
    cell.fill = fill(BG_ALT)
    cell.border = ALL_BORDER
    ws.row_dimensions[note_row].height = 40

    add_comment(
        ws, 6, 3,
        "Pasivo total / Activo total. Solicitar el dato exacto al área administrativa del proponente con cifras de los dos últimos años.",
    )


def hoja_experiencia(wb: Workbook):
    ws = wb.create_sheet("03 · Técnicos · Experiencia")
    title_block(ws, 1, "Requisitos técnicos — Experiencia habilitante", "Bloque 3 — Contratos, UNSPSC y cualitativos críticos")
    header_row(
        ws, 5,
        ["#", "Requisito", "Norma / Numeral pliego", "Responsable", "Evidencia esperada", "Fecha objetivo", "Estado", "Observaciones"],
        [10, 50, 24, 22, 32, 14, 14, 50],
    )
    for i, r in enumerate(REQ_EXP):
        write_row(ws, 6 + i, list(r[:6]), alt=(i % 2 == 1))
        add_status(ws, 6 + i, 7, r[6])
        cell = ws.cell(row=6 + i, column=8, value=r[7])
        cell.font = fbody()
        cell.alignment = Alignment(vertical="top", wrap_text=True)
        cell.border = ALL_BORDER
        cell.fill = fill(BG_ALT if i % 2 == 1 else WHITE)
        ws.row_dimensions[6 + i].height = 70

    base = 6 + len(REQ_EXP) + 2
    section_label(ws, base, "Plantilla — contratos a aportar")
    header_row(
        ws, base + 1,
        ["#", "Contratante", "Objeto", "Cuantía COP", "SMMLV", "UNSPSC", "Fecha inicio", "Fecha fin", "Cualitativos cumplidos"],
        [6, 24, 50, 20, 14, 18, 14, 14, 36],
    )
    for i, c in enumerate(CONTRATOS_TEMPLATE):
        write_row(ws, base + 2 + i, list(c), alt=(i % 2 == 1))
        ws.row_dimensions[base + 2 + i].height = 30

    add_comment(
        ws, base + 2, 6,
        "Llene los códigos UNSPSC válidos del proceso (los del pliego). El número mínimo de contratos con esos códigos y la suma mínima en SMMLV dependen del pliego.",
    )

    # Totales
    totales_row = base + 2 + len(CONTRATOS_TEMPLATE) + 1
    ws.cell(row=totales_row, column=1, value="TOTAL").font = fbody(bold=True, color=INK)
    ws.cell(row=totales_row, column=1).fill = fill(TEAL_LIGHT)
    ws.cell(row=totales_row, column=1).border = ALL_BORDER
    for col in range(2, 10):
        ws.cell(row=totales_row, column=col, value="").fill = fill(TEAL_LIGHT)
        ws.cell(row=totales_row, column=col).border = ALL_BORDER
    ws.cell(row=totales_row, column=5, value="Σ ≥ [CAMPO]").font = fbody(bold=True, color=TEAL_DARK)
    ws.cell(row=totales_row, column=5).alignment = Alignment(horizontal="center")
    ws.row_dimensions[totales_row].height = 24


def hoja_ies(wb: Workbook):
    ws = wb.create_sheet("04 · Técnicos · Capacidad")
    title_block(ws, 1, "Requisitos técnicos específicos — capacidad institucional y acreditaciones", "Bloque 4 — Capacidad institucional + suscripción del Anexo Técnico")
    header_row(
        ws, 5,
        ["#", "Requisito", "Norma / Numeral pliego", "Responsable", "Evidencia esperada", "Fecha objetivo", "Estado", "Observaciones"],
        [10, 46, 28, 24, 36, 14, 14, 46],
    )
    for i, r in enumerate(REQ_IES):
        write_row(ws, 6 + i, list(r[:6]), alt=(i % 2 == 1))
        add_status(ws, 6 + i, 7, r[6])
        cell = ws.cell(row=6 + i, column=8, value=r[7])
        cell.font = fbody()
        cell.alignment = Alignment(vertical="top", wrap_text=True)
        cell.border = ALL_BORDER
        cell.fill = fill(BG_ALT if i % 2 == 1 else WHITE)
        ws.row_dimensions[6 + i].height = 60


def hoja_equipo_minimo(wb: Workbook):
    ws = wb.create_sheet("05 · Equipo mínimo")
    title_block(ws, 1, "Equipo mínimo exigido", "Bloque 5 — Perfiles habilitantes del proponente seleccionado")
    header_row(
        ws, 5,
        ["#", "Rol", "Perfil exigido por el pliego", "Candidato propuesto", "Pregrado", "Posgrado", "Exp. general", "Exp. específica", "Acred. especial", "CV adjunto", "Estado"],
        [8, 24, 50, 22, 18, 24, 18, 30, 14, 14, 12],
    )
    for i, r in enumerate(EQUIPO_MINIMO):
        # cols 1-10 + estado
        write_row(ws, 6 + i, list(r[:10]), alt=(i % 2 == 1))
        add_status(ws, 6 + i, 11, r[10])
        # destacar acreditación especial Sí
        if r[8] == "Sí":
            cell = ws.cell(row=6 + i, column=9)
            cell.fill = fill("FEE2E2")
            cell.font = fbody(bold=True, color=RED)
            cell.alignment = Alignment(horizontal="center", vertical="center")
        ws.row_dimensions[6 + i].height = 110

    ws.freeze_panes = "B6"

    add_comment(
        ws, 6, 9,
        "Marque 'Sí' en los perfiles para los que el pliego exija una acreditación o certificación especial; suelen ser el filtro duro de la convocatoria.",
    )


def hoja_equipo_adicional(wb: Workbook):
    ws = wb.create_sheet("06 · Equipo adicional")
    title_block(ws, 1, "Equipo adicional — puntaje", "Perfiles que suman en la evaluación cualitativa")
    header_row(
        ws, 5,
        ["#", "Rol propuesto", "Perfil clave", "Aporta", "Candidato propuesto", "Aporte estratégico", "Estado"],
        [8, 38, 50, 22, 24, 50, 12],
    )
    for i, r in enumerate(EQUIPO_ADICIONAL):
        write_row(ws, 6 + i, list(r[:6]), alt=(i % 2 == 1))
        add_status(ws, 6 + i, 7, r[6])
        ws.row_dimensions[6 + i].height = 70


def hoja_documento_tecnico(wb: Workbook):
    ws = wb.create_sheet("07 · Doc. técnico")
    title_block(ws, 1, "Documento técnico-metodológico", "Mapeo de los 15 capítulos a los requisitos del pliego")
    header_row(
        ws, 5,
        ["#", "Capítulo", "Contenido", "Páginas", "Redactor", "Revisor", "Estado", "Fecha objetivo"],
        [8, 50, 60, 12, 22, 22, 14, 16],
    )
    for i, r in enumerate(DOCUMENTO_TECNICO):
        # cols 1..6 + estado + fecha
        write_row(ws, 6 + i, list(r[:6]), alt=(i % 2 == 1))
        add_status(ws, 6 + i, 7, r[6])
        cell = ws.cell(row=6 + i, column=8, value=r[7])
        cell.font = fbody()
        cell.alignment = Alignment(vertical="top", wrap_text=True)
        cell.border = ALL_BORDER
        cell.fill = fill(BG_ALT if i % 2 == 1 else WHITE)
        ws.row_dimensions[6 + i].height = 50


def hoja_anexos(wb: Workbook):
    ws = wb.create_sheet("08 · Anexos")
    title_block(ws, 1, "Anexos y formatos", "Listado exhaustivo de documentos a aportar con la oferta (SECOP II)")
    header_row(
        ws, 5,
        ["#", "Anexo", "Origen del requisito", "Responsable", "Formato esperado", "Plazo interno", "Estado", "Notas"],
        [8, 44, 30, 26, 26, 14, 14, 42],
    )
    for i, r in enumerate(ANEXOS):
        write_row(ws, 6 + i, list(r[:6]), alt=(i % 2 == 1))
        add_status(ws, 6 + i, 7, r[6])
        cell = ws.cell(row=6 + i, column=8, value=r[7])
        cell.font = fbody()
        cell.alignment = Alignment(vertical="top", wrap_text=True)
        cell.border = ALL_BORDER
        cell.fill = fill(BG_ALT if i % 2 == 1 else WHITE)
        ws.row_dimensions[6 + i].height = 55
    ws.freeze_panes = "B6"


def hoja_cronograma(wb: Workbook):
    ws = wb.create_sheet("09 · Cronograma")
    title_block(ws, 1, "Cronograma interno", "Hitos diarios con responsable y entregable")
    header_row(
        ws, 5,
        ["Fecha", "Hito", "Responsable", "Entregable", "Prioridad"],
        [12, 60, 32, 60, 12],
    )
    for i, r in enumerate(CRONOGRAMA):
        write_row(ws, 6 + i, list(r[:4]), alt=(i % 2 == 1))
        add_status(ws, 6 + i, 5, r[4])
        ws.row_dimensions[6 + i].height = 32


def hoja_riesgos(wb: Workbook):
    ws = wb.create_sheet("10 · Riesgos")
    title_block(ws, 1, "Matriz de riesgos del proponente", "Riesgos identificados con mitigación, figura alterna y owner")
    header_row(
        ws, 5,
        ["#", "Riesgo", "Probabilidad", "Impacto", "Mitigación", "Figura alterna / contingencia", "Owner", "Estado"],
        [8, 50, 14, 16, 60, 50, 22, 12],
    )
    for i, r in enumerate(RIESGOS):
        write_row(ws, 6 + i, list(r[:7]), alt=(i % 2 == 1))
        add_status(ws, 6 + i, 8, r[7])
        ws.row_dimensions[6 + i].height = 70
    ws.freeze_panes = "B6"


def hoja_criterios(wb: Workbook):
    ws = wb.create_sheet("11 · Criterios eval.")
    title_block(ws, 1, "Criterios de evaluación", "Placeholder — completar tras descarga oficial del pliego (P0)")
    header_row(
        ws, 5,
        ["#", "Factor", "Tipo", "Puntaje / Rúbrica", "Notas", "Owner"],
        [8, 40, 24, 30, 60, 24],
    )
    for i, r in enumerate(CRITERIOS_PLACEHOLDER):
        write_row(ws, 6 + i, list(r), alt=(i % 2 == 1))
        ws.row_dimensions[6 + i].height = 36

    # Nota
    note_row = 6 + len(CRITERIOS_PLACEHOLDER) + 1
    ws.merge_cells(start_row=note_row, start_column=1, end_row=note_row, end_column=6)
    cell = ws.cell(
        row=note_row, column=1,
        value=(
            "Esta hoja se llenará con datos del pliego oficial descargado de SECOP II "
            "(acción P0). Mientras tanto, los factores listados son los típicos del "
            "concurso de méritos / licitación pública y deben validarse contra el "
            "texto definitivo del pliego."
        ),
    )
    cell.font = fmono(MUTED, 9)
    cell.alignment = Alignment(vertical="center", wrap_text=True)
    cell.fill = fill(BG_ALT)
    cell.border = ALL_BORDER
    ws.row_dimensions[note_row].height = 40


# ============================================================================
#                                  MAIN
# ============================================================================

def main() -> None:
    OUT.parent.mkdir(parents=True, exist_ok=True)
    wb = Workbook()
    # eliminar hoja default
    wb.remove(wb.active)

    hoja_portada(wb)
    hoja_juridicos(wb)
    hoja_financieros(wb)
    hoja_experiencia(wb)
    hoja_ies(wb)
    hoja_equipo_minimo(wb)
    hoja_equipo_adicional(wb)
    hoja_documento_tecnico(wb)
    hoja_anexos(wb)
    hoja_cronograma(wb)
    hoja_riesgos(wb)
    hoja_criterios(wb)

    wb.save(OUT)
    print(f"OK · Matriz generada: {OUT}")
    print(f"   · Hojas: {len(wb.sheetnames)}")
    for s in wb.sheetnames:
        print(f"     - {s}")
    totals = {
        "Jurídicos": len(REQ_JURIDICOS),
        "Financieros": len(REQ_FINANCIEROS),
        "Experiencia": len(REQ_EXP),
        "Capacidad institucional": len(REQ_IES),
        "Equipo mínimo": len(EQUIPO_MINIMO),
        "Equipo adicional": len(EQUIPO_ADICIONAL),
        "Documento técnico": len(DOCUMENTO_TECNICO),
        "Anexos": len(ANEXOS),
        "Cronograma": len(CRONOGRAMA),
        "Riesgos": len(RIESGOS),
        "Criterios": len(CRITERIOS_PLACEHOLDER),
    }
    total = sum(totals.values())
    print(f"   · Total filas-requisito: {total}")
    for k, v in totals.items():
        print(f"     - {k:24s}: {v:3d}")


if __name__ == "__main__":
    main()
