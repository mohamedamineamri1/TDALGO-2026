import random
# Distances entre les villes A, B, C et D
D = [
    [0, 6, 5, 8],
    [6, 0, 4, 4],
    [5, 4, 0, 5],
    [8, 4, 5, 0]
]
n = 4
Q = 20
alpha = 1
beta = 2
rho = 0.1
tau0 = 1
nb_fourmis = 4
nb_iterations = 10
# Initialisation des pheromones
tau = [[tau0 for j in range(n)] for i in range(n)]
# Construire un tour
def construire_tour(depart):
    tour = [depart]
    non_visitees = list(range(n))
    non_visitees.remove(depart)
    while non_visitees:
        i = tour[-1]
        probabilites = []
        for j in non_visitees:
            p = tau[i][j] ** alpha * (1 / D[i][j]) ** beta
            probabilites.append(p)
        total = sum(probabilites)
        probabilites = [p / total for p in probabilites]
        j = random.choices(non_visitees, weights=probabilites)[0]
        tour.append(j)
        non_visitees.remove(j)
    return tour
# Calculer la longueur du tour
def longueur(tour):
    L = 0
    for i in range(n):
        L += D[tour[i]][tour[(i + 1) % n]]
    return L
# Algorithme ACO
meilleur_tour = None
meilleure_longueur = float("inf")
for iteration in range(nb_iterations):
    tours = []
    for k in range(nb_fourmis):
        tour = construire_tour(k % n)
        L = longueur(tour)
        tours.append((tour, L))
        if L < meilleure_longueur:
            meilleure_longueur = L
            meilleur_tour = tour[:]
    # Evaporation
    for i in range(n):
        for j in range(n):
            tau[i][j] *= (1 - rho)
    # Depot de pheromones
    for tour, L in tours:
        depot = Q / L
        for i in range(n):
            j = tour[(i + 1) % n]
            a = tour[i]
            tau[a][j] += depot
            tau[j][a] += depot
    print("Iteration", iteration + 1,
          "| Meilleure longueur:", meilleure_longueur)
# pp
villes = ["A", "B", "C", "D"]
tour_final = [villes[i] for i in meilleur_tour]
print("\nMeilleur tour:", tour_final + [tour_final[0]])
print("Longueur:", meilleure_longueur)