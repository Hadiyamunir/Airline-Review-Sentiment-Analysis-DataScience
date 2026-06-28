import csv
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.cluster import KMeans

print("--- Starting Airline K-Means Topic Clustering Pipeline ---\n")

# ---------------- AIRLINE FILES ----------------
files_to_load = {
    "american": "american_calculated_features.csv",
    "spirit": "spirit_calculated_features.csv",
    "united": "united_calculated_features.csv"
}

# ---------------- STORAGE ----------------
master_reviews = []
master_sentiments = []
master_word_counts = []
master_count_good = []
master_count_average = []
master_count_medium = []
master_count_worst = []

airline_row_counts = {
    "american": 0,
    "spirit": 0,
    "united": 0
}

# ---------------- LOAD DATA ----------------
for airline, file_path in files_to_load.items():
    print(f"Reading {airline.upper()} dataset...")
    try:
        with open(file_path, "r", encoding="utf-8", errors="replace") as f:
            reader = csv.DictReader(f)

            for row in reader:
                master_reviews.append(row['Sentence'])
                master_sentiments.append(row['Sentiment'])
                master_word_counts.append(int(row['Total_Word_Count']))
                master_count_good.append(int(row['Count_Good']))
                master_count_average.append(int(row['Count_Average']))
                master_count_medium.append(int(row['Count_Medium']))
                master_count_worst.append(int(row['Count_Worst']))
                airline_row_counts[airline] += 1

    except FileNotFoundError:
        print(f"ERROR: Missing file '{file_path}'")

# TF-IDF VECTORIZATION
print("\nConverting airline reviews into TF-IDF vectors...")

tfidf = TfidfVectorizer(
    max_features=2000,
    stop_words='english'
)

X_tfidf = tfidf.fit_transform(master_reviews)

# K-MEANS CLUSTERING
print("Running K-Means clustering (K=5)...")

kmeans = KMeans(
    n_clusters=5,
    random_state=42,
    n_init=10
)
cluster_labels = kmeans.fit_predict(X_tfidf)
print("K-Means clustering completed")

# PRINT TOPIC WORDS
print("\n--- DISCOVERED AIRLINE TOPICS ---")
order_centroids = kmeans.cluster_centers_.argsort()[:, ::-1]
terms = tfidf.get_feature_names_out()

for i in range(5):

    top_words = [
        terms[ind]
        for ind in order_centroids[i, :8]
    ]

    print(f"Cluster {i} Topics:")
    print(", ".join(top_words))
    print()

print("----------------------------------\n")

# SAVE OUTPUT FILES
print("Saving clustered airline datasets...\n")

current_index = 0

for airline, count in airline_row_counts.items():
    output_filename = f"{airline}_unsupervised_topics.csv"
    print(f"Generating: {output_filename}")
    with open(output_filename, "w", encoding="utf-8", newline="") as f:

        writer = csv.writer(f)

        writer.writerow([
            "Sentence",
            "Total_Word_Count",
            "Count_Good",
            "Count_Average",
            "Count_Medium",
            "Count_Worst",
            "Sentiment",
            "Topic_Cluster"
        ])

        for i in range(current_index, current_index + count):

            writer.writerow([
                master_reviews[i],
                master_word_counts[i],
                master_count_good[i],
                master_count_average[i],
                master_count_medium[i],
                master_count_worst[i],
                master_sentiments[i],
                cluster_labels[i]
            ])

    current_index += count

print("\nAirline Topic Clustering Completed")
