"""Ligação do Chip com os dados reais da FreeFlex.

Hoje o Chip mostra dados de EXEMPLO para você ver funcionando. Quando quiser
conectar à API/banco real, é só trocar o corpo da função servicos_de_hoje.

Formato esperado:
    [
        {"titulo": "Ajudante de carga", "horario": "08:00 às 17:00", "local": "Av. Brasil, 100"},
        {"titulo": "Operador de empilhadeira", "horario": "13:00 às 21:00", "local": "Rua das Flores, 20"},
    ]

Retorne None para o Chip explicar onde a pessoa pode conferir no app/site.
Retorne [] (lista vazia) para "não tem serviços hoje".
"""


def servicos_de_hoje(usuario_id: str, perfil: str):
    # TODO: trocar por consulta real na API/banco da FreeFlex.
    # Enquanto não está conectado, devolve exemplos para você testar a conversa.
    if perfil == "prestador":
        return [
            {"titulo": "Ajudante de carga", "horario": "08:00 às 17:00", "local": "Av. Brasil, 100"},
            {"titulo": "Operador de empilhadeira", "horario": "13:00 às 21:00", "local": "Rua das Flores, 20"},
        ]
    if perfil == "empresa":
        return [
            {"titulo": "Motorista (entrega)", "horario": "09:00 às 18:00", "local": "CD Centro"},
            {"titulo": "Estoquista", "horario": "14:00 às 22:00", "local": "Filial Sul"},
        ]
    return []