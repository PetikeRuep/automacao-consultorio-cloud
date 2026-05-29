import datetime as dt
from pathlib import Path

from app.services.atestado import (
    gerar_html_atestado,
    nome_arquivo_atestado,
    parse_data_atestado,
    parse_dias,
)


def test_parse_dias_extrai_numero() -> None:
    assert parse_dias("7 a partir de 25/03") == "7"


def test_parse_data_atestado_com_ano_curto() -> None:
    assert parse_data_atestado("10 a partir de 25/03/26") == "25/03/2026"


def test_parse_data_atestado_sem_data_usa_hoje() -> None:
    assert parse_data_atestado("5") == dt.date.today().strftime("%d/%m/%Y")


def test_gerar_html_atestado_escapa_campos(tmp_path: Path) -> None:
    template_path = tmp_path / "atestado.html"
    template_path.write_text(
        "{{PACIENTE}} {{DIAS}} {{CID}} {{DATA}}",
        encoding="utf-8",
    )

    html = gerar_html_atestado(
        paciente="João <Teste>",
        dias="3",
        cid="A00",
        data="28/05/2026",
        template_path=template_path,
    )

    assert "João &lt;Teste&gt;" in html
    assert "3" in html
    assert "A00" in html
    assert "28/05/2026" in html


def test_nome_arquivo_atestado() -> None:
    assert nome_arquivo_atestado("João da Silva") == "atestado-joao-da-silva.pdf"
