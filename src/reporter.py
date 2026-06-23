import os
import sys
import logging
from typing import List, Dict
from datetime import datetime

# Setup logging
logging.basicConfig(
    level=logging.ERROR,
    format='%(asctime)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)


def save_report(topic: str, summaries: List[Dict[str, str]]) -> str:
    """
    Save article summaries to a report file.

    Args:
        topic: The search topic
        summaries: List of dicts with keys: title, url, summary

    Returns:
        Path to the saved report file
    """
    try:
        # Create /output folder if it doesn't exist
        output_dir = 'output'
        if not os.path.exists(output_dir):
            os.makedirs(output_dir)
            print(f"Created output directory: {output_dir}")

        # Generate filename with timestamp
        now = datetime.now()
        timestamp = now.strftime('%Y%m%d_%H%M%S')
        filename = f"report_{timestamp}.txt"
        filepath = os.path.join(output_dir, filename)

        # Format report content
        report_lines = []
        report_lines.append(f"TOPIC: {topic}")
        report_lines.append(f"DATE: {now.strftime('%Y-%m-%d')}")
        report_lines.append("")

        for i, summary_dict in enumerate(summaries, 1):
            title = summary_dict.get('title', 'Unknown Title')
            url = summary_dict.get('url', 'N/A')
            summary = summary_dict.get('summary', 'No summary available')

            report_lines.append(f"Article {i}: {title}")
            report_lines.append(f"URL: {url}")
            report_lines.append(f"Summary: {summary}")
            report_lines.append("")

        report_content = "\n".join(report_lines)

        # Write to file
        with open(filepath, 'w', encoding='utf-8') as f:
            f.write(report_content)

        print(f"Report saved to: {filepath}")
        return filepath

    except IOError as e:
        logger.error(f"Failed to write report file: {e}")
        print(f"ERROR: Failed to save report - {str(e)}")
        sys.exit(1)
    except Exception as e:
        logger.error(f"Unexpected error in save_report: {e}")
        print(f"ERROR: Unexpected error - {str(e)}")
        sys.exit(1)


if __name__ == '__main__':
    # Test with 2 fake summaries
    test_topic = "artificial intelligence"
    test_summaries = [
        {
            'title': 'Apple\'s iPhone Camera App Is Getting an AI Upgrade in iOS 27',
            'url': 'https://example.com/article1',
            'summary': 'Apple announced new AI-powered features for the iPhone camera app in iOS 27. The new computational photography enhancements include better low-light performance and improved portrait mode. These features will be powered by on-device machine learning, keeping user privacy intact.'
        },
        {
            'title': 'Anthropic: AI could escape human control',
            'url': 'https://example.com/article2',
            'summary': 'Anthropic researchers discussed potential risks of advanced AI systems becoming difficult to control. The paper outlines safety measures needed as AI capabilities increase. The team emphasizes the importance of alignment research to ensure AI systems behave as intended.'
        }
    ]

    print("Testing reporter with 2 sample summaries...\n")
    filepath = save_report(test_topic, test_summaries)

    print("\n" + "="*60)
    print("REPORT FILE CONTENTS:")
    print("="*60 + "\n")

    with open(filepath, 'r', encoding='utf-8') as f:
        print(f.read())
