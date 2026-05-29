import datetime as dt
import html
import re
import unicodedata
from pathlib import Path

from app.config import TEMPLATES_DIR


def parse_data_atestado(dias_raw: str, data_override: str | None = None) -> str:
    if data_override:
        return normalizar_data(data_override)

    match = re.search(r"(\d{1,2})/(\d{1,2})(?:/(\d{2,4}))?", dias_raw)
    if not match:
        return dt.date.today().strftime("%d/%m/%Y")

    dia = int(match.group(1))
    mes = int(match.group(2))
    ano = int(match.group(3)) if match.group(3) else dt.date.today().year
    if ano < 100:
        ano += 2000

    return dt.date(ano, mes, dia).strftime("%d/%m/%Y")


def normalizar_data(data: str) -> str:
    data = data.strip()
    for formato in ("%d/%m/%Y", "%d/%m/%y", "%Y-%m-%d"):
        try:
            return dt.datetime.strptime(data, formato).strftime("%d/%m/%Y")
        except ValueError:
            pass
    raise ValueError("Use uma data no formato DD/MM/AAAA.")


def parse_dias(dias_raw: str) -> str:
    match = re.search(r"\b(\d+)\b", dias_raw)
    return match.group(1) if match else dias_raw.strip()


def gerar_html_atestado(
    paciente: str,
    dias: str,
    cid: str = "",
    data: str | None = None,
    template_path: Path | None = None,
) -> str:
    template = (template_path or TEMPLATES_DIR / "atestado.html").read_text(encoding="utf-8")
    dias_limpo = parse_dias(dias)
    data_atestado = parse_data_atestado(dias, data)

    return (
        template
        .replace("{{PACIENTE}}", html.escape(paciente.strip()))
        .replace("{{DIAS}}", html.escape(dias_limpo))
        .replace("{{CID}}", html.escape(cid.strip()))
        .replace("{{DATA}}", html.escape(data_atestado))
    )


def nome_arquivo_atestado(paciente: str) -> str:
    nome = unicodedata.normalize("NFKD", paciente)
    nome = nome.encode("ascii", "ignore").decode("ascii")
    nome = re.sub(r"[^a-zA-Z0-9]+", "-", nome).strip("-").lower()
    return f"atestado-{nome or 'paciente'}.pdf"
