# Automação Consultório Cloud

MVP para gerar PDFs do consultório pela nuvem, começando pelo atestado médico.

Este projeto é separado do projeto atual usado no Raycast. Ele reaproveita o template visual do atestado e expõe uma API para ser chamada por um Atalho do iPhone/Siri.

## Primeiro endpoint

`POST /v1/documentos/atestado`

Corpo:

```json
{
  "paciente": "João da Silva",
  "dias": "7",
  "cid": "N20",
  "data": "28/05/2026"
}
```

Também é possível enviar uma frase única, pensada para ditado por voz:

```json
{
  "texto": "Atestado para João da Silva, 7 dias, CID N20"
}
```

O campo `data` é opcional. Se `dias` vier como `7 a partir de 25/03`, a data do atestado será interpretada como `25/03` do ano atual.

## Rodar localmente

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
APP_TOKEN=troque-este-token uvicorn app.main:app --reload
```

Teste:

```bash
curl -X POST http://localhost:8000/v1/documentos/atestado \
  -H "Authorization: Bearer troque-este-token" \
  -H "Content-Type: application/json" \
  -o atestado.pdf \
  -d '{"paciente":"João da Silva","dias":"7","cid":"N20"}'
```

## Deploy

Use o `Dockerfile` em um serviço como Render, Railway ou Fly.io.

Configure a variável de ambiente:

```text
APP_TOKEN=um-token-longo-e-secreto
```

Depois de publicado, o Atalho do iPhone deve chamar:

```text
https://seu-endereco/v1/documentos/atestado
```

com o cabeçalho:

```text
Authorization: Bearer seu-token
```

## Atalho da Siri

Fluxo sugerido para uma única frase:

1. Perguntar texto: `Dite o atestado`
2. Obter conteúdo da URL:
   - Método: `POST`
   - Corpo: JSON
   - Cabeçalho: `Authorization`
   - Campo JSON: `texto`
3. Visualizar arquivo ou abrir folha de compartilhamento

Exemplo de ditado:

```text
Atestado para João da Silva, 7 dias, CID N20
```
