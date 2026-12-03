
# Documentação dos Diagramas — Algoritmo A*

## 1. Introdução

Este documento apresenta os diagramas desenvolvidos para representar a estrutura e o funcionamento do projeto de implementação do algoritmo A* aplicado ao Mapa da Romênia.

Foram elaborados três diagramas:
- Diagrama de atividades: representa o fluxo de execução da busca A*.
- Diagrama de sequência: demonstra a interação entre as funções e os módulos.
- Diagrama de pacotes: apresenta a organização dos arquivos e suas dependências.

Os diagramas foram elaborados com Mermaid e podem ser visualizados diretamente pelo GitHub.

---

## 2. Diagrama de atividades — Busca A*

Representa as etapas executadas pelo algoritmo: inicialização, ordenação da fronteira, seleção do nó, verificação do objetivo, expansão dos vizinhos e atualização da fronteira.

```mermaid
flowchart TD
    A([Início]) --> B[Receber cidade inicial e objetivo]
    B --> C[Inicializar fronteira com nó inicial]
    C --> D[Inicializar conjunto de explorados]
    D --> E{Fronteira não vazia?}
    E -- Não --> F[Retornar nenhum caminho e infinito]
    F --> Z([Fim])
    E -- Sim --> G[Ordenar fronteira pelo menor f]
    G --> H[Retirar primeiro nó]
    H --> I[Incrementar iteração]
    I --> J{Cidade atual é o objetivo?}
    J -- Sim --> K[Retornar caminho e custo g]
    K --> Z
    J -- Não --> L{Cidade já foi explorada?}
    L -- Sim --> E
    L -- Não --> M[Adicionar cidade aos explorados]
    M --> N[Percorrer vizinhos]
    N --> O{Vizinho não explorado?}
    O -- Sim --> P[Calcular novo g e novo f]
    P --> Q[Adicionar vizinho à fronteira]
    O -- Não --> R{Há mais vizinhos?}
    Q --> R
    R -- Sim --> N
    R -- Não --> S{Mostrar rastro ativado?}
    S -- Sim --> T[Exibir resumo da fronteira]
    S -- Não --> E
    T --> E
```

### Interpretação

O algoritmo seleciona sempre o nó com menor valor de avaliação:

**f(n) = g(n) + h(n)**

- **g(n):** custo real acumulado desde a origem.
- **h(n):** estimativa da distância até o destino.
- **f(n):** custo estimado total do caminho.

A busca termina quando o objetivo é retirado da fronteira ou quando não existem mais nós para explorar.

---

## 3. Diagrama de sequência — Execução do programa

Representa a interação entre o usuário, a função principal, a busca A*, o módulo de dados e a função de resumo da fronteira.

```mermaid
sequenceDiagram
    actor Usuario
    participant Main as main()
    participant Busca as busca_a_estrela()
    participant Mapa as mapa.py
    participant Resumo as resumo_fronteira()

    Usuario->>Main: Executa a_estrela.py
    Main->>Mapa: Utiliza mapa e heurística
    Main->>Busca: Busca Arad até Bucharest
    loop Enquanto houver fronteira
        Busca->>Busca: Ordena e seleciona menor f
        Busca->>Busca: Verifica objetivo e explorados
        Busca->>Mapa: Consulta vizinhos e distâncias
        Busca->>Resumo: Solicita resumo da fronteira
        Resumo-->>Busca: Retorna cidades e valores f
    end
    Busca-->>Main: Retorna caminho e custo
    Main->>Main: Exibe resultado e executa desafios
    Main-->>Usuario: Apresenta os resultados
```

### Interpretação

A função `main()` inicia o programa e chama `busca_a_estrela()`. Durante a execução, a busca consulta os dados do módulo `mapa.py` e utiliza `resumo_fronteira()` para apresentar o estado da fronteira quando a exibição está ativada.

Ao final, o programa apresenta o caminho encontrado, o custo total e os resultados dos desafios implementados.

---

## 4. Diagrama de pacotes — Organização do projeto

Apresenta a relação de dependência entre o módulo de dados, os arquivos das fases e o programa final.

```mermaid
flowchart TB
    M["mapa.py<br/>Dados do problema<br/>mapa_romenia<br/>heuristica_bucareste"]

    subgraph F["Fases de desenvolvimento"]
        F1["fase1_explorar.py"]
        F2["fase2_caminhos.py"]
        F3["fase3_fronteira.py"]
        F4["fase4_expandir.py"]
        F5["fase5_busca.py"]
    end

    A["a_estrela.py<br/>Programa completo"]

    M --> F1
    M --> F2
    M --> F3
    M --> F4
    M --> F5
    M --> A
```

### Interpretação

O arquivo `mapa.py` centraliza os dados utilizados em todo o projeto: as conexões entre as cidades, os custos das estradas e a heurística até Bucareste.

Os arquivos das fases demonstram a evolução gradual da implementação. O arquivo `a_estrela.py` reúne a implementação completa do algoritmo e os desafios finais.

---

## 5. Considerações finais

Os diagramas complementam a implementação em Python, facilitando a compreensão da lógica do algoritmo, da interação entre as funções e da organização dos módulos.

A documentação contribui para a manutenção do projeto, sua apresentação acadêmica e a compreensão das etapas de desenvolvimento do algoritmo A*.
