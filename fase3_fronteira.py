
# -*- coding: utf-8 -*-
# FASE 3 - O NO DE BUSCA E A FRONTEIRA
# Projeto: Mapa da Romenia - Algoritmo A*

# ==================================================
# 1. IMPORTACAO DOS DADOS
# ==================================================
from mapa import mapa_romenia, heuristica_bucareste


# ==================================================
# 2. CRIACAO DO NO INICIAL E DA FRONTEIRA
# ==================================================
# Cada no possui quatro posicoes:
# (f, g, cidade, caminho)
# f = custo total estimado
# g = custo percorrido
# cidade = cidade atual
# caminho = trajeto realizado

inicio = 'Arad'
g = 0
h = heuristica_bucareste[inicio]

no_inicial = (g + h, g, inicio, [inicio])
fronteira = [no_inicial]

print('===== FASE 3 - FRONTEIRA =====')
print('Fronteira no começo:', fronteira)


# ==================================================
# 3. RETIRAR O PRIMEIRO NO DA FRONTEIRA
# ==================================================
# pop(0) remove o primeiro elemento da lista.
no = fronteira.pop(0)

f_atual, g_atual, cidade_atual, caminho = no

print('\nNo retirado:', no)
print('f =', f_atual, '| g =', g_atual,
      '| cidade =', cidade_atual,
      '| caminho =', caminho)

print('Fronteira agora:', fronteira)


# ==================================================
# 4. GERAR OS FILHOS (VIZINHOS)
# ==================================================
# Cada vizinho gera um novo no de busca.
for vizinho, custo_estrada in mapa_romenia[cidade_atual]:

    novo_g = g_atual + custo_estrada
    novo_h = heuristica_bucareste[vizinho]
    novo_f = novo_g + novo_h

    # Cria uma nova lista sem alterar o caminho do pai.
    novo_caminho = caminho + [vizinho]

    fronteira.append(
        (novo_f, novo_g, vizinho, novo_caminho)
    )

print('\nFronteira depois de expandir Arad:')
for item in fronteira:
    print(item)


# ==================================================
# 5. ORDENAR A FRONTEIRA PELO VALOR DE F
# ==================================================
# A posicao zero da tupla contem o valor f.
fronteira.sort(key=lambda no: no[0])

print('\nFronteira ordenada pelo f:')
for item in fronteira:
    print(item)


# ==================================================
# 6. IDENTIFICAR O PROXIMO NO
# ==================================================
# O primeiro elemento possui o menor valor f.
proximo = fronteira.pop(0)

print('\nProximo no a expandir:',
      proximo[2], 'com f =', proximo[0])


# ==================================================
# DESAFIO 1 - EXPANDIR SIBIU MANUALMENTE
# ==================================================
# Reproduz a fronteira apos expandir Arad e Sibiu.

print('\n===== DESAFIO 1: EXPANSAO DE SIBIU =====')

fronteira_desafio = fronteira.copy()

cidade_desafio = proximo[2]
g_desafio = proximo[1]
caminho_desafio = proximo[3]

for vizinho, custo_estrada in mapa_romenia[cidade_desafio]:

    novo_g = g_desafio + custo_estrada
    novo_h = heuristica_bucareste[vizinho]
    novo_f = novo_g + novo_h
    novo_caminho = caminho_desafio + [vizinho]

    fronteira_desafio.append(
        (novo_f, novo_g, vizinho, novo_caminho)
    )

fronteira_desafio.sort(key=lambda no: no[0])

print('Fronteira depois de expandir Sibiu:')
for item in fronteira_desafio:
    print(item)

print('\nPor que Arad apareceu novamente?')
print('Porque Sibiu possui uma estrada de volta para Arad.')
print('A verificacao de nos repetidos sera tratada na Fase 4.')


# ==================================================
# DESAFIO 2 - ORDENAR PELO CUSTO G
# ==================================================
# O criterio g considera somente o custo percorrido.
# Essa ordenacao representa a busca de custo uniforme.

print('\n===== DESAFIO 2: ORDENACAO POR G =====')

fronteira_por_g = []

for vizinho, custo_estrada in mapa_romenia['Arad']:

    novo_g = custo_estrada
    novo_h = heuristica_bucareste[vizinho]
    novo_f = novo_g + novo_h

    fronteira_por_g.append(
        (novo_f, novo_g, vizinho, ['Arad', vizinho])
    )

fronteira_por_g.sort(key=lambda no: no[1])

print('Fronteira ordenada pelo custo g:')
for item in fronteira_por_g:
    print(item)

primeiro_g = fronteira_por_g.pop(0)

print('\nPrimeiro no selecionado por g:',
      primeiro_g[2], 'com g =', primeiro_g[1])

print('\n===== FIM DA FASE 3 =====')