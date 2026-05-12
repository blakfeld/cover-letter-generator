import atexit
import subprocess
import sys
import tempfile
from pathlib import Path
from typing import List

import markdown
from weasyprint import HTML

from src.templates import PDF_HTML


def markdown_to_pdf(md: str, pdf_path: str = None) -> Path:
    rendered_md = markdown.markdown(
        md,
        extensions=[
            "extra",
            "toc",
            "sane_lists",
        ],
    )
    html = PDF_HTML.format(html=rendered_md)

    if not pdf_path:
        with tempfile.NamedTemporaryFile(
            suffix=".pdf", prefix="report-", delete=False
        ) as tmp:
            pdf_path = Path(tmp.name)

        atexit.register(lambda: pdf_path.unlink(missing_ok=True))

    HTML(string=html).write_pdf(pdf_path)

    return pdf_path


def open_file(path: Path) -> None:
    path = path.resolve()

    match sys.platform:
        case "darwin":
            subprocess.run(["open", str(path)], check=True)
        case "win32":
            import os

            os.startfile(path)
        case _:
            subprocess.run(["xdg-open", str(path)], check=True)


def prettier_lists(items: List) -> str:
    if not items:
        return ""

    return "  * " + "\n  * ".join(items)
