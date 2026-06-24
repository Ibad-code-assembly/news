"""News article categories and filtering."""

from typing import List, Optional

# Available news categories
CATEGORIES = [
    'technology',
    'business',
    'science',
    'health',
    'sports',
    'entertainment',
    'general'
]

# Category to keywords mapping for RSS feed filtering
CATEGORY_KEYWORDS = {
    'technology': ['technology', 'tech', 'software', 'hardware', 'ai', 'artificial intelligence',
                   'crypto', 'blockchain', 'app', 'web', 'programming', 'code', 'algorithm'],
    'business': ['business', 'finance', 'market', 'economy', 'trade', 'commerce', 'company',
                 'investment', 'stock', 'earnings', 'corporate', 'sales'],
    'science': ['science', 'research', 'study', 'discovery', 'physics', 'chemistry', 'biology',
                'space', 'astronomy', 'scientist', 'laboratory', 'experiment'],
    'health': ['health', 'medical', 'medicine', 'disease', 'doctor', 'hospital', 'vaccine',
               'wellness', 'fitness', 'mental health', 'covid', 'pandemic', 'nutrition'],
    'sports': ['sports', 'football', 'basketball', 'baseball', 'soccer', 'hockey', 'game',
               'team', 'player', 'match', 'championship', 'league', 'athletic'],
    'entertainment': ['entertainment', 'movie', 'film', 'music', 'celebrity', 'actor', 'show',
                      'concert', 'award', 'hollywood', 'streaming', 'tv', 'artist'],
    'general': []  # General category includes everything
}

# NewsAPI category parameters (they use different names)
NEWSAPI_CATEGORIES = {
    'technology': 'technology',
    'business': 'business',
    'science': 'science',
    'health': 'health',
    'sports': 'sports',
    'entertainment': 'entertainment',
    'general': 'general'
}

# GNews category parameters
GNEWS_CATEGORIES = {
    'technology': 'TECHNOLOGY',
    'business': 'BUSINESS',
    'science': 'SCIENCE',
    'health': 'HEALTH',
    'sports': 'SPORTS',
    'entertainment': 'ENTERTAINMENT',
    'general': 'GENERAL'
}


def is_valid_category(category: str) -> bool:
    """Check if category is valid."""
    return category.lower() in CATEGORIES


def get_newsapi_category(category: Optional[str]) -> Optional[str]:
    """Get NewsAPI category parameter."""
    if not category:
        return None
    category_lower = category.lower()
    return NEWSAPI_CATEGORIES.get(category_lower)


def get_gnews_category(category: Optional[str]) -> Optional[str]:
    """Get GNews category parameter."""
    if not category:
        return None
    category_lower = category.lower()
    return GNEWS_CATEGORIES.get(category_lower)


def get_category_keywords(category: Optional[str]) -> List[str]:
    """Get keywords for category (for RSS filtering)."""
    if not category:
        return []
    category_lower = category.lower()
    return CATEGORY_KEYWORDS.get(category_lower, [])


def matches_category(article: dict, category: Optional[str]) -> bool:
    """Check if article matches category based on keywords."""
    if not category or category.lower() == 'general':
        return True

    keywords = get_category_keywords(category)
    if not keywords:
        return True

    # Check title and content for keywords
    title = article.get('title', '').lower()
    content = article.get('content', '').lower()

    for keyword in keywords:
        if keyword in title or keyword in content:
            return True

    return False


def filter_articles_by_category(articles: List[dict], category: Optional[str]) -> List[dict]:
    """Filter articles by category."""
    if not category or category.lower() == 'general':
        return articles

    return [article for article in articles if matches_category(article, category)]
