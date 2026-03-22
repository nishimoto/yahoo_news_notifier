from domain.news import NewsItem, NewsNotifier, NewsRepository


class NotifyNewsUseCase:
    def __init__(self, repository: NewsRepository, notifier: NewsNotifier) -> None:
        self._repository = repository
        self._notifier = notifier

    def execute(self, keywords: list[str]) -> None:
        all_news = self._repository.fetch_top_news()
        matched = self._filter_by_keywords(all_news, keywords)
        self._notifier.send(matched, keywords)

    def _filter_by_keywords(self, items: list[NewsItem], keywords: list[str]) -> list[NewsItem]:
        matched = []
        for item in items:
            for kw in keywords:
                if kw in item.title:
                    matched.append(NewsItem(title=item.title, url=item.url, matched_keyword=kw))
                    break
        return matched
