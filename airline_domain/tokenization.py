import csv
import re
import nltk
from nltk.tokenize import word_tokenize
from nltk.util import ngrams  
from vaderSentiment.vaderSentiment import SentimentIntensityAnalyzer

nltk.download('punkt', quiet=True)

print("Lexicon Pipeline with N-Gram Negation Support\n")

lexicon = {
    "good": {
        "good","great","excellent","amazing","awesome","wonderful",
        "fantastic","outstanding","perfect","superb","pleasant",
        "comfortable","clean","friendly","helpful","professional",
        "courteous","polite","efficient","smooth","safe","reliable",
        "punctual","organized","spacious","relaxing","impressive",
        "exceptional","satisfied","happy","enjoyable","quick",
        "fast","easy","affordable","recommend","recommended",
        "love","loved","best","beautiful","delightful",
        "on-time","upgrade","upgraded","premium","luxury",
        "attentive","welcoming","cooperative","responsive",
        "convenient","pleasant","smoothly","timely",
        "comfortable","cleanliness","hospitality",
        "great flight",
        "excellent flight",
        "amazing flight",
        "comfortable flight",
        "smooth flight",
        "pleasant journey",
        "great experience",
        "excellent service",
        "friendly crew",
        "helpful crew",
        "professional crew",
        "friendly staff",
        "helpful staff",
        "professional staff",
        "great cabin crew",
        "excellent cabin crew",
        "clean aircraft",
        "clean cabin",
        "comfortable seat",
        "comfortable seats",
        "extra legroom",
        "great food",
        "good food",
        "delicious meal",
        "tasty meal",
        "on time",
        "arrived early",
        "smooth landing",
        "smooth takeoff",
        "easy boarding",
        "fast boarding",
        "quick checkin",
        "easy checkin",
        "good entertainment",
        "great entertainment",
        "highly recommend",
        "worth the money",
        "value for money",
        "pleasant staff",
        "great customer service",
        "excellent customer service"
    },

    "average": {
        "average","okay","ok","fine","decent",
        "acceptable","reasonable","satisfactory",
        "normal","standard","basic","fair",
        "regular","typical","ordinary","moderate",
        "adequate","sufficient","passable",
        "acceptable service","average flight",
        "nothing special",
        "not bad",
        "not great",
        "average experience",
        "average journey",
        "average service",
        "average seat",
        "average food",
        "average crew",
        "acceptable flight",
        "decent service",
        "fair service",
        "reasonable experience",
        "standard flight"
    },

    "medium": {
         "mediocre","limited","crowded","slow",
        "delayed","delay","noisy","weak",
        "confusing","hard","annoying","tired",
        "inconsistent","frustrating","overpriced",
        "boring","messy","lacking","ordinary",
        "cramped","restricted","average",
        "outdated","congested","packed",
        "could be better",
        "needs improvement",
        "room for improvement",
        "mixed experience",
        "mixed review",
        "average flight",
        "average experience",
        "average service",
        "average food",
        "average staff",
        "slightly delayed",
        "a bit crowded",
        "a bit expensive",
        "a bit noisy",
        "some issues",
        "minor issues",
        "not fully satisfied",
        "partially satisfied",
        "expectations not met",
        "below average"
    },

    "worst": {
        "bad","terrible","awful","worst","horrible",
        "dirty","filthy","rude","poor","pathetic",
        "useless","broken","damaged","unsafe",
        "disaster","hate","angry","disappointed",
        "frustrated","unprofessional","cancelled",
        "refund","problem","problems","issues",
        "late","expensive","ridiculous","unacceptable",
        "disgusting","nightmare","complaint",
        "miserable","unhappy","smelly","crowded",
        "overbooked","cancelation","cancellation",
        "lost","missing","denied","stranded",
        "delayed","delay","chaotic","ignored",
        "misleading","deceptive","unresponsive",
        "flight delayed",
        "flight cancelled",
        "flight canceled",
        "lost baggage",
        "missing baggage",
        "lost luggage",
        "missing luggage",
        "rude staff",
        "rude crew",
        "poor service",
        "bad service",
        "terrible service",
        "horrible service",
        "worst experience",
        "terrible experience",
        "horrible experience",
        "customer service failed",
        "never again",
        "waste of money",
        "not recommend",
        "not worth",
        "not satisfied",
        "very disappointed",
        "below expectations",
        "missed connection",
        "long delay",
        "severe delay",
        "cancelled flight",
        "broken seat",
        "dirty cabin",
        "dirty aircraft",
        "uncomfortable seat",
        "poor food",
        "bad food",
        "terrible food",
        "crew ignored",
        "staff ignored",
        "refund denied",
        "boarding chaos",
        "worst airline",
        "bad airline",
        "horrible airline",
        "not good",
        "not clean",
        "not comfortable",
        "not friendly",
        "not helpful",
        "not professional",
        "not organized",
        "not punctual",
        "not worth",
        "not safe",
        "not reliable",
        "not on time"
    }
}

