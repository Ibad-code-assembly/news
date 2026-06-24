"""News fetcher with category filtering support."""

import logging
from typing import List, Dict, Optional

from newsapi_fetcher import NewsAPIFetcher
from gnews_fetcher import GNewsFetcher
from aggregator import ArticleAggregator
from categories import (
    filter_articles_by_category,
    is_valid_category,
    get_newsapi_category,
    get_gnews_category
)

logger = logging.getLogger(__name__)


class CategoryAwareAggregator:
    """News aggregator with category filtering."""

    def __init__(self):
        """Initialize the aggregator."""
        self.aggregator = ArticleAggregator()

    def fetch(
        self,
        topic: str,
        category: Optional[str] = None,
        max_articles: int = 5
    ) -> List[Dict[str, str]]:
        """
        Fetch articles with optional category filtering.

        Args:
            topic: Search topic
            category: Optional category filter
            max_articles: Maximum articles to return

        Returns:
            List of articles filtered by category
        """
        if category and not is_valid_category(category):
            logger.warning(f"Invalid category: {category}")
            category = None

        logger.info(f"Fetching articles: topic={topic}, category={category}")

        # Fetch articles from all sources
        articles = self.aggregator.fetch(topic, max_articles)

        # Filter by category if specified
        if category and category.lower() != 'general':
            articles = filter_articles_by_category(articles, category)
            logger.info(f"Filtered to {len(articles)} {category} articles")

        return articles


class CategoryNewsAPIFetcher(NewsAPIFetcher):
    """NewsAPI fetcher with category support."""

    def fetch(
        self,
        topic: str,
        category: Optional[str] = None
    ) -> List[Dict[str, str]]:
        """
        Fetch articles from NewsAPI with category.

        Args:
            topic: Search topic
            category: Optional category filter

        Returns:
            List of articles
        """
        if not self.is_available():
            return []

        try:
            # Build params
            params = {
                'q': topic,
                'sortBy': 'relevancy',
                'language': 'en',
                'pageSize': 5
            }

            # Add category if specified and valid
            if category and is_valid_category(category):
                newsapi_category = get_newsapi_category(category)
                if newsapi_category and newsapi_category != 'general':
                    params['category'] = newsapi_category

            # Fetch articles
            response = self.client.get_everything(**params)

            if response is None:
                return []

            articles = []
            for article in response.get('articles', []):
                if not article.get('content'):
                    continue

                articles.append({
                    'title': article.get('title', 'N/A'),
                    'content': article.get('content', 'N/A'),
                    'url': article.get('url', 'N/A'),
                    'source_name': 'NewsAPI',
                    'date': article.get('publishedAt', '').split('T')[0] if article.get('publishedAt') else 'N/A'
                })

            return articles

        except Exception as e:
            self.logger.error(f"NewsAPI error: {e}")
            return []


class CategoryGNewsFetcher(GNewsFetcher):
    """GNews fetcher with category support."""

    def fetch(
        self,
        topic: str,
        category: Optional[str] = None
    ) -> List[Dict[str, str]]:
        """
        Fetch articles from GNews with category.

        Args:
            topic: Search topic
            category: Optional category filter

        Returns:
            List of articles
        """
        if not self.is_available():
            return []

        try:
            # Build params
            params = {
                'q': topic,
                'lang': 'en',
                'max': 5,
                'sortby': 'relevancy'
            }

            # Add category if specified and valid
            if category and is_valid_category(category):
                gnews_category = get_gnews_category(category)
                if gnews_category and gnews_category != 'GENERAL':
                    params['topic'] = gnews_category

            # Fetch articles
            response = self.client.search(
                topic=params.get('topic'),
                query=topic,
                language=params['lang'],
                max=params['max'],
                sortby=params['sortby']
            )

            if response is None:
                return []

            articles = []
            for article in response.get('articles', []):
                if not article.get('content'):
                    continue

                articles.append({
                    'title': article.get('title', 'N/A'),
                    'content': article.get('content', 'N/A'),
                    'url': article.get('url', 'N/A'),
                    'source_name': 'GNews',
                    'date': article.get('publishedAt', '').split('T')[0] if article.get('publishedAt') else 'N/A'
                })

            return articles

        except Exception as e:
            self.logger.error(f"GNews error: {e}")
            return []
