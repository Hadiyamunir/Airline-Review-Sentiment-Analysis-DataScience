import csv

def create_blank_matrix(labels):
    return {
        actual: {predicted: 0 for predicted in labels}
        for actual in labels
    }

def print_matrix_grid(title, matrix, labels, total_rows):
    print("=" * 80)
    print(title.upper())
    print("=" * 80)

    print(f"{'Actual \\ Pred':<15}|", end="")
    for label in labels:
        print(f" {label:<10}|", end="")
    print()
    print("-" * 80)

    for actual in labels:
        print(f"{actual:<15}|", end="")
        for predicted in labels:
            value = matrix[actual][predicted]
            print(f" {value:<10}|", end="")
        print()

    print("=" * 80)
    print(f"Total Rows Processed: {total_rows}")
    print("\n")

labels_order = ["Good", "Average", "Medium", "Worst", "Neutral"]

airline_files = {
    "American": "american_classified.csv",
    "Spirit": "spirit_classified.csv",
    "United": "united_classified.csv"
}

matrices = {
    airline: create_blank_matrix(labels_order)
    for airline in airline_files
}

combined_matrix = create_blank_matrix(labels_order)

airline_totals = {
    airline: 0
    for airline in airline_files
}

grand_total_rows = 0

for airline_name, file_path in airline_files.items():
    try:
        with open(file_path, "r", encoding="utf-8", errors="replace") as f:
            reader = csv.DictReader(f)
            for row in reader:
                actual = row['Lexicon_Sentiment'].strip()
                predicted = row['predicted_sentiment'].strip()

                if actual in labels_order and predicted in labels_order:
                    matrices[airline_name][actual][predicted] += 1
                    airline_totals[airline_name] += 1
                    combined_matrix[actual][predicted] += 1
                    grand_total_rows += 1
    except FileNotFoundError:
        print(f"WARNING: File '{file_path}' not found.")

for airline in airline_files:
    print_matrix_grid(
        f"{airline} Multiclass Confusion Matrix",
        matrices[airline],
        labels_order,
        airline_totals[airline]
    )

print_matrix_grid(
    "Combined Global Multiclass Confusion Matrix",
    combined_matrix,
    labels_order,
    grand_total_rows
)

print("Done")
