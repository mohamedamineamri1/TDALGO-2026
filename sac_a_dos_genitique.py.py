import random
# Donnees du probleme
credits = [8, 5, 2, 7, 4]
heures = [24, 20, 30, 40, 12]
capacite = 50
# Parametres genetiques
population_size = 6
nb_generations = 50
pc = 0.8
pm = 0.1
# Calculer la valeur d'une solution
def fitness(individu):
    poids = sum(individu[i] * heures[i] for i in range(5))
    valeur = sum(individu[i] * credits[i] for i in range(5))
    if poids > capacite:
        return 0
    return valeur
# Creer la population initiale
population = []
for i in range(population_size):
    individu = [random.randint(0, 1) for j in range(5)]
    population.append(individu)
# Algorithme genetique
for generation in range(nb_generations):
    nouvelle_population = []
    while len(nouvelle_population) < population_size:
        # Selection
        parent1 = random.choice(population)
        parent2 = random.choice(population)
        # Croisement
        enfant1 = parent1[:]
        enfant2 = parent2[:]
        if random.random() < pc:
            point = random.randint(1, 4)
            enfant1 = parent1[:point] + parent2[point:]
            enfant2 = parent2[:point] + parent1[point:]
        # Mutation
        for i in range(5):
            if random.random() < pm:
                enfant1[i] = 1 - enfant1[i]
            if random.random() < pm:
                enfant2[i] = 1 - enfant2[i]
        nouvelle_population.append(enfant1)
        if len(nouvelle_population) < population_size:
            nouvelle_population.append(enfant2)
    population = nouvelle_population
# pp
meilleur = max(population, key=fitness)
poids = sum(meilleur[i] * heures[i] for i in range(5))
valeur = sum(meilleur[i] * credits[i] for i in range(5))
print("------------------------------------------------------------------")
print("Meilleure solution :", meilleur)
print("Modules selectionnes :",
      [i + 1 for i in range(5) if meilleur[i] == 1])
print("Total heures :", poids)
print("Total credits :", valeur)
