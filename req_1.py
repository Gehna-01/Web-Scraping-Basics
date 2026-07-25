import requests
from bs4 import BeautifulSoup

# Website URL
url = "https://quotes.toscrape.com"

# Send HTTP request
response = requests.get(url)

# Check status code
print("Status Code:", response.status_code)

# Parse HTML content
soup = BeautifulSoup(response.content, "html.parser")

# Print page title
print("Page Title:", soup.title.get_text())

print("\nQuotes:\n")

# Extract all quotes
quotes = soup.find_all("span", class_="text")

for i, quote in enumerate(quotes, start=1):
    print(f"{i}. {quote.get_text()}")