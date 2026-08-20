import requests
from bs4 import BeautifulSoup


def read_url(url):
    response = requests.get(url)

    soup = BeautifulSoup(response.text, "html.parser")

    text = soup.get_text(separator=" ", strip=True)

    return text

if __name__ == "__main__":
    text = read_url("https://example.com")
    print(text)