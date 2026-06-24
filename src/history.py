import logging
from typing import List, Dict
from datetime import datetime

logger = logging.getLogger(__name__)


class SearchHistory:
    """In-memory search history manager."""

    def __init__(self, max_items: int = 10):
        """
        Initialize search history.

        Args:
            max_items: Maximum number of items to keep in history
        """
        self.max_items = max_items
        self.history: List[Dict[str, str]] = []

    def add(self, query: str, date_from: str = None, date_to: str = None,
            sources: List[str] = None, keywords: List[str] = None) -> Dict:
        """
        Add a search to history.

        Args:
            query: Search query
            date_from: Optional start date
            date_to: Optional end date
            sources: Optional source filters
            keywords: Optional keyword filters

        Returns:
            Search history item
        """
        # Create history item
        item = {
            'query': query,
            'date_from': date_from,
            'date_to': date_to,
            'sources': sources,
            'keywords': keywords,
            'timestamp': datetime.utcnow().isoformat()
        }

        # Remove duplicate if exists (most recent wins)
        self.history = [h for h in self.history
                       if not (h['query'] == query and
                              h['date_from'] == date_from and
                              h['date_to'] == date_to and
                              h['sources'] == sources)]

        # Add to front (most recent first)
        self.history.insert(0, item)

        # Keep only max_items
        self.history = self.history[:self.max_items]

        logger.info(f"Added to search history: {query}")
        return item

    def get_all(self) -> List[Dict]:
        """
        Get all search history items.

        Returns:
            List of search history items (most recent first)
        """
        return self.history.copy()

    def clear(self) -> bool:
        """
        Clear all search history.

        Returns:
            True if cleared successfully
        """
        self.history.clear()
        logger.info("Cleared search history")
        return True

    def get_recent(self, limit: int = 10) -> List[Dict]:
        """
        Get recent search history items.

        Args:
            limit: Maximum number of items to return

        Returns:
            List of recent search items
        """
        return self.history[:limit]


# Global history instance
_history = SearchHistory()


def add_to_history(query: str, date_from: str = None, date_to: str = None,
                   sources: List[str] = None, keywords: List[str] = None) -> Dict:
    """Add a search to global history."""
    return _history.add(query, date_from, date_to, sources, keywords)


def get_history() -> List[Dict]:
    """Get all search history."""
    return _history.get_all()


def clear_history() -> bool:
    """Clear all search history."""
    return _history.clear()


def get_recent_history(limit: int = 10) -> List[Dict]:
    """Get recent search history."""
    return _history.get_recent(limit)
