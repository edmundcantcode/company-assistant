# Creates the sample company data: a small SQLite database and a
# handful of policy documents. Run once: python make_mock_data.py

import os
import sqlite3

DB_FILE = "data/company.db"
DOCS_DIR = "data/docs"

EMPLOYEES = [
    ("Amira Hassan", "SAP Consultant", "Finance"),
    ("Jason Lim", "SAP Consultant", "Finance"),
    ("Wei Ling Tan", "Senior Consultant", "Treasury"),
    ("Daniel Ong", "Basis Administrator", "Infrastructure"),
    ("Priya Nair", "Project Manager", "Delivery"),
    ("Marcus Yap", "Junior Consultant", "Finance"),
]

PROJECTS = [
    ("Payment Automation", "Northfield Energy", "active"),
    ("Invoice Workflow Revamp", "OrchidMart", "active"),
    ("Bank Integration Phase 2", "Kembara Logistics", "on hold"),
    ("Year End Support", "Northfield Energy", "completed"),
]

TICKETS = [
    ("Northfield Energy", "Payment run failed", "open", "Amira Hassan"),
    ("Northfield Energy", "Duplicate vendor invoice", "open", "Jason Lim"),
    ("OrchidMart", "Workflow approval stuck", "in progress", "Jason Lim"),
    ("Kembara Logistics", "Bank file rejected", "open", "Wei Ling Tan"),
    ("OrchidMart", "Report timeout", "closed", "Amira Hassan"),
    ("Northfield Energy", "User locked out", "closed", "Daniel Ong"),
]

DOCUMENTS = {
    "leave_policy.md": """# Leave Policy

Full time employees get 18 days of annual leave per year. Leave must be
applied through the HR portal at least 3 working days in advance, except
for emergencies.

Unused leave can be carried forward to the next year, up to a maximum of
5 days. Carried forward days expire at the end of March.

Medical leave is 14 days per year with a clinic or hospital certificate.
""",
    "expense_claims.md": """# Expense Claims

Claims must be submitted before the 25th of each month through the finance
portal, with receipts attached. Claims submitted after the cutoff are paid
the following month.

Mileage is claimable at RM 0.70 per km for travel to client sites.
Meals during outstation work are claimable up to RM 50 per day.

Claims above RM 500 need manager approval before submission.
""",
    "it_security.md": """# IT Security Guidelines

Passwords must be at least 12 characters and changed every 90 days.
Two factor authentication is required for email and the VPN.

Company laptops must not be left unattended at client sites. Lost or
stolen equipment must be reported to IT within 24 hours.

Client data must never be copied to personal devices or personal cloud
storage accounts.
""",
    "onboarding_checklist.md": """# New Joiner Onboarding Checklist

Before day one: laptop prepared by IT, email account created, added to
the team calendar.

Week one: HR induction, security briefing, meet the assigned buddy,
access requested for the project systems.

Month one: first project assignment, probation goals agreed with the
reporting manager.
""",
}


def main():
    os.makedirs(DOCS_DIR, exist_ok=True)

    for filename, content in DOCUMENTS.items():
        with open(os.path.join(DOCS_DIR, filename), "w", encoding="utf-8") as f:
            f.write(content)
    print(f"Wrote {len(DOCUMENTS)} documents to {DOCS_DIR}")

    conn = sqlite3.connect(DB_FILE)
    conn.executescript("""
        DROP TABLE IF EXISTS employees;
        DROP TABLE IF EXISTS projects;
        DROP TABLE IF EXISTS tickets;

        CREATE TABLE employees (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT, role TEXT, team TEXT
        );
        CREATE TABLE projects (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT, client TEXT, status TEXT
        );
        CREATE TABLE tickets (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            client TEXT, subject TEXT, status TEXT, assigned_to TEXT
        );
    """)
    conn.executemany("INSERT INTO employees (name, role, team) VALUES (?, ?, ?)", EMPLOYEES)
    conn.executemany("INSERT INTO projects (name, client, status) VALUES (?, ?, ?)", PROJECTS)
    conn.executemany(
        "INSERT INTO tickets (client, subject, status, assigned_to) VALUES (?, ?, ?, ?)", TICKETS)
    conn.commit()
    conn.close()
    print(f"Created {DB_FILE} with {len(EMPLOYEES)} employees, "
          f"{len(PROJECTS)} projects and {len(TICKETS)} tickets")


if __name__ == "__main__":
    main()
