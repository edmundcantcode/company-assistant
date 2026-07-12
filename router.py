# Decides which tool should handle a question, using keyword rules.

SQL_WORDS = ["how many", "count", "list", "ticket", "project", "employee",
             "who works", "team", "open", "active", "status"]

FILE_WORDS = ["where is", "which file", "find the file", "filename", "file for",
              "locate", "checklist"]


def pick_tool(question):
    """Return ('sql' | 'files' | 'docs', reason)."""
    q = question.lower()

    for phrase in FILE_WORDS:
        if phrase in q:
            return "files", f"question contains '{phrase}'"

    for phrase in SQL_WORDS:
        if phrase in q:
            return "sql", f"question contains '{phrase}'"

    return "docs", "no database or file keywords, searching the documents"
