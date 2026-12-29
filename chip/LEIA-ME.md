# Chip no site da FreeFlex

## 1. Copie seus arquivos para esta pasta
Da sua pasta `chip`: `chatbot.py`, `conhecimento.py`, `integracoes.py` e `freeflex_app.md`.
Em `integracoes.py`, mude para `MODO_TESTE = False`.

## 2. Teste no seu computador (PowerShell, dentro desta pasta)
Terminal 1 (API):

    python -m venv .venv
    .\.venv\Scripts\Activate.ps1
    python -m pip install -r requirements.txt
    $env:ANTHROPIC_API_KEY="sua-chave"      # opcional
    python -m uvicorn api:app --port 8000

Terminal 2 (site de teste):

    python -m http.server 5500

Abra http://localhost:5500/exemplo.html

## 3. Publique a API (com quem cuida do servidor)
1. Envie esta pasta para um servidor com Python.
2. Instale com `pip install -r requirements.txt`.
3. Configure as variáveis de ambiente:
   - `CHIP_SITES`: endereço do site, sem barra no final (ex.: https://seusite.com.br)
   - `ANTHROPIC_API_KEY`: a chave da IA
4. Deixe este comando sempre ligado (como serviço): `uvicorn api:app --host 127.0.0.1 --port 8000`
5. O servidor web (Nginx ou Apache) deve publicar a API com HTTPS e repassar o IP do visitante.

## 4. Coloque no site
Antes do `</body>`, trocando pelo endereço real da API:

    <script src="https://chip.seusite.com.br/chip-widget.js"></script>
