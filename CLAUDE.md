\# Project: Smart News Summarizer



\## What This Does

Fetches top news articles on a topic the user chooses,

sends each article to Ollama for summarization,

and saves a clean summary report to /output folder.



\## How It Works (Pipeline)

User gives topic → fetch news articles → 

Ollama summarizes each → save report to /output



\## Tech Stack

\- Language: Python 3.8+

\- News fetching: requests library + NewsAPI

\- AI Summarization: Ollama (llama3 model)

\- Output: plain text report saved to /output



\## File Structure

src/

&#x20; fetcher.py      → fetches news articles from NewsAPI

&#x20; summarizer.py   → sends articles to Ollama for summary

&#x20; reporter.py     → formats and saves the final report

&#x20; main.py         → orchestrates the full pipeline

tests/

&#x20; test\_fetcher.py

&#x20; test\_summarizer.py

output/           → generated reports saved here

logs/             → log files saved here

.env              → API keys (never commit this)

requirements.txt  → Python libraries needed



\## Environment Variables (in .env)

NEWS\_API\_KEY      → from newsapi.org (free account)

OLLAMA\_URL        → http://localhost:11434

OLLAMA\_MODEL      → llama3



\## Step Contracts (what each file receives and returns)

fetcher.py:     receives topic string

&#x20;               → returns list of articles

&#x20;                 \[{"title": "...", "content": "...", "url": "..."}]



summarizer.py:  receives single article dict

&#x20;               → returns summary string



reporter.py:    receives list of summaries

&#x20;               → saves report to /output/report\_YYYYMMDD\_HHMMSS.txt

&#x20;               → returns saved filepath



main.py:        receives topic from command line argument

&#x20;               → calls fetcher → summarizer → reporter

&#x20;               → prints progress at each step



\## Rules Claude Must Always Follow

\- Never hardcode API keys anywhere

\- Always use os.getenv() to read from .env

\- Always use python-dotenv to load .env file

\- Every function must have try/except error handling

\- Every error must be printed clearly to user

\- Create /output and /logs folders if they don't exist

\- Print progress so user knows what's happening:

&#x20; "Fetching articles about \[topic]..."

&#x20; "Summarizing article 1 of 5..."

&#x20; "Report saved to output/report\_xxx.txt"

\- If Ollama is offline: print clear error and exit

\- If NewsAPI fails: print clear error and exit

\- Maximum 5 articles per run (keep it simple)



\## Code Style Rules

\- Use type hints on all functions

\- Write a docstring for every function

\- Use snake\_case for all variable and function names

\- Use logger for errors, print() for user progress messages



\## What "Done" Looks Like

User runs:

&#x20; python src/main.py --topic "artificial intelligence"



They see:

&#x20; Fetching articles about artificial intelligence...

&#x20; Found 5 articles

&#x20; Summarizing article 1 of 5: "AI Breakthrough in..."

&#x20; Summarizing article 2 of 5: "Google Releases..."

&#x20; Summarizing article 3 of 5: "The Future of..."

&#x20; Summarizing article 4 of 5: "AI Safety Concerns..."

&#x20; Summarizing article 5 of 5: "OpenAI Announces..."

&#x20; 

&#x20; Report saved to: output/report\_20260623\_143022.txt

&#x20; Done!



The report file contains:

&#x20; TOPIC: artificial intelligence

&#x20; DATE: 2026-06-23

&#x20; 

&#x20; Article 1: AI Breakthrough in...

&#x20; URL: https://...

&#x20; Summary: \[2-3 sentence summary]

&#x20; 

&#x20; Article 2: ...



\## Phases

Phase 1: Build fetcher.py (get news articles)

Phase 2: Build summarizer.py (Ollama integration)

Phase 3: Build reporter.py (save report)

Phase 4: Build main.py (wire everything together)

Phase 5: Add tests

