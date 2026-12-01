# Donnees
credits = [8, 5, 2, 7, 4]
heures = [24, 20, 30, 40, 12]
C = 50
alpha = 2
beta = 2
tau0 = 2
# Nombre de solutions
n = len(credits)
print("Nombre de solutions :", 2**n)
# Calcul des distances depuis le module 1
distances = []
for j in range(1, n):
    d = abs(heures[0] / credits[0] - heures[j] / credits[j]) + 1
    distances.append(d)
print("Distances :", distances)

# Calcul des probabilites
poids = []
for d in distances:
    p = tau0**alpha * (1 / d)**beta
    poids.append(p)
total = sum(poids)
probabilites = [p / total for p in poids]
print("\nProbabilites :")
for i in range(4):
    print("Module", i + 2, ":", round(probabilites[i], 2))

# Depot de pheromone sur l'arete (1, 2)
Q = 20  # Exemple de valeur de Q
d12 = distances[0]
depot = Q / d12
print("\nDepot de pheromone sur (1, 2) :", round(depot, 2))