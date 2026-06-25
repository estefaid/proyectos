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

df = pd.DataFrame(X, columns=iris.feature_names)
df['target'] = y

# --------------------------
# 2️ Inicializar centroides aleatoriamente
# --------------------------
np.random.seed(42)
K = 3
initial_indices = np.random.choice(len(X), K, replace=False)
centroids = X[initial_indices]

# --------------------------
# 3️ Graficar centroides iniciales aleatorios
# --------------------------
plt.figure(figsize=(8,6))
plt.scatter(X[:,0], X[:,1], c='gray', s=30, label='Datos')
for k in range(K):
    plt.scatter(centroids[k,0], centroids[k,1], color=['red','green','blue'][k], 
                marker='X', s=200, label=f'Centroide inicial {k}')
plt.xlabel('Sepal length (cm)')
plt.ylabel('Sepal width (cm)')
plt.title('Centroides iniciales aleatorios')
plt.legend()
plt.show()

# --------------------------
# 4️ Función de distancia euclidiana
# --------------------------
def euclidean_distance(a,b):
    return np.linalg.norm(a - b, axis=1)

# --------------------------
# 5️ Iteraciones K-means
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
        cluster_points = X[labels==k]
        new_centroid = cluster_points.mean(axis=0)
        new_centroids.append(new_centroid)
    new_centroids = np.array(new_centroids)
    
    if np.allclose(centroids, new_centroids):
        break
    centroids = new_centroids

# --------------------------
# 6️ Asignar especies reales a clusters
# --------------------------
df_result = df.copy()
df_result['Cluster'] = labels

# Mapear clusters a especie mayoritaria
cluster_to_species = {}
for k in range(K):
    cluster_species = df_result[df_result['Cluster']==k]['target']
    species_label = cluster_species.value_counts().idxmax()
    cluster_to_species[k] = target_names[species_label]

df_result['Species'] = df_result['Cluster'].map(cluster_to_species)

# --------------------------
# 7️ Graficar centroides finales con especies
# --------------------------
plt.figure(figsize=(8,6))
colors = ['red','green','blue']
for species, color in zip(target_names, colors):
    species_points = df_result[df_result['Species']==species]
    plt.scatter(species_points.iloc[:,0], species_points.iloc[:,1], color=color, label=species, s=50)

# Centroides finales
plt.scatter(centroids[:,0], centroids[:,1], color='black', marker='X', s=200, label='Centroides finales')
plt.xlabel('Sepal length (cm)')
plt.ylabel('Sepal width (cm)')
plt.title('Clusters finales con centroides y especies')
plt.legend()
plt.show()