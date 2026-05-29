import os
from pathlib import Path


_homebrew_lib = "/opt/homebrew/lib"
if os.path.isdir(_homebrew_lib):
    current = os.environ.get("DYLD_FALLBACK_LIBRARY_PATH", "")
    if _homebrew_lib not in current:
        os.environ["DYLD_FALLBACK_LIBRARY_PATH"] = (
            _homebrew_lib + (":" + current if current else "")
        )

from weasyprint import HTML


def html_to_pdf_bytes(html: str, base_url: Path) -> bytes:
    return HTML(string=html, base_url=str(base_url)).write_pdf()
