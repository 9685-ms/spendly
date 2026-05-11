# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Commands

```bash
# Run the app
python app.py                  # starts on http://localhost:5001

# Run all tests
pytest

# Run a single test file
pytest tests/test_auth.py

# Run a single test
pytest tests/test_auth.py::test_register_success

# Install dependencies
pip install -r requirements.txt
```

## Architecture

This is a Flask + SQLite expense tracker called **Spendly**. All server-side logic lives in `app.py`. There is no ORM — raw SQLite via the standard `sqlite3` module.

**Database layer** (`database/db.py`):
- `get_db()` — returns a SQLite connection with `row_factory = sqlite3.Row` and foreign keys enabled
- `init_db()` — creates tables with `CREATE TABLE IF NOT EXISTS`
- `seed_db()` — inserts sample data for development
- The database file is `expense_tracker.db` (git-ignored)

**Auth pattern**: Session-based auth using Flask's signed cookie session (`app.secret_key`). A logged-in user's ID is stored in `session['user_id']`. Routes that require login check for this key and redirect to `/login` if absent.

**Template structure**: All templates extend `base.html`. The base includes the navbar (always visible) and conditionally shows auth links vs. user links depending on session state. The `{% if error %}` block in auth templates renders server-side validation errors passed via `render_template(..., error="...")`.

**Planned route map** (stub → implementation steps):
| Route | Step |
|---|---|
| `POST /register`, `POST /login` | Step 2–3 |
| `GET /logout` | Step 3 |
| `GET /profile` | Step 4 |
| `GET /expenses`, `POST /expenses/add` | Steps 5–7 |
| `POST /expenses/<id>/edit`, `POST /expenses/<id>/delete` | Steps 8–9 |

Forms POST to their own URL (e.g. `<form method="POST" action="/register">`), so GET renders the form and POST handles submission on the same route using `request.method`.
