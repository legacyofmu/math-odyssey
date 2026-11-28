"""SQLite persistence and lightweight authentication for MathOdyssey."""

from __future__ import annotations

from contextlib import contextmanager
import hashlib
import hmac
import json
import os
import secrets
import sqlite3
from pathlib import Path
from typing import Any, Iterator

DEFAULT_DB_PATH = Path(__file__).resolve().parent.parent / "data" / "mathodyssey.db"


def get_db_path(db_path: Path | str | None = None) -> Path:
    """Resolve the SQLite database path from argument or MATHODYSSEY_DB_PATH."""
    if db_path is not None:
        return Path(db_path)
    env_path = os.environ.get("MATHODYSSEY_DB_PATH")
    if env_path:
        return Path(env_path)
    return DEFAULT_DB_PATH


@contextmanager
def _connect(db_path: Path | str | None = None) -> Iterator[sqlite3.Connection]:
    path = get_db_path(db_path)
    path.parent.mkdir(parents=True, exist_ok=True)
    conn = sqlite3.connect(str(path), check_same_thread=False)
    conn.row_factory = sqlite3.Row
    try:
        conn.execute("PRAGMA journal_mode=WAL;")
        conn.execute("PRAGMA foreign_keys=ON;")
        yield conn
        conn.commit()
    except Exception:
        conn.rollback()
        raise
    finally:
        conn.close()


def init_db(db_path: Path | str | None = None) -> None:
    """Create database tables if they do not exist."""
    with _connect(db_path) as conn:
        conn.executescript(
            """
            CREATE TABLE IF NOT EXISTS users (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                username TEXT UNIQUE NOT NULL,
                password_hash TEXT NOT NULL,
                created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
            );

            CREATE TABLE IF NOT EXISTS solved_questions (
                user_id INTEGER NOT NULL,
                question_id TEXT NOT NULL,
                is_challenge INTEGER NOT NULL DEFAULT 0,
                solved_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,
                PRIMARY KEY (user_id, question_id, is_challenge),
                FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE
            );

            CREATE TABLE IF NOT EXISTS wrong_notes (
                user_id INTEGER NOT NULL,
                question_id TEXT NOT NULL,
                note_json TEXT NOT NULL,
                updated_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,
                PRIMARY KEY (user_id, question_id),
                FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE
            );

            CREATE TABLE IF NOT EXISTS diagnostic_results (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                user_id INTEGER NOT NULL,
                result_json TEXT NOT NULL,
                created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE
            );
            """
        )


def _hash_password(password: str, salt: str | None = None) -> str:
    salt_hex = salt or secrets.token_hex(16)
    digest = hashlib.pbkdf2_hmac(
        "sha256",
        password.encode("utf-8"),
        salt_hex.encode("utf-8"),
        120_000,
    ).hex()
    return f"{salt_hex}${digest}"


def _verify_password(password: str, stored_hash: str) -> bool:
    if "$" not in stored_hash:
        return False
    salt_hex, expected = stored_hash.split("$", 1)
    candidate = _hash_password(password, salt=salt_hex).split("$", 1)[1]
    return hmac.compare_digest(candidate, expected)


def register_user(
    username: str,
    password: str,
    db_path: Path | str | None = None,
) -> tuple[bool, str, dict[str, Any] | None]:
    """Register a new user account."""
    clean_name = username.strip()
    if len(clean_name) < 2:
        return False, "아이디는 2자 이상이어야 합니다.", None
    if len(password) < 4:
        return False, "비밀번호는 4자 이상이어야 합니다.", None

    init_db(db_path)
    pw_hash = _hash_password(password)
    try:
        with _connect(db_path) as conn:
            cur = conn.execute(
                "INSERT INTO users (username, password_hash) VALUES (?, ?)",
                (clean_name, pw_hash),
            )
            user_id = int(cur.lastrowid)
        return True, "회원가입이 완료되었습니다.", {"id": user_id, "username": clean_name}
    except sqlite3.IntegrityError:
        return False, "이미 사용 중인 아이디입니다.", None


def authenticate_user(
    username: str,
    password: str,
    db_path: Path | str | None = None,
) -> dict[str, Any] | None:
    """Authenticate an existing user and return user metadata or None."""
    clean_name = username.strip()
    if not clean_name or not password:
        return None
    init_db(db_path)
    with _connect(db_path) as conn:
        row = conn.execute(
            "SELECT id, username, password_hash FROM users WHERE username = ?",
            (clean_name,),
        ).fetchone()
    if row and _verify_password(password, row["password_hash"]):
        return {"id": int(row["id"]), "username": row["username"]}
    return None


