

# **Modelo de Otimização (Problema das p-medianas)**

#### **1. Conjuntos e Índices**

* Seja $I = \{1, 2, ..., 853\}$ o conjunto de todas as cidades (municípios).
* Usaremos os índices $i$ e $j$ para nos referirmos às cidades neste conjunto.

#### **2. Parâmetros**

* $k$: O número de clusters (unidades de tratamento) a serem estabelecidas (parâmetro de entrada).
* $d_{ij}$: A distância euclidiana pré-calculada entre a cidade $i$ e a cidade $j$.

#### **3. Variáveis de Decisão**

Para formular o problema, precisamos de duas séries de variáveis para decidir:
a. Onde localizar as unidades de tratamento.
b. Como alocar cada cidade a uma unidade de tratamento.

* $y_j$: Uma variável binária que indica se uma unidade de tratamento será localizada na cidade $j$.
    $$
    y_j = \begin{cases} 1, & \text{se a cidade } j \text{ for escolhida como centroide} \\ 0, & \text{caso contrário} \end{cases} \quad \forall j \in I
    $$

* $x_{ij}$: Uma variável binária que indica se a cidade $i$ é atendida (alocada) pela unidade de tratamento localizada na cidade $j$.
    $$
    x_{ij} = \begin{cases} 1, & \text{se a cidade } i \text{ for alocada ao centroide } j \\ 0, & \text{caso contrário} \end{cases} \quad \forall i, j \in I
    $$

#### **4. Função Objetivo**

O objetivo é minimizar a soma total das distâncias de cada cidade ao seu centroide designado. Isso corresponde exatamente à função $J$ fornecida no enunciado.

$$\text{Minimizar} \quad Z = \sum_{i \in I} \sum_{j \in I} d_{ij} x_{ij}$$

Esta função soma a distância $d_{ij}$ apenas se a cidade $i$ for alocada ao centroide $j$ (ou seja, quando $x_{ij}=1$).

#### **5. Restrições**

O modelo está sujeito às seguintes restrições:

1.  **Restrição de Alocação:** Cada cidade $i$ deve ser alocada a exatamente um centroide $j$.
    $$
    \sum_{j \in I} x_{ij} = 1 \quad \forall i \in I
    $$

2.  **Restrição de Número de Centroides:** Exatamente $k$ cidades devem ser selecionadas para se tornarem centroides.
    $$
    \sum_{j \in I} y_j = k
    $$

3.  **Restrição de Ligação:** Uma cidade $i$ só pode ser alocada a uma cidade $j$ se a cidade $j$ for, de fato, um centroide. Esta é a restrição crucial que conecta as variáveis $x_{ij}$ e $y_j$.
    $$
    x_{ij} \le y_j \quad \forall i, j \in I
    $$
    *Isso garante que, se $y_j=0$ (a cidade $j$ não é um centroide), então nenhum $x_{ij}$ pode ser 1 para esse $j$. Se $y_j=1$ (a cidade $j$ é um centroide), então as cidades $i$ estão livres para serem alocadas a ela.*

4.  **Restrição de Natureza das Variáveis:** As variáveis de decisão devem ser binárias.
    $$
    x_{ij} \in \{0, 1\} \quad \forall i, j \in I
    $$
    $$
    y_j \in \{0, 1\} \quad \forall j \in I
    $$

---

Este modelo matemático formula de maneira precisa o problema de clusterização, garantindo que as $k$ localizações ótimas para as unidades de tratamento sejam escolhidas dentre as 853 cidades, e que a alocação de cada cidade ao seu centroide mais próximo minimize a distância total do sistema.