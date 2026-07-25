import requests
from bs4 import BeautifulSoup
import json
url="https://books.toscrape.com"
response=requests.get(url)
#print(response.content)
soup=BeautifulSoup(response.text,"html.parser")
data = {
    "Title": soup.title.get_text().strip(),

    "headings": [
        h.get_text().strip()
        for h in soup.find_all(['h1', 'h2', 'h3'])[:10]
    ],

    "paragraph_count": len(soup.find_all('p')),

    "links_count": len(soup.find_all('a')),

    "images_count": len(soup.find_all('img')),

    "prices": [
        p.get_text().strip()
        for p in soup.find_all('p', class_='price_color')
    ],

    "ratings": [
        p['class'][1]
        for p in soup.find_all('p', class_='star-rating')
    ],

    "book_titles": [
        a['title']
        for a in soup.select('h3 a')
    ],

    "availability": [
        p.get_text(strip=True)
        for p in soup.find_all('p', class_='instock availability')
    ],

    "full_text_sample": soup.get_text()[:500]
}
json_data=json.dumps(data,indent=4)

with open("output.json","w") as f:
    f.write(json_data)
