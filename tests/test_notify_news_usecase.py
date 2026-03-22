import os
import sys

import pytest
from unittest.mock import MagicMock

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from domain.news import NewsItem
from usecase.notify_news import NotifyNewsUseCase


def make_news_items() -> list[NewsItem]:
    """実際のYahooから取得したニュースに基づくテストデータ"""
    return [
        NewsItem(title="停戦後の自衛隊派遣巡り 外相言及", url="https://news.yahoo.co.jp/pickup/6573889"),
        NewsItem(title="柏崎刈羽6号機 発電・送電を再開", url="https://news.yahoo.co.jp/pickup/6573890"),
        NewsItem(title="速報センバツ 長崎日大vs山梨学院", url="https://news.yahoo.co.jp/pickup/6573885"),
        NewsItem(title="壮絶タイブレーク 両校のエース涙", url="https://news.yahoo.co.jp/pickup/6573891"),
        NewsItem(title="骨董「河童のミイラ」注目集める", url="https://news.yahoo.co.jp/pickup/6573887"),
    ]


@pytest.fixture
def mock_repository():
    repo = MagicMock()
    repo.fetch_top_news.return_value = make_news_items()
    return repo


@pytest.fixture
def mock_notifier():
    return MagicMock()


class TestNotifyNewsUseCase:
    def test_matched_items_are_sent_to_notifier(self, mock_repository, mock_notifier):
        usecase = NotifyNewsUseCase(repository=mock_repository, notifier=mock_notifier)
        usecase.execute(keywords=["センバツ"])

        mock_notifier.send.assert_called_once()
        sent_items, _ = mock_notifier.send.call_args[0]
        assert len(sent_items) == 1
        assert sent_items[0].title == "速報センバツ 長崎日大vs山梨学院"
        assert sent_items[0].matched_keyword == "センバツ"

    def test_no_match_sends_empty_list(self, mock_repository, mock_notifier):
        usecase = NotifyNewsUseCase(repository=mock_repository, notifier=mock_notifier)
        usecase.execute(keywords=["存在しないキーワード"])

        mock_notifier.send.assert_called_once()
        sent_items, _ = mock_notifier.send.call_args[0]
        assert sent_items == []

    def test_multiple_keywords_match_correctly(self, mock_repository, mock_notifier):
        usecase = NotifyNewsUseCase(repository=mock_repository, notifier=mock_notifier)
        usecase.execute(keywords=["センバツ", "自衛隊"])

        mock_notifier.send.assert_called_once()
        sent_items, _ = mock_notifier.send.call_args[0]
        assert len(sent_items) == 2
        matched_keywords = {item.matched_keyword for item in sent_items}
        assert matched_keywords == {"センバツ", "自衛隊"}

    def test_each_item_matched_only_once(self, mock_repository, mock_notifier):
        """1記事が複数キーワードにマッチしても重複しないこと"""
        usecase = NotifyNewsUseCase(repository=mock_repository, notifier=mock_notifier)
        usecase.execute(keywords=["センバツ", "速報センバツ"])

        sent_items, _ = mock_notifier.send.call_args[0]
        titles = [item.title for item in sent_items]
        assert len(titles) == len(set(titles))
