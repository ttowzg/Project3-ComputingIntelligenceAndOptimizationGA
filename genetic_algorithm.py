import random
import numpy as np
from deap import base, creator, tools, algorithms

creator.create("FitnessMin", base.Fitness, weights=(-1.0,))
creator.create("Individual", list, fitness=creator.FitnessMin)

def criar_individuo(num_cidades, k):
    return random.sample(range(num_cidades), k)

def evalPmediana(individual, dist_matrix, num_cidades):
    centroides = individual
    total_distancia = 0
    for i in range(num_cidades):
        distancia_minima = float('inf')
        for c in centroides:
            dist = dist_matrix[i][c]
            if dist < distancia_minima:
                distancia_minima = dist
        total_distancia += distancia_minima
    return (total_distancia,)

def mutSwapIndex(individual, num_cidades, k):
    idx_remover = random.choice(individual)
    possiveis_novos_indices = set(range(num_cidades)) - set(individual)
    idx_adicionar = random.choice(list(possiveis_novos_indices))
    individual.remove(idx_remover)
    individual.append(idx_adicionar)
    return individual,

def executar_ag(k, dist_matrix, num_cidades, params):
    toolbox = base.Toolbox()
    toolbox.register("individual", tools.initIterate, creator.Individual, lambda: criar_individuo(num_cidades, k))
    toolbox.register("population", tools.initRepeat, list, toolbox.individual)
    toolbox.register("evaluate", evalPmediana, dist_matrix=dist_matrix, num_cidades=num_cidades)
    toolbox.register("mate", tools.cxTwoPoint)
    toolbox.register("mutate", mutSwapIndex, num_cidades=num_cidades, k=k)
    toolbox.register("select", tools.selTournament, tournsize=int(params["tournsize"]))

    # PARAMETROSSSSSSS

    POP_SIZE = int(params["POP_SIZE"])
    CXPB = float(params["CXPB"])
    MUTPB = float(params["MUTPB"])
    NGEN = int(params["NGEN"])

    print(f"\n--- Executando para k = {k} ---")

    pop = toolbox.population(n=POP_SIZE)
    hof = tools.HallOfFame(1)
    stats = tools.Statistics(lambda ind: ind.fitness.values)
    stats.register("avg", np.mean)
    stats.register("min", np.min)

    algorithms.eaSimple(pop, toolbox, cxpb=CXPB, mutpb=MUTPB, ngen=NGEN, 
                        stats=stats, halloffame=hof, verbose=True)

    melhor_individuo = hof[0]
    valor_J = melhor_individuo.fitness.values[0]

    print(f"Melhor solução para k={k}: Centroides nos índices {melhor_individuo}")
    print(f"Valor da Função Objetivo (J): {valor_J}")

    return melhor_individuo, valor_J