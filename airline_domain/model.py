import csv
import joblib
from sklearn.feature_extraction.text import TfidfVectorizer
from xgboost import XGBClassifier
from sklearn.preprocessing import LabelEncoder

print("Loading and Merging Multiple Airline Datasets")

csv_files = [
    "american_classified.csv",
    "spirit_classified.csv",
    "united_classified.csv"
]

raw_reviews = []
raw_labels = []

for file_path in csv_files:
    print(f"\nReading data from: {file_path}...")
    try:
        with open(file_path, "r", encoding="utf-8", errors="replace") as f:
            reader = csv.DictReader(f)
            headers = reader.fieldnames
            print(f"DEBUG: Found column names: {headers}")

            file_row_count = 0
            for row in reader:
                review_text = (
                    row.get('Sentence')
                )
                sentiment_text = (
                    row.get('Lexicon_Sentiment')
                )

                if review_text and sentiment_text:
                    review_text = review_text.strip()
                    sentiment_text = sentiment_text.strip()
                    if review_text and sentiment_text:
                        raw_reviews.append(review_text)
                        raw_labels.append(sentiment_text)
                        file_row_count += 1

            print(f"-> Successfully extracted {file_row_count} rows.")
    except FileNotFoundError:
        print(f"WARNING: Could not find '{file_path}'")

if len(raw_reviews) == 0:
    print("\nERROR: No data loaded.")
    exit()

print(f"\n[OK] TOTAL DATASET SIZE: {len(raw_reviews)} rows.")

print("\nStep 2: TF-IDF Vectorization")

vectorizer = TfidfVectorizer(
    max_features=3000,
    ngram_range=(1, 2)
)

X_train = vectorizer.fit_transform(raw_reviews)
print("OK")

print("\nStep 3: Label Encoding")
label_encoder = LabelEncoder()
y_train = label_encoder.fit_transform(raw_labels)
print("OK")

print("\nStep 4: Training XGBoost Classifier")
model = XGBClassifier(
    random_state=42,
    eval_metric='mlogloss'
)

model.fit(X_train, y_train)
print("OK")

single_pkl_bundle = {
    "vectorizer": vectorizer,
    "model": model,
    "label_encoder": label_encoder
}

output_filename = "xgboost_airline_pipeline.pkl"
joblib.dump(single_pkl_bundle, output_filename)

print("\n" + "=" * 60)
print(f"SUCCESS! Model saved as: {output_filename}")
print("=" * 60)
