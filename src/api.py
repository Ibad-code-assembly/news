import sys
import os
from flask import Flask, jsonify, request
from flask_cors import CORS
from typing import List, Dict

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from fetcher import fetch_articles
from summarizer import summarize_article
from reporter import save_report

app = Flask(__name__)
CORS(app)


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

        # Fetch articles
        articles = fetch_articles(topic)
        total = len(articles)

        # Summarize each article
        summaries: List[Dict[str, str]] = []
        skipped = 0

        for i, article in enumerate(articles, 1):
            title = article.get('title', 'Unknown Title')
            try:
                summary = summarize_article(article)
                summaries.append({
                    'title': title,
                    'url': article.get('url', 'N/A'),
                    'summary': summary
                })
            except SystemExit:
                skipped += 1
                continue
            except Exception:
                skipped += 1
                continue

        # Save report if we have valid summaries
        if not summaries:
            return jsonify({
                'status': 'error',
                'message': f'Failed to summarize articles (skipped {skipped}/{total})'
            }), 500

        filepath = save_report(topic, summaries)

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

    except SystemExit:
        return jsonify({
            'status': 'error',
            'message': 'Error during processing (API/external service unavailable)'
        }), 503
    except Exception as e:
        return jsonify({
            'status': 'error',
            'message': f'Unexpected error: {str(e)}'
        }), 500


@app.route('/api/health', methods=['GET'])
def health() -> tuple:
    """Health check endpoint."""
    return jsonify({'status': 'ok'}), 200


if __name__ == '__main__':
    app.run(debug=True, host='localhost', port=5000)
