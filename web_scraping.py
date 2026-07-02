import requests
from bs4 import BeautifulSoup
import pandas as pd

print("Starting Web Scraping...")


url = "https://books.toscrape.com/"

try:
    
    response = requests.get(url, timeout=10)
    response.raise_for_status()

    
    soup = BeautifulSoup(response.text, "html.parser")

    
    books = []

    
    for book in soup.find_all("article", class_="product_pod"):
        title = book.h3.a["title"]
        price = book.find("p", class_="price_color").text

        books.append({
            "Book Title": title,
            "Price": price
        })

    
    df = pd.DataFrame(books)

    
    print("\nScraped Data:\n")
    print(df)

    
    df.to_csv("books_dataset.csv", index=False)

    print("\nData saved successfully as 'books_dataset.csv'")
    print("Total Books Scraped:", len(df))

except requests.exceptions.RequestException as e:
    print("Error:", e)