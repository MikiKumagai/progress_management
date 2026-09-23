import sqlite3
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]
DB_PATH = PROJECT_ROOT / "db" / "progress.db"

def get_connection():
    return sqlite3.connect(DB_PATH)


def ensure_github_tables():
    """既存の課題・進捗を保持したままGitHub用テーブルを追加する。"""
    conn = get_connection()
    try:
        columns = [column[1] for column in conn.execute("PRAGMA table_info(commits)")]
        if "commit_count" in columns:
            conn.execute("ALTER TABLE commits RENAME TO commits_daily_backup")
        elif "total" in columns:
            conn.execute("ALTER TABLE commits DROP COLUMN total")
        conn.executescript((PROJECT_ROOT / "db/migrate_github.sql").read_text(encoding="utf-8"))
    finally:
        conn.close()
