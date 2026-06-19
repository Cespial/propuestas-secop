#!/usr/bin/env python3
"""Renderiza un HTML de propuesta a PDF con Playwright (Chromium).

Plantilla reutilizable del plugin propuestas-publicas. Layout Letter,
sin márgenes de navegador (los controla el @page del CSS), fondos activados
(paletas institucionales + páginas dark).

Uso:
    python3 build_pdf.py <ruta.html> [ruta_salida.pdf]

Si no se pasa salida, usa el mismo nombre con extensión .pdf.

Requisitos:
    pip install playwright && playwright install chromium
"""

import sys
from pathlib import Path

from playwright.sync_api import sync_playwright


def build(html_path: Path, pdf_path: Path) -> None:
    if not html_path.exists():
        raise SystemExit(f"HTML source not found: {html_path}")
    with sync_playwright() as p:
        browser = p.chromium.launch()
        page = browser.new_context().new_page()
        page.goto(f"file://{html_path.resolve()}")
        page.wait_for_load_state("networkidle")
        page.pdf(
            path=str(pdf_path),
            format="Letter",
            print_background=True,
            prefer_css_page_size=True,
            margin={"top": "0", "right": "0", "bottom": "0", "left": "0"},
        )
        browser.close()
    print(f"PDF generated: {pdf_path}")


def main() -> None:
    if len(sys.argv) < 2:
        raise SystemExit("Uso: python3 build_pdf.py <ruta.html> [salida.pdf]")
    html_path = Path(sys.argv[1])
    pdf_path = Path(sys.argv[2]) if len(sys.argv) > 2 else html_path.with_suffix(".pdf")
    build(html_path, pdf_path)


if __name__ == "__main__":
    main()
