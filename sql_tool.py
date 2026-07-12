# Answers questions about structured data (employees, projects, tickets)
# by matching the question against a set of known patterns and running
# the matching SQL query. The SQL that was run is returned as the source,
# so every answer can be checked.

import sqlite3

DB_FILE = "data/company.db"


def query(sql, params=()):
    conn = sqlite3.connect(DB_FILE)
    conn.row_factory = sqlite3.Row
    rows = conn.execute(sql, params).fetchall()
    conn.close()
    return [dict(row) for row in rows]


def answer(question):
    """Try to answer the question from the database.

    Returns (answer_text, sql_used) or None if no pattern matches.
    """
    q = question.lower()

    if "how many" in q and "employee" in q:
        sql = "SELECT COUNT(*) AS n FROM employees"
        rows = query(sql)
        return f"There are {rows[0]['n']} employees.", sql

    if "how many" in q and "ticket" in q:
        if "open" in q:
            sql = "SELECT COUNT(*) AS n FROM tickets WHERE status = 'open'"
            rows = query(sql)
            return f"There are {rows[0]['n']} open tickets.", sql
        sql = "SELECT COUNT(*) AS n FROM tickets"
        rows = query(sql)
        return f"There are {rows[0]['n']} tickets in total.", sql

    if "open ticket" in q or ("ticket" in q and "open" in q):
        sql = "SELECT subject, client, assigned_to FROM tickets WHERE status = 'open'"
        rows = query(sql)
        lines = [f"- {r['subject']} ({r['client']}) - assigned to {r['assigned_to']}" for r in rows]
        return "Open tickets:\n" + "\n".join(lines), sql

    if "ticket" in q:
        sql = "SELECT subject, client, status, assigned_to FROM tickets"
        rows = query(sql)
        lines = [f"- {r['subject']} ({r['client']}) - {r['status']}, {r['assigned_to']}" for r in rows]
        return "All tickets:\n" + "\n".join(lines), sql

    if "project" in q:
        if "active" in q:
            sql = "SELECT name, client FROM projects WHERE status = 'active'"
            rows = query(sql)
            lines = [f"- {r['name']} for {r['client']}" for r in rows]
            return "Active projects:\n" + "\n".join(lines), sql
        sql = "SELECT name, client, status FROM projects"
        rows = query(sql)
        lines = [f"- {r['name']} for {r['client']} ({r['status']})" for r in rows]
        return "Projects:\n" + "\n".join(lines), sql

    if "who" in q and ("team" in q or "finance" in q or "treasury" in q):
        for team in ("finance", "treasury", "infrastructure", "delivery"):
            if team in q:
                sql = "SELECT name, role FROM employees WHERE LOWER(team) = ?"
                rows = query(sql, (team,))
                if rows:
                    lines = [f"- {r['name']} ({r['role']})" for r in rows]
                    return f"People in the {team.title()} team:\n" + "\n".join(lines), sql
        return None

    if "employee" in q or "who works" in q or "team member" in q:
        sql = "SELECT name, role, team FROM employees"
        rows = query(sql)
        lines = [f"- {r['name']} - {r['role']}, {r['team']}" for r in rows]
        return "Employees:\n" + "\n".join(lines), sql

    return None
