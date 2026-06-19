#!/usr/bin/env python3
"""Ensambla una propuesta HTML reemplazando el inner HTML de cada
<section ... id="sNN-slug">...</section> del HTML maestro por el contenido
del archivo correspondiente en sections/<id>.html.

Plantilla reutilizable del plugin propuestas-secop.

Convenciones:
 - Cada archivo sections/<id>.html contiene SOLO el inner HTML que va entre
   <section ...> y </section>. NO incluye los tags <section>.
 - Si un archivo de sección NO existe, conserva el placeholder original (con
   sus marcadores [REDACTAR: ...]) — útil para builds parciales.
 - El ensamblaje es in-place sobre el HTML maestro.

Uso:
    python3 assemble.py <maestro.html> [carpeta_sections]

Si no se pasa carpeta, usa <dir-del-maestro>/sections/.
"""

import re
import sys
from pathlib import Path

PATTERN = re.compile(
    r'(<section[^>]*\bid="(?P<id>s\d{2}-[a-z0-9-]+)"[^>]*>)(?P<body>.*?)(</section>)',
    re.DOTALL,
)


def assemble(master: Path, sections: Path) -> None:
    html = master.read_text(encoding="utf-8")
    replaced: list[str] = []
    missing: list[str] = []

    def repl(m: re.Match) -> str:
        sid = m.group("id")
        section_open = m.group(1)
        path = sections / f"{sid}.html"
        if path.exists():
            body = path.read_text(encoding="utf-8").rstrip() + "\n"
            replaced.append(sid)
            return f"{section_open}\n{body}</section>"
        missing.append(sid)
        return m.group(0)

    new_html = PATTERN.sub(repl, html)
    master.write_text(new_html, encoding="utf-8")

    print(f"OK ensamblaje: {master}")
    print(f"  Secciones reemplazadas ({len(replaced)}): "
          f"{', '.join(replaced[:5])}{'...' if len(replaced) > 5 else ''}")
    if missing:
        print(f"  Secciones SIN archivo ({len(missing)}): {', '.join(missing)}")
        print("  -> conservan placeholder [REDACTAR: ...]")
    if not replaced:
        print("WARN: ninguna sección reemplazada. Verifica sections/ y los IDs.")
        sys.exit(1)


def main() -> None:
    if len(sys.argv) < 2:
        raise SystemExit("Uso: python3 assemble.py <maestro.html> [carpeta_sections]")
    master = Path(sys.argv[1])
    sections = Path(sys.argv[2]) if len(sys.argv) > 2 else master.parent / "sections"
    assemble(master, sections)


if __name__ == "__main__":
    main()
