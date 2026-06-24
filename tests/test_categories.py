import pytest
from src.categories import (
    CATEGORIES,
    is_valid_category,
    get_newsapi_category,
    get_gnews_category,
    get_category_keywords,
    matches_category,
    filter_articles_by_category
)


@pytest.fixture
def sample_articles():
    """Sample articles for category testing."""
    return [
        {
            'title': 'AI Breakthrough in Machine Learning',
            'content': 'New artificial intelligence model shows promising results in technology research',
            'source_name': 'NewsAPI',
            'url': 'https://example.com/1'
        },
        {
            'title': 'Stock Market Hits Record High',
            'content': 'Business sector experiences strong growth in financial markets',
            'source_name': 'NewsAPI',
            'url': 'https://example.com/2'
        },
        {
            'title': 'Scientists Discover New Species',
            'content': 'Researchers announce major scientific discovery in remote forest',
            'source_name': 'NewsAPI',
            'url': 'https://example.com/3'
        },
        {
            'title': 'New Health Guidelines Released',
            'content': 'Medical professionals provide updated health recommendations',
            'source_name': 'NewsAPI',
            'url': 'https://example.com/4'
        },
        {
            'title': 'Championship Game Tomorrow',
            'content': 'Top sports teams prepare for upcoming athletic competition',
            'source_name': 'NewsAPI',
            'url': 'https://example.com/5'
        }
    ]


class TestCategoryValidation:
    """Test category validation functions."""

    def test_valid_categories(self):
        """Test that all defined categories are valid."""
        for category in CATEGORIES:
            assert is_valid_category(category)

    def test_invalid_category(self):
        """Test that invalid categories are rejected."""
        assert not is_valid_category('invalid')
        assert not is_valid_category('crypto')
        assert not is_valid_category('')

    def test_case_insensitive_validation(self):
        """Test that validation is case-insensitive."""
        assert is_valid_category('TECHNOLOGY')
        assert is_valid_category('Business')
        assert is_valid_category('SCIENCE')

    def test_all_defined_categories(self):
        """Test all defined categories."""
        expected = [
            'technology', 'business', 'science',
            'health', 'sports', 'entertainment', 'general'
        ]
        assert CATEGORIES == expected


class TestCategoryMapping:
    """Test category to API parameter mapping."""

    def test_newsapi_category_mapping(self):
        """Test NewsAPI category mapping."""
        assert get_newsapi_category('technology') == 'technology'
        assert get_newsapi_category('business') == 'business'
        assert get_newsapi_category('science') == 'science'
        assert get_newsapi_category('health') == 'health'
        assert get_newsapi_category('sports') == 'sports'
        assert get_newsapi_category('entertainment') == 'entertainment'
        assert get_newsapi_category('general') == 'general'

    def test_newsapi_category_case_insensitive(self):
        """Test that NewsAPI mapping is case-insensitive."""
        assert get_newsapi_category('TECHNOLOGY') == 'technology'
        assert get_newsapi_category('Business') == 'business'

    def test_newsapi_invalid_category(self):
        """Test that invalid categories return None."""
        assert get_newsapi_category('invalid') is None
        assert get_newsapi_category('') is None

    def test_gnews_category_mapping(self):
        """Test GNews category mapping."""
        assert get_gnews_category('technology') == 'TECHNOLOGY'
        assert get_gnews_category('business') == 'BUSINESS'
        assert get_gnews_category('science') == 'SCIENCE'
        assert get_gnews_category('health') == 'HEALTH'
        assert get_gnews_category('sports') == 'SPORTS'
        assert get_gnews_category('entertainment') == 'ENTERTAINMENT'
        assert get_gnews_category('general') == 'GENERAL'

    def test_gnews_category_case_insensitive(self):
        """Test that GNews mapping is case-insensitive."""
        assert get_gnews_category('TECHNOLOGY') == 'TECHNOLOGY'
        assert get_gnews_category('Business') == 'BUSINESS'

    def test_gnews_invalid_category(self):
        """Test that invalid categories return None."""
        assert get_gnews_category('invalid') is None


class TestCategoryKeywords:
    """Test category keyword retrieval."""

    def test_technology_keywords(self):
        """Test technology category keywords."""
        keywords = get_category_keywords('technology')
        assert 'technology' in keywords
        assert 'ai' in keywords
        assert 'software' in keywords
        assert len(keywords) > 0

    def test_business_keywords(self):
        """Test business category keywords."""
        keywords = get_category_keywords('business')
        assert 'business' in keywords
        assert 'finance' in keywords
        assert 'market' in keywords

    def test_science_keywords(self):
        """Test science category keywords."""
        keywords = get_category_keywords('science')
        assert 'science' in keywords
        assert 'research' in keywords
        assert 'discovery' in keywords

    def test_health_keywords(self):
        """Test health category keywords."""
        keywords = get_category_keywords('health')
        assert 'health' in keywords
        assert 'medical' in keywords
        assert 'vaccine' in keywords

    def test_sports_keywords(self):
        """Test sports category keywords."""
        keywords = get_category_keywords('sports')
        assert 'sports' in keywords
        assert 'football' in keywords
        assert 'game' in keywords

    def test_entertainment_keywords(self):
        """Test entertainment category keywords."""
        keywords = get_category_keywords('entertainment')
        assert 'entertainment' in keywords
        assert 'movie' in keywords
        assert 'music' in keywords

    def test_general_keywords(self):
        """Test general category has no keywords."""
        keywords = get_category_keywords('general')
        assert keywords == []

    def test_no_category_keywords(self):
        """Test that no category returns empty keywords."""
        assert get_category_keywords(None) == []


