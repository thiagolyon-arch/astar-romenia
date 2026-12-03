
# -*- coding: utf-8 -*-
# FASE 6 - PROGRAMA COMPLETO A*

from mapa import mapa_romenia, heuristica_bucareste


def busca_a_estrela(grafo, heuristica, inicio, objetivo):
    fronteira = [(heuristica[inicio], 0, inicio, [inicio])]
    melhores_custos = {inicio: 0}
    explorados = set()

    print("\n===== RASTREAMENTO DA BUSCA A* =====")

    while fronteira:
        fronteira.sort(key=lambda no: no[0])
        f, g, cidade, caminho = fronteira.pop(0)

        if g != melhores_custos[cidade]:
            continue

        print(f"\nExpandindo: {cidade}")
        print(f"g = {g}, h = {heuristica[cidade]}, f = {f}")

        if cidade == objetivo:
            return caminho, g

        explorados.add(cidade)

        for vizinho, custo in grafo[cidade]:
            novo_g = g + custo

            if novo_g < melhores_custos.get(vizinho, float('inf')):
                melhores_custos[vizinho] = novo_g
                novo_f = novo_g + heuristica[vizinho]
                novo_caminho = caminho + [vizinho]

                fronteira.append(
                    (novo_f, novo_g, vizinho, novo_caminho)
                )

    return None, float('inf')


def main():
    inicio = 'Arad'
    objetivo = 'Bucharest'

    caminho, custo = busca_a_estrela(
        mapa_romenia,
        heuristica_bucareste,
        inicio,
        objetivo
    )

    print("\n===== RESULTADO FINAL =====")

    if caminho:
        print("Caminho:", " -> ".join(caminho))
        print("Custo:", custo, "km")
        print("Passos:", len(caminho) - 1, "estradas")

        if custo == 418:
            print("VALIDAÇÃO: resultado correto!")
        else:
            print("VALIDAÇÃO: confira o resultado.")
    else:
        print("Não foi encontrado um caminho.")


if __name__ == '__main__':
    main()
