import requests
import json
from bs4 import BeautifulSoup

# Url
url = 'https://es.wikipedia.org/wiki/Chile'
headers = {
    "User-Agent": (
        "Mozilla/5.0 (X11; Linux x86_64) "
        "AppleWebKit/537.36 (KHTML, like Gecko) "
        "Chrome/120.0.0.0 Safari/537.36"
    ),
    "Accept": (
        "text/html,application/xhtml+xml,"
        "application/xml;q=0.9,image/webp,*/*;q=0.8"
    ),
    "Accept-Language": "es-CL,es;q=0.9,en;q=0.8",
    "Connection": "keep-alive"
}

r = requests.get(url, headers= headers)

soup = BeautifulSoup(r.text, "html.parser")
content = soup.find("div", id="mw-content-text")

# print(content)

links = set()

base_url = 'https://es.wikipedia.org'

for link in content.find_all("a"):
    href = link.get("href")
    if href and href.startswith("/wiki/") and ":" not in href:
        links.add(base_url + href)


for link in list(links):
    print(link)

links_list = list(links)

data = {
    "source": url,
    "links": links_list
}

with open("chile_links.json", "w", encoding="utf-8") as f:
    json.dump(data, f, ensure_ascii=False, indent=2)