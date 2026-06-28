from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import csv

app = FastAPI()

# CORS FIX
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
AIRLINES = []
with open("master_airline_data.csv", mode="r", encoding="utf-8") as file:
    reader = csv.DictReader(file)
    for row in reader:
        AIRLINES.append({
            "_ID": int(row["Airline_ID"]),
            "Airline_Brand": row["Airline_Brand"],
            "Total_Words": int(row["Total_Words"]),
            "Count_Good": int(row["Count_Good"]),
            "Count_Average": int(row["Count_Average"]),
            "Count_Medium": int(row["Count_Medium"]),
            "Count_Worst": int(row["Count_Worst"]),
            "Count_Neutral": int(row["Count_Neutral"]),

            "Cluster_0": int(row["Cluster_0"]),
            "Cluster_1": int(row["Cluster_1"]),
            "Cluster_2": int(row["Cluster_2"]),
            "Cluster_3": int(row["Cluster_3"]),
            "Cluster_4": int(row["Cluster_4"])
        })

@app.get("/airlines")
def get_airlines():
    return AIRLINES
