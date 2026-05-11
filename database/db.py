import sqlite3

from werkzeug.security import generate_password_hash

DB_PATH = "expense_tracker.db"


def get_db():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA foreign_keys = ON")
    return conn


def init_db():
    conn = get_db()
    conn.executescript("""
        CREATE TABLE IF NOT EXISTS users (
            id         INTEGER PRIMARY KEY AUTOINCREMENT,
            name       TEXT    NOT NULL,
            email      TEXT    NOT NULL UNIQUE,
            password   TEXT    NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        );

        CREATE TABLE IF NOT EXISTS expenses (
            id          INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id     INTEGER NOT NULL,
            category    TEXT    NOT NULL,
            amount      REAL    NOT NULL,
            date        DATE    NOT NULL,
            description TEXT,
            created_at  TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE
        );
    """)
    conn.commit()
    conn.close()


def seed_db():
    conn = get_db()
    conn.execute(
        "INSERT OR IGNORE INTO users (name, email, password) VALUES (?, ?, ?)",
        ("Demo User", "demo@example.com", generate_password_hash("password123")),
    )
    conn.commit()
    user = conn.execute(
        "SELECT id FROM users WHERE email = ?", ("demo@example.com",)
    ).fetchone()
    conn.executemany(
        "INSERT INTO expenses (user_id, category, amount, date, description) VALUES (?, ?, ?, ?, ?)",
        [
            (user["id"], "Food",      450.00,  "2026-05-01", "Lunch at office canteen"),
            (user["id"], "Transport", 200.00,  "2026-05-03", "Uber to client meeting"),
            (user["id"], "Bills",     1200.00, "2026-05-05", "Electricity bill"),
        ],
    )
    conn.commit()
    conn.close()
