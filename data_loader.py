import pandas as pd
import numpy as np

def load_data(file_path='municipios.csv'):
    """
    Carrega os dados dos municípios, filtra para Minas Gerais,
    e calcula a matriz de distâncias euclidianas.

    Retorna:
        dist_matrix (np.array): Matriz de distâncias.
        coordenadas (np.array): Array com longitude e latitude.
        num_cidades (int): Número de cidades.
    """
    df_todos_municipios = pd.read_csv(file_path)
    
    # Filtrar municípios de Minas Gerais (código UF 31)
    df_mg = df_todos_municipios[df_todos_municipios['codigo_uf'] == 31].copy()
    
    # Extrair as coordenadas
    coordenadas = df_mg[['longitude', 'latitude']].values
    num_cidades = len(coordenadas)
    
    # Calcular a matriz de distâncias euclidianas
    dist_matrix = np.sqrt(((coordenadas[:, np.newaxis, :] - coordenadas[np.newaxis, :, :]) ** 2).sum(axis=2))
    
    return dist_matrix, coordenadas, num_cidades
