
import requests
from bs4 import BeautifulSoup
import pandas as pd
import matplotlib.pyplot as plt
import os


all_quotes = []
base_url = "http://quotes.toscrape.com/page/{}/"


for page in range(1, 6):  # scrape first 5 pages
    print(f"Scraping page {page}: {base_url.format(page)}")
    response = requests.get(base_url.format(page))
    if response.status_code != 200:
        print("Page not found or blocked!")
        break

    soup = BeautifulSoup(response.text, "lxml")
    quotes = soup.find_all("div", class_="quote")

    for q in quotes:
        text = q.find("span", class_="text").get_text(strip=True)
        author = q.find("small", class_="author").get_text(strip=True)
        tags = [t.get_text(strip=True) for t in q.find_all("a", class_="tag")]
        all_quotes.append({"quote": text, "author": author, "tags": ", ".join(tags)})

print(f"\nTotal quotes scraped: {len(all_quotes)}")


df = pd.DataFrame(all_quotes)


author_counts = df["author"].value_counts().head(10)
print("\nTop authors (by number of quotes):")
print(author_counts)


plt.figure(figsize=(10, 5))
author_counts.plot(kind="bar", color="skyblue")
plt.title("Top 10 Authors by Number of Quotes")
plt.xlabel("Author")
plt.ylabel("Quote Count")
plt.xticks(rotation=45, ha="right")
plt.tight_layout()


os.makedirs("outputs", exist_ok=True)
df.to_csv("outputs/quotes_raw.csv", index=False)
plt.savefig("outputs/top_authors.png")
print("\nData and chart saved in 'outputs' folder.")

print("\n✅ Scraping + analysis complete!")
