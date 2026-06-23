import os
import sys
import logging
import requests
from typing import Dict
from dotenv import load_dotenv

# Setup logging
logging.basicConfig(
    level=logging.ERROR,
    format='%(asctime)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

# Load environment variables from .env
load_dotenv()


def summarize_article(article: Dict[str, str]) -> str:
    """
    Send an article to Ollama and get a summary.

    Args:
        article: Dict with keys 'title', 'content', 'url'

    Returns:
        Summary string from Ollama
    """
    try:
        ollama_url = os.getenv('OLLAMA_URL')
        ollama_model = os.getenv('OLLAMA_MODEL')

        if not ollama_url or not ollama_model:
            print("ERROR: OLLAMA_URL or OLLAMA_MODEL not found in .env file")
            sys.exit(1)

        # Extract article content
        title = article.get('title', 'Unknown Title')
        content = article.get('content', '')

        if not content:
            print("ERROR: Article has no content to summarize")
            sys.exit(1)

        # Create summarization prompt
        prompt = f"""Summarize the following news article in 2-3 sentences:

Title: {title}
Content: {content}

Summary:"""

        # Call Ollama API
        url = f"{ollama_url}/api/generate"
        payload = {
            'model': ollama_model,
            'prompt': prompt,
            'stream': False
        }

        response = requests.post(url, json=payload, timeout=120)
        response.raise_for_status()

        data = response.json()

        if 'response' not in data:
            print("ERROR: Invalid response from Ollama - no 'response' field")
            sys.exit(1)

        summary = data['response'].strip()

        if not summary:
            print("ERROR: Ollama returned empty summary")
            sys.exit(1)

        return summary

    except requests.exceptions.Timeout:
        print("ERROR: Request to Ollama timed out. Ollama may be processing slowly or offline.")
        sys.exit(1)
    except requests.exceptions.ConnectionError:
        print("ERROR: Cannot connect to Ollama. Is it running on " + os.getenv('OLLAMA_URL', 'http://localhost:11434') + "?")
        sys.exit(1)
    except requests.exceptions.RequestException as e:
        logger.error(f"Ollama request failed: {e}")
        print(f"ERROR: Failed to call Ollama - {str(e)}")
        sys.exit(1)
    except Exception as e:
        logger.error(f"Unexpected error in summarize_article: {e}")
        print(f"ERROR: Unexpected error - {str(e)}")
        sys.exit(1)


if __name__ == '__main__':
    # Sample article for testing
    sample_article = {
        'title': 'Apple\'s iPhone Camera App Is Getting an AI Upgrade',
        'content': 'Apple announced new AI-powered features coming to the iPhone camera app in iOS 27. The new computational photography enhancements will include better low-light performance, improved portrait mode with better edge detection, and new smart cropping suggestions. These features will be powered by on-device machine learning, keeping user privacy intact.',
        'url': 'https://example.com/article'
    }

    print("Testing summarizer with sample article...")
    print(f"Article: {sample_article['title']}\n")

    summary = summarize_article(sample_article)

    print("Summary:")
    print(summary)
