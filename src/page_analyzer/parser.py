from bs4 import BeautifulSoup


def shorten(text):
    if text is None or len(text) <= 200:
        return text
    return text[:200] + "..."


def parse_page(html):
    soup = BeautifulSoup(html, "html.parser")
    h1 = soup.find("h1")
    title = soup.find("title")
    meta = soup.find("meta", attrs={"name": "description"})
    return {
        "h1": shorten(h1.get_text(strip=True)) if h1 else None,
        "title": shorten(title.get_text(strip=True)) if title else None,
        "description": shorten(meta.get("content")) if meta else None,
    }