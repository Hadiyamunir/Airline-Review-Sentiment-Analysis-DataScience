import re
import csv

# ---------------- FILES ----------------
files = [
    ("americanAirline.txt", "american_sentences.csv"),
    ("spiritAirline.txt", "spirit_sentences.csv"),
    ("unitedAirline.txt", "united_sentences.csv")
]

# ---------------- PROCESS EACH FILE ----------------
for txt_file, csv_file in files:

    # READ TXT FILE
    with open(txt_file, "r", encoding="utf-8") as f:
        text = f.read()

    # ---------------- SPLIT INTO SENTENCES ----------------
    # split where full stop comes
    sentences = text.split(".")
    cleaned_sentences = []
    for sentence in sentences:

        # remove extra spaces/new lines
        sentence = sentence.strip()

        # ignore empty sentences
        if len(sentence) > 2:

            # add full stop back
            sentence = sentence + "."

            cleaned_sentences.append(sentence)

    # ---------------- SAVE CSV ----------------
    with open(csv_file, "w", newline="", encoding="utf-8") as f:

        writer = csv.writer(f)

        # header
        writer.writerow(["Sentence"])

        # one sentence per row
        for s in cleaned_sentences:
            writer.writerow([s])

    print(f"{csv_file} created ✔")
    print("Total Sentences:", len(cleaned_sentences))

print("\nALL CSV FILES CREATED")
