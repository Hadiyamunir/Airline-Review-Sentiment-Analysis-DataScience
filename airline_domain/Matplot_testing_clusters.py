import csv
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.decomposition import PCA
import matplotlib.pyplot as plt

print("Generating Improved Unsupervised Topic Scatter Plot (Airline)")

# =========================================================
# LOAD DATA (AIRLINE FILE)
# =========================================================

file_path = "american_unsupervised_topics.csv"

reviews = []
topic_clusters = []

try:
    with open(file_path, "r", encoding="utf-8", errors="replace") as f:
        reader = csv.DictReader(f)

        for row in reader:
            reviews.append(row['Sentence'])
            topic_clusters.append(int(row['Topic_Cluster']))

except FileNotFoundError:
    print(f"ERROR: Could not find '{file_path}'")
    exit()

# =========================================================
# TF-IDF VECTORIZATION
# =========================================================

print("Creating TF-IDF vectors...")

tfidf = TfidfVectorizer(
    max_features=500,
    stop_words='english'
)

X_matrix = tfidf.fit_transform(reviews)

# =========================================================
# PCA DIMENSION REDUCTION
# =========================================================

print("Calculating PCA coordinates...")

sample_size = min(15000, len(reviews))

pca = PCA(
    n_components=2,
    random_state=42
)

pca_elements = pca.fit_transform(
    X_matrix[:sample_size].toarray()
)

x_coords = [item[0] for item in pca_elements]
y_coords = [item[1] for item in pca_elements]

cluster_subset = topic_clusters[:sample_size]

# =========================================================
# AIRLINE CLUSTER LABELS
# =========================================================

colors = [
    '#1f77b4',   # Blue
    '#2ca02c',   # Green
    '#ff7f0e',   # Orange
    '#d62728',   # Red
    '#9467bd'    # Purple
]

cluster_names = [
    'Cluster 0 : Flight Delay Issues',
    'Cluster 1 : Flight schedule & timing',
    'Cluster 2 : Customer Service Complaints',
    'Cluster 3 : Seat / Airport / Baggage Issues',
    'Cluster 4 : General Airline Experience'
]

# =========================================================
# PLOT EACH CLUSTER
# =========================================================

plt.figure(figsize=(14, 10))

for cluster_id in range(5):

    x_cluster = [
        x_coords[i]
        for i in range(sample_size)
        if cluster_subset[i] == cluster_id
    ]

    y_cluster = [
        y_coords[i]
        for i in range(sample_size)
        if cluster_subset[i] == cluster_id
    ]

    plt.scatter(
        x_cluster,
        y_cluster,
        color=colors[cluster_id],
        label=cluster_names[cluster_id],
        alpha=0.65,
        s=40,
        edgecolors='black',
        linewidths=0.3
    )

# =========================================================
# TITLES
# =========================================================

plt.title(
    "American Airlines - Unsupervised Topic Clusters",
    fontsize=18,
    fontweight='bold',
    pad=20
)

plt.xlabel("Semantic Dimension 1", fontsize=13, fontweight='bold')
plt.ylabel("Semantic Dimension 2", fontsize=13, fontweight='bold')

plt.grid(True, linestyle='--', alpha=0.25)

legend = plt.legend(
    title="Airline Review Clusters",
    title_fontsize=13,
    fontsize=11,
    loc='upper right',
    frameon=True,
    shadow=True,
    markerscale=2.5
)

legend.get_title().set_fontweight('bold')

plt.tight_layout()

print("Displaying enhanced airline cluster visualization...")

plt.show()