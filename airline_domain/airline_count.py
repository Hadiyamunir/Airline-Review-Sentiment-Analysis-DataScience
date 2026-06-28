import csv

files = {
    "American": "american_sentences_classified.csv",
    "Spirit": "spirit_sentences_classified.csv",
    "United": "united_sentences_classified.csv"
}

for airline, file_path in files.items():
    print(f"\n========== {airline.upper()} ==========")

    total_good = 0
    total_worst = 0
    total_average = 0
    total_medium = 0

    try:
        with open(file_path, "r", encoding="utf-8", errors="replace") as f:
            reader = csv.DictReader(f)
            for row in reader:
                total_good += int(row.get("Count_Good", 0))
                total_worst += int(row.get("Count_Worst", 0))
                total_average += int(row.get("Count_Average", 0))
                total_medium += int(row.get("Count_Medium", 0))

    except FileNotFoundError:
        print(f"File not found: {file_path}")
        continue

    print(f"Total 'Good' words: {total_good}")
    print(f"Total 'Average' words: {total_average}")
    print(f"Total 'Medium' words: {total_medium}")
    print(f"Total 'Worst' words: {total_worst}")
    