from datetime import date, timedelta

from models import activity_model


def get_weekly_activity():
    today = date.today()
    start = (today - timedelta(days=6)).isoformat()
    progress = 0
    previous = {}
    # 進捗は累計なので、課題ごとの前回値との差分を合計する。
    for task_id, day, value in activity_model.select_progresses(today.isoformat()):
        if day >= start:
            progress += value - previous.get(task_id, 0)
        previous[task_id] = value
    commits, additions, deletions = activity_model.select_commit_total(start, today.isoformat())
    return progress, commits, additions, deletions
