import random
# Donnees du probleme
valeurs = [10, 20, 30, 40]
poids = [2, 5, 10, 8]
C = 15
# Parametres ACO
num_ants = 20
num_iterations = 100
taux_evaporation = 0.5
alpha = 1
beta = 2
Q = 1
# Fonction pour calculer la valeur d'une solution
def calculer_valeur(solution):
    valeur = 0
    for i in range(len(solution)):
        valeur += solution[i] * valeurs[i]
    return valeur
# Fonction pour calculer le poids d'une solution
def calculer_poids(solution):
    poids_total = 0
    for i in range(len(solution)):
        poids_total += solution[i] * poids[i]
    return poids_total
# Construire une solution par une fourmi
def tour_fourmi(pheromone):
    n = len(valeurs)
    solution = [0] * n
    poids_total = 0
    objets = list(range(n))
    while objets:
        admissibles = []
        for i in objets:
            if poids_total + poids[i] <= C:
                admissibles.append(i)
        if not admissibles:
            break
        probabilites = []
        for i in admissibles:
            eta = valeurs[i] / poids[i]
            p = pheromone[i]**alpha * eta**beta
            probabilites.append(p)
        total = sum(probabilites)
        probabilites = [p / total for p in probabilites]
        objet = random.choices(admissibles, weights=probabilites)[0]
        solution[objet] = 1
        poids_total += poids[objet]
        objets.remove(objet)
    return solution
def mettre_a_jour_pheromone(pheromone, solutions):
    for i in range(len(pheromone)):
        pheromone[i] *= (1 - taux_evaporation)
    for solution in solutions:
        valeur = calculer_valeur(solution)
        for i in range(len(solution)):
            if solution[i] == 1:
                pheromone[i] += Q * valeur / 100
# Algorithme ACO
def aco():
    n = len(valeurs)
    pheromone = [1.0] * n
    meilleure_solution = [0] * n
    meilleure_valeur = 0
    for iteration in range(num_iterations):
        solutions = []
        for k in range(num_ants):
            solution = tour_fourmi(pheromone)
            solutions.append(solution)
            valeur = calculer_valeur(solution)
            if valeur > meilleure_valeur:
                meilleure_valeur = valeur
                meilleure_solution = solution.copy()
        mettre_a_jour_pheromone(pheromone, solutions)
    return meilleure_solution, meilleure_valeur
#pp
solution, valeur = aco()
print("Meilleure solution :", solution)
print("Poids total :", calculer_poids(solution))
print("Valeur totale :", valeur)