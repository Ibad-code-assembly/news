import sys
import os
import io
import logging
from contextlib import redirect_stdout, redirect_stderr
from flask import Flask, jsonify, request
from flask_cors import CORS
from typing import List, Dict

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from fetcher import fetch_articles
from summarizer import summarize_article
from reporter import save_report
from categories import CATEGORIES, is_valid_category

app = Flask(__name__)
CORS(app)
logger = logging.getLogger(__name__)


@app.route('/api/summarize', methods=['POST'])
def summarize() -> tuple:
    """
    API endpoint to summarize news articles.

    Expects JSON: {"topic": "string"}
    Returns JSON: {"status": "success|error", "data": {...}, "message": "..."}
    """
    try:
        data = request.get_json()
        if not data or 'topic' not in data:
            return jsonify({
                'status': 'error',
                'message': 'Missing required field: topic'
            }), 400

        topic = data['topic'].strip()
        if not topic:
            return jsonify({
                'status': 'error',
                'message': 'Topic cannot be empty'
            }), 400

        # Get optional category filter
        category = data.get('category')
        if category and not is_valid_category(category):
            return jsonify({
                'status': 'error',
                'message': f'Invalid category: {category}. Valid categories: {", ".join(CATEGORIES)}'
            }), 400

        # Fetch articles (suppress stdout from module)
        try:
            with redirect_stdout(io.StringIO()), redirect_stderr(io.StringIO()):
                articles = fetch_articles(topic, category)
        except SystemExit as e:
            return jsonify({
                'status': 'error',
                'message': 'Failed to fetch articles. Check: NewsAPI key valid, internet connection, topic exists'
            }), 503

        total = len(articles)

        # Summarize each article
        summaries: List[Dict[str, str]] = []
        skipped = 0

        for i, article in enumerate(articles, 1):
            title = article.get('title', 'Unknown Title')
            try:
                with redirect_stdout(io.StringIO()), redirect_stderr(io.StringIO()):
                    summary = summarize_article(article)
                summaries.append({
                    'title': title,
                    'url': article.get('url', 'N/A'),
                    'summary': summary
                })
            except SystemExit:
                logger.warning(f"Skipped article {i}: Ollama error or invalid content")
                skipped += 1
                continue
            except Exception as e:
                logger.error(f"Error summarizing article {i}: {e}")
                skipped += 1
                continue

        # Save report if we have valid summaries
        if not summaries:
            return jsonify({
                'status': 'error',
                'message': f'Failed to summarize articles (skipped {skipped}/{total}). Check: Ollama running, valid article content'
            }), 500

        # Save report (suppress stdout from module)
        try:
            with redirect_stdout(io.StringIO()), redirect_stderr(io.StringIO()):
                filepath = save_report(topic, summaries)
        except SystemExit as e:
            return jsonify({
                'status': 'error',
                'message': 'Failed to save report. Check: /output folder writable'
            }), 500

        return jsonify({
            'status': 'success',
            'data': {
                'topic': topic,
                'total_articles': total,
                'skipped': skipped,
                'report_path': filepath,
                'summaries': summaries
            },
            'message': f'Successfully summarized {len(summaries)} articles'
        }), 200

    except Exception as e:
        logger.error(f"Unexpected error: {e}")
        return jsonify({
            'status': 'error',
            'message': f'Unexpected error: {str(e)}'
        }), 500


@app.route('/api/categories', methods=['GET'])
def get_categories() -> tuple:
    """Get available news categories."""
    return jsonify({
        'status': 'success',
        'data': {'categories': CATEGORIES},
        'message': f'Available categories: {", ".join(CATEGORIES)}'
    }), 200


@app.route('/api/health', methods=['GET'])
def health() -> tuple:
    """Health check endpoint."""
    return jsonify({'status': 'ok'}), 200


if __name__ == '__main__':
    app.run(debug=True, host='localhost', port=5000)
