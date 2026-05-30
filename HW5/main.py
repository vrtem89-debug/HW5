import requests
from bs4 import BeautifulSoup
url = "http://books.toscrape.com"
response = requests.get(url)
soup = BeautifulSoup(response.text, "html.parser")
books = soup.find_all("article", class_="product_pod")
for book in books[:5]:
    title = book.find("h3").find("a")["title"]
    print(title)