analyzer = SentimentIntensityAnalyzer()
input_files = {
    "american": "american_sentences.csv",      
    "spirit": "spirit_sentences.csv",          
    "united": "united_sentences.csv"  
}

for brand, file_path in input_files.items():
    print(f"Processing File: {file_path}...")
    file_totals = {"good": 0, "average": 0, "medium": 0, "worst": 0, "neutral": 0, "words": 0}
    rows_to_save = []
    
    try:
        with open(file_path, "r", encoding="utf-8", errors="replace") as f:
            reader = csv.reader(f)
            try:
                header = next(reader)
            except StopIteration:
                continue
            
            text_index = 0
            header_lower = [h.lower().strip() for h in header]
            if "review" in header_lower: text_index = header_lower.index("review")
            elif "sentence" in header_lower: text_index = header_lower.index("sentence")
                
            for row in reader:
                if not row or len(row) <= text_index: continue
                sentence_text = row[text_index].replace("\n", " ").replace("\r", " ").strip()

                # Detect non-English / garbled reviews

                english_chars = len(re.findall(r'[a-zA-Z]', sentence_text))
                total_chars = len(sentence_text)

                if total_chars > 0:
                    english_ratio = english_chars / total_chars
                else:
                    english_ratio = 0

                # Less than 70% English → Neutral
                if english_ratio < 0.7:
                    assigned_sentiment = "Neutral"

                    rows_to_save.append([
                        sentence_text,
                        0,
                        0,
                        0,
                        0,
                        0,
                        0,
                        assigned_sentiment
                    ])

                    file_totals["neutral"] += 1
                    continue

                # Tokenization
                tokenized_words = word_tokenize(sentence_text.lower())
                sentence_word_count = len(tokenized_words)
                if sentence_word_count == 0: continue
                
                # --- GENERATE BI-GRAMS & TRI-GRAMS ---
                bi_grams = [' '.join(bg) for bg in ngrams(tokenized_words, 2)]
                tri_grams = [' '.join(tg) for tg in ngrams(tokenized_words, 3)]
                
                # Master tokens list containing everything (Uni + Bi + Tri)
                all_tokens = tri_grams + bi_grams + tokenized_words
                
                count_good = 0
                count_average = 0
                count_medium = 0
                count_worst = 0
                
                # Match combinations against updated lexicons
                for token in all_tokens:
                    if token in lexicon["good"]: count_good += 1
                    elif token in lexicon["average"]: count_average += 1
                    elif token in lexicon["medium"]: count_medium += 1.5
                    elif token in lexicon["worst"]: count_worst += 1
                
                counts_dict = {
                    "Good": count_good,
                    "Average": count_average,
                    "Medium": count_medium,
                    "Worst": count_worst
                }

                max_score = max(counts_dict.values())

                if max_score > 0:
                    assigned_sentiment = max(counts_dict, key=counts_dict.get)
                else:
                    vader_score = analyzer.polarity_scores(sentence_text)["compound"]

                    if vader_score >= 0.5:
                        assigned_sentiment = "Good"
                    elif vader_score <= -0.05:
                        assigned_sentiment = "Worst"
                    else:
                        assigned_sentiment = "Average"

                if max_score == 0:
                    vader_score = analyzer.polarity_scores(sentence_text)["compound"]

                    if vader_score >= 0.05:
                        assigned_sentiment = "Good"
                    elif vader_score <= -0.05:
                        assigned_sentiment = "Worst"
                    else:
                        assigned_sentiment = "Average"

                file_totals[assigned_sentiment.lower()] += 1
                file_totals["words"] += sentence_word_count

                vader_score = analyzer.polarity_scores(sentence_text)["compound"]

                rows_to_save.append([
                    sentence_text,
                    sentence_word_count,
                    count_good,
                    count_average,
                    count_medium,
                    count_worst,
                    vader_score,
                    assigned_sentiment
                ])
        output_filename = f"{brand}_calculated_features.csv"
        with open(output_filename, "w", encoding="utf-8", newline="") as out_f:
            writer = csv.writer(out_f)
            writer.writerow([

"Sentence",
"Total_Word_Count",
"Count_Good",
"Count_Average",
"Count_Medium",
"Count_Worst",
"vader_score",
"Sentiments"
])
            writer.writerows(rows_to_save)
            
        print(f"GRAND TOTAL REPORT FOR {brand.upper()} COMPLETELY RE-BUILT WITH N-GRAMS!")
    except FileNotFoundError:
        print(f"ERROR: File not found")

print("Pipeline executed successfully.")