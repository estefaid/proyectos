import numpy as np
import matplotlib.pyplot as plt
from sklearn.datasets import load_iris
from numba import njit

# -----------------------------
# Inicialización de pesos
# -----------------------------
def inicializacionpesos(a, b, input_size, hidden_size):
    # Pesos capa oculta: (features + bias) x neuronas ocultas
    return np.random.uniform(a, b, size=(input_size + 1, hidden_size))

def inicializacionpesos2(a, b, hidden_size, output_size):
    # Pesos capa salida: (neuronas ocultas + bias) x neuronas salida
    return np.random.uniform(a, b, size=(hidden_size + 1, output_size))

# -----------------------------
# Activación
# -----------------------------
@njit
def valuarsigmoide(val):
    return 1 / (1 + np.exp(-val))

# -----------------------------
# Feedforward
# -----------------------------
@njit
def zinfeedforward(x_vec, vi):
    return np.dot(x_vec, vi)  # x_vec incluye bias

@njit
def yinfeedforward(zj, wj):
    zj_bias = np.append(zj, 1.0)  # bias
    return np.dot(zj_bias, wj)

# -----------------------------
# Backpropagation
# -----------------------------
@njit
def dkcalculo(yk, target):
    return (target - yk) * (yk * (1 - yk))

@njit
def djfuncion(dk, wj):
    pesos_sin_bias = wj[:-1, :]
    return np.dot(pesos_sin_bias, dk)

@njit
def awjkcalculo(dk, zj, delta):
    return delta * np.outer(zj, dk)

@njit
def aw0jkcalculo(dk, delta):
    return dk * delta

@njit
def avijkcalculo(dj, delta, x_vec):
    return delta * np.outer(x_vec, dj)

@njit
def ajustedepesosw(wj, awjk, aw0k):
    wj[:-1, :] += awjk
    wj[-1, :] += aw0k
    return wj

@njit
def ajustedepesosv(vi, avij, avoj):
    vi[:-1, :] += avij
    vi[-1, :] += avoj
    return vi

# -----------------------------
# Evaluación
# -----------------------------
def redfinal(X_test, y_test_onehot, wj, vi):
    matriz_confusion = np.zeros((3, 3), dtype=int)
    for i in range(X_test.shape[0]):
        x_vec = X_test[i, :]
        zin = np.dot(x_vec, vi)
        zj = valuarsigmoide(zin)
        yin = yinfeedforward(zj, wj)
        yk = valuarsigmoide(yin)
        target = np.argmax(y_test_onehot[i])
        pred = np.argmax(yk)
        matriz_confusion[target, pred] += 1
    print("Matriz de Confusión:")
    print(matriz_confusion)
    exactitud = np.trace(matriz_confusion) / X_test.shape[0] * 100
    print(f"Exactitud: {exactitud:.2f}%")

# -----------------------------
# Entrenamiento
# -----------------------------
def principal(X_train, y_train_onehot, X_test, y_test_onehot,
              iteraciones=10000, delta=0.3, numero_corrida=0):
    
    input_size = X_train.shape[1] - 1  # Sin contar bias
    hidden_size = 5
    output_size = y_train_onehot.shape[1]

    vi = inicializacionpesos(-1, 1, input_size, hidden_size)
    wj = inicializacionpesos2(-1, 1, hidden_size, output_size)
    errortotal = []

    for it in range(iteraciones):
        errorvector = []
        for j in range(X_train.shape[0]):
            x_vec = X_train[j, :]
            target_vec = y_train_onehot[j]

            # Forward
            zin = zinfeedforward(x_vec, vi)
            zj = valuarsigmoide(zin)
            yin = yinfeedforward(zj, wj)
            yk = valuarsigmoide(yin)

            # Backprop
            dk = dkcalculo(yk, target_vec)
            dinj = djfuncion(dk, wj)
            dj = dinj * zj * (1 - zj)

            # Ajuste pesos
            awjk = awjkcalculo(dk, zj, delta)
            aw0k = aw0jkcalculo(dk, delta)
            avij = avijkcalculo(dj, delta, x_vec)
            avoj = dj * delta

            wj = ajustedepesosw(wj, awjk, aw0k)
            vi = ajustedepesosv(vi, avij, avoj)

            errorvector.append(0.5 * np.sum((target_vec - yk) ** 2))
        errortotal.append(np.sum(errorvector))

    redfinal(X_test, y_test_onehot, wj, vi)

    # Graficar error
    plt.plot(errortotal, label="Error por iteración")
    plt.xlabel("Iteración")
    plt.ylabel("Error total")
    plt.title("Error de entrenamiento")
    plt.grid(True)
    plt.legend()
    plt.savefig(f"grafica_corrida_{numero_corrida}.png")
    plt.close()

# -----------------------------
# Preparar datos
# -----------------------------
iris = load_iris()
X = iris.data
y_labels = iris.target

# Agregar bias
X_full = np.hstack([X, np.ones((X.shape[0], 1))])

# One-hot encoding
y_onehot = np.zeros((len(y_labels), 3))
for i, val in enumerate(y_labels):
    y_onehot[i, val] = 1

# -----------------------------
# Experimentos
# -----------------------------
for n_experimento in range(31):
    # Muestreo estratificado simple
    indices_train = np.hstack([
        np.random.choice(np.where(y_labels == c)[0], 40, replace=False)
        for c in range(3)
    ])
    indices_test = np.setdiff1d(np.arange(len(y_labels)), indices_train)

    X_train = X_full[indices_train]
    y_train_onehot = y_onehot[indices_train]
    X_test = X_full[indices_test]
    y_test_onehot = y_onehot[indices_test]

    print(f"\nExperimento {n_experimento}")
    principal(X_train, y_train_onehot, X_test, y_test_onehot,
              iteraciones=10000, delta=0.3, numero_corrida=n_experimento)