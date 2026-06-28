import csv
import os

# INPUT FILES
files = [
    "american_unsupervised_topics.csv",
    "spirit_unsupervised_topics.csv",
    "united_unsupervised_topics.csv"
]

# OUTPUT FILE
output_file = "master_airline_data.csv"

# FINAL COUNTS STORAGE
airline_summary = {}

# PROCESS EACH FILE
for file_name in files:

    # AIRLINE NAME FROM FILE
    airline_brand = os.path.splitext(file_name)[0].upper()
    good = 0
    average = 0
    medium = 0
    worst = 0
    neutral = 0
    total_words = 0

    cluster_counts = {
        0: 0,
        1: 0,
        2: 0,
        3: 0,
        4: 0
    }

    # READ CSV
    with open(file_name, "r", encoding="utf-8") as file:
        reader = csv.DictReader(file)
        for row in reader:
            total_words += int(row["Total_Word_Count"])
            sentiment = row["Sentiment"].strip().lower()
            if sentiment == "good":
                good += 1
            elif sentiment == "average":
                average += 1
            elif sentiment == "medium":
                medium += 1
            elif sentiment == "worst":
                worst += 1
            elif sentiment == "neutral":
                neutral += 1

            # CLUSTER
            cluster = int(row["Topic_Cluster"])
            if cluster in cluster_counts:
                cluster_counts[cluster] += 1

    airline_summary[airline_brand] = {
        "Total_Words": total_words,
        "Count_Good": good,
        "Count_Average": average,
        "Count_Medium": medium,
        "Count_Worst": worst,
        "Count_Neutral": neutral,

        "Cluster_0": cluster_counts[0],
        "Cluster_1": cluster_counts[1],
        "Cluster_2": cluster_counts[2],
        "Cluster_3": cluster_counts[3],
        "Cluster_4": cluster_counts[4]
    }

with open(output_file, "w", newline="", encoding="utf-8") as file:
    writer = csv.writer(file)
    # HEADER
    writer.writerow([
        "Airline_ID",
        "Airline_Brand",

        "Total_Words",
        "Count_Good",
        "Count_Average",
        "Count_Medium",
        "Count_Worst",
        "Count_Neutral",

        "Cluster_0",
        "Cluster_1",
        "Cluster_2",
        "Cluster_3",
        "Cluster_4"
    ])

    # WRITE DATA
    airline_id = 1
    for airline, data in airline_summary.items():
        writer.writerow([
            airline_id,
            airline,

            data["Total_Words"],
            data["Count_Good"],
            data["Count_Average"],
            data["Count_Medium"],
            data["Count_Worst"],
            data["Count_Neutral"],

            data["Cluster_0"],
            data["Cluster_1"],
            data["Cluster_2"],
            data["Cluster_3"],
            data["Cluster_4"]
        ])

        airline_id += 1
print("Master airline dataset!")
