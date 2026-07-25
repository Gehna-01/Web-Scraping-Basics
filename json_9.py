import requests
from bs4 import BeautifulSoup
import re
import json
url = 'http://www.bu.edu/president/boston-university-facts-stats/'
response=requests.get(url)

print("Status Code:", response.status_code)
content=response.content
soup = BeautifulSoup(content, "html.parser")
data={"Title": soup.title.get_text(),
      'headings':[h.get_text() for h in soup.find_all(['h1', 'h2', 'h3'])[:10]],
                  'paragraph_count': len(soup.find_all('p')),
                  'links_count': len(soup.find_all('a')),
                  'images_count': len(soup.find_all('img')),
                  'full_text_sample':soup.get_text()[:500]
                  }
print(data)
with open('bu_facts.json', 'w') as f:
    json.dump(data, f, indent=4)

print("Data saved to bu_facts.json")

