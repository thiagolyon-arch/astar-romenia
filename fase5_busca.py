
# -*- coding: utf-8 -*-
# FASE 5 - Busca A* com laço while

from mapa import mapa_romenia, heuristica_bucareste


def busca_a_estrela(inicio, objetivo):
    """Retorna o melhor caminho e seu custo."""

    fronteira = [(heuristica_bucareste[inicio], 0, inicio, [inicio])]
    explorados = set()

    while fronteira:
        # Escolhe o nó com menor valor de f
        fronteira.sort(key=lambda no: no[0])
        f_atual, g_atual, cidade_atual, caminho = fronteira.pop(0)

        # Verifica se chegou ao objetivo
        if cidade_atual == objetivo:
            return caminho, g_atual

        # Evita expandir cidades já exploradas
        if cidade_atual in explorados:
            continue

        explorados.add(cidade_atual)

        # Adiciona os vizinhos à fronteira
        for vizinho, custo_estrada in mapa_romenia[cidade_atual]:
            if vizinho not in explorados:
                novo_g = g_atual + custo_estrada
                novo_f = novo_g + heuristica_bucareste[vizinho]

                fronteira.append(
                    (novo_f, novo_g, vizinho, caminho + [vizinho])
                )

    return None, float('inf')


# Executa a busca de Arad até Bucareste
caminho, custo = busca_a_estrela('Arad', 'Bucharest')

print('Caminho:', ' -> '.join(caminho))
print('Custo :', custo, 'km')
print('Passos :', len(caminho) - 1, 'estradas')


# ==================================================
# DESAFIO 1 - BUSCA GULOSA (USA SOMENTE h)
# ==================================================

def busca_gulosa(inicio, objetivo):
    fronteira = [(heuristica_bucareste[inicio], inicio, [inicio])]
    explorados = set()

    while fronteira:
        fronteira.sort(key=lambda no: no[0])
        h_atual, cidade, caminho = fronteira.pop(0)

        if cidade == objetivo:
            return caminho

        if cidade in explorados:
            continue

        explorados.add(cidade)

        for vizinho, custo in mapa_romenia[cidade]:
            if vizinho not in explorados:
                fronteira.append((
                    heuristica_bucareste[vizinho],
                    vizinho,
                    caminho + [vizinho]
                ))

    return None


print('\n===== DESAFIO 1 - BUSCA GULOSA =====')

caminho_guloso = busca_gulosa('Arad', 'Bucharest')

custo_guloso = sum(
    custo
    for cidade_atual, proxima in zip(caminho_guloso, caminho_guloso[1:])
    for vizinho, custo in mapa_romenia[cidade_atual]
    if vizinho == proxima
)

print('Caminho:', ' -> '.join(caminho_guloso))
print('Custo:', custo_guloso, 'km')


# ==================================================
# DESAFIO 2 - TESTE DO OBJETIVO DENTRO DO FOR
# ==================================================

def busca_teste_interno(inicio, objetivo):
    fronteira = [(heuristica_bucareste[inicio], 0, inicio, [inicio])]
    explorados = set()

    while fronteira:
        fronteira.sort(key=lambda no: no[0])
        f, g, cidade, caminho = fronteira.pop(0)

        if cidade in explorados:
            continue

        explorados.add(cidade)

        for vizinho, custo in mapa_romenia[cidade]:
            novo_g = g + custo

            # Teste antecipado: retorna assim que gera o objetivo.
            if vizinho == objetivo:
                return caminho + [vizinho], novo_g

            if vizinho not in explorados:
                novo_f = novo_g + heuristica_bucareste[vizinho]
                fronteira.append((
                    novo_f, novo_g, vizinho, caminho + [vizinho]
                ))

    return None, float('inf')


print('\n===== DESAFIO 2 - TESTE DENTRO DO FOR =====')

caminho_interno, custo_interno = busca_teste_interno(
    'Arad', 'Bucharest'
)

print('Caminho:', ' -> '.join(caminho_interno))
print('Custo:', custo_interno, 'km')