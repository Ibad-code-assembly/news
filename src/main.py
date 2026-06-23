import sys
import logging
from typing import List, Dict
from fetcher import fetch_articles
from summarizer import summarize_article
from reporter import save_report

# Setup logging
logging.basicConfig(
    level=logging.ERROR,
    format='%(asctime)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)


def main(topic: str) -> None:
    """
    Orchestrate the full news summarization pipeline.

    Args:
        topic: The news topic to search for
    """
    try:
        # Step 1: Fetch articles
        articles = fetch_articles(topic)

        # Step 2: Summarize each article
        summaries: List[Dict[str, str]] = []
        total_articles = len(articles)

        for i, article in enumerate(articles, 1):
            title = article.get('title', 'Unknown Title')
            print(f"Summarizing article {i} of {total_articles}: \"{title}\"")

            summary = summarize_article(article)

            summaries.append({
                'title': title,
                'url': article.get('url', 'N/A'),
                'summary': summary
            })

        # Step 3: Save report
        print()
        filepath = save_report(topic, summaries)

        print("Done!")

    except SystemExit:
        # Allow fetcher, summarizer, reporter to exit on error
        raise
    except Exception as e:
        logger.error(f"Unexpected error in main: {e}")
        print(f"ERROR: Unexpected error - {str(e)}")
        sys.exit(1)


if __name__ == '__main__':
    if len(sys.argv) < 2:
        print("Usage: python src/main.py --topic <topic>")
        sys.exit(1)

    # Parse command line arguments
    if sys.argv[1] == '--topic' and len(sys.argv) > 2:
        topic = sys.argv[2]
    else:
        print("Usage: python src/main.py --topic <topic>")
        sys.exit(1)

    main(topic)
