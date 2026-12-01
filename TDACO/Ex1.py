import random
# Distances entre les villes
D = [
    [0, 6, 5, 8],
    [6, 0, 4, 4],
    [5, 4, 0, 5],
    [8, 4, 5, 0]
]
villes = ["A", "B", "C", "D"]
def calculer_proba(ville, visite, pheromone, alpha, beta):
    choix = []
    poids = []
    for j in range(4):
        if j not in visite:
            p = pheromone[ville][j]**alpha * (1 / D[ville][j])**beta
            choix.append(j)
            poids.append(p)
    total = sum(poids)
    poids = [p / total for p in poids]
    return choix, poids
def choisir(choix, poids):
    return random.choices(choix, weights=poids)[0]
def construire_tour(depart, pheromone, alpha, beta):
    chemin = [depart]
    visite = [depart]
    while len(chemin) < 4:
        ville = chemin[-1]
        choix, poids = calculer_proba(ville, visite, pheromone, alpha, beta)
        prochaine = choisir(choix, poids)
        chemin.append(prochaine)
        visite.append(prochaine)
    return chemin
def distance_tour(chemin):
    total = 0
    for i in range(3):
        total += D[chemin[i]][chemin[i + 1]]
    total += D[chemin[-1]][chemin[0]]
    return total
def aco(alpha, beta, rho):
    pheromone = [[1.0] * 4 for i in range(4)]
    for iteration in range(2):
        chemins = []
        # 4 fourmis, chacune part d'une ville différente
        for depart in range(4):
            chemin = construire_tour(depart, pheromone, alpha, beta)
            chemins.append(chemin)
        # Calcul des depots
        depot = [[0.0] * 4 for i in range(4)]
        for chemin in chemins:
            L = distance_tour(chemin)
            for i in range(3):
                a = chemin[i]
                b = chemin[i + 1]
                depot[a][b] += 20 / L
                depot[b][a] += 20 / L
            a = chemin[-1]
            b = chemin[0]
            depot[a][b] += 20 / L
            depot[b][a] += 20 / L
        # Mise a jour des pheromones
        for i in range(4):
            for j in range(4):
                pheromone[i][j] = (
                    (1 - rho) * pheromone[i][j] + depot[i][j]
                )
        print("\nIteration", iteration + 1)
        for chemin in chemins:
            nom = [villes[i] for i in chemin]
            print(nom, "Distance =", distance_tour(chemin))
        print("Matrice pheromone :")
        for ligne in pheromone:
            print([round(x, 2) for x in ligne])
# Les 3 configurations
configurations = [
    [1, 1, 0.001],
    [1, 5, 0.01],
    [5, 1, 0.1]
]
for alpha, beta, rho in configurations:
    print("\n           **")
    print("Alpha =", alpha, "Beta =", beta, "Rho =", rho)
    aco(alpha, beta, rho)