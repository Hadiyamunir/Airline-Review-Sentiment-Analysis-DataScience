# import requests
# from bs4 import BeautifulSoup
# import re

# # ---------------- MINIMAL CLEAN FUNCTION ----------------
# def clean(text):
#     if not isinstance(text, str):
#         return ""

#     text = text.replace("✅ Trip Verified |", "")
#     text = text.replace("Not Verified |", "")
#     text = text.replace("Trip Verified |", "")
#     text = text.replace("Verified Review |", "")
#     text = text.replace("Verified |", "")

#     text = re.sub(r"[^\x00-\xFF]+", "", text)
#     text = re.sub(r"\s+", " ", text)

#     return text.strip()


# # ---------------- SKYTRAX SCRAPER ----------------
# headers = {
#     "User-Agent": "Mozilla/5.0"
# }

# def scrape_skytrax(url):
#     data = []
#     page = 1

#     while True:
#         full_url = f"{url}page/{page}/"

#         r = requests.get(full_url, headers=headers)
#         soup = BeautifulSoup(r.text, "html.parser")

#         blocks = soup.find_all("div", class_="text_content")

#         print(f"Page {page} -> {len(blocks)} reviews")

#         if len(blocks) == 0:
#             break

#         for b in blocks:
#             text = clean(b.get_text())

#             if len(text) > 5:
#                 data.append(text)

#         page += 1

#     return data


# # ---------------- SCRAPE AIRLINES ----------------
# print("\nScraping American Airlines...")
# american = scrape_skytrax(
#     "https://www.airlinequality.com/airline-reviews/american-airlines/"
# )

# print("\nScraping Spirit Airlines...")
# spirit = scrape_skytrax(
#     "https://www.airlinequality.com/airline-reviews/spirit-airlines/"
# )

# print("\nScraping United Airlines...")
# united = scrape_skytrax(
#     "https://www.airlinequality.com/airline-reviews/united-airlines/"
# )


# # ---------------- FINAL COUNTS ----------------
# print("\nFINAL COUNTS:")
# print("American Airlines:", len(american))
# print("Spirit Airlines:", len(spirit))
# print("United Airlines:", len(united))


# # ---------------- SAVE AS PARAGRAPH TEXT ----------------
# def save_paragraph(name, data):
#     text = " ".join(data)   # <-- ALL reviews in ONE paragraph

#     with open(name, "w", encoding="utf-8") as f:
#         f.write(text)


# save_paragraph("americanAirline.txt", american)
# save_paragraph("spiritAirline.txt", spirit)
# save_paragraph("unitedAirline.txt", united)

# print("\nPARAGRAPH FILES CREATED")


# import requests
# from bs4 import BeautifulSoup
# import re

# # ---------------- CLEAN ----------------
# def clean(text):

#     if not isinstance(text, str):
#         return ""

#     text = text.replace("Trip Verified", "")
#     text = text.replace("Not Verified", "")
#     text = text.replace("Verified Review", "")
#     text = text.replace("Verified", "")
#     text = text.replace("✅", "")
#     text = text.replace("|", "")

#     text = re.sub(r"[^\x00-\x7F]+", "", text)
#     text = re.sub(r"\s+", " ", text)
#     return text.strip()

# # ---------------- SCRAPER ----------------
# headers = {
#     "User-Agent": "Mozilla/5.0"
# }

# def scrape_skytrax(url):

#     data = []
#     page = 1

#     while True:

#         full_url = f"{url}page/{page}/"

#         print(f"Scraping Page {page}")

#         r = requests.get(full_url, headers=headers)
#         soup = BeautifulSoup(r.text, "html.parser")

#         blocks = soup.find_all("div", class_="text_content")

#         print("Found:", len(blocks))

#         if len(blocks) == 0:
#             break

#         for b in blocks:
#             text = clean(b.get_text(" ", strip=True))
#             if len(text) > 5:
#                 data.append(text)

#         page += 1
#     return data

# # ---------------- RUN ONLY UNITED ----------------
# print("\nScraping United Airlines...")

# united = scrape_skytrax(
#     "https://www.airlinequality.com/airline-reviews/united-airlines/"
# )

# print("\nTotal United Reviews:", len(united))

# # ---------------- SAVE ----------------
# with open("unitedAirline.txt", "w", encoding="utf-8") as f:
#     f.write(" ".join(united))

# print("\nDONE ✔ United file created")


# import requests
# from bs4 import BeautifulSoup
# import re
# # ---------------- CLEAN ----------------
# def clean(text):

#     if not isinstance(text, str):
#         return ""

#     text = text.replace("Trip Verified", "")
#     text = text.replace("Not Verified", "")
#     text = text.replace("Verified Review", "")
#     text = text.replace("Verified", "")
#     text = text.replace("✅", "")
#     text = text.replace("|", "")

#     text = re.sub(r"[^\x00-\x7F]+", "", text)
#     text = re.sub(r"\s+", " ", text)
#     return text.strip()

# # ---------------- SCRAPER ----------------
# headers = {
#     "User-Agent": "Mozilla/5.0"
# }

# def scrape_skytrax(url):

#     data = []
#     page = 1

#     while True:

#         full_url = f"{url}page/{page}/"

#         print(f"Scraping Page {page}")

#         r = requests.get(full_url, headers=headers)
#         soup = BeautifulSoup(r.text, "html.parser")

#         blocks = soup.find_all("div", class_="text_content")

#         print("Found:", len(blocks))

#         if len(blocks) == 0:
#             break

#         for b in blocks:
#             text = clean(b.get_text(" ", strip=True))

#             if len(text) > 5:
#                 data.append(text)

#         page += 1

#     return data

# # ---------------- RUN ONLY UNITED ----------------
# print("\nScraping United Airlines...")

# united = scrape_skytrax(
#     "https://www.airlinequality.com/airline-reviews/united-airlines/"
# )

# print("\nTotal United Reviews:", len(united))

# # ---------------- SAVE ----------------
# with open("unitedAirline.txt", "w", encoding="utf-8") as f:
#     f.write(" ".join(united))

# print("\nDONE ✔ United file created")



