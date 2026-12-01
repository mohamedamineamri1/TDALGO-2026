import random
def f(x):
    return -x**2 + 4*x
def initialisation(n):
    x = []
    v = []
    pbest = []
    fitness = []
    for i in range(n):
        x.append(random.uniform(-5, 5))
        v.append(random.uniform(-1, 1))
        pbest.append(x[i])
        fitness.append(f(x[i]))
    gbest = pbest[fitness.index(max(fitness))]
    return x, v, pbest, gbest
def pso(n,iterations):
    c1 = 0.8
    c2 = 2
    c3 = 2
    x, v, pbest, gbest = initialisation(n)
    print("Population initiale :")
    for i in range(n):
        print("Particule", i+1, ":", x[i],
              " | Vitesse :", v[i],
              " | Fitness :", f(x[i]))
    print("\nGbest initial :", gbest, "Fitness :", f(gbest))
    for t in range(iterations):
        for i in range(n):
            r1 = random.random()
            r2 = random.random()
            v[i] = (c1 * v[i]
                    + c2 * r1 * (pbest[i] - x[i])
                    + c3 * r2 * (gbest - x[i]))
            x[i] =x[i] + v[i]
            x[i] =max(-5,min(5, x[i]))
            if f(x[i])>f(pbest[i]):
                pbest[i] = x[i]
        gbest = max(pbest,key=f)
    print("\nRésultats finaux :")
    for i in range(n):
        print("Particule", i+1,
              "| Position :", round(x[i],4),
              "| Pbest :", round(pbest[i],4),
              "| Fitness Pbest :", round(f(pbest[i]),4))
    print("\nMeilleure position globale :", round(gbest,4))
    print("Meilleure fitness :", round(f(gbest),4))
# Programme principal
n = 5
iterations = 100
pso(n,iterations)