# Company Assistant

A small question-answering service for company data. You ask a question in
plain English and it decides where the answer lives — the database, the
policy documents, or the file system — then answers with its sources shown.

I built the original version of this at work so colleagues could ask things
like "how many open tickets do we have" or "what's the expense claim cutoff"
without knowing where that information is stored. This standalone version
keeps the same idea but uses simple, transparent rules for the routing so
it runs with no API keys, and all sample data is made up.

## How a question flows through it

1. **Router** (`router.py`) — keyword rules decide which tool fits the question.
2. One of three tools answers:
   - **SQL tool** (`sql_tool.py`) — matches the question against known patterns
     (ticket counts, project lists, team members...) and runs the SQL. The query
     it ran is returned as the source.
   - **Document search** (`doc_search.py`) — a mini vector search engine written
     from scratch: every paragraph becomes a word-count vector and the question
     is matched with cosine similarity. Best chunks are returned with the file
     they came from.
   - **File lookup** (`file_lookup.py`) — finds files by name for questions like
     "where is the onboarding checklist".
3. Every answer shows which tool answered, why it was picked, and the sources.

If the SQL tool gets the question but no pattern matches, it falls back to
document search.

## Running it

```
pip install -r requirements.txt
python make_mock_data.py
uvicorn main:app --reload
```

Then open http://127.0.0.1:8000 and ask something, e.g.:

- How many open tickets are there?
- Who is in the finance team?
- How do I claim mileage?
- How much annual leave do I get?
- Where is the onboarding checklist?

## Files

- `main.py` — the API (one endpoint: POST /ask)
- `router.py` — decides which tool handles a question
- `sql_tool.py` — pattern-matched questions over SQLite
- `doc_search.py` — the from-scratch vector search
- `file_lookup.py` — filename search
- `make_mock_data.py` — creates the sample database and documents
- `static/index.html` — the web page
