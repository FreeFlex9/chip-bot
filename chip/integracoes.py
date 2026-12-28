"""Ligação do Chip com os dados reais da FreeFlex.

MODO_TESTE = True mostra serviços de EXEMPLO, só para você ver a conversa funcionando.
Antes de usar com pessoas de verdade, troque para False (ou conecte à API da FreeFlex).

Retorne None para o Chip explicar onde a pessoa pode conferir no app/site.
Retorne [] (lista vazia) apenas quando você SOUBER que a pessoa não tem serviços hoje.
"""

MODO_TESTE = False


def servicos_de_hoje(usuario_id: str, perfil: str):
    if not MODO_TESTE:
        return None  # TODO: trocar por consulta real na API/banco da FreeFlex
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
    return None