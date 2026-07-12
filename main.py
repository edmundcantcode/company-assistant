from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from pydantic import BaseModel

import doc_search
import file_lookup
import router
import sql_tool

app = FastAPI(title="Company Assistant")

# built once at startup; rebuild by restarting after adding documents
INDEX = doc_search.build_index()


class Question(BaseModel):
    question: str


@app.post("/ask")
def ask(body: Question):
    question = body.question.strip()
    if not question:
        raise HTTPException(status_code=400, detail="Empty question")

    tool, reason = router.pick_tool(question)

    if tool == "sql":
        result = sql_tool.answer(question)
        if result:
            answer, sql_used = result
            return {"answer": answer, "tool": "sql", "reason": reason,
                    "sources": [{"type": "sql", "detail": sql_used}]}
        # no pattern matched, fall back to searching the documents
        tool, reason = "docs", reason + ", but no database pattern matched"

    if tool == "files":
        matches = file_lookup.lookup(question)
        if matches:
            answer = "Found these files:\n" + "\n".join("- " + m for m in matches)
        else:
            answer = "No matching files found."
        return {"answer": answer, "tool": "files", "reason": reason,
                "sources": [{"type": "file", "detail": m} for m in matches]}

    chunks = doc_search.search(INDEX, question)
    if not chunks:
        return {"answer": "I couldn't find anything about that in the documents.",
                "tool": "docs", "reason": reason, "sources": []}

    answer = "\n\n".join(chunk["text"] for chunk in chunks)
    return {"answer": answer, "tool": "docs", "reason": reason,
            "sources": [{"type": "document", "detail": chunk["file"]} for chunk in chunks]}


@app.get("/")
def home():
    return FileResponse("static/index.html")
