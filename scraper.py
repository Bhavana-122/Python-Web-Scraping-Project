
import requests
from bs4 import BeautifulSoup
import pandas as pd
from urllib.parse import urljoin
import time

# Website URL
base_url = "https://books.toscrape.com/"
next_page = urljoin(base_url, "catalogue/page-1.html")
# Store scraped records
all_books = []

# Request headers
headers = {
    "User-Agent": "Mozilla/5.0"
}

# Scrape multiple pages
while next_page:

    url = next_page

    print("Scraping:", url)

    try:
        response = requests.get(
            url,
            headers=headers,
            timeout=15
        )

        response.raise_for_status()
        response.encoding = "utf-8"
        soup = BeautifulSoup(
            response.text,
            "html.parser"
        )

        # Extract book details
        books = soup.select("article.product_pod")

        for book in books:

            title = book.h3.a["title"]

            price = book.select_one(
                ".price_color"
            ).get_text(strip=True)

            availability = book.select_one(
                ".availability"
            ).get_text(strip=True)

            rating = book.select_one(
                ".star-rating"
            )["class"][1]

            product_url = urljoin(
                url,
                book.h3.a["href"]
            )

            all_books.append({
                "Title": title,
                "Price": price,
                "Availability": availability,
                "Rating": rating,
                "Product_URL": product_url
            })

        print("Total records:", len(all_books))

        # Check next page
        next_button = soup.select_one("li.next a")

        if next_button:
            next_page = urljoin(url, next_button["href"])
        else:
            next_page = None

    except requests.RequestException as error:
        print("Error:", error)
        break

# Convert data into a DataFrame
df = pd.DataFrame(all_books)

# Save as CSV
df.to_csv("books.csv", index=False, encoding="utf-8-sig")

# Save as JSON
df.to_json(
    "books.json",
    orient="records",
    indent=4
)

print("\nScraping completed!")
print("Total books collected:", len(df))
print("CSV and JSON files saved successfully!")
