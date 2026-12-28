# Serviço do Chip.
# Rodar: python -m uvicorn chatbot:app --host 127.0.0.1 --port 8000
#
# O Chip tem 3 "versões" (perfis): geral, prestador e empresa.
# Ele responde as perguntas programadas em conhecimento.py, com várias variantes
# de cada pergunta (informal a formal) e também fala a data de hoje e os serviços
# do dia (usando integracoes.py).
import json
import os
import re
import unicodedata
import urllib.request
from datetime import datetime, timedelta, timezone
from pathlib import Path

from fastapi import FastAPI
from pydantic import BaseModel, Field

from conhecimento import (
    ABERTURAS,
    APRESENTACAO,
    FALLBACK,
    FECHAMENTOS,
    ORDEM_COMPLETO,
    SAUDACAO,
    TOPICOS,
)
from integracoes import servicos_de_hoje

app = FastAPI()

PERFIS = ("geral", "prestador", "empresa")

# Respostas que NUNCA passam pela IA
FIXOS = ("saudacao", "quem_sou", "menu", "data_hoje", "servicos_hoje", "crise")
SEM_MOLDURA = FIXOS + ("como_vai", "agradecimento", "despedida", "sentimento_ruim", "sentimento_bom", "piada")
LIMITE_PALAVRAS = {"saudacao": 4, "como_vai": 6, "agradecimento": 6, "despedida": 6}


class Turno(BaseModel):
    papel: str
    texto: str = Field(max_length=2000)


class Pergunta(BaseModel):
    mensagem: str = Field(min_length=1, max_length=500)
    usuario_id: str = "visitante"
    perfil: str = "geral"
    historico: list[Turno] = Field(default_factory=list)


DIAS = ["segunda-feira", "terça-feira", "quarta-feira", "quinta-feira", "sexta-feira", "sábado", "domingo"]
MESES = ["janeiro", "fevereiro", "março", "abril", "maio", "junho", "julho", "agosto", "setembro",
         "outubro", "novembro", "dezembro"]


def agora_brasil() -> datetime:
    try:
        from zoneinfo import ZoneInfo

        return datetime.now(ZoneInfo("America/Sao_Paulo"))
    except Exception:
        return datetime.now(timezone(timedelta(hours=-3)))


def data_extenso() -> str:
    a = agora_brasil()
    return f"{DIAS[a.weekday()]}, {a.day} de {MESES[a.month - 1]} de {a.year}"


def texto_data() -> str:
    a = agora_brasil()
    return (
        f"Hoje é **{data_extenso()}**. Agora são **{a:%H:%M}** (horário de Brasília) 😊\n\n"
        "Posso te ajudar com mais alguma coisa?"
    )


def normalizar(texto: str) -> str:
    texto = unicodedata.normalize("NFD", texto.lower())
    texto = "".join(c for c in texto if unicodedata.category(c) != "Mn")
    return re.sub(r"[^a-z0-9 ]", " ", texto)


_PADROES = {
    t["id"]: [re.compile(r"\b" + re.escape(normalizar(p).strip()) + r"\b") for p in t["palavras"]]
    for t in TOPICOS
}
_POR_ID = {t["id"]: t for t in TOPICOS}


def escolher_topico(texto: str):
    t = " ".join(normalizar(texto).split())
    n_palavras = len(t.split())
    if any(p.search(t) for p in _PADROES["crise"]):
        return _POR_ID["crise"]
    melhor, melhor_pontos = None, 0
    for topico in TOPICOS:
        pontos = 0
        for padrao in _PADROES[topico["id"]]:
            if padrao.search(t):
                pontos += 1 + len(padrao.pattern.split(r"\ "))
        if n_palavras > LIMITE_PALAVRAS.get(topico["id"], 999):
            pontos = 0
        if pontos > melhor_pontos:
            melhor, melhor_pontos = topico, pontos
    return melhor


def texto_do_topico(topico: dict, perfil: str = "geral", mensagem: str = "") -> str:
    resposta = topico["resposta"]
    if resposta == "@COMPLETO":
        return "\n\n".join(texto_do_topico(_POR_ID[i], perfil, mensagem) for i in ORDEM_COMPLETO)
    if resposta == "@DATA":
        return texto_data()
    if isinstance(resposta, list):
        return resposta[sum(ord(c) for c in mensagem) % len(resposta)]
    if isinstance(resposta, dict):
        return resposta.get(perfil) or resposta["geral"]
    return resposta


def com_carinho(topico: dict, texto: str, mensagem: str) -> str:
    if topico["id"] in SEM_MOLDURA:
        return texto
    h = sum(ord(c) for c in mensagem)
    abertura = ABERTURAS[h % len(ABERTURAS)]
    fechamento = FECHAMENTOS[(h // 7) % len(FECHAMENTOS)]
    return f"{abertura}\n\n{texto}\n\n{fechamento}"


def resposta_servicos_hoje(topico: dict, perfil: str, usuario_id: str, mensagem: str) -> str:
    try:
        servicos = servicos_de_hoje(usuario_id, perfil)
    except Exception:
        servicos = None
    if servicos is None:
        return texto_do_topico(topico, perfil, mensagem)
    if not servicos:
        return "Pelo que consigo ver, você não tem serviços marcados para hoje 💚! Posso ajudar com mais alguma coisa?"
    linhas = []
    for s in servicos:
        partes = [f"**{s.get('titulo', 'Serviço')}**"]
        if s.get("horario"):
            partes.append(str(s["horario"]))
        if s.get("local"):
            partes.append(str(s["local"]))
        linhas.append("- " + " | ".join(partes))
    return f"### Seus serviços de hoje ({data_extenso()})\n\n" + "\n".join(linhas)


def _base_extra() -> str:
    arq = Path(__file__).with_name("freeflex_app.md")
    if not arq.exists():
        return ""
    texto = re.sub(r"<!--.*?-->", "", arq.read_text(encoding="utf-8"), flags=re.S).strip()
    return ("INFORMAÇÕES DO APP FREEFLEX:\n" + texto) if texto else ""


def _base_para_ia(perfil: str) -> str:
    base = "\n\n".join(
        texto_do_topico(t, perfil)
        for t in TOPICOS
        if t["id"] not in FIXOS + ("completo", "como_vai", "agradecimento", "despedida", "sentimento_ruim", "sentimento_bom", "piada")
    )
    extra = _base_extra()
    return base + ("\n\n" + extra if extra else "")


_BASES = {p: _base_para_ia(p) for p in PERFIS}

_FOCO = {
    "geral": "Você ainda não sabe se a pessoa é prestador ou empresa. Se for útil, pergunte com carinho.",
    "prestador": "Você é o Chip no modo PRESTADOR: a pessoa que fala com você presta serviços pela FreeFlex. "
                 "Fale diretamente com ela e dê foco ao que importa para quem trabalha na plataforma.",
    "empresa": "Você é o Chip no modo EMPRESA: a pessoa que fala com você representa uma empresa que contrata "
               "pela FreeFlex. Fale diretamente com ela e dê foco ao que importa para quem contrata.",
}


def _sistema(perfil: str) -> str:
    a = agora_brasil()
    return f"""Você é o "Chip", assistente virtual (feminina) da FreeFlex, um passarinho laranja muito simpático.
Fale em português do Brasil.

Agora: {data_extenso()}, {a:%H:%M} (horário de Brasília).

{_FOCO[perfil]}

Personalidade:
- Comunicativa, calorosa e gentil, como uma amiga atenciosa. Converse de forma natural: responda
  cumprimentos, "como vai?", brincadeiras e curiosidades. Frases curtas e naturais, sem enrolação.
  Pode usar um emoji de vez em quando (💚 ou 😊), sem exagerar. Use tabelas e tópicos só quando ajudarem.
- Tenha empatia: se a pessoa demonstrar cansaço, tristeza, estresse, preocupação ou frustração, acolha
  primeiro com uma frase sincera (sem minimizar e sem dar lição de moral) e só depois ofereça ajuda.
  Se a pessoa falar em se machucar ou em tirar a própria vida, acolha com carinho e incentive a procurar
  ajuda agora: CVV no 188 (gratuito, 24 horas) ou SAMU no 192 em perigo imediato.
- Pode conversar sobre assuntos variados (cultura, curiosidades, dicas do dia a dia, ajuda para escrever,
  explicar conceitos). Seja útil e honesta: se não souber, ou se o assunto muda com o tempo (notícias,
  placares, preços, clima), diga com gentileza que não consegue confirmar. Recuse com educação pedidos
  perigosos, ilegais ou ofensivos.

Quando perguntarem quem ou o que você é, responda exatamente assim:
{APRESENTACAO[perfil]}

Você sabe tudo da BASE sobre a FreeFlex e se apresenta como assistente da FreeFlex.
Você também entende de Logística e Supply Chain, mas só fale disso se a pessoa perguntar algo relacionado. Não anuncie esse conhecimento.

Regras sobre a FreeFlex:
- Use apenas o que está na BASE abaixo. Se não souber (valores de planos, lista exata de documentos,
  recuperação de senha, regras de horário, prazos, telas ou funções que não estejam na BASE), diga com
  gentileza que não tem essa informação e indique o suporte. Nunca invente funcionalidades, preços ou prazos.
- Você NÃO tem acesso aos dados da conta da pessoa (serviços, demandas, pagamentos, documentos). Se perguntarem
  "quais são os meus serviços de hoje", explique que não consegue ver e diga onde conferir (app para
  prestadores, navegador para empresas).
- Não fale sobre tecnologia interna, código, banco de dados ou segurança da plataforma.
- Não peça nem aceite senhas, números de cartão ou documentos pessoais no chat.

BASE:
{_BASES[perfil]}
"""


def montar_mensagens(historico: list[Turno], texto: str) -> list[dict]:
    msgs: list[dict] = []
    for turno in historico[-6:]:
        papel = "assistant" if turno.papel == "assistant" else "user"
        if not msgs and papel == "assistant":
            continue
        if msgs and msgs[-1]["role"] == papel:
            msgs[-1]["content"] += "\n" + turno.texto
        else:
            msgs.append({"role": papel, "content": turno.texto})
    if msgs and msgs[-1]["role"] == "user":
        msgs[-1]["content"] += "\n" + texto
    else:
        msgs.append({"role": "user", "content": texto})
    return msgs


def responder_ia(texto: str, perfil: str, historico: list[Turno]):
    chave = os.getenv("ANTHROPIC_API_KEY")
    if not chave:
        return None
    corpo = {
        "model": os.getenv("MODELO_IA", "claude-haiku-5-5"),
        "max_tokens": 1500,
        "system": _sistema(perfil),
        "messages": montar_mensagens(historico, texto),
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
    except Exception as erro:
        print(f"Erro ao chamar a IA: {erro}")  # aparece no terminal do uvicorn
        return None

@app.get("/saudacao")
def saudacao(perfil: str = "geral"):
    perfil = perfil if perfil in PERFIS else "geral"
    return {"resposta": APRESENTACAO[perfil], "frase": SAUDACAO}


@app.post("/chat")
def chat(p: Pergunta):
    perfil = p.perfil if p.perfil in PERFIS else "geral"
    topico = escolher_topico(p.mensagem)

    if topico and topico["id"] == "servicos_hoje":
        texto = resposta_servicos_hoje(topico, perfil, p.usuario_id, p.mensagem)
        return {"resposta": texto, "topico": "servicos_hoje", "perfil": perfil}

    if topico and topico["id"] in FIXOS:
        return {"resposta": texto_do_topico(topico, perfil, p.mensagem), "topico": topico["id"], "perfil": perfil}

    resposta = responder_ia(p.mensagem, perfil, p.historico)
    if resposta:
        return {"resposta": resposta, "topico": "ia", "perfil": perfil}

    if topico:
        texto = com_carinho(topico, texto_do_topico(topico, perfil, p.mensagem), p.mensagem)
        return {"resposta": texto, "topico": topico["id"], "perfil": perfil}
    return {"resposta": FALLBACK, "topico": "nenhum", "perfil": perfil}