from fastapi import Depends, FastAPI, HTTPException
from fastapi.responses import Response
from pydantic import BaseModel, Field

from app.auth import require_token
from app.config import TEMPLATES_DIR
from app.services.atestado import gerar_html_atestado, nome_arquivo_atestado
from app.services.pdf import html_to_pdf_bytes


app = FastAPI(
    title="Automação Consultório Cloud",
    version="0.1.0",
    docs_url=None,
    redoc_url=None,
)


class AtestadoRequest(BaseModel):
    paciente: str = Field(min_length=1, examples=["João da Silva"])
    dias: str = Field(min_length=1, examples=["7", "7 a partir de 25/03"])
    cid: str = Field(default="", examples=["N20"])
    data: str | None = Field(default=None, examples=["28/05/2026"])


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.post("/v1/documentos/atestado", dependencies=[Depends(require_token)])
def criar_atestado(payload: AtestadoRequest) -> Response:
    try:
        html = gerar_html_atestado(
            paciente=payload.paciente,
            dias=payload.dias,
            cid=payload.cid,
            data=payload.data,
        )
    except ValueError as exc:
        raise HTTPException(status_code=422, detail=str(exc)) from exc

    pdf = html_to_pdf_bytes(html, base_url=TEMPLATES_DIR)
    filename = nome_arquivo_atestado(payload.paciente)

    return Response(
        content=pdf,
        media_type="application/pdf",
        headers={"Content-Disposition": f'attachment; filename="{filename}"'},
    )
