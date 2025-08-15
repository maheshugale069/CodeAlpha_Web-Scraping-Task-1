import requests
from bs4 import BeautifulSoup
import pandas as pd

# New target website
url = "http://books.toscrape.com/"
response = requests.get(url)
soup = BeautifulSoup(response.text, "html.parser")

# Extract book info
books = soup.find_all("article", class_="product_pod")

data = []
for book in books:
    title = book.h3.a["title"]
    price = book.find("p", class_="price_color").get_text(strip=True)
    availability = book.find("p", class_="instock availability").get_text(strip=True)
    
    data.append({
        "Title": title,
        "Price": price,
        "Availability": availability
    })

# Save to CSV
df = pd.DataFrame(data)
df.to_csv("books_dataset.csv", index=False)

print("✅ Data extraction complete. File saved: books_dataset.csv")