class TestCategoryMatching:
    """Test category matching for articles."""

    def test_matches_technology(self):
        """Test matching technology articles."""
        article = {
            'title': 'AI Technology Advance',
            'content': 'New software development'
        }
        assert matches_category(article, 'technology')

    def test_matches_business(self):
        """Test matching business articles."""
        article = {
            'title': 'Stock Market Update',
            'content': 'Business sector growth'
        }
        assert matches_category(article, 'business')

    def test_matches_science(self):
        """Test matching science articles."""
        article = {
            'title': 'Research Discovery',
            'content': 'Scientists announce findings'
        }
        assert matches_category(article, 'science')

    def test_matches_health(self):
        """Test matching health articles."""
        article = {
            'title': 'Medical Breakthrough',
            'content': 'Health guidelines released'
        }
        assert matches_category(article, 'health')

    def test_matches_sports(self):
        """Test matching sports articles."""
        article = {
            'title': 'Championship Game',
            'content': 'Sports teams compete'
        }
        assert matches_category(article, 'sports')

    def test_matches_entertainment(self):
        """Test matching entertainment articles."""
        article = {
            'title': 'Movie Release',
            'content': 'New film starring celebrities'
        }
        assert matches_category(article, 'entertainment')

    def test_no_match(self):
        """Test article that doesn't match category."""
        article = {
            'title': 'Breakfast Recipe',
            'content': 'How to cook eggs'
        }
        assert not matches_category(article, 'technology')

    def test_general_matches_all(self):
        """Test that general category matches all articles."""
        article = {'title': 'Random Article', 'content': 'Random content'}
        assert matches_category(article, 'general')

    def test_no_category_matches(self):
        """Test that no category matches all articles."""
        article = {'title': 'Any Article', 'content': 'Any content'}
        assert matches_category(article, None)

    def test_case_insensitive_matching(self):
        """Test that matching is case-insensitive."""
        article = {'title': 'TECHNOLOGY ADVANCE', 'content': 'AI BREAKTHROUGH'}
        assert matches_category(article, 'technology')

    def test_keyword_in_content(self):
        """Test that keywords in content are matched."""
        article = {
            'title': 'Random Title',
            'content': 'Article about software development'
        }
        assert matches_category(article, 'technology')

    def test_keyword_in_title(self):
        """Test that keywords in title are matched."""
        article = {
            'title': 'Science Research Study',
            'content': 'Unrelated content'
        }
        assert matches_category(article, 'science')


class TestCategoryFiltering:
    """Test filtering articles by category."""

    def test_filter_by_technology(self, sample_articles):
        """Test filtering to technology articles."""
        filtered = filter_articles_by_category(sample_articles, 'technology')
        assert len(filtered) >= 1
        assert any('AI' in article['title'] or 'AI' in article['content'] for article in filtered)

    def test_filter_by_business(self, sample_articles):
        """Test filtering to business articles."""
        filtered = filter_articles_by_category(sample_articles, 'business')
        assert len(filtered) >= 1
        assert any('Stock' in article['title'] or 'Business' in article['content'] for article in filtered)

    def test_filter_by_science(self, sample_articles):
        """Test filtering to science articles."""
        filtered = filter_articles_by_category(sample_articles, 'science')
        assert len(filtered) >= 1
        assert any('Scientists' in article['title'] or 'scientific' in article['content'] for article in filtered)

    def test_filter_by_health(self, sample_articles):
        """Test filtering to health articles."""
        filtered = filter_articles_by_category(sample_articles, 'health')
        assert len(filtered) >= 1
        assert any('Health' in article['title'] or 'Medical' in article['content'] for article in filtered)

    def test_filter_by_sports(self, sample_articles):
        """Test filtering to sports articles."""
        filtered = filter_articles_by_category(sample_articles, 'sports')
        assert len(filtered) >= 1
        assert any('Championship' in article['title'] or 'sports' in article['content'] for article in filtered)

    def test_filter_no_category(self, sample_articles):
        """Test that no category returns all articles."""
        filtered = filter_articles_by_category(sample_articles, None)
        assert len(filtered) == len(sample_articles)

    def test_filter_general_category(self, sample_articles):
        """Test that general category returns all articles."""
        filtered = filter_articles_by_category(sample_articles, 'general')
        assert len(filtered) == len(sample_articles)

    def test_filter_empty_results(self, sample_articles):
        """Test filtering with no matching articles."""
        articles = [
            {
                'title': 'Recipe for Cookies',
                'content': 'How to bake delicious cookies'
            }
        ]
        filtered = filter_articles_by_category(articles, 'technology')
        assert len(filtered) == 0

    def test_filter_returns_copy(self, sample_articles):
        """Test that filtering returns a copy, not modifying original."""
        original_length = len(sample_articles)
        filtered = filter_articles_by_category(sample_articles, 'technology')
        assert len(sample_articles) == original_length
