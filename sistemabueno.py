import random
import math
import numpy as np
import matplotlib.pyplot as plt
def funcion(x):
    A = 10
    n = len(x)
    return A * n + sum([xi**2 - A * math.cos(2 * math.pi * xi) for xi in x])
#def funcion(x):
 #   return sum([xi**2 for xi in x])

def inicializar_poblacion(tamano_poblacion, longitud_antigeno, rango_valores):
    return [[random.uniform(*rango_valores) for _ in range(longitud_antigeno)] for _ in range(tamano_poblacion)]

def afinidad(anticuerpo):
    valor = funcion(anticuerpo)
    return 1 / (1 + valor)

def seleccion_torneo(anticuerpos, afinidades, k, tamaño_torneo=2):
    seleccionados = []
    for _ in range(k):
        participantes = random.sample(list(zip(anticuerpos, afinidades)), tamaño_torneo)
        ganador = max(participantes, key=lambda x: x[1])
        seleccionados.append(ganador[0])
    return seleccionados

def clonacion(anticuerpos, numero_clones):
    clones = []
    for ab in anticuerpos:
        for _ in range(numero_clones):
            clones.append(np.copy(ab))
    return clones

def mutacion(tasa_mutacion, clones_array):
    clones_mutados = clones_array + np.random.normal(0, tasa_mutacion, clones_array.shape)
    clones_mutados = np.clip(clones_mutados, 0, 10)
    return clones_mutados


tamano_poblacion = 20
longitud_antigeno = 10
rango_valores = (0, 10)
n_clones =5
tasa_mutacion = 0.9
n_generaciones = 1000


poblacion = inicializar_poblacion(tamano_poblacion, longitud_antigeno, rango_valores)
mejores_valores = []
for gen in range(n_generaciones):

    # calcular afinidades
    afinidades = [afinidad(ind) for ind in poblacion]

    # seleccion
    selec = seleccion_torneo(poblacion, afinidades, k=2)

    # clonacion
    clones = clonacion(selec, n_clones)

    # mutacion
    clones_array = np.array(clones)
    muta = mutacion(tasa_mutacion, clones_array)

    # afinidades de mutados
    afinidades_mutados = [afinidad(list(m)) for m in muta]

    # reemplazo competitivo
    poblacion_completa = poblacion + [list(m) for m in muta]
    afinidades_completas = afinidades + afinidades_mutados
    poblacion_ordenada = [x for _, x in sorted(zip(afinidades_completas, poblacion_completa), reverse=True)]

    # nueva poblacion
    poblacion = poblacion_ordenada[:tamano_poblacion]

    # imprimir el mejor de cada generacion
    mejor = poblacion[0]
    mejor_afinidad = afinidad(mejor)
    print(f"Generación {gen+1}: Mejor afinidad = {mejor_afinidad:.6f}, funcion = {(1 / mejor_afinidad - 1):.6f}, Solución = {list(map(float, mejor))}")
    mejores_valores.append(1 / mejor_afinidad - 1) 


plt.plot(mejores_valores, marker='o', color='blue')
plt.title("Evolución del mejor valor de la funcion por generación")
plt.xlabel("Generación")
plt.ylabel("Mejor valor ")
plt.grid(True)
plt.tight_layout()
plt.show()