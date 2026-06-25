import numpy as np
import matplotlib.pyplot as plt
from sklearn.datasets import load_iris
import pandas as pd

# --------------------------
# 1️ Cargar dataset
# --------------------------
iris = load_iris()
X = iris.data
y = iris.target
target_names = iris.target_names  # ['setosa', 'versicolor', 'virginica']

# Convertimos a DataFrame
df = pd.DataFrame(X, columns=iris.feature_names)
df['target'] = y

# --------------------------
# 2️ Inicializar centroides aleatoriamente
# --------------------------
np.random.seed(42)
K = 3
initial_indices = np.random.choice(len(X), K, replace=False)
centroids = X[initial_indices]

# Graficar centroides iniciales
plt.figure(figsize=(8,6))
colors = ['red', 'green', 'blue']
for k in range(K):
    plt.scatter(X[:, 0], X[:, 1], c='gray', s=30)
    plt.scatter(centroids[k, 0], centroids[k, 1], color=colors[k], marker='X', s=200, label=f'Centroide inicial {k}')
plt.xlabel('Sepal length (cm)')
plt.ylabel('Sepal width (cm)')
plt.title('Centroides iniciales aleatorios')
plt.legend()
plt.show()

# --------------------------
#  Función de distancia euclidiana
# --------------------------
def euclidean_distance(a, b):
    return np.linalg.norm(a - b, axis=1)

# --------------------------
# 4 Iteraciones K-means
# --------------------------
max_iters = 100
for it in range(max_iters):
    # Asignar clusters
    labels = []
    for x_point in X:
        distances = euclidean_distance(x_point, centroids)
        cluster = np.argmin(distances)
        labels.append(cluster)
    labels = np.array(labels)
    
    # Recalcular centroides
    new_centroids = []
    for k in range(K):
        cluster_points = X[labels == k]
        new_centroid = cluster_points.mean(axis=0)
        new_centroids.append(new_centroid)
    new_centroids = np.array(new_centroids)
    
    # Verificar convergencia
    if np.allclose(centroids, new_centroids):
        break
    centroids = new_centroids

# --------------------------
# 5️ Asignar especies reales a clusters
# --------------------------
df_result = df.copy()
df_result['Cluster'] = labels

# Mapear clusters a especie mayoritaria en cada cluster
cluster_to_species = {}
for k in range(K):
    cluster_species = df_result[df_result['Cluster'] == k]['target']
    species_label = cluster_species.value_counts().idxmax()
    cluster_to_species[k] = target_names[species_label]

df_result['Species'] = df_result['Cluster'].map(cluster_to_species)

# --------------------------
# 6️ Graficar centroides finales y especies
# --------------------------
plt.figure(figsize=(8,6))
for species, color in zip(target_names, colors):
    species_points = df_result[df_result['Species'] == species]