
# -*- coding: utf-8 -*-
# FASE 4 - EXPANDIR VIRA FUNCAO
# Projeto: Mapa da Romenia - Algoritmo A*

# 1. IMPORTACAO DOS DADOS
from mapa import mapa_romenia, heuristica_bucareste


# 2. FUNCAO PARA MOSTRAR A FRONTEIRA
def mostrar_fronteira(fronteira):
    """Exibe os nos da fronteira de forma resumida."""
    partes = []

    for f, g, cidade, caminho in fronteira:
        partes.append(f'{cidade}(f={f})')

    print('   fronteira:', ', '.join(partes))


# 3. FUNCAO PARA EXPANDIR UM NO
def expandir(no, explorados, fronteira):
    """Gera filhos sem repetir cidades exploradas ou pendentes."""

    f_atual, g_atual, cidade_atual, caminho = no

    filhos = []

    for vizinho, custo_estrada in mapa_romenia[cidade_atual]:

        # Evita cidades que ja foram exploradas.
        if vizinho in explorados:
            continue

        # Evita adicionar uma cidade que ja esta na fronteira.
        if vizinho in [item[2] for item in fronteira]:
            continue

        novo_g = g_atual + custo_estrada
        novo_f = novo_g + heuristica_bucareste[vizinho]

        # Cria um novo caminho sem alterar o anterior.
        novo_caminho = caminho + [vizinho]

        filhos.append(
            (novo_f, novo_g, vizinho, novo_caminho)
        )

    return filhos


# 4. PREPARACAO DA FRONTEIRA E DOS EXPLORADOS
inicio = 'Arad'

fronteira = [
    (heuristica_bucareste[inicio], 0, inicio, [inicio])
]

explorados = set()


# 5. EXECUCAO DE TRES RODADAS
print('===== FASE 4 - TRES RODADAS =====')

for rodada in range(1, 4):

    fronteira.sort(key=lambda no: no[0])

    no = fronteira.pop(0)
    cidade = no[2]

    explorados.add(cidade)

    print(
        f'Rodada {rodada}: expandindo {cidade} '
        f'(f={no[0]}, g={no[1]})'
    )

    fronteira += expandir(no, explorados, fronteira)

    mostrar_fronteira(fronteira)
    print('   explorados:', sorted(explorados))
    print()


# 6. DESAFIO - BUSCA DE ATE SEIS RODADAS
print('===== DESAFIO: ATE SEIS RODADAS =====')

fronteira_desafio = [
    (heuristica_bucareste[inicio], 0, inicio, [inicio])
]

explorados_desafio = set()

for rodada in range(1, 7):

    if not fronteira_desafio:
        print('Fronteira vazia. Busca encerrada.')
        break

    fronteira_desafio.sort(key=lambda no: no[0])

    no = fronteira_desafio.pop(0)
    cidade = no[2]

    # Condicao de parada: destino encontrado.
    if cidade == 'Bucharest':
        print(
            f'Rodada {rodada}: Bucharest encontrado!'
        )
        print('Custo total:', no[1], 'km')
        print('Caminho:', ' -> '.join(no[3]))
        break

    explorados_desafio.add(cidade)

    print(
        f'Rodada {rodada}: expandindo {cidade} '
        f'(f={no[0]}, g={no[1]})'
    )

    fronteira_desafio += expandir(
        no, explorados_desafio, fronteira_desafio
    )

    mostrar_fronteira(fronteira_desafio)

print('\n===== FIM DA FASE 4 =====')

# DESAFIO FINAL - BUSCA COMPLETA ATE BUCARESTE

print("\n===== BUSCA COMPLETA ATE BUCARESTE =====")

inicio = 'Arad'
destino = 'Bucharest'

fronteira = [(heuristica_bucareste[inicio], 0, inicio, [inicio])]
melhores_custos = {inicio: 0}
explorados = set()

while fronteira:
    fronteira.sort(key=lambda no: no[0])
    f, g, cidade, caminho = fronteira.pop(0)

    if g != melhores_custos[cidade]:
        continue

    if cidade == destino:
        print("\nBucareste encontrado!")
        print("Melhor caminho:", " -> ".join(caminho))
        print("Custo total:", g, "km")
        print("Cidades exploradas:", len(explorados))
        break

    explorados.add(cidade)
    print(f"Expandindo {cidade} (g={g}, f={f})")

    for vizinho, custo in mapa_romenia[cidade]:
        novo_g = g + custo

        if novo_g < melhores_custos.get(vizinho, float('inf')):
            melhores_custos[vizinho] = novo_g
            novo_f = novo_g + heuristica_bucareste[vizinho]
            novo_caminho = caminho + [vizinho]

            fronteira.append(
                (novo_f, novo_g, vizinho, novo_caminho)
            )
else:
    print("Bucareste nao foi encontrado.")