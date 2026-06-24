import os
import sys
import logging
import requests
from typing import List, Dict, Optional
from dotenv import load_dotenv

from categories import filter_articles_by_category, is_valid_category

# Setup logging
logging.basicConfig(
    level=logging.ERROR,
    format='%(asctime)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

# Load environment variables from .env
load_dotenv()


def fetch_articles(topic: str, category: Optional[str] = None) -> List[Dict[str, str]]:
    """
    Fetch news articles from NewsAPI based on a given topic.

    Args:
        topic: The search topic string
        category: Optional category filter (technology, business, science, health, sports, entertainment, general)

    Returns:
        List of article dictionaries with keys: title, content, url, source_name, date
        Maximum 5 articles per run.
    """
    try:
        if category and not is_valid_category(category):
            print(f"WARNING: Invalid category '{category}'. Using all categories.")
            category = None

        api_key = os.getenv('NEWS_API_KEY')
        if not api_key:
            print("ERROR: NEWS_API_KEY not found in .env file")
            sys.exit(1)

        url = 'https://newsapi.org/v2/everything'
        params = {
            'q': topic,
            'apiKey': api_key,
            'sortBy': 'relevance',
            'pageSize': 5
        }

        print(f"Fetching articles about {topic}" + (f" ({category})" if category else "") + "...")

        response = requests.get(url, params=params, timeout=10)
        response.raise_for_status()

        data = response.json()

        if data.get('status') != 'ok':
            error_msg = data.get('message', 'Unknown error from NewsAPI')
            print(f"ERROR: NewsAPI request failed - {error_msg}")
            sys.exit(1)

        articles = data.get('articles', [])

        if not articles:
            print(f"ERROR: No articles found for topic: {topic}")
            sys.exit(1)

        # Extract title, content, url from each article (max 5)
        result = []
        for article in articles[:5]:
            result.append({
                'title': article.get('title', 'N/A'),
                'content': article.get('description', article.get('content', 'N/A')),
                'url': article.get('url', 'N/A'),
                'source_name': 'NewsAPI',
                'date': article.get('publishedAt', '').split('T')[0] if article.get('publishedAt') else 'N/A'
            })

        # Filter by category if specified
        if category and category.lower() != 'general':
            result = filter_articles_by_category(result, category)

        print(f"Found {len(result)} articles" + (f" in {category}" if category else ""))
        return result

    except requests.exceptions.Timeout:
        print("ERROR: Request to NewsAPI timed out. Check your internet connection.")
        sys.exit(1)
    except requests.exceptions.ConnectionError:
        print("ERROR: Cannot connect to NewsAPI. Check your internet connection.")
        sys.exit(1)
    except requests.exceptions.RequestException as e:
        logger.error(f"NewsAPI request failed: {e}")
        print(f"ERROR: Failed to fetch articles - {str(e)}")
        sys.exit(1)
    except Exception as e:
        logger.error(f"Unexpected error in fetch_articles: {e}")
        print(f"ERROR: Unexpected error - {str(e)}")
        sys.exit(1)


if __name__ == '__main__':
    if len(sys.argv) < 2:
        print("Usage: python src/fetcher.py <topic> [category]")
        print("Categories: technology, business, science, health, sports, entertainment, general")
        sys.exit(1)

    topic = sys.argv[1]
    category = sys.argv[2] if len(sys.argv) > 2 else None
    articles = fetch_articles(topic, category)

    print("\nArticles found:")
    for i, article in enumerate(articles, 1):
        print(f"{i}. {article['title']}")
