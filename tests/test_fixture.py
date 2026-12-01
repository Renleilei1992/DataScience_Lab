import importlib.util
import sqlite3
import tempfile
import unittest
from pathlib import Path

spec = importlib.util.spec_from_file_location("fixture", Path(__file__).resolve().parents[1] / "labs/001_sql_foundations/setup.py")
fixture = importlib.util.module_from_spec(spec)
spec.loader.exec_module(fixture)

class FixtureTest(unittest.TestCase):
    def test_reproducible_setup(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "test.sqlite3"
            fixture.create_fixture(path)
            fixture.create_fixture(path)
            with sqlite3.connect(path) as db:
                self.assertEqual(db.execute("SELECT COUNT(*) FROM customer").fetchone()[0], 4)
                self.assertEqual(db.execute("PRAGMA foreign_key_check").fetchall(), [])
