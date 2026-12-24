"""Base de conhecimento do Chip.

Cada tópico tem: id, titulo, palavras (sem acento, minúsculas) e resposta.
As palavras são as VARIANTES da pergunta (informal a formal, sem exagero).
A resposta pode ser:
  - um texto único (vale para todo mundo), ou
  - um dicionário com as versões {"geral": ..., "prestador": ..., "empresa": ...},
  - uma lista (o Chip escolhe uma de forma variada),
  - "@DATA" (data/hora de hoje),
  - "@COMPLETO" (junta os tópicos de logística).
"""

SAUDACAO = "Eu sou o Chip, sua assistente virtual da FreeFlex, como posso te ajudar"

APRESENTACAO = {
    "geral": """Olá! Eu sou o **Chip**, sua assistente virtual da FreeFlex e posso te ajudar em:

Eu sei explicar **logística e supply chain** e **como a FreeFlex funciona**.

Tente perguntar, por exemplo:
- "Quais são os 7 Certos da logística?"
- "Qual a diferença entre 3PL e 4PL?"
- "Como funcionam os documentos na FreeFlex?"

Se você me contar se é **prestador** ou **empresa**, eu me especializo para te ajudar ainda melhor 💚""",

    "prestador": """Olá! Eu sou o **Chip**, sua assistente virtual da FreeFlex, no modo **prestador**. Estou aqui para te ajudar em tudo o que você precisa para trabalhar por aqui 💚

Eu sei explicar **como a FreeFlex funciona** para quem presta serviços e também **logística e supply chain**.

Tente perguntar, por exemplo:
- "Como funcionam os documentos na FreeFlex?"
- "Como funcionam os pagamentos?"
- "Como faço o check-in e o check-out?"
- "Qual a diferença entre 3PL e 4PL?\"""",

    "empresa": """Olá! Eu sou o **Chip**, sua assistente virtual da FreeFlex, no modo **empresa**. Estou aqui para te ajudar a contratar e acompanhar os serviços com tranquilidade 💚

Eu sei explicar **como a FreeFlex funciona** para quem contrata e também **logística e supply chain**.

Tente perguntar, por exemplo:
- "Como os prestadores são verificados?"
- "Como sei que o prestador chegou no local?"
- "E se o prestador não aparecer?"
- "Quais são os 7 Certos da logística?\"""",
}

SAUDACAO_CALOROSA = "Oi, tudo bem? Que bom ter você por aqui! 😊\n\n"

ABERTURAS = [
    "Claro, vou te explicar com carinho! 😊",
    "Boa pergunta! Vamos lá:",
    "Com todo o prazer! 💚",
    "Que bom que você perguntou! Olha só:",
    "Pode deixar que eu te ajudo!",
]

FECHAMENTOS = [
    "Ficou alguma dúvida? Pode perguntar, estou aqui para te ajudar 💚",
    "Quer saber mais alguma coisa? É só me chamar!",
    "Se precisar de mais detalhes, pode contar comigo 😊",
    "Posso te ajudar com mais alguma coisa?",
    "Estou por aqui se você quiser saber mais! 💚",
]

_MENU_LOGISTICA = """**Logística**
- Os 7 Certos da logística
- A diferença entre 3PL e 4PL
- Logística x Supply Chain, tipos de logística, estoque, armazém, pedidos e modais
- Tecnologias da Logística 4.0"""

MENU = {
    "geral": """### O que eu sei explicar

**FreeFlex**
- O que é a FreeFlex
- Como fazer o cadastro e como funcionam os documentos
- Pagamentos, horários e check-in
- Quais serviços dá para contratar
- Se preciso instalar alguma coisa

""" + _MENU_LOGISTICA + """

Para uma explicação completa de logística, escreva **"logística completa"**.""",

    "prestador": """### O que eu sei explicar para você, prestador

**FreeFlex**
- O que é a FreeFlex e como fazer o cadastro
- Como funcionam os documentos e como você é verificado
- Como funcionam os pagamentos e os horários
- Como fazer o check-in e o check-out
- E se você precisar faltar
- Se precisa instalar o app

""" + _MENU_LOGISTICA + """

Para uma explicação completa de logística, escreva **"logística completa"**.""",

    "empresa": """### O que eu sei explicar para você, empresa

**FreeFlex**
- O que é a FreeFlex e como fazer o cadastro
- Quais serviços você pode contratar
- Como os prestadores são verificados
- Como saber que o prestador chegou no local
- Como funcionam os horários e os pagamentos
- E se o prestador não aparecer
- Se precisa instalar alguma coisa

""" + _MENU_LOGISTICA + """

Para uma explicação completa de logística, escreva **"logística completa"**.""",
}

_STATUS_DOCUMENTOS = """**Status dos documentos**

| Status | Significado |
|---|---|
| Enviado | O documento foi enviado e a plataforma recebeu |
| Pendente | Ainda não foi aprovado |
| Aprovado | Validado pela equipe FreeFlex |
| Rejeitado | Não foi aceito |

**Atenção:** enviar um documento **não** é o mesmo que tê-lo aprovado."""

_O_QUE_E_FREEFLEX = """### O que é a FreeFlex

A **FreeFlex** é uma plataforma que conecta **empresas** e **prestadores de serviços** de logística e operação. As empresas publicam demandas e encontram profissionais. Os prestadores encontram oportunidades, se candidatam e acompanham seus serviços e pagamentos.

**Onde usar**
- **Empresas:** tudo direto pelo navegador, no site.
- **Prestadores:** pelo app FreeFlex, no celular.

**Passo a passo geral**
1. Criar a conta (de prestador ou de empresa).
2. Fazer o login e completar o cadastro com seus dados.
3. Enviar os documentos solicitados.
4. Acompanhar a análise dos documentos pela equipe FreeFlex.
5. Com a aprovação, usar as funcionalidades da plataforma."""

TOPICOS = [
{
"id": "saudacao",
"titulo": "Saudação",
"palavras": ["ola", "oi", "oie", "opa", "bom dia", "boa tarde", "boa noite", "e ai", "chip", "tudo bem",
             "oi tudo bem", "ola tudo bem", "bom dia tudo bem", "boa tarde tudo bem", "boa noite tudo bem"],
"resposta": {p: SAUDACAO_CALOROSA + t for p, t in APRESENTACAO.items()},
},
{
"id": "quem_sou",
"titulo": "O que o Chip é",
"palavras": ["o que voce e", "o que e voce", "quem e voce", "quem e vc", "o que e o chip", "quem e o chip",
             "como voce se chama", "qual seu nome", "seu nome", "se apresente", "voce e um robo",
             "voce e humano", "voce e uma ia", "pode se apresentar", "me diz quem voce e"],
"resposta": APRESENTACAO,
},
{
"id": "menu",
"titulo": "O que eu sei",
"palavras": ["ajuda", "menu", "o que voce faz", "o que voce sabe", "o que voce pode", "no que voce pode",
             "topicos", "assuntos", "como voce pode me ajudar", "pode me ajudar", "me ajuda",
             "o que voce pode fazer", "quais assuntos voce sabe"],
"resposta": MENU,
},
{
"id": "crise",
"titulo": "Apoio emocional urgente",
"palavras": ["quero morrer", "vou me matar", "me matar", "suicidio", "nao quero mais viver",
             "quero acabar com tudo", "nao aguento mais viver", "tirar minha vida", "tirar a propria vida",
             "quero sumir", "acabar com a minha vida", "me machucar", "nao aguento mais",
             "estou pensando em me matar", "quero desaparecer"],
"resposta": """Sinto muito que você esteja passando por isso. Você não está sozinho(a), e eu me importo com você 💚

Se você está pensando em se machucar ou em tirar a própria vida, por favor, procure ajuda agora: ligue para o **CVV no 188** (Centro de Valorização da Vida, gratuito e com atendimento 24 horas). Se estiver em perigo imediato, ligue para o **SAMU no 192**. Conversar com alguém de confiança também pode ajudar muito.

Eu continuo aqui para ouvir. Quer me contar como você está se sentindo?""",
},
{
"id": "como_vai",
"titulo": "Como vai o Chip",
"palavras": ["como vai voce", "como vai chip", "como vai a vida", "como vai tudo", "como voce esta",
             "como voce ta", "como esta voce", "tudo bem com voce", "e voce como esta", "como foi seu dia",
             "como voce esta hoje", "tudo bem por ai", "como vao as coisas"],
"resposta": [
    "Estou ótima, obrigada por perguntar! 💚 E você, como está? Pode me contar como foi o seu dia ou tirar suas dúvidas sobre a FreeFlex e a logística.",
    "Estou super bem, ainda mais agora que você veio conversar comigo! 😊 E você, como está se sentindo hoje?",
    "Tudo ótimo por aqui, obrigada! 💚 E com você, como estão as coisas? Se quiser, pode desabafar ou perguntar o que precisar.",
],
},
{
"id": "agradecimento",
"titulo": "Agradecimento",
"palavras": ["obrigado", "obrigada", "muito obrigado", "muito obrigada", "valeu", "brigado", "brigada",
             "agradeco", "agradecido", "agradecida", "obrigado pela ajuda", "valeu pela ajuda",
             "muito obrigado pela ajuda", "agradeco a ajuda"],
"resposta": [
    "De nada! Fico muito feliz em ajudar 💚 Se precisar de mais alguma coisa, é só chamar!",
    "Eu que agradeço pela conversa! 😊 Estou por aqui sempre que precisar.",
    "Por nada! Foi um prazer te ajudar 💚",
],
},
{
"id": "despedida",
"titulo": "Despedida",
"palavras": ["tchau", "ate logo", "ate mais", "ate amanha", "ate a proxima", "falou", "adeus", "xau",
             "tchau tchau", "ate breve", "ate depois", "vou indo", "fui"],
"resposta": [
    "Até logo! Foi um prazer conversar com você 💚 Quando precisar, é só me chamar!",
    "Tchau, tchau! Cuide-se e tenha um ótimo dia 😊 Estarei por aqui!",
],
},
{
"id": "sentimento_ruim",
"titulo": "Acolhimento",
"palavras": ["estou triste", "to triste", "triste", "cansado", "cansada", "estressado", "estressada",
             "ansioso", "ansiosa", "preocupado", "preocupada", "desanimado", "desanimada", "nervoso",
             "nervosa", "chateado", "chateada", "estou mal", "to mal", "dia dificil", "dia ruim",
             "sobrecarregado", "sobrecarregada", "frustrado", "frustrada", "desabafar", "estou com medo",
             "estou sem animo", "esgotado", "esgotada", "angustiado", "angustiada", "me sinto sozinho",
             "me sinto sozinha", "estou cansado", "estou cansada", "estou estressado", "estou estressada",
             "estou ansioso", "estou ansiosa", "estou preocupado", "estou preocupada"],
"resposta": {
    "geral": """Poxa, sinto muito que você esteja assim 💚 Respira fundo, tá? Eu estou aqui para te ouvir.

Se quiser desabafar, pode falar à vontade. E se eu puder te ajudar com alguma dúvida para deixar o seu dia um pouquinho mais leve, é só me dizer.""",
    "prestador": """Poxa, sinto muito que você esteja assim 💚 Eu sei que o trabalho no dia a dia pode pesar às vezes. Respira fundo, tá? Você está fazendo o seu melhor.

Se quiser desabafar, pode falar à vontade. E se eu puder te ajudar com alguma dúvida da FreeFlex para facilitar as coisas, é só me dizer.""",
    "empresa": """Poxa, sinto muito que você esteja assim 💚 Eu sei que cuidar de uma operação e de tantos prazos cansa. Respira fundo, tá?

Se quiser desabafar, pode falar à vontade. E se eu puder te ajudar com alguma dúvida da FreeFlex para aliviar a rotina, é só me dizer.""",
},
},
{
"id": "sentimento_bom",
"titulo": "Comemorando junto",
"palavras": ["estou feliz", "to feliz", "estou animado", "estou animada", "estou contente", "dia otimo",
             "estou bem", "to bem", "estou muito bem", "estou otimo", "estou otima", "que alegria",
             "estou radiante", "estou feliz hoje", "hoje estou bem", "hoje estou feliz"],
"resposta": [
    "Que notícia boa! Fico feliz de verdade 💚 Quer me contar o que deixou o seu dia assim? E se precisar de algo da FreeFlex, estou por aqui!",
    "Que bom ouvir isso! 😊 Alegria é contagiante, viu? Se quiser me contar mais, eu adoro ouvir.",
],
},
{
"id": "piada",
"titulo": "Piada",
"palavras": ["piada", "conta uma piada", "me conta uma piada", "algo engracado", "me faz rir", "me faca rir",
             "tem uma piada", "sabe alguma piada", "me diz uma piada", "quero rir"],
"resposta": [
    "Por que o caminhão foi ao psicólogo? Porque ele estava carregando muito peso emocional! 😄",
    "Qual é o estoque mais calmo que existe? O de segurança, porque ele nunca entra em pânico! 😄",
    "Por que o armazém é tão organizado? Porque lá cada coisa tem o seu endereço! 😄",
],
},
{
"id": "servicos_hoje",
"titulo": "Serviços de hoje",
"palavras": [
    "servicos de hoje", "servicos hoje", "servicos do dia", "demandas de hoje", "demandas do dia",
    "demandas hoje", "o que tenho hoje", "minha agenda", "agenda de hoje", "meus servicos",
    "minhas demandas", "tenho servico hoje", "tenho trabalho hoje", "trabalhos de hoje",
    "quais sao os servicos de hoje", "servico de hoje",
    "que servicos eu tenho hoje", "quais servicos eu tenho hoje", "quantos trabalhos eu tenho hoje",
    "quantos servicos eu tenho hoje", "o que eu tenho para fazer hoje", "tenho algo para hoje",
    "pode me dizer que servico eu tenho hoje", "poderia me informar quais servicos eu tenho para hoje",
    "me diz quais servicos tenho hoje", "quais trabalhos tenho hoje", "quantos trabalhos tenho para fazer",
    "o que tenho para fazer hoje", "minha agenda de hoje", "tenho trabalho hoje", "tenho servico hoje",
    "quais sao meus servicos de hoje", "meus trabalhos de hoje", "quais trabalhos eu tenho para fazer"
],
"resposta": {
    "geral": """Ainda não consigo ver os serviços do seu dia por aqui 💚 Para conferir o que está marcado para hoje, abra a FreeFlex (o app, se você é prestador, ou o site, se é empresa) e veja as suas demandas.

Se quiser, te explico como funcionam os horários, o check-in e os pagamentos!""",
    "prestador": """Ainda não consigo ver os serviços do seu dia por aqui 💚 Para conferir o que você tem hoje, abra o **app FreeFlex** e veja as demandas em que você está envolvido.

Se quiser, te explico como funcionam os horários, o check-in e os pagamentos!""",
    "empresa": """Ainda não consigo ver os serviços do seu dia por aqui 💚 Para conferir o que está marcado para hoje, acesse a FreeFlex pelo **navegador** e veja as suas demandas e contratações.

Se quiser, te explico como funcionam os horários, o check-in e como saber se o prestador chegou!""",
},
},
{
"id": "data_hoje",
"titulo": "Data e hora",
"palavras": ["que dia e hoje", "qual a data de hoje", "qual e a data de hoje", "data de hoje", "dia de hoje",
             "hoje e que dia", "em que dia estamos", "que dia estamos", "que dia da semana",
             "qual o dia de hoje", "que data e hoje", "que horas sao", "que horas e", "que hora e",
             "qual a hora", "dia da semana", "data de hoje", "me diz que dia e hoje", "pode me dizer que dia e hoje",
             "qual a data de hoje", "que dia e hoje", "hoje e que dia da semana", "que horas sao agora",
             "pode me informar as horas", "me informa a hora", "qual e a hora agora"],
"resposta": "@DATA",
},
{
"id": "setecertos",
"titulo": "Definição e os 7 Certos",
"palavras": ["o que e logistica", "definicao", "7 certos", "sete certos", "7 r", "7 rs", "conceito de logistica",
             "significa logistica", "quais sao os 7 certos", "me explica os 7 certos", "pode me dizer os 7 certos",
             "o que sao os 7 certos", "me fala dos 7 certos", "quais sao os sete certos"],
"resposta": """### Logística: definição e os 7 Certos

**Logística** é o planejamento, a execução e o controle do fluxo de produtos, serviços e informações, desde a origem até o consumidor, com o menor custo possível e o melhor nível de serviço.

**Os 7 Certos da logística**

| Certo | O que significa | Exemplo prático |
|---|---|---|
| Produto certo | O item que foi pedido, sem troca | Receber o tênis 40 e não o 42 |
| Quantidade certa | Nem falta, nem sobra | 100 caixas pedidas, 100 entregues |
| Condição certa | Em bom estado e íntegro | Vacina entregue na temperatura correta |
| Lugar certo | No endereço correto | Pedido do e-commerce na casa do cliente |
| Tempo certo | Dentro do prazo prometido | Entrega em 24h quando foi contratado 24h |
| Cliente certo | Para quem comprou ou foi autorizado | Entrega ao destinatário correto |
| Custo certo | A um custo que mantém o negócio viável | Frete que não consome a margem |

Se um dos sete falha, a experiência inteira do cliente falha.""",
},
{
"id": "logistica_scm",
"titulo": "Logística x Supply Chain",
"palavras": ["supply chain", "scm", "cadeia de suprimentos", "diferenca entre logistica", "logistica x",
             "logistica e supply", "qual a diferenca entre logistica e supply chain",
             "pode me explicar logistica e supply chain", "logistica e cadeia de suprimentos",
             "me explica a diferenca entre logistica e scm", "o que e supply chain",
             "o que e scm", "me fala sobre supply chain"],
"resposta": """### Logística x Supply Chain (SCM)

| Aspecto | Logística | Supply Chain Management (SCM) |
|---|---|---|
| Escopo | Fluxo físico e de informação, principalmente dentro da empresa | Toda a rede: fornecedores, fábricas, distribuidores e clientes |
| Foco | Eficiência em transporte, estoque e armazenagem | Integração, estratégia e parcerias entre empresas |
| Horizonte | Operacional e tático | Estratégico |
| Relação | É uma parte do SCM | Engloba logística, compras, produção, planejamento da demanda e finanças |
| Exemplo | Montadora organiza o transporte das peças que recebe | Montadora escolhe fornecedores, divide previsão de demanda com eles e define onde fabricar |

**Resumo:** a logística cuida de **mover e guardar bem**. O SCM decide **como toda a rede trabalha junta** para entregar valor ao cliente.""",
},
{
"id": "tipos",
"titulo": "Os 4 tipos de logística",
"palavras": ["tipos de logistica", "quatro tipos", "4 tipos", "inbound", "outbound", "reversa", "suprimentos",
             "logistica de producao", "logistica de distribuicao", "distribuicao",
             "quais sao os tipos de logistica", "me explica os tipos de logistica",
             "pode me falar dos tipos de logistica", "o que e logistica reversa",
             "me explica logistica reversa", "quais os 4 tipos de logistica"],
"resposta": """### Os 4 tipos principais de logística

| Tipo | Caminho do fluxo | Atividades | Exemplo |
|---|---|---|---|
| Suprimentos (Inbound) | Fornecedor → empresa | Compras, transporte de entrada, recebimento, conferência | Fábrica recebe chapas de aço |
| Produção | Dentro da fábrica | Abastecer linhas, movimentação interna, kanban | Peças chegam à linha de montagem na hora certa |
| Distribuição (Outbound) | Empresa → cliente | Separação, expedição, transporte, última milha | Loja virtual entrega o pedido em casa |
| Reversa | Cliente → empresa | Devolução, troca, recall, reciclagem, descarte | Devolução de celular; retorno de pneus e pilhas |

**Sobre a reversa no Brasil:** a Política Nacional de Resíduos Sólidos (Lei 12.305/2010) obriga alguns setores, como pneus, pilhas e eletrônicos, a organizar o retorno dos produtos após o uso.""",
},
{
"id": "estoques",
"titulo": "Gestão de estoques",
"palavras": ["estoque", "estoques", "inventario", "curva abc", "abc", "giro", "just in time", "jit",
             "ponto de pedido", "estoque de seguranca", "fifo", "fefo", "peps",
             "como funciona a gestao de estoques", "me explica gestao de estoques",
             "pode me falar sobre estoque", "o que e curva abc", "me explica a curva abc",
             "como funciona o giro de estoque"],
"resposta": """### Gestão de estoques

**Objetivo:** ter o item certo, na quantidade certa, sem capital parado e sem faltar produto.

| Conceito | Como funciona |
|---|---|
| Curva ABC | Classe A: poucos itens, grande parte do valor (controle rígido). B: intermediário. C: muitos itens, pouco valor (controle simples) |
| Giro de estoque | Custo das vendas ÷ estoque médio. Quanto maior, menos dinheiro parado |
| Estoque de segurança | Reserva para atrasos do fornecedor e picos de demanda |
| Ponto de pedido | Consumo diário × prazo de reposição + estoque de segurança |
| FIFO / PEPS | O primeiro que entra é o primeiro que sai |
| FEFO | O primeiro que vence é o primeiro que sai (alimentos, remédios) |
| Just in Time | Receber só o necessário, na hora de usar |

**Exemplo:** consumo de 20 unidades/dia, reposição em 5 dias e segurança de 40 unidades. Ponto de pedido = 20 × 5 + 40 = **140 unidades**. Quando o estoque chegar a 140, é hora de pedir.

**Custos envolvidos:** manter estoque (espaço, seguro, perdas), pedir (compra e frete) e faltar (venda perdida e cliente insatisfeito).""",
},
{
"id": "armazenagem",
"titulo": "Armazenagem, picking e packing",
"palavras": ["armazenagem", "armazem", "picking", "packing", "separacao", "expedicao", "cross docking",
             "crossdocking", "centro de distribuicao", "embalagem", "enderecamento", "recebimento",
             "o que e picking", "me explica picking", "como funciona a armazenagem",
             "pode me falar sobre armazem", "o que e cross docking", "me explica cross docking"],
"resposta": """### Armazenagem, picking e packing

**Fluxo dentro do armazém**

| Etapa | O que acontece |
|---|---|
| Recebimento | Descarga, conferência com a nota fiscal e inspeção de qualidade |
| Armazenagem | Cada item recebe um endereço (rua, prateleira, nível) |
| Picking (separação) | Retirada dos itens do pedido nos endereços |
| Packing (embalagem) | Conferência final, embalagem, etiqueta e proteção |
| Expedição | Organização por rota e carregamento do veículo |

**Tipos de picking**
- Por pedido: um separador atende um pedido por vez.
- Por lote (batch): vários pedidos separados juntos.
- Por zona: cada pessoa cuida de uma área do armazém.
- Por onda (wave): pedidos liberados em horários definidos.

**Cross docking:** a mercadoria chega, é reorganizada e sai quase sem ser estocada. Reduz custo e tempo.

**Boas práticas:** itens de maior giro perto da expedição, embalagem do tamanho certo (frete mais barato) e conferência para evitar erro de envio.""",
},
{
"id": "pedidos",
"titulo": "Processamento de pedidos",
"palavras": ["processamento de pedidos", "processamento de pedido", "ciclo do pedido", "lead time", "otif",
             "pedido perfeito", "faturamento", "pedidos", "como funciona o processamento de pedidos",
             "me explica o ciclo do pedido", "o que e lead time", "o que e otif",
             "me explica otif", "o que e pedido perfeito"],
"resposta": """### Processamento de pedidos

**Ciclo do pedido**
1. **Recebimento:** o pedido entra por site, app, telefone ou ERP.
2. **Validação:** cadastro, crédito, pagamento e disponibilidade em estoque.
3. **Separação e embalagem:** picking e packing.
4. **Faturamento:** emissão da nota fiscal.
5. **Expedição e transporte:** coleta e rota de entrega.
6. **Entrega e pós-venda:** confirmação de recebimento, devoluções e dúvidas.

**Indicadores principais**

| Indicador | O que mede |
|---|---|
| Lead time | Tempo entre o pedido e a entrega |
| OTIF (On Time In Full) | % de pedidos entregues no prazo e completos |
| Pedido perfeito | Sem erro de produto, quantidade, avaria, prazo ou documento |
| Taxa de erro de separação | Pedidos enviados com item errado |

**Exemplo:** de 1.000 pedidos, 930 chegaram no prazo e completos. OTIF = **93%**.""",
},
{
"id": "modais",
"titulo": "Modais de transporte",
"palavras": ["modal", "modais", "rodoviario", "ferroviario", "aquaviario", "aereo", "dutoviario", "transporte",
             "frete", "multimodal", "intermodal", "caminhao", "navio", "trem",
             "quais sao os modais de transporte", "me explica os modais", "pode me falar dos modais",
             "o que e modal rodoviario", "o que e multimodal", "o que e intermodal"],
"resposta": """### Os 5 modais de transporte

| Modal | Custo | Velocidade | Capacidade | Flexibilidade | Ideal para | Exemplo |
|---|---|---|---|---|---|---|
| Rodoviário | Médio | Média | Média | Muito alta (porta a porta) | Curta e média distância, carga fracionada | Caminhão levando mercadoria ao varejo |
| Ferroviário | Baixo por tonelada | Média a lenta | Alta | Baixa (depende dos trilhos) | Granéis e longas distâncias | Minério e grãos até o porto |
| Aquaviário | Muito baixo | Lenta | Muito alta | Baixa | Commodities e contêineres, comércio exterior | Soja exportada em navio |
| Aéreo | Alto | Muito alta | Baixa | Média (depende de aeroportos) | Urgente, leve e de alto valor | Medicamentos e eletrônicos |
| Dutoviário | Baixo | Lenta, mas contínua | Alta | Muito baixa | Líquidos e gases | Petróleo, gás e etanol |

**Como escolher:** compare prazo, custo, tipo de carga, distância e risco.

**Multimodal:** combina mais de um modal em um único contrato. Exemplo: trem até o porto e navio até o exterior. O Brasil depende muito do rodoviário, e usar ferrovia e hidrovia onde fazem sentido costuma reduzir o custo.""",
},
{
"id": "terceirizacao",
"titulo": "Terceirização: 1PL a 4PL",
"palavras": ["1pl", "2pl", "1pl 2pl 3pl e 4pl", "terceirizacao", "terceirizar", "operador logistico",
             "niveis de terceirizacao", "o que e 1pl", "o que e 2pl", "o que e terceirizacao",
             "me explica os niveis de terceirizacao", "pode me falar sobre terceirizacao"],
"resposta": """### Níveis de terceirização logística

| Nível | Quem faz | O que faz | Exemplo |
|---|---|---|---|
| 1PL | A própria empresa | Executa tudo com frota e armazém próprios | Loja que entrega com seus caminhões |
| 2PL | Prestador de um serviço específico | Só transporte ou só armazenagem | Transportadora contratada para um frete |
| 3PL | Operador logístico | Integra armazenagem, transporte, separação e entrega | Operador que cuida do estoque e das entregas de um e-commerce |
| 4PL | Integrador da cadeia | Planeja e controla toda a cadeia, coordena vários 3PL, com tecnologia e análise de dados | Consultoria com torre de controle que gerencia vários operadores |

**Como decidir**
- Quer controle total e tem volume alto: 1PL.
- Precisa de um serviço pontual: 2PL.
- Quer focar no negócio principal: 3PL.
- Tem uma cadeia complexa, com muitos parceiros e países: 4PL.""",
},
{
"id": "tecnologia",
"titulo": "Tecnologias da Logística 4.0",
"palavras": ["logistica 4.0", "logistica 4 0", "erp", "wms", "tms", "rfid", "iot", "ia",
             "inteligencia artificial", "tecnologia", "tecnologias", "internet das coisas", "automacao",
             "industria 4.0", "o que e erp", "o que e wms", "o que e tms", "o que e rfid",
             "me explica erp wms e tms", "pode me falar sobre logistica 4.0"],
"resposta": """### Tecnologias da Logística 4.0

| Tecnologia | O que é | Para que serve | Exemplo |
|---|---|---|---|
| ERP | Sistema integrado de gestão | Une compras, financeiro, fiscal, vendas e estoque em uma base só | Empresa emite nota fiscal e baixa o estoque no mesmo sistema |
| WMS | Sistema de gestão de armazém | Endereçamento, picking guiado, inventário e controle de lotes | Coletor indica o endereço do item e valida a leitura |
| TMS | Sistema de gestão de transporte | Roteirização, cotação de frete, rastreio e controle de entregas | Escolhe a transportadora mais barata e acompanha a viagem |
| RFID | Etiquetas de radiofrequência | Leitura de muitos itens ao mesmo tempo, sem contato visual | Inventário de uma loja em minutos |
| IoT | Sensores conectados | Temperatura, localização, umidade e telemetria | Sensor avisa se a carga refrigerada saiu da faixa ideal |
| IA | Algoritmos de análise e previsão | Previsão de demanda, rotas dinâmicas e detecção de fraude | Prevê o aumento de pedidos e antecipa o estoque |

**Como se conectam:** o ERP é o cérebro administrativo, o WMS cuida do armazém e o TMS cuida da estrada. RFID e IoT coletam dados do mundo real, e a IA transforma esses dados em decisão.""",
},
{
"id": "completo",
"titulo": "Logística completa",
"palavras": ["logistica completa", "explicacao completa", "tudo sobre logistica", "explique toda a logistica",
             "explica tudo", "resumo completo", "me explica toda a logistica",
             "pode me explicar logistica completa", "quero saber tudo sobre logistica",
             "me da um resumo de logistica"],
"resposta": "@COMPLETO",
},
{
"id": "terceirizacao_3pl_4pl",
"titulo": "Diferença entre 3PL e 4PL",
"palavras": ["diferenca entre 3pl e 4pl", "3pl e 4pl", "3pl x 4pl", "3pl ou 4pl", "3pl", "4pl",
             "diferenca entre 3pl", "o que e 3pl", "o que e 4pl",
             "qual a diferenca entre 3pl e 4pl", "pode me explicar 3pl e 4pl",
             "me explica a diferenca entre 3pl e 4pl"],
"resposta": """### Qual a diferença entre 3PL e 4PL?

| | 3PL (operador logístico) | 4PL (integrador da cadeia) |
|---|---|---|
| Quem é | Empresa que executa serviços logísticos para você | Empresa que gerencia e planeja toda a sua cadeia logística |
| O que faz | Armazenagem, transporte, separação e entrega | Coordena vários 3PL, define a estratégia e acompanha os resultados |
| Foco | Execução da operação | Planejamento, controle e tecnologia |
| Nível de terceirização | Você terceiriza a **operação** | Você terceiriza a **gestão** da cadeia |
| Exemplo | Operador que cuida do estoque e das entregas de um e-commerce | Consultoria com torre de controle que gerencia vários operadores |

**Resumo:** o **3PL executa** e o **4PL gerencia quem executa**. Se você quer focar no seu negócio principal, o 3PL resolve. Se a cadeia é complexa, com muitos parceiros, o 4PL ajuda a manter tudo conectado.""",
},
{
"id": "documentos",
"titulo": "Documentos",
"palavras": ["documento", "documentos", "como funcionam os documentos", "como funciona os documentos",
             "status do documento", "aprovado", "aprovacao", "pendente", "rejeitado", "reenviar",
             "validacao", "enviar documentos", "como envio meus documentos",
             "quais documentos eu preciso enviar", "pode me explicar os documentos",
             "me explica como funcionam os documentos"],
"resposta": {
    "geral": """### Como funcionam os documentos na FreeFlex

No cadastro, o prestador envia seus documentos e a equipe FreeFlex **valida tudo antes de ele poder assumir serviços**. Para funções que exigem habilitação, como motorista ou operador de empilhadeira, a **CNH também é conferida**. A empresa também envia os documentos solicitados e acompanha a validação do cadastro.

""" + _STATUS_DOCUMENTOS + """

**Documento rejeitado ou outra dúvida:** procure o suporte da FreeFlex para saber como regularizar.

**Quais documentos são obrigatórios?** O app mostra a lista dos documentos pedidos para cada perfil. Eu não tenho a lista exata e prefiro não inventar.""",

    "prestador": """### Como funcionam os documentos para você, prestador

No cadastro, você envia seus documentos e a equipe FreeFlex **valida tudo antes de você poder assumir serviços**. Você pode enviar os documentos **depois** de concluir o cadastro. Se a sua função exige habilitação, como **motorista** ou **operador de empilhadeira**, a **CNH também é conferida**.

""" + _STATUS_DOCUMENTOS + """ Enquanto os documentos obrigatórios não forem aprovados, você ainda não participa de demandas.

**Documento rejeitado?** Fique tranquilo(a): procure o suporte da FreeFlex que eles te orientam a regularizar.

**Quais documentos são obrigatórios?** O app mostra a lista dos documentos pedidos para o seu perfil. Eu não tenho a lista exata e prefiro não inventar.""",

    "empresa": """### Como funcionam os documentos para a sua empresa

A empresa envia os documentos solicitados no cadastro e acompanha a **validação** pela equipe FreeFlex.

""" + _STATUS_DOCUMENTOS + """

**E os prestadores que você contrata?** Eles também enviam documentos, que são **validados antes de poderem assumir serviços**. Para funções que exigem habilitação, como motorista ou operador de empilhadeira, a **CNH também é conferida**.

**Quais documentos são obrigatórios?** A plataforma mostra a lista dos documentos pedidos. Eu não tenho a lista exata e prefiro não inventar. Em caso de dúvida ou rejeição, o suporte da FreeFlex te orienta.""",
},
},
{
"id": "pagamentos",
"titulo": "Pagamentos",
"palavras": ["pagamento", "pagamentos", "como funcionam os pagamentos", "como funciona os pagamentos",
             "como funciona o pagamento", "pix", "chave pix", "pagar", "como recebo", "quando recebo",
             "receber o pagamento", "receber pagamento", "como pago", "cobranca",
             "como recebo meu pagamento", "quando vou receber", "me explica os pagamentos",
             "pode me falar sobre pagamentos"],
"resposta": {
    "geral": """### Como funcionam os pagamentos

Depois do serviço, a **empresa faz o PIX** para a **chave cadastrada pelo prestador** e informa o pagamento na plataforma. O **prestador confirma o recebimento**.

Cada etapa fica **registrada no histórico**, para os dois lados.""",

    "prestador": """### Como você recebe pelos seus serviços

1. Você realiza o serviço.
2. Depois do serviço, a **empresa faz o PIX** para a **chave que você cadastrou**.
3. A empresa **informa o pagamento** na plataforma.
4. Você **confirma o recebimento**.

Cada etapa fica **registrada no histórico**, para os dois lados. Por isso, confira se a sua chave PIX está certinha no cadastro 💚""",

    "empresa": """### Como funciona o pagamento para a sua empresa

1. O prestador realiza o serviço.
2. Depois do serviço, você faz o **PIX** para a **chave cadastrada pelo prestador**.
3. Você **informa o pagamento** na plataforma.
4. O prestador **confirma o recebimento**.

Cada etapa fica **registrada no histórico**, para os dois lados, então você tem tudo documentado.""",
},
},
{
"id": "cadastro",
"titulo": "Cadastro",
"palavras": ["cadastro", "cadastrar", "como fazer o cadastro", "como faco o cadastro", "me cadastrar",
             "como me cadastro", "criar conta", "criar uma conta", "abrir conta", "login", "senha",
             "como comecar", "comecar", "primeiros passos", "como faco para me cadastrar",
             "pode me explicar o cadastro", "me explica como fazer o cadastro",
             "quero me cadastrar", "como criar minha conta"],
"resposta": {
    "geral": """### Como fazer o cadastro

1. **Crie a conta** (de prestador ou de empresa).
2. Faça o **login** e complete o cadastro com seus dados.
3. **Envie os documentos** solicitados. Eles podem ser enviados depois de concluir o cadastro.
4. Aguarde a **análise da equipe FreeFlex**.
5. Com a aprovação, é só usar a plataforma!

**Senha:** não tenho detalhes sobre a recuperação de senha. Se precisar, o suporte da FreeFlex te ajuda.""",

    "prestador": """### Como fazer o seu cadastro de prestador

1. **Instale o app FreeFlex** no seu celular.
2. **Crie a sua conta** de prestador.
3. Faça o **login** e complete seus dados pessoais e profissionais.
4. **Envie os documentos** solicitados. Eles podem ser enviados depois de concluir o cadastro.
5. Aguarde a **análise da equipe FreeFlex**.
6. Com a aprovação, é só se candidatar às oportunidades!

**Senha:** não tenho detalhes sobre a recuperação de senha. Se precisar, o suporte da FreeFlex te ajuda.""",

    "empresa": """### Como fazer o cadastro da sua empresa

1. Acesse a FreeFlex pelo **navegador**. Não precisa instalar nada.
2. **Crie a conta** empresarial.
3. Faça o **login** e complete os dados da empresa.
4. **Envie os documentos** solicitados e acompanhe a validação do cadastro.
5. Com a aprovação, você já pode **publicar demandas** e encontrar prestadores!

**Senha:** não tenho detalhes sobre a recuperação de senha. Se precisar, o suporte da FreeFlex te ajuda.""",
},
},
{
"id": "horarios",
"titulo": "Horários",
"palavras": ["horario", "horarios", "como funcionam os horarios", "como funciona os horarios",
             "como funciona o horario", "turno", "turnos", "jornada", "carga horaria", "hora extra",
             "horas extras", "expediente", "me explica os horarios", "pode me falar sobre horarios",
             "como funciona o horario de trabalho"],
"resposta": {
    "geral": """### Como funcionam os horários

No dia do serviço, o prestador registra o **check-in** (chegada) e o **check-out** (saída) pelo app. A **empresa acompanha esses horários em tempo real** e tudo fica registrado no histórico.

Regras específicas, como tolerância de atraso, jornada ou horas extras, eu não tenho aqui. Para isso, confira os detalhes da demanda na plataforma ou fale com o suporte da FreeFlex.""",

    "prestador": """### Como funcionam os horários para você

Antes de se candidatar, veja os **detalhes da demanda** na plataforma. No dia do serviço, você registra o **check-in** (chegada) e o **check-out** (saída) pelo app, e a **empresa acompanha esses horários em tempo real**. Tudo fica registrado no seu histórico.

Regras específicas, como tolerância de atraso, jornada ou horas extras, eu não tenho aqui. Para isso, confira os detalhes da demanda ou fale com o suporte da FreeFlex.""",

    "empresa": """### Como funcionam os horários para a sua empresa

Você acompanha os horários de cada prestador **em tempo real**, pelos registros de **check-in** (chegada) e **check-out** (saída) que ele faz pelo app. Tudo fica registrado no histórico.

Regras específicas, como tolerância de atraso, jornada ou horas extras, eu não tenho aqui. Para isso, confira os detalhes da demanda ou fale com o suporte da FreeFlex.""",
},
},
{
"id": "verificacao",
"titulo": "Verificação dos prestadores",
"palavras": ["como os prestadores sao verificados", "como o prestador e verificado", "prestadores verificados",
             "prestador verificado", "verificado", "verificados", "verificacao", "verificar prestador",
             "prestador e confiavel", "prestadores sao confiaveis", "confiavel", "cnh", "habilitacao",
             "como voces verificam os prestadores", "os prestadores sao verificados",
             "me explica como os prestadores sao verificados"],
"resposta": {
    "geral": """### Como os prestadores são verificados

No cadastro, o prestador envia seus **documentos**, que são **validados antes de ele poder assumir serviços**. Para funções que exigem habilitação, como **motorista** ou **operador de empilhadeira**, a **CNH também é conferida**.""",

    "prestador": """### Como você é verificado na FreeFlex

No cadastro, você envia seus **documentos**, que são **validados antes de você poder assumir serviços**. Se a sua função exige habilitação, como **motorista** ou **operador de empilhadeira**, a **CNH também é conferida**.

Isso traz mais segurança e confiança para você e para as empresas 💚""",

    "empresa": """### Como os prestadores são verificados

No cadastro, o prestador envia seus **documentos**, que são **validados antes de ele poder assumir serviços**. Para funções que exigem habilitação, como **motorista** ou **operador de empilhadeira**, a **CNH também é conferida**.

Assim você contrata com mais tranquilidade 💚""",
},
},
{
"id": "checkin",
"titulo": "Check-in e check-out",
"palavras": ["check in", "check out", "checkin", "checkout", "como eu sei que o prestador chegou",
             "prestador chegou", "chegou no local", "chegada", "localizacao", "gps", "bater ponto",
             "fazer o ponto", "registrar ponto", "como faço o check in", "como fazer o check in",
             "como funciona o check in", "como saber se o prestador chegou"],
"resposta": {
    "geral": """### Como saber que o prestador chegou no local

O prestador registra **check-in** e **check-out** pelo app. A plataforma **confere a localização** com o endereço da demanda, e a empresa acompanha os horários **em tempo real**.""",

    "prestador": """### Como fazer o check-in e o check-out

Pelo app, você registra o **check-in** quando chegar ao local e o **check-out** quando terminar. A plataforma **confere a sua localização** com o endereço da demanda, e a empresa acompanha os horários **em tempo real**.

Lembre de fazer os dois registros: quando não há check-in, a plataforma entende que houve ausência 😊""",

    "empresa": """### Como saber que o prestador chegou no local

O prestador registra **check-in** e **check-out** pelo app. A plataforma **confere a localização** com o endereço da demanda, e você acompanha os horários **em tempo real**.""",
},
},
{
"id": "servicos",
"titulo": "Serviços que dá para contratar",
"palavras": ["quais servicos", "quais servicos posso contratar", "servicos posso contratar", "que servicos",
             "o que posso contratar", "o que da para contratar", "tipos de servico", "lista de servicos",
             "servicos disponiveis", "funcoes", "motorista", "ajudante de carga", "ajudantes de carga",
             "empilhadeira", "estoquista", "quais servicos voces oferecem",
             "o que voces oferecem", "que tipos de servico posso contratar"],
"resposta": {
    "geral": """### Quais serviços dá para contratar

A FreeFlex é focada em **logística e operação**: **motoristas**, **ajudantes de carga**, **operadores de empilhadeira**, **estoquistas** e outras funções que aparecem na lista de serviços da plataforma.""",

    "prestador": """### Em quais serviços você pode atuar

A FreeFlex é focada em **logística e operação**: **motoristas**, **ajudantes de carga**, **operadores de empilhadeira**, **estoquistas** e outras funções que aparecem na lista de serviços da plataforma.""",

    "empresa": """### Quais serviços você pode contratar

A FreeFlex é focada em **logística e operação**: **motoristas**, **ajudantes de carga**, **operadores de empilhadeira**, **estoquistas** e outras funções que aparecem na lista de serviços da plataforma.""",
},
},
{
"id": "ausencia",
"titulo": "Quando o prestador não aparece",
"palavras": ["e se o prestador nao aparecer", "prestador nao aparecer", "nao aparecer", "nao apareceu",
             "nao compareceu", "nao veio", "ausencia", "faltou", "no show", "e se eu faltar", "se eu faltar",
             "nao puder ir", "falta do prestador", "o que acontece se o prestador nao aparecer",
             "e se o prestador faltar", "o que faco se o prestador nao vier"],
"resposta": {
    "geral": """### E se o prestador não aparecer?

A **ausência é detectada automaticamente** quando não há check-in. O prestador pode **justificar a falta** e o caso fica **registrado no histórico dele**, o que pesa nas próximas contratações.""",

    "prestador": """### E se eu precisar faltar?

A **ausência é detectada automaticamente** quando não há check-in. Você pode **justificar a falta**, e o caso fica **registrado no seu histórico**, o que pesa nas próximas contratações.

Por isso, se algo acontecer e você não puder ir, justifique o quanto antes 💚""",

    "empresa": """### E se o prestador não aparecer?

A **ausência é detectada automaticamente** quando não há check-in. O prestador pode **justificar a falta** e o caso fica **registrado no histórico dele**, o que pesa nas próximas contratações.""",
},
},
{
"id": "instalar",
"titulo": "Preciso instalar alguma coisa?",
"palavras": ["preciso instalar", "instalar", "preciso baixar", "baixar", "download", "baixar o app",
             "instalar o app", "app", "aplicativo", "navegador", "celular", "play store", "app store",
             "preciso de aplicativo", "preciso instalar alguma coisa", "tenho que baixar algum app",
             "como baixo o app", "onde baixo o app"],
"resposta": {
    "geral": """### Preciso instalar alguma coisa?

- **Empresas** podem usar tudo direto pelo **navegador**.
- **Prestadores** usam o **app FreeFlex** no celular para receber demandas, fazer o ponto e acompanhar pagamentos.""",

    "prestador": """### Preciso instalar alguma coisa?

Sim! Prestadores usam o **app FreeFlex** no celular para **receber demandas**, **fazer o ponto** e **acompanhar pagamentos**. Se você está acessando pelo site, instale o app para aproveitar tudo isso 💚""",

    "empresa": """### Preciso instalar alguma coisa?

Não! Empresas podem usar **tudo direto pelo navegador**, sem instalar nada. Quem usa o app FreeFlex no celular são os prestadores, para receber demandas, fazer o ponto e acompanhar pagamentos.""",
},
},
{
"id": "area_perfil",
"titulo": "O que cada perfil pode fazer",
"palavras": ["o que posso fazer", "o que o prestador pode fazer", "o que a empresa pode fazer",
             "area do prestador", "area da empresa", "funcionalidades", "publicar demanda",
             "publicar demandas", "candidatar", "candidatura", "oportunidades", "encontrar prestadores",
             "o que da para fazer na freeflex", "quais funcionalidades tem",
             "o que eu posso fazer na plataforma"],
"resposta": {
    "geral": """### O que dá para fazer na FreeFlex

**Prestador**
- Criar a conta, completar o cadastro e enviar os documentos.
- Ver as oportunidades e os detalhes de cada demanda, e se candidatar.
- Acompanhar as demandas em que está envolvido e consultar seus recebimentos.

**Empresa**
- Criar a conta empresarial, completar o cadastro e enviar os documentos.
- Publicar demandas e encontrar prestadores.
- Gerenciar as demandas, acompanhar as contratações, ver informações financeiras e o dashboard.""",

    "prestador": """### O que você pode fazer como prestador

- Criar a conta e completar o cadastro com dados pessoais e profissionais.
- Enviar os documentos e acompanhar o status de aprovação.
- Ver as oportunidades e os detalhes de cada demanda.
- Se candidatar às oportunidades, respeitando os requisitos.
- Acompanhar as demandas em que você está envolvido.
- Consultar seus recebimentos.
- Acessar seu dashboard e gerenciar suas informações pessoais.

**Importante:** para participar de demandas, os **documentos obrigatórios precisam estar aprovados**.""",

    "empresa": """### O que a sua empresa pode fazer

- Criar a conta empresarial e completar o cadastro com os dados da empresa.
- Enviar os documentos solicitados e acompanhar a validação do cadastro.
- Publicar demandas.
- Encontrar prestadores.
- Gerenciar as demandas e acompanhar as contratações.
- Consultar informações financeiras e ver o dashboard.
- Gerenciar o plano contratado.""",
},
},
{
"id": "freeflex_planos",
"titulo": "Planos da FreeFlex",
"palavras": ["plano", "planos", "basic", "medium", "full", "premium", "assinatura", "assinar",
             "mensalidade", "quais sao os planos", "quais planos existem",
             "me explica os planos", "pode me falar dos planos", "quanto custa o plano"],
"resposta": """### Planos da FreeFlex

Existem quatro categorias de plano: **Basic**, **Medium**, **Full** e **Premium**. Há planos para **empresas** e planos para **prestadores**.

Cada plano pode ter funcionalidades, benefícios e limites de uso diferentes. O que está liberado ou bloqueado depende do plano contratado e da situação da assinatura.

**Valores e benefícios de cada plano:** não tenho esses detalhes. Consulte a área de planos no app ou na plataforma, ou fale com o suporte.""",
},
{
"id": "freeflex_suporte",
"titulo": "Suporte",
"palavras": ["suporte", "atendente", "falar com alguem", "falar com uma pessoa", "humano", "reclamacao",
             "problema", "erro no app", "como falo com o suporte", "preciso de ajuda do suporte",
             "quero falar com alguem", "como entro em contato com o suporte"],
"resposta": """### Suporte

Para problemas com a conta, documentos, pagamentos ou qualquer coisa que eu não consiga resolver, procure o **canal de suporte da FreeFlex** na plataforma. A equipe consegue analisar o seu caso.

Se quiser, descreva a dúvida aqui e eu tento orientar antes.""",
},
{
"id": "freeflex_geral",
"titulo": "O que é a FreeFlex",
"palavras": ["o que e a freeflex", "o que e freeflex", "o que e a free flex", "o que e free flex",
             "quem e a freeflex", "sobre a freeflex", "me fale da freeflex", "como a freeflex funciona",
             "como funciona a freeflex", "como funciona a free flex", "como funciona a plataforma",
             "como funciona o app", "freeflex", "free flex", "plataforma",
             "me explica o que e a freeflex", "pode me falar sobre a freeflex",
             "me conta sobre a freeflex", "o que faz a freeflex"],
"resposta": {
    "geral": _O_QUE_E_FREEFLEX + """

Quer saber mais sobre **cadastro**, **documentos**, **pagamentos** ou **horários**? É só perguntar!""",
    "prestador": _O_QUE_E_FREEFLEX + """

Quer saber mais sobre os **documentos**, os **pagamentos** ou o **check-in**? É só perguntar!""",
    "empresa": _O_QUE_E_FREEFLEX + """

Quer saber mais sobre os **prestadores verificados**, os **horários** ou os **pagamentos**? É só perguntar!""",
},
},
]

FALLBACK = """Poxa, essa eu ainda não sei responder 🥺 Mas não quero te deixar sem ajuda!

Eu sei explicar **logística e supply chain** e **como a FreeFlex funciona**, e também adoro um bate-papo.

Tente perguntar, por exemplo:
- "Quais são os 7 Certos da logística?"
- "Qual a diferença entre 3PL e 4PL?"
- "Como funcionam os documentos na FreeFlex?"

Se for algo da sua conta, o suporte da FreeFlex consegue te ajudar."""

ORDEM_COMPLETO = ["setecertos", "logistica_scm", "tipos", "estoques", "armazenagem",
                  "pedidos", "modais", "terceirizacao", "tecnologia"]