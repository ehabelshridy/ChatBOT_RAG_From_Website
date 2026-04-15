import requests
from bs4 import BeautifulSoup


def scrape_website(url):

    response = requests.get(url)
    soup = BeautifulSoup(response.text, "html.parser")
    text = soup.get_text()

    with open("website_data.txt", "w", encoding="utf-8") as f:
        f.write(text)

    return text

scrape_website("https://news.ycombinator.com")
