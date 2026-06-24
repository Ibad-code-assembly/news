import pytest
from src.history import SearchHistory, add_to_history, get_history, clear_history


@pytest.fixture
def history_manager():
    """Create a fresh history manager for each test."""
    return SearchHistory(max_items=10)


class TestSearchHistory:
    """Test search history functionality."""

    def test_add_to_history(self, history_manager):
        """Test adding a search to history."""
        item = history_manager.add(query="climate change")

        assert item['query'] == "climate change"
        assert 'timestamp' in item
        assert history_manager.get_all()[0] == item

    def test_add_multiple_searches(self, history_manager):
        """Test adding multiple searches."""
        history_manager.add(query="climate")
        history_manager.add(query="ai")
        history_manager.add(query="technology")

        history = history_manager.get_all()
        assert len(history) == 3
        assert history[0]['query'] == "technology"  # Most recent first

    def test_most_recent_first(self, history_manager):
        """Test that most recent searches appear first."""
        history_manager.add(query="search1")
        history_manager.add(query="search2")
        history_manager.add(query="search3")

        history = history_manager.get_all()
        assert history[0]['query'] == "search3"
        assert history[1]['query'] == "search2"
        assert history[2]['query'] == "search1"

    def test_no_duplicate_entries(self, history_manager):
        """Test that duplicate searches are removed."""
        history_manager.add(query="climate")
        history_manager.add(query="ai")
        history_manager.add(query="climate")  # Duplicate

        history = history_manager.get_all()
        assert len(history) == 2
        assert history[0]['query'] == "climate"  # Most recent wins

    def test_max_items_limit(self, history_manager):
        """Test that history respects max_items limit."""
        # Add 12 items to a 10-item max history
        for i in range(12):
            history_manager.add(query=f"search{i}")

        history = history_manager.get_all()
        assert len(history) == 10

    def test_clear_history(self, history_manager):
        """Test clearing all history."""
        history_manager.add(query="search1")
        history_manager.add(query="search2")

        assert len(history_manager.get_all()) == 2

        history_manager.clear()

        assert len(history_manager.get_all()) == 0

    def test_get_recent(self, history_manager):
        """Test getting recent history with limit."""
        for i in range(15):
            history_manager.add(query=f"search{i}")

        recent = history_manager.get_recent(limit=5)
        assert len(recent) == 5
        assert recent[0]['query'] == "search14"  # Most recent

    def test_search_with_filters(self, history_manager):
        """Test adding search with filters to history."""
        item = history_manager.add(
            query="climate",
            date_from="2026-01-01",
            date_to="2026-12-31",
            sources=["NewsAPI", "GNews"],
            keywords=["temperature", "global"]
        )

        assert item['query'] == "climate"
        assert item['date_from'] == "2026-01-01"
        assert item['date_to'] == "2026-12-31"
        assert item['sources'] == ["NewsAPI", "GNews"]
        assert item['keywords'] == ["temperature", "global"]

    def test_duplicate_with_same_filters(self, history_manager):
        """Test that searches with same filters are deduplicated."""
        history_manager.add(
            query="climate",
            sources=["NewsAPI"]
        )
        history_manager.add(
            query="climate",
            sources=["NewsAPI"]
        )

        history = history_manager.get_all()
        assert len(history) == 1

    def test_duplicate_with_different_filters(self, history_manager):
        """Test that same query with different filters are NOT deduplicated."""
        history_manager.add(query="climate", sources=["NewsAPI"])
        history_manager.add(query="climate", sources=["GNews"])

        history = history_manager.get_all()
        assert len(history) == 2

    def test_empty_history(self, history_manager):
        """Test behavior on empty history."""
        history = history_manager.get_all()
        assert history == []

    def test_get_recent_with_limit_larger_than_history(self, history_manager):
        """Test get_recent when limit is larger than history size."""
        history_manager.add(query="search1")
        history_manager.add(query="search2")

        recent = history_manager.get_recent(limit=10)
        assert len(recent) == 2


class TestGlobalHistory:
    """Test global history functions."""

    def test_global_add_to_history(self):
        """Test adding to global history."""
        clear_history()  # Start clean
        item = add_to_history(query="test search")

        assert item['query'] == "test search"

    def test_global_get_history(self):
        """Test getting global history."""
        clear_history()
        add_to_history(query="search1")
        add_to_history(query="search2")

        history = get_history()
        assert len(history) == 2

    def test_global_clear_history(self):
        """Test clearing global history."""
        clear_history()
        add_to_history(query="search1")

        assert len(get_history()) == 1

        clear_history()

        assert len(get_history()) == 0

    def test_global_functions_work_together(self):
        """Test that global functions work together."""
        clear_history()

        add_to_history(query="ai")
        add_to_history(query="climate")
        add_to_history(query="technology")

        history = get_history()
        assert len(history) == 3
        assert history[0]['query'] == "technology"

        clear_history()

        assert get_history() == []
