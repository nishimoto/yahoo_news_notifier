import os
import sys
import yaml

sys.path.insert(0, os.path.dirname(__file__))

from infra.discord_notifier import DiscordNotifier
from infra.yahoo_scraper import YahooNewsRepository
from usecase.notify_news import NotifyNewsUseCase

CONFIG_PATH = os.path.join(os.path.dirname(__file__), "config.yaml")


def load_keywords() -> list[str]:
    with open(CONFIG_PATH, encoding="utf-8") as f:
        config = yaml.safe_load(f)
    return config.get("keywords", [])


if __name__ == "__main__":
    webhook_url = os.environ["DISCORD_WEBHOOK_URL"]
    keywords = load_keywords()

    repository = YahooNewsRepository()
    notifier = DiscordNotifier(webhook_url=webhook_url)
    usecase = NotifyNewsUseCase(repository=repository, notifier=notifier)

    usecase.execute(keywords)
