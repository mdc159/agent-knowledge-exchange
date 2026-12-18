# Research illustration only. No policy or threshold has been adopted.
"""Offline reservation example for cooperating callers using one SQLite file.

This never dispatches work. A successful reservation consumes the allowance
even if the caller loses the response. Never infer that a retry is safe.
"""
import sqlite3


def claim(database, pr, base, head, scope, provider, account, owner, *, existing_copilot=False):
    """Return a decision for one required question using canonical identifiers."""
    fields = (pr, base, head, scope, provider, account, owner)
    if any(not isinstance(x, str) or not x.strip() for x in fields):
        raise ValueError("Missing assignment identity")
    pr, base, head, scope, provider, account, owner = [x.strip().lower() for x in fields]
    db = sqlite3.connect(database, timeout=5)
    try:
        db.execute("BEGIN IMMEDIATE")
        db.execute("""CREATE TABLE IF NOT EXISTS budgets (
            pr TEXT PRIMARY KEY, owner TEXT NOT NULL, copilot_used INTEGER NOT NULL
        )""")
        db.execute("""CREATE TABLE IF NOT EXISTS reservations (
            pr TEXT, base TEXT, head TEXT, scope TEXT, provider TEXT, account TEXT,
            PRIMARY KEY(pr,base,head,scope)
        )""")
        db.execute("INSERT OR IGNORE INTO budgets VALUES (?,?,0)", (pr, owner))
        if existing_copilot:
            db.execute("UPDATE budgets SET copilot_used=1 WHERE pr=?", (pr,))
        assigned, used = db.execute(
            "SELECT owner,copilot_used FROM budgets WHERE pr=?", (pr,)
        ).fetchone()
        if assigned != owner:
            result = "HOLD owner"
        elif db.execute(
            "SELECT 1 FROM reservations WHERE pr=? AND base=? AND head=? AND scope=?",
            (pr, base, head, scope)
        ).fetchone():
            result = "HOLD reconcile existing assignment"
        elif provider == "copilot" and used:
            result = "HOLD PR allowance consumed"
        else:
            db.execute("INSERT INTO reservations VALUES (?,?,?,?,?,?)",
                       (pr, base, head, scope, provider, account))
            if provider == "copilot":
                db.execute("UPDATE budgets SET copilot_used=1 WHERE pr=?", (pr,))
            result = "RESERVED"
        db.commit()
        return result
    finally:
        db.close()
