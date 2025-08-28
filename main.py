import os
import datetime
from data_loader import load_data
from genetic_algorithm import executar_ag
from plotting import plot_k_vs_j, plot_clusters

def main():
    """
    Ponto de entrada principal para executar o algoritmo genético
    para o problema das p-medianas.
    """
    # Criar diretório para salvar os resultados
    if not os.path.exists('paramsRef'):
        os.makedirs('paramsRef')
    
    timestamp = datetime.datetime.now().strftime("%Y%m%d-%H%M%S")
    results_dir = os.path.join('paramsRef', timestamp)
    os.makedirs(results_dir)

    # Carregar dados
    dist_matrix, coordenadas, num_cidades = load_data('municipios.csv')

    # Definir e salvar os parâmetros
    params = {
        "POP_SIZE": 100,
        "CXPB": 0.8,
        "MUTPB": 0.4,
        "NGEN": 200,
        "tournsize": 5
    }
    with open(os.path.join(results_dir, 'parametros.txt'), 'w') as f:
        f.write("Parâmetros do Algoritmo Genetico\n")
        f.write("---------------------------------\n")
        for key, value in params.items():
            f.write(f"{key}: {value}\n")

    # Dicionários para armazenar os resultados
    resultados = {}
    melhores_solucoes = {}

    # Executar para k no intervalo de 2 a 10
    for k_teste in range(2, 11):
        individuo, j = executar_ag(k_teste, dist_matrix, num_cidades, params)
        resultados[k_teste] = j
        melhores_solucoes[k_teste] = individuo
        print(f"Plotando clusters para k={k_teste}")
        plot_clusters(k_teste, individuo, coordenadas, dist_matrix, num_cidades, results_dir)

    # Plotar os resultados
    plot_k_vs_j(resultados, results_dir)

    # Salvar os resultados em um arquivo de texto
    with open(os.path.join(results_dir, 'resultados.txt'), 'w') as f:
        f.write(" k | Valor da Função Objetivo (J)\n")
        f.write("---|------------------------------\n")
        for k, j in sorted(resultados.items()):
            f.write(f" {k:<2}| {j}\n")

    # Imprimir a tabela de resultados finais
    print("\n--- Resultados Finais ---")
    print(" k | Valor da Função Objetivo (J)")
    print("---|------------------------------")
    for k, j in sorted(resultados.items()):
        print(f" {k:<2}| {j}")

if __name__ == "__main__":
    main()