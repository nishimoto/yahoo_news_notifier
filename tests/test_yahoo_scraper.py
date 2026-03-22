import os
import sys

import pytest
from unittest.mock import MagicMock, patch

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from infra.yahoo_scraper import YahooNewsRepository

FIXTURE_PATH = os.path.join(os.path.dirname(__file__), "fixtures", "yahoo_top.html")


@pytest.fixture
def yahoo_html() -> str:
    with open(FIXTURE_PATH, encoding="utf-8") as f:
        return f.read()


@pytest.fixture
def mock_response(yahoo_html):
    mock = MagicMock()
    mock.text = yahoo_html
    mock.raise_for_status = MagicMock()
    return mock


class TestYahooNewsRepository:
    def test_fetch_top_news_returns_news_items(self, mock_response):
        with patch("infra.yahoo_scraper.requests.get", return_value=mock_response):
            repo = YahooNewsRepository()
            items = repo.fetch_top_news()

        assert len(items) > 0

    def test_fetch_top_news_items_have_title_and_url(self, mock_response):
        with patch("infra.yahoo_scraper.requests.get", return_value=mock_response):
            repo = YahooNewsRepository()
            items = repo.fetch_top_news()

        for item in items:
            assert item.title != ""
            assert item.url != ""

    def test_fetch_top_news_no_duplicates(self, mock_response):
        with patch("infra.yahoo_scraper.requests.get", return_value=mock_response):
            repo = YahooNewsRepository()
            items = repo.fetch_top_news()

        titles = [item.title for item in items]
        assert len(titles) == len(set(titles))

    def test_fetch_top_news_contains_senbatsu(self, mock_response):
        """実際に取得したHTMLにセンバツ記事が含まれることを確認"""
        with patch("infra.yahoo_scraper.requests.get", return_value=mock_response):
            repo = YahooNewsRepository()
            items = repo.fetch_top_news()

        titles = [item.title for item in items]
        assert any("センバツ" in t for t in titles)
