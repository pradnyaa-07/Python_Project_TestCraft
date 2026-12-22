import ast
import json
import sqlite3
from pathlib import Path

DB_PATH = Path(__file__).resolve().parent / "questions.db"


def connect_db():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn


def init_db():
    with connect_db() as conn:
        conn.execute("""CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT UNIQUE NOT NULL,
            password TEXT NOT NULL,
            role TEXT NOT NULL CHECK(role IN ('admin','faculty','student'))
        )""")
        conn.execute("""CREATE TABLE IF NOT EXISTS questions (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            question TEXT NOT NULL,
            answer TEXT NOT NULL,
            question_type TEXT NOT NULL,
            options TEXT DEFAULT '[]',
            created_at TEXT DEFAULT CURRENT_TIMESTAMP
        )""")
        cols = [r[1] for r in conn.execute("PRAGMA table_info(questions)").fetchall()]
        if "options" not in cols:
            conn.execute("ALTER TABLE questions ADD COLUMN options TEXT DEFAULT '[]'")
        if "created_at" not in cols:
            conn.execute("ALTER TABLE questions ADD COLUMN created_at TEXT")


def encode_options(options):
    if not options:
        return "[]"
    if isinstance(options, str):
        options = decode_options(options)
    return json.dumps([str(x) for x in options], ensure_ascii=False)


def decode_options(raw):
    """Read current JSON and older Python-list strings saved by previous versions."""
    if not raw:
        return []
    if isinstance(raw, (list, tuple)):
        return [str(x) for x in raw]
    try:
        value = json.loads(raw)
    except (json.JSONDecodeError, TypeError):
        try:
            value = ast.literal_eval(raw)
        except (ValueError, SyntaxError):
            value = [x.strip() for x in str(raw).split(",") if x.strip()]
    if isinstance(value, (list, tuple)):
        return [str(x) for x in value]
    return [str(value)] if value else []


def save_question(question, answer, question_type, options=None):
    with connect_db() as conn:
        cur = conn.execute(
            "INSERT INTO questions (question, answer, question_type, options) VALUES (?, ?, ?, ?)",
            (question.strip(), answer.strip(), question_type, encode_options(options))
        )
        return cur.lastrowid


def get_questions():
    with connect_db() as conn:
        rows = conn.execute(
            "SELECT id, question, answer, question_type, options, created_at FROM questions ORDER BY id DESC"
        ).fetchall()
    return [dict(row) | {"options_list": decode_options(row["options"])} for row in rows]


def delete_question(question_id):
    with connect_db() as conn:
        conn.execute("DELETE FROM questions WHERE id = ?", (question_id,))


def get_question_count():
    with connect_db() as conn:
        return conn.execute("SELECT COUNT(*) FROM questions").fetchone()[0]


def get_users():
    with connect_db() as conn:
        return [dict(r) for r in conn.execute("SELECT id, username, role FROM users ORDER BY id DESC").fetchall()]
