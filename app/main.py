from fastapi import Depends, FastAPI, HTTPException
from fastapi.responses import Response
from pydantic import BaseModel, Field

from app.auth import require_token
from app.config import TEMPLATES_DIR
from app.services.atestado import (
    gerar_html_atestado,
    nome_arquivo_atestado,
    parse_texto_atestado,
)
from app.services.pdf import html_to_pdf_bytes


app = FastAPI(
    title="Automação Consultório Cloud",
    version="0.1.0",
    docs_url=None,
    redoc_url=None,
)


class AtestadoRequest(BaseModel):
    paciente: str | None = Field(default=None, examples=["João da Silva"])
    dias: str | None = Field(default=None, examples=["7", "7 a partir de 25/03"])
    cid: str = Field(default="", examples=["N20"])
    data: str | None = Field(default=None, examples=["28/05/2026"])
    texto: str | None = Field(
        default=None,
        examples=["Atestado para João da Silva, 3 dias, CID Z00"],
    )


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.post("/v1/documentos/atestado", dependencies=[Depends(require_token)])
def criar_atestado(payload: AtestadoRequest) -> Response:
    try:
        paciente = payload.paciente
        dias = payload.dias
        cid = payload.cid

        if payload.texto and (not paciente or not dias):
            extraido = parse_texto_atestado(payload.texto)
            paciente = paciente or extraido["paciente"]
            dias = dias or extraido["dias"]
            cid = cid or extraido["cid"]

        if not paciente:
            raise ValueError("Informe o nome do paciente.")
        if not dias:
            raise ValueError("Informe a quantidade de dias.")

        html = gerar_html_atestado(
            paciente=paciente,
            dias=dias,
            cid=cid,
            data=payload.data,
        )
    except ValueError as exc:
        raise HTTPException(status_code=422, detail=str(exc)) from exc

    pdf = html_to_pdf_bytes(html, base_url=TEMPLATES_DIR)
    filename = nome_arquivo_atestado(paciente)

    return Response(
        content=pdf,
        media_type="application/pdf",
        headers={"Content-Disposition": f'attachment; filename="{filename}"'},
    )