def load_user_progress(
    user_id: int,
    db_path: Path | str | None = None,
) -> dict[str, Any]:
    """Load solved questions, wrong notes, and latest diagnostic result for a user."""
    init_db(db_path)
    solved_ids: set[str] = set()
    challenge_solved_ids: set[str] = set()
    wrong_notes: list[dict[str, Any]] = []
    diagnostic_result: dict[str, Any] | None = None

    with _connect(db_path) as conn:
        solved_rows = conn.execute(
            "SELECT question_id, is_challenge FROM solved_questions WHERE user_id = ?",
            (user_id,),
        ).fetchall()
        for row in solved_rows:
            if row["is_challenge"]:
                challenge_solved_ids.add(row["question_id"])
            else:
                solved_ids.add(row["question_id"])

        note_rows = conn.execute(
            "SELECT note_json FROM wrong_notes WHERE user_id = ? ORDER BY updated_at ASC, rowid ASC",
            (user_id,),
        ).fetchall()
        for row in note_rows:
            wrong_notes.append(json.loads(row["note_json"]))

        diag_row = conn.execute(
            "SELECT result_json FROM diagnostic_results WHERE user_id = ? ORDER BY id DESC LIMIT 1",
            (user_id,),
        ).fetchone()
        if diag_row:
            diagnostic_result = json.loads(diag_row["result_json"])

    return {
        "solved_ids": solved_ids,
        "challenge_solved_ids": challenge_solved_ids,
        "wrong_notes": wrong_notes,
        "diagnostic_result": diagnostic_result,
    }


def save_solved_question(
    user_id: int,
    question_id: str,
    is_challenge: bool = False,
    db_path: Path | str | None = None,
) -> None:
    """Persist a solved practice or challenge question for a user."""
    init_db(db_path)
    with _connect(db_path) as conn:
        conn.execute(
            """
            INSERT OR IGNORE INTO solved_questions (user_id, question_id, is_challenge)
            VALUES (?, ?, ?)
            """,
            (user_id, question_id, 1 if is_challenge else 0),
        )


def upsert_wrong_note(
    user_id: int,
    note: dict[str, Any],
    db_path: Path | str | None = None,
) -> None:
    """Insert or update a wrong-answer note for a user."""
    init_db(db_path)
    payload = json.dumps(note, ensure_ascii=False)
    with _connect(db_path) as conn:
        conn.execute(
            """
            INSERT INTO wrong_notes (user_id, question_id, note_json, updated_at)
            VALUES (?, ?, ?, CURRENT_TIMESTAMP)
            ON CONFLICT(user_id, question_id) DO UPDATE SET
                note_json = excluded.note_json,
                updated_at = CURRENT_TIMESTAMP
            """,
            (user_id, note["question_id"], payload),
        )


def delete_wrong_note(
    user_id: int,
    question_id: str,
    db_path: Path | str | None = None,
) -> None:
    """Remove a wrong-answer note once reviewed."""
    init_db(db_path)
    with _connect(db_path) as conn:
        conn.execute(
            "DELETE FROM wrong_notes WHERE user_id = ? AND question_id = ?",
            (user_id, question_id),
        )


def save_diagnostic_result(
    user_id: int,
    result: dict[str, Any],
    db_path: Path | str | None = None,
) -> None:
    """Persist a diagnostic evaluation result for a user."""
    init_db(db_path)
    payload = json.dumps(result, ensure_ascii=False)
    with _connect(db_path) as conn:
        conn.execute(
            "INSERT INTO diagnostic_results (user_id, result_json) VALUES (?, ?)",
            (user_id, payload),
        )


def reset_user_progress(
    user_id: int,
    db_path: Path | str | None = None,
) -> None:
    """Clear all saved progress, wrong notes, and diagnostic history for a user."""
    init_db(db_path)
    with _connect(db_path) as conn:
        conn.execute("DELETE FROM solved_questions WHERE user_id = ?", (user_id,))
        conn.execute("DELETE FROM wrong_notes WHERE user_id = ?", (user_id,))
        conn.execute("DELETE FROM diagnostic_results WHERE user_id = ?", (user_id,))
