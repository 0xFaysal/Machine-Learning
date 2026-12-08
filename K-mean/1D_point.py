import math
import matplotlib.pyplot as plt

points = [0, 2, 8, 10, 12, 15, 18, 20]
centroids = [0, 8]

max_iterations = 100

for iteration in range(max_iterations):
    clusters = {centroid: [] for centroid in centroids}

    for point in points:
        nearest_centroid = min(
            centroids,
            key=lambda centroid: math.dist([point], [centroid])
        )
        clusters[nearest_centroid].append(point)

    new_centroids = []

    for centroid, cluster_points in clusters.items():
        if cluster_points:
            new_centroid = sum(cluster_points) / len(cluster_points)
        else:
            new_centroid = centroid

        new_centroids.append(new_centroid)

    if new_centroids == centroids:
        break

    centroids = new_centroids

print("Final centroids:", centroids)
print("Clusters:")

for centroid, cluster_points in clusters.items():
    print(f"Centroid {centroid}: {cluster_points}")

# Diagram
colors = ["red", "blue", "green", "purple"]

plt.figure(figsize=(8, 4))

for index, (centroid, cluster_points) in enumerate(clusters.items()):
    y_values = [0] * len(cluster_points)

    plt.scatter(
        cluster_points,
        y_values,
        color=colors[index],
        label=f"Cluster {index + 1}"
    )

    plt.scatter(
        centroid,
        0,
        color=colors[index],
        marker="X",
        s=400,
        edgecolors="black",
        label=f"Centroid {index + 1}: {centroid}"
    )

plt.axhline(0, color="black", linewidth=1)
plt.yticks([])
plt.xlabel("Number Line")
plt.title("K-Means Clustering Diagram")
plt.legend()
plt.grid(axis="x", linestyle="--", alpha=0.5)

plt.show()