"""Unit tests for MathOdyssey SQLite authentication and persistence layer."""

from __future__ import annotations

from contextlib import closing
import sqlite3
import tempfile
import unittest
from pathlib import Path

from math_odyssey.db import (
    authenticate_user,
    delete_wrong_note,
    init_db,
    load_user_progress,
    register_user,
    reset_user_progress,
    save_diagnostic_result,
    save_solved_question,
    upsert_wrong_note,
)


class DatabasePersistenceTests(unittest.TestCase):
    def setUp(self) -> None:
        self.tmp_dir = tempfile.TemporaryDirectory()
        self.db_path = Path(self.tmp_dir.name) / "test_mathodyssey.db"
        init_db(self.db_path)

    def tearDown(self) -> None:
        self.tmp_dir.cleanup()

    def test_register_and_authenticate_user(self) -> None:
        ok, _, _ = register_user("a", "1234", db_path=self.db_path)
        self.assertFalse(ok)

        ok, _, _ = register_user("alice", "123", db_path=self.db_path)
        self.assertFalse(ok)

        ok, _, user = register_user("alice", "secret123", db_path=self.db_path)
        self.assertTrue(ok)
        self.assertIsNotNone(user)
        assert user is not None
        self.assertEqual(user["username"], "alice")

        dup_ok, _, _ = register_user("alice", "otherpass", db_path=self.db_path)
        self.assertFalse(dup_ok)

        # Stored password must be hashed, never plaintext
        with closing(sqlite3.connect(self.db_path)) as conn:
            row = conn.execute("SELECT password_hash FROM users WHERE username = 'alice'").fetchone()
            self.assertIsNotNone(row)
            self.assertNotIn("secret123", row[0])

        self.assertIsNotNone(authenticate_user("alice", "secret123", db_path=self.db_path))
        self.assertIsNone(authenticate_user("alice", "wrong", db_path=self.db_path))
        self.assertIsNone(authenticate_user("nobody", "secret123", db_path=self.db_path))

    def test_progress_wrong_notes_and_diagnostic_persistence(self) -> None:
        _, _, u1 = register_user("user1", "pass1234", db_path=self.db_path)
        _, _, u2 = register_user("user2", "pass1234", db_path=self.db_path)
        assert u1 is not None and u2 is not None

        save_solved_question(u1["id"], "mid_algebra_p1", is_challenge=False, db_path=self.db_path)
        save_solved_question(u1["id"], "mid_algebra", is_challenge=True, db_path=self.db_path)

        note = {
            "question_id": "high_limit_p1",
            "module_id": "high_limit",
            "module_title": "1. 함수의 극한과 연속",
            "stage": "고등 수학",
            "question_text": "테스트 문항",
            "chosen_option": "0",
            "correct_option": "4",
            "reason": "부정형 약분 누락",
            "explanation": "인수분해 후 약분",
            "weak_concept_id": "high_limit",
            "weak_concept_title": "고등 수학 · 1. 함수의 극한과 연속",
            "prereq_chain": ["mid_algebra", "mid_linear_fn"],
        }
        upsert_wrong_note(u1["id"], note, db_path=self.db_path)
        upsert_wrong_note(u1["id"], {**note, "chosen_option": "2"}, db_path=self.db_path)

        diag = {"total_correct": 6, "total_questions": 8, "recommended_stage": "대학 기초 수학"}
        save_diagnostic_result(u1["id"], diag, db_path=self.db_path)

        loaded1 = load_user_progress(u1["id"], db_path=self.db_path)
        self.assertEqual(loaded1["solved_ids"], {"mid_algebra_p1"})
        self.assertEqual(loaded1["challenge_solved_ids"], {"mid_algebra"})
        self.assertEqual(len(loaded1["wrong_notes"]), 1)
        self.assertEqual(loaded1["wrong_notes"][0]["chosen_option"], "2")
        self.assertEqual(loaded1["diagnostic_result"]["recommended_stage"], "대학 기초 수학")

        # User isolation check
        loaded2 = load_user_progress(u2["id"], db_path=self.db_path)
        self.assertEqual(loaded2["solved_ids"], set())
        self.assertEqual(loaded2["wrong_notes"], [])
        self.assertIsNone(loaded2["diagnostic_result"])

        delete_wrong_note(u1["id"], "high_limit_p1", db_path=self.db_path)
        self.assertEqual(load_user_progress(u1["id"], db_path=self.db_path)["wrong_notes"], [])

        reset_user_progress(u1["id"], db_path=self.db_path)
        after_reset = load_user_progress(u1["id"], db_path=self.db_path)
        self.assertEqual(after_reset["solved_ids"], set())
        self.assertEqual(after_reset["challenge_solved_ids"], set())
        self.assertIsNone(after_reset["diagnostic_result"])


if __name__ == "__main__":
    unittest.main()
