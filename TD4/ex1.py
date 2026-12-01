def est_schema(h,individu):
    for i in range(len(h)):
        if h[i]!="*"and h[i]!=individu[i]:
            return False
    return True
def nb_attendu_schema(h,population,fitness):
    s = 0
    fit = 0
    for i in range(len(population)):
        if est_schema(h,population[i]):
            s += 1
            fit += fitness[i]
    if s > 0:
        return s,fit/s
    return 0,0
def longueur_utile(h):
    positions = []
    for i in range(len(h)):
        if h[i] != "*":
            positions.append(i)
    return positions[-1] - positions[0]
def nb_attendu_generation_1(h):
    population = ["10001", "11100", "00011", "01110"]
    fitness = [20, 10, 5, 15]
    F = sum(fitness)
    nb,fit = nb_attendu_schema(h,population,fitness)
    delta = longueur_utile(h)
    L = len(h)
    ordre = L - h.count("*")
    pm = 0.01
    pc = 0.1
    return nb*(fit/F)*(1-pc*delta/(L-1))*(1-pm)**ordre

h1 = "1****"
h2 = "0**10"
print("***************")
print("H1 :",nb_attendu_generation_1(h1))
print("H2 :",nb_attendu_generation_1(h2))