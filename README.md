# Chip, assistente virtual da FreeFlex

O Chip tem 3 versões: **geral**, **Chip Prestador** e **Chip Empresa**.

## Novidades desta versão
- **Várias variantes de pergunta** por tópico (informal a formal), para o Chip entender do jeito que a pessoa falar.
- **Serviços de hoje** funcionando (com dados de exemplo em `integracoes.py`).
- **Voz do Chip** no navegador (voz calma, aguda e atenciosa), com botão para ligar/desligar.
- **Data e hora** de hoje, empatia, bate-papo básico, piada e apoio emocional urgente (CVV 188 / SAMU 192).

## Arquivos
- `index.html`: a página do chat (cores da FreeFlex, imagem do Chip e voz)
- `chat.php`: ponte entre a página e o Python
- `chatbot.py`: o "cérebro" do Chip
- `conhecimento.py`: tudo o que o Chip sabe responder sem IA (com as variantes)
- `integracoes.py`: ponto para ligar o Chip aos dados reais (serviços de hoje)
- `freeflex_app.md`: espaço para colar informações do app/site (a IA lê)

## Como rodar
1. `pip install -r requirements.txt`
2. `python -m uvicorn chatbot:app --host 127.0.0.1 --port 8000`
3. Em outro terminal, na mesma pasta: `php -S localhost:8080`
4. Abra `http://localhost:8080` no navegador

## Voz
A voz usa a Web Speech API do navegador. O botão **🔊 Voz** liga/desliga.
Para a voz ficar mais aguda, calma e atenciosa, o código usa `pitch = 1.25` e `rate = 0.95`.
Se o navegador não tiver voz em português, ele usa a voz disponível.

## IA opcional
Se existir `ANTHROPIC_API_KEY`, o Chip conversa de forma livre usando a base como referência.
Sem ela, responde só com o `conhecimento.py`.

## Serviços de hoje
Hoje `integracoes.py` devolve dados de exemplo. Para conectar de verdade, basta preencher
a função `servicos_de_hoje`.