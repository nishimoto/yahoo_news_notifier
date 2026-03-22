import requests

from domain.news import NewsItem


class DiscordNotifier:
    def __init__(self, webhook_url: str) -> None:
        self._webhook_url = webhook_url

    def send(self, items: list[NewsItem], keywords: list[str]) -> None:
        if not items:
            print(f"キーワード {keywords} を含む記事は見つかりませんでした。")
            return

        lines = [
            f"・[{item.matched_keyword}] {item.title}\n<{item.url}>"
            for item in items
        ]
        payload = {"content": "\n".join(lines)}
        response = requests.post(self._webhook_url, json=payload, timeout=10)
        response.raise_for_status()
        print(f"{len(items)}件の記事をDiscordに送信しました。")
