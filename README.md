<p align="center">
  <img src="A_%20Romania_%20Rota%20de%20Menor%20Custo.png" alt="Mapa da Romênia — Rota de Menor Custo" width="100%">
</p>

# A* Romania — Busca pelo Melhor Caminho


### Implementação do algoritmo A\* aplicada ao problema clássico do mapa da Romênia.






**Aluno:** Thiago Luis Sabino Leão
**Instituição:** Fatec Araraquara
**Disciplina:** Engenharia de Software
**Ano:** 2026

---

## 🎯 Sobre o projeto


Este projeto implementa o algoritmo de busca **A* (A-Star)** para encontrar o caminho de menor custo entre cidades do mapa da Romênia, utilizando Arad como origem e Bucareste como destino.

Desenvolvido em Python como atividade prática da disciplina de **Engenharia de Software**, o trabalho foi organizado em seis fases progressivas, desde a exploração dos dados do mapa até a implementação completa do algoritmo.

**Aluno:** Thiago Luis Sabino Leão  
**Instituição:** Fatec Araraquara  
**Disciplina:** Engenharia de Software  
**Referência:** Russell & Norvig — Inteligência Artificial, capítulo 3.

## 🏆 Resultado principal

<blockquote>
  **Melhor caminho encontrado**

  Arad → Sibiu → Rimnicu Vilcea → Pitesti → Bucharest

  **418 km** — 4 estradas — 6 iterações
</blockquote>

O resultado corresponde ao caminho de menor custo apresentado no exemplo clássico do problema da Romênia.

### Visualização do percurso

```text
       Arad
         |
       Sibiu
         |
  Rimnicu Vilcea
         |
      Pitesti
         |
    Bucharest
```

## 🧠 Como funciona o algoritmo A*?

O algoritmo A* busca o caminho de menor custo combinando o custo já percorrido com uma estimativa do custo restante até o destino.

Sua função de avaliação é:

**f(n) = g(n) + h(n)**

| Elemento | Significado |
|---|---|
| **g(n)** | Custo real acumulado desde a origem |
| **h(n)** | Estimativa do custo restante até o destino |
| **f(n)** | Custo total estimado do caminho |

A cada iteração, o algoritmo seleciona da fronteira o nó com menor valor de **f(n)**, expandindo suas cidades vizinhas.

A heurística utilizada é admissível, pois não superestima o custo real restante até o destino. Isso permite encontrar uma solução ótima nas condições do problema.

## 📊 Comparação de caminhos

Durante a busca de Arad até Bucareste, duas alternativas ilustram a importância da avaliação dos custos:

| Caminho | Distância |
|---|---:|
| Arad → Sibiu → Fagaras → Bucharest | 450 km |
| Arad → Sibiu → Rimnicu Vilcea → Pitesti → Bucharest | **418 km** |

O segundo caminho apresenta o menor custo total.

## ⚙️ Como executar

### Pré-requisitos

- Python instalado.
- Git (opcional, para clonar o repositório).

### 1. Clonar o repositório

```bash
git clone https://github.com/thiagolyon-arch/astar-romenia.git
```

### 2. Entrar na pasta

```bash
cd astar-romenia
```

### 3. Executar o programa principal

No Windows:

```bash
py a_estrela.py
```

Em ambientes com o comando `python` configurado:

```bash
python a_estrela.py
```

## 📂 Estrutura do projeto

O desenvolvimento foi dividido em fases, permitindo acompanhar a evolução da implementação.

| Arquivo | Fase | Conteúdo |
|---|---|---|
| `README.md` | 0 | Documentação do projeto |
| `.gitignore` | 0 | Arquivos ignorados pelo Git |
| `mapa.py` | 1 | Dados do mapa e heurística |
| `fase1_explorar.py` | 1 | Exploração dos dados |
| `fase2_caminhos.py` | 2 | Custos dos caminhos e valores g, h e f |
| `fase3_fronteira.py` | 3 | Nós de busca e organização da fronteira |
| `fase4_expandir.py` | 4 | Expansão de nós e cidades exploradas |
| `fase5_busca.py` | 5 | Busca A* utilizando laço while |
| `a_estrela.py` | 6 | Implementação completa do algoritmo A* |

## 📐 Documentação e diagramas

Para complementar a compreensão da implementação, o projeto possui uma documentação visual com três diagramas:

- **Diagrama de atividades:** fluxo de execução do algoritmo A*.
- **Diagrama de sequência:** interação entre as funções e os módulos.
- **Diagrama de pacotes:** organização dos arquivos e suas dependências.

[Consultar documentação dos diagramas](documentacao/diagramas.md).

## 🔬 Testes e desafios implementados

Além da busca principal, o programa contempla:

- Rastreamento das iterações e expansão dos nós.
- Exibição dos elementos da fronteira por meio da função `resumo_fronteira()`.
- Opção `mostrar=False` para executar buscas sem exibir o rastreamento.
- Testes com diferentes cidades de origem.
- Comparação com uma heurística de valor zero (`h_zero`).

### Teste com heurística zero

Ao substituir a heurística por valores iguais a zero, o algoritmo continua encontrando o caminho de 418 km, mas realiza **14 iterações**, demonstrando a importância da informação heurística para orientar a busca.

## 📚 Referências

RUSSELL, Stuart; NORVIG, Peter. *Inteligência Artificial: uma abordagem moderna*. Capítulo 3 — Resolução de problemas por busca.

Atividade prática: Algoritmo A* — Mapa da Romênia. Disciplina de Engenharia de Software, Fatec Araraquara.

---

<p align="center">
  **Projeto acadêmico desenvolvido em Python**
  
  Fatec Araraquara · 2026
</p>
