import matplotlib.pyplot as plt
import numpy as np
import os

def plot_k_vs_j(resultados, results_dir):
    """Gera o gráfico comparativo de k vs. J."""
    k_valores = list(resultados.keys())
    j_valores = list(resultados.values())

    plt.figure(figsize=(10, 6))
    plt.plot(k_valores, j_valores, marker='o', linestyle='-')
    plt.title('Comparativo: Número de Clusters (k) vs. Valor da Função Objetivo (J)')
    plt.xlabel('Número de Clusters (k)')
    plt.ylabel('Soma Total das Distâncias (J)')
    plt.xticks(k_valores)
    plt.grid(True)
    plt.savefig(os.path.join(results_dir, 'k_vs_j.png'))
    plt.close()

def plot_clusters(k, melhor_solucao, coordenadas, dist_matrix, num_cidades, results_dir):
    """Gera o gráfico de clusterização para um valor de k."""
    centroides_coords = coordenadas[melhor_solucao]

    # Atribuir cada cidade ao seu centroide mais próximo
    cores_cidades = np.zeros(num_cidades)
    for i in range(num_cidades):
        dist_para_centroides = dist_matrix[i, melhor_solucao]
        id_centroide_prox = np.argmin(dist_para_centroides)
        cores_cidades[i] = id_centroide_prox

    plt.figure(figsize=(12, 10))
    # Plotar as cidades normais
    plt.scatter(coordenadas[:, 0], coordenadas[:, 1], c=cores_cidades, cmap='tab10', s=20, alpha=0.7)
    # Plotar os centroides com destaque
    plt.scatter(centroides_coords[:, 0], centroides_coords[:, 1], c='red', s=150, marker='*', edgecolors='black', label='Centroides')

    plt.title(f'Visualização dos Clusters para k={k}')
    plt.xlabel('Coordenada X')
    plt.ylabel('Coordenada Y')
    plt.legend()
    plt.grid(True)
    plt.savefig(os.path.join(results_dir, f'clusters_k_{k}.png'))
    plt.close()