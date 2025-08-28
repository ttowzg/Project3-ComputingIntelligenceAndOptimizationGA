# Relatório do Projeto: Problema das p-Medianas com Algoritmo Genético

## 1. O Problema

O problema das p-medianas é um problema clássico de localização de instalações em pesquisa operacional. O objetivo é localizar `p` instalações (medianas) em uma rede de tal forma que a soma das distâncias de cada nó de demanda à sua instalação mais próxima seja minimizada. Este problema tem uma vasta gama de aplicações, como a localização de armazéns, hospitais, escolas, ou qualquer outro tipo de serviço centralizado para atender a uma população distribuída.

Neste projeto, o problema foi modelado para determinar a localização ótima de `p` centrais de distribuição (as medianas) para atender a um conjunto de cidades (os nós de demanda), utilizando as suas coordenadas geográficas para calcular as distâncias.

## 2. Metodologia

Para resolver o problema das p-medianas, foi implementado um Algoritmo Genético (AG). A seguir, detalha-se a configuração e as estratégias evolutivas utilizadas.

### 2.1. Representação do Indivíduo

Cada indivíduo na população do AG representa uma solução candidata, ou seja, um conjunto de `p` cidades escolhidas para serem as medianas. O indivíduo é representado como uma lista de inteiros, onde cada inteiro é o índice de uma cidade que foi designada como uma mediana.

### 2.2. Função de Avaliação (Fitness)

A aptidão de um indivíduo é avaliada pela função objetivo, que se deseja minimizar. A função `evalPmediana` calcula a soma total das distâncias de cada cidade ao seu centroide (mediana) mais próximo. Quanto menor o valor da função objetivo (denotado como `J`), mais apto é o indivíduo.

### 2.3. Estratégias Evolutivas

As seguintes estratégias e parâmetros foram utilizados no algoritmo genético:

- **Seleção:** Foi utilizado o método de **seleção por torneio** (`tools.selTournament`) com `tournsize=5`. Neste método, cinco indivíduos são selecionados aleatoriamente da população, e o melhor entre eles é escolhido para ser um dos pais.
- **Crossover (Recombinação):** Foi aplicado o operador de **crossover de dois pontos** (`tools.cxTwoPoint`) com uma probabilidade de `CXPB = 0.8`. Este operador troca um segmento do material genético entre dois pais para gerar dois novos descendentes.
- **Mutação:** Foi implementado um operador de mutação customizado (`mutSwapIndex`) com uma probabilidade de `MUTPB = 0.2`. Este operador seleciona aleatoriamente uma das medianas existentes no indivíduo e a substitui por uma nova cidade que ainda não é uma mediana.

Os parâmetros gerais do AG foram:
- **Tamanho da População (`POP_SIZE`):** 100 indivíduos.
- **Número de Gerações (`NGEN`):** 200 gerações.

## 3. Resultados

O algoritmo foi executado para diferentes valores de `k` (o número de medianas), variando de 2 a 10.

### 3.1. Gráfico de Clusterização (k=10)

O gráfico abaixo ilustra a solução encontrada para `k=10`. As estrelas vermelhas representam as 10 cidades escolhidas como medianas, e os pontos coloridos representam as demais cidades, agrupadas pela cor de acordo com a mediana que as atende.

![Clusterização para k=10](paramsRef/20250828-131619/clusters_k_10.png)

### 3.2. Gráfico Comparativo (k vs. J)

O gráfico a seguir compara o valor da função objetivo (`J`) para cada valor de `k` testado.

![k vs. J](paramsRef/20250828-131619/k_vs_j.png)

## 4. Conclusões

A análise do gráfico "k vs. J" permite tirar algumas conclusões importantes. Como esperado, o valor da função objetivo `J` (soma total das distâncias) diminui à medida que o número de medianas `k` aumenta. Isso ocorre porque, com mais centrais de distribuição, as cidades tendem a ser atendidas por instalações mais próximas, reduzindo as distâncias totais.

A "curva de cotovelo" observada no gráfico é um indicativo útil para a tomada de decisão. A partir de um certo ponto, o ganho obtido ao adicionar uma nova mediana (a redução em `J`) torna-se cada vez menor. A escolha do `k` ideal dependeria de uma análise de custo-benefício: o custo de abrir uma nova instalação versus a economia obtida na logística de distribuição.

O Algoritmo Genético demonstrou ser uma metodologia eficaz para encontrar soluções de boa qualidade para o problema das p-medianas em um tempo computacional razoável.