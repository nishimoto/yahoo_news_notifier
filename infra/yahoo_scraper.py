import requests
from bs4 import BeautifulSoup

from domain.news import NewsItem

YAHOO_URL = "https://www.yahoo.co.jp/"


class YahooNewsRepository:
    def fetch_top_news(self) -> list[NewsItem]:
        headers = {
            "User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36"
        }
        response = requests.get(YAHOO_URL, headers=headers, timeout=10)
        response.raise_for_status()

        soup = BeautifulSoup(response.text, "html.parser")

        news_items: list[NewsItem] = []
        for panel in soup.select("[id^='tabpanelTopics']"):
            for ul in panel.select("div:first-child div:first-child ul"):
                for a in ul.select("a[href]"):
                    title = a.get_text(strip=True)
                    href = a["href"]
                    if title:
                        news_items.append(NewsItem(title=title, url=href))

        return self._deduplicate(news_items)

    def _deduplicate(self, items: list[NewsItem]) -> list[NewsItem]:
        seen: set[str] = set()
        unique = []
        for item in items:
            if item.title not in seen:
                seen.add(item.title)
                unique.append(item)
        return unique
