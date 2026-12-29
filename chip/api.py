# API do Chip para o site. Usa o mesmo "cérebro" do chatbot.py.
import os
import time
from collections import defaultdict
from pathlib import Path

from fastapi import FastAPI, HTTPException, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse

import chatbot

# Endereços que podem usar a API, separados por vírgula
SITES = os.getenv("CHIP_SITES", "http://localhost:5500,http://127.0.0.1:5500").split(",")
LIMITE = 10  # mensagens por minuto para cada visitante
acessos = defaultdict(list)

app = FastAPI()
app.add_middleware(CORSMiddleware, allow_origins=SITES,
                   allow_methods=["GET", "POST"], allow_headers=["Content-Type"])


@app.post("/api/chat")
def conversar(p: chatbot.Pergunta, request: Request):
    ip = request.client.host
    agora = time.time()
    acessos[ip] = [t for t in acessos[ip] if agora - t < 60]
    if len(acessos[ip]) >= LIMITE:
        raise HTTPException(429, "Muitas mensagens. Espere um minuto.")
    acessos[ip].append(agora)
    p.usuario_id = "visitante"  # o navegador não pode dizer quem é o usuário
    p.historico = p.historico[-6:]
    return chatbot.chat(p)


@app.get("/chip-widget.js")
def widget():
    return FileResponse(Path(__file__).with_name("chip-widget.js"),
                        media_type="application/javascript")

from fastapi.staticfiles import StaticFiles

app.mount("/img", StaticFiles(directory=Path(__file__).with_name("img")), name="img")


@app.get("/")
def pagina():
    return FileResponse(Path(__file__).with_name("index.html"))