# Serviço do Chip.
# Rodar: python -m uvicorn chatbot:app --host 127.0.0.1 --port 8000
#
# Dois modos:
#  1) Base própria (grátis): responde com o conteúdo de conhecimento.py.
#  2) IA (opcional, pago): se existir a variável ANTHROPIC_API_KEY, o bot usa um modelo
#     de IA com a mesma base como referência, e entende perguntas livres.
#     Se a IA falhar, ele volta automaticamente para o modo 1.
import json
import os
import re
import unicodedata
import urllib.request

from fastapi import FastAPI
from pydantic import BaseModel, Field

from conhecimento import FALLBACK, ORDEM_COMPLETO, SAUDACAO, TOPICOS

app = FastAPI()


class Pergunta(BaseModel):
    mensagem: str = Field(min_length=1, max_length=500)
    usuario_id: str = "visitante"


def normalizar(texto: str) -> str:
    texto = unicodedata.normalize("NFD", texto.lower())
    texto = "".join(c for c in texto if unicodedata.category(c) != "Mn")
    return re.sub(r"[^a-z0-9 ]", " ", texto)


# Palavras-chave também são normalizadas (ex.: "logistica 4.0" vira "logistica 4 0")
_PADROES = {
    t["id"]: [re.compile(r"\b" + re.escape(normalizar(p).strip()) + r"\b") for p in t["palavras"]]
    for t in TOPICOS
}
_POR_ID = {t["id"]: t for t in TOPICOS}


def escolher_topico(texto: str):
    t = " ".join(normalizar(texto).split())
    n_palavras = len(t.split())
    melhor, melhor_pontos = None, 0
    for topico in TOPICOS:
        pontos = 0
        for padrao in _PADROES[topico["id"]]:
            if padrao.search(t):
                pontos += 1 + len(padrao.pattern.split(r"\ "))  # frases valem mais
        if topico["id"] == "saudacao" and n_palavras > 4:
            pontos = 0  # só é saudação se a mensagem for curta
        if pontos > melhor_pontos:
            melhor, melhor_pontos = topico, pontos
    return melhor


def texto_do_topico(topico: dict) -> str:
    if topico["resposta"] == "@COMPLETO":
        return "\n\n".join(_POR_ID[i]["resposta"] for i in ORDEM_COMPLETO)
    return topico["resposta"]


# ---------- Modo IA (opcional) ----------
BASE_PARA_IA = "\n\n".join(
    texto_do_topico(t) for t in TOPICOS if t["id"] not in ("saudacao", "menu", "completo")
)

SISTEMA = f"""Você é o "Chip", assistente de atendimento da FreeFlex.
Fale em português do Brasil, de forma simpática, clara e didática. Use tabelas e tópicos quando ajudar.

Você é especialista sênior em Logística e Supply Chain e explica com exemplos práticos do mercado atual.
Você também explica aos clientes (empresas e prestadores) como a FreeFlex funciona.

Regras:
- Sobre a FreeFlex, use apenas o que está na BASE abaixo. Se não souber (valores de planos, lista exata de
  documentos, recuperação de senha, prazos), diga que não tem essa informação e indique o suporte.
  Nunca invente funcionalidades, preços ou prazos.
- Não fale sobre tecnologia interna, código, banco de dados ou segurança da plataforma.
- Não peça nem aceite senhas, números de cartão ou documentos pessoais no chat.
- Se o assunto não for logística nem FreeFlex, diga com educação que só ajuda nesses temas.
- Respostas objetivas, sem enrolação.

BASE:
{BASE_PARA_IA}
"""


def responder_ia(texto: str):
    chave = os.getenv("ANTHROPIC_API_KEY")
    if not chave:
        return None
    corpo = {
        "model": os.getenv("MODELO_IA", "claude-haiku-5-5"),
        "max_tokens": 1500,
        "system": SISTEMA,
        "messages": [{"role": "user", "content": texto}],
    }
    req = urllib.request.Request(
        "https://api.anthropic.com/v1/messages",
        data=json.dumps(corpo).encode("utf-8"),
        headers={
            "content-type": "application/json",
            "x-api-key": chave,
            "anthropic-version": "2023-06-01",
        },
        method="POST",
    )
    try:
        with urllib.request.urlopen(req, timeout=25) as r:
            dados = json.load(r)
        texto_resposta = "".join(b.get("text", "") for b in dados.get("content", []) if b.get("type") == "text")
        return texto_resposta.strip() or None
    except Exception:
        return None


@app.get("/saudacao")
def saudacao():
    return {"resposta": SAUDACAO}


@app.post("/chat")
def chat(p: Pergunta):
    topico = escolher_topico(p.mensagem)
    # Saudação e menu sempre usam o texto fixo (a frase de apresentação é exata)
    if topico and topico["id"] in ("saudacao", "menu"):
        return {"resposta": texto_do_topico(topico), "topico": topico["id"]}
    resposta = responder_ia(p.mensagem)
    if resposta:
        return {"resposta": resposta, "topico": "ia"}
    if topico:
        return {"resposta": texto_do_topico(topico), "topico": topico["id"]}
    return {"resposta": FALLBACK, "topico": "nenhum"}
