import random
def aco(valeurs,poids,C,m,iterations):
    n = len(valeurs)
    pheromone = [1.0] * n
    alpha = 1
    beta = 2
    evaporation = 0.5
    meilleure_solution = [0] * n
    meilleure_valeur = 0
    for t in range(iterations):
        solutions = []
        for k in range(m):
            solution = [0] * n
            poids_total = 0
            for i in range(n):
                if poids_total + poids[i] <= C:
                    eta = valeurs[i] / poids[i]
                    proba = pheromone[i]**alpha * eta**beta
                    if random.random() < proba / (proba + 1):
                        solution[i] = 1
                        poids_total += poids[i]
            valeur_total = 0
            for i in range(n):
                valeur_total += valeurs[i] * solution[i]
            solutions.append([solution, valeur_total])
            if valeur_total > meilleure_valeur:
                meilleure_valeur = valeur_total
                meilleure_solution = solution.copy()
        for i in range(n):
            pheromone[i] = pheromone[i] * (1 - evaporation)
        for solution, valeur in solutions:
            for i in range(n):
                if solution[i] == 1:
                    pheromone[i] += valeur / (meilleure_valeur + 1)
    return meilleure_solution, meilleure_valeur
# pp
valeurs = [10, 20, 30, 40]
poids = [2, 5, 10, 8]
C = 15
solution, valeur = aco(valeurs,poids,C,10,100)
print("Solution :",solution)
print("Valeur totale :",valeur)