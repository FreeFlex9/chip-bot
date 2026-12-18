"""Base de conhecimento do Chip.
Cada tópico tem: id, titulo, palavras (sem acento, minúsculas) e resposta (Markdown simples).
Para ensinar algo novo ao bot, basta adicionar um tópico aqui."""
 
SAUDACAO = "Eu sou o Chip sou sua IA expecializada em te ajudar no que você precisar, como posso te ajudar?"

TOPICOS = [
{
"id": "saudacao",
"titulo": "Apresentação",
"palavras": ["ola", "oi", "bom dia", "boa tarde", "boa noite", "e ai", "Chip",
             "Chip", "quem e voce", "quem e vc", "como voce se chama", "seu nome"],
"resposta": SAUDACAO + "\n\nPosso falar sobre **logística e supply chain** e explicar como a **FreeFlex** funciona. Escolha um tema no menu ou escreva sua dúvida.",
},
{
"id": "menu",
"titulo": "O que eu sei",
"palavras": ["ajuda", "menu", "o que voce faz", "o que voce sabe", "o que voce pode", "topicos", "assuntos"],
"resposta": """### O que eu sei explicar
 
**Logística**
- Definição e os 7 Certos
- Logística x Supply Chain
- Os 4 tipos de logística
- Estoque, armazenagem e pedidos
- Modais de transporte
- Terceirização: 1PL, 2PL, 3PL e 4PL
- Tecnologias da Logística 4.0
 
**FreeFlex**
- Como a plataforma funciona
- Área do prestador e da empresa
- Cadastro e documentos
- Planos
 
Para uma explicação completa, escreva **"logística completa"**.""",
},
{
"id": "setecertos",
"titulo": "Definição e os 7 Certos",
"palavras": ["o que e logistica", "definicao", "7 certos", "sete certos", "7 r", "7 rs", "conceito de logistica", "significa logistica"],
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
"palavras": ["supply chain", "scm", "cadeia de suprimentos", "diferenca entre logistica", "logistica x", "logistica e supply"],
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
"palavras": ["tipos de logistica", "quatro tipos", "4 tipos", "inbound", "outbound", "reversa", "suprimentos", "logistica de producao", "logistica de distribuicao", "distribuicao"],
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
"palavras": ["estoque", "estoques", "inventario", "curva abc", "abc", "giro", "just in time", "jit", "ponto de pedido", "estoque de seguranca", "fifo", "fefo", "peps"],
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
"palavras": ["armazenagem", "armazem", "picking", "packing", "separacao", "expedicao", "cross docking", "crossdocking", "centro de distribuicao", "embalagem", "enderecamento", "recebimento"],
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
"palavras": ["processamento de pedidos", "processamento de pedido", "ciclo do pedido", "lead time", "otif", "pedido perfeito", "faturamento", "pedidos"],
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
"palavras": ["modal", "modais", "rodoviario", "ferroviario", "aquaviario", "aereo", "dutoviario", "transporte", "frete", "multimodal", "intermodal", "caminhao", "navio", "trem"],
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
"palavras": ["1pl", "2pl", "3pl", "4pl", "terceirizacao", "terceirizar", "operador logistico", "niveis de terceirizacao"],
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
"palavras": ["logistica 4.0", "logistica 4 0", "erp", "wms", "tms", "rfid", "iot", "ia", "inteligencia artificial", "tecnologia", "tecnologias", "internet das coisas", "automacao", "industria 4.0"],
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
"palavras": ["logistica completa", "explicacao completa", "tudo sobre logistica", "explique toda a logistica", "explica tudo", "resumo completo"],
"resposta": "@COMPLETO",
},
{
"id": "freeflex_geral",
"titulo": "Como a FreeFlex funciona",
"palavras": ["freeflex", "free flex", "aplicativo", "app", "plataforma", "como usar o app", "como funciona o app", "como funciona a freeflex"],
"resposta": """### Como a FreeFlex funciona
 
A **FreeFlex** conecta **empresas** e **prestadores de serviços**. As empresas publicam demandas e encontram profissionais. Os prestadores encontram oportunidades, se candidatam e acompanham seus serviços.
 
**Onde usar**
- **Aplicativo:** pensado principalmente para os prestadores.
- **Site / plataforma web:** acesso para empresas e prestadores.
 
**Passo a passo geral**
1. Criar a conta (de prestador ou de empresa).
2. Fazer o login e completar o cadastro com seus dados.
3. Enviar os documentos solicitados.
4. Acompanhar a análise dos documentos pela equipe FreeFlex.
5. Com a aprovação, usar as funcionalidades da plataforma.
 
Quer saber mais sobre a **área do prestador**, a **área da empresa**, os **documentos** ou os **planos**?""",
},
{
"id": "freeflex_prestador",
"titulo": "Área do prestador",
"palavras": ["prestador", "prestadores", "profissional", "candidatar", "candidatura", "oportunidade", "oportunidades", "recebimentos", "receber", "sou prestador"],
"resposta": """### Área do prestador
 
O prestador pode:
- Criar a conta e fazer login.
- Completar o cadastro com dados pessoais e profissionais.
- Enviar os documentos e acompanhar o status de aprovação.
- Ver as oportunidades e os detalhes de cada demanda.
- Se candidatar às oportunidades, respeitando os requisitos.
- Acompanhar as demandas em que está envolvido.
- Consultar seus recebimentos.
- Acessar seu dashboard e gerenciar suas informações pessoais.
 
**Importante:** para participar de demandas, os **documentos obrigatórios precisam estar aprovados**.""",
},
{
"id": "freeflex_empresa",
"titulo": "Área da empresa",
"palavras": ["empresa", "empresas", "publicar demanda", "publicar demandas", "contratar", "contratacao", "contratacoes", "sou empresa", "encontrar prestadores"],
"resposta": """### Área da empresa
 
A empresa pode:
- Criar uma conta empresarial e fazer login.
- Completar o cadastro com os dados da empresa.
- Enviar os documentos solicitados e acompanhar a validação do cadastro.
- Publicar demandas.
- Encontrar prestadores.
- Gerenciar as demandas e acompanhar as contratações.
- Consultar informações financeiras e ver o dashboard.
- Gerenciar o plano contratado.""",
},
{
"id": "freeflex_documentos",
"titulo": "Cadastro e documentos",
"palavras": ["documento", "documentos", "cadastro", "cadastrar", "criar conta", "conta", "login", "entrar", "senha", "aprovado", "aprovacao", "pendente", "rejeitado", "enviado", "status", "reenviar", "validacao"],
"resposta": """### Cadastro e documentos
 
**Cadastro:** crie a conta, faça o login e complete seus dados. Os documentos podem ser enviados **depois** de concluir o cadastro.
 
**Status dos documentos**
 
| Status | Significado |
|---|---|
| Enviado | Você enviou e a plataforma recebeu |
| Pendente | Ainda não está aprovado |
| Aprovado | Validado pela equipe FreeFlex |
| Rejeitado | Não foi aceito |
 
**Atenção:** enviar um documento **não** é o mesmo que tê-lo aprovado. Enquanto os documentos obrigatórios não forem aprovados, o prestador não participa de demandas.
 
**Documento rejeitado ou outra dúvida:** procure o suporte da FreeFlex para saber como regularizar.
 
**Quais documentos são obrigatórios?** O app mostra a lista dos documentos solicitados para o seu perfil. Não tenho a lista exata, e prefiro não inventar.
 
**Senha:** não tenho detalhes sobre a recuperação de senha. Se precisar, fale com o suporte.""",
},
{
"id": "freeflex_planos",
"titulo": "Planos da FreeFlex",
"palavras": ["plano", "planos", "basic", "medium", "full", "premium", "assinatura", "assinar", "mensalidade", "pagamento", "pagamentos"],
"resposta": """### Planos da FreeFlex
 
Existem quatro categorias de plano: **Basic**, **Medium**, **Full** e **Premium**. Há planos para **empresas** e planos para **prestadores**.
 
Cada plano pode ter funcionalidades, benefícios e limites de uso diferentes. O que está liberado ou bloqueado depende do plano contratado e da situação da assinatura.
 
**Valores e benefícios de cada plano:** não tenho esses detalhes. Consulte a área de planos no app ou na plataforma, ou fale com o suporte.""",
},
{
"id": "freeflex_suporte",
"titulo": "Suporte",
"palavras": ["suporte", "atendente", "falar com alguem", "falar com uma pessoa", "humano", "reclamacao", "problema", "erro no app"],
"resposta": """### Suporte
 
Para problemas com a conta, documentos, pagamentos ou qualquer coisa que eu não consiga resolver, procure o **canal de suporte da FreeFlex** na plataforma. A equipe consegue analisar o seu caso.
 
Se quiser, descreva a dúvida aqui e eu tento orientar antes.""",
},
]
 
FALLBACK = """Não encontrei isso na minha base. Eu sei explicar **logística e supply chain** e **como a FreeFlex funciona**.
 
Tente perguntar, por exemplo:
- "Quais são os 7 Certos da logística?"
- "Qual a diferença entre 3PL e 4PL?"
- "Como funcionam os documentos na FreeFlex?"
 
Se for algo da sua conta, procure o suporte da FreeFlex."""
 
ORDEM_COMPLETO = ["setecertos", "logistica_scm", "tipos", "estoques", "armazenagem",
                  "pedidos", "modais", "terceirizacao", "tecnologia"]
 