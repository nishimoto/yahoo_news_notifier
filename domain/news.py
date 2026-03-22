from dataclasses import dataclass
from typing import Protocol


@dataclass
class NewsItem:
    title: str
    url: str
    matched_keyword: str = ""

    def to_dict(self) -> dict:
        return {
            "title": self.title,
            "url": self.url,
            "matched_keyword": self.matched_keyword,
        }


class NewsRepository(Protocol):
    def fetch_top_news(self) -> list[NewsItem]:
        ...


class NewsNotifier(Protocol):
    def send(self, items: list[NewsItem], keywords: list[str]) -> None:
        ...
