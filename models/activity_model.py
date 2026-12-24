"""TOP画面に表示する期間内の合計。"""

from services.db import get_connection


def select_progresses(end_date):
    conn = get_connection()
    rows = conn.execute("""
        SELECT task_id, progress_date, progress_value FROM progresses
        WHERE progress_date <= ? ORDER BY task_id, progress_date
    """, (end_date,)).fetchall()
    conn.close()
    return rows


def select_commit_total(start_date, end_date):
    conn = get_connection()
    totals = conn.execute("""
        SELECT COUNT(*),
               COALESCE(SUM(additions), 0),
               COALESCE(SUM(deletions), 0)
        FROM commits
        WHERE date(committed_at, '+9 hours') BETWEEN ? AND ?
    """, (start_date, end_date)).fetchone()
    conn.close()
    return totals
