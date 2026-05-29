import datetime as dt
from pathlib import Path

from app.services.atestado import (
    gerar_html_atestado,
    nome_arquivo_atestado,
    parse_data_atestado,
    parse_dias,
    parse_texto_atestado,
)


def test_parse_dias_extrai_numero() -> None:
    assert parse_dias("7 a partir de 25/03") == "7"


def test_parse_texto_atestado_com_frase_completa() -> None:
    assert parse_texto_atestado(
        "Atestado para João Henrique da Silva, 3 dias, CID Z00"
    ) == {
        "paciente": "João Henrique da Silva",
        "dias": "3",
        "cid": "Z00",
    }


def test_parse_texto_atestado_sem_cid() -> None:
    assert parse_texto_atestado("Maria Oliveira 5 dias") == {
        "paciente": "Maria Oliveira",
        "dias": "5",
        "cid": "",
    }


def test_parse_texto_atestado_com_cid_decimal() -> None:
    assert parse_texto_atestado("Gerar atestado médico para Ana Souza por 10 dias CID m54.5") == {
        "paciente": "Ana Souza",
        "dias": "10",
        "cid": "M54.5",
    }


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
