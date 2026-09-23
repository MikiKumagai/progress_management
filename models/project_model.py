from services.db import get_connection


def save_commits(name, language, commits):
    """コミットごとに保存。同じリポジトリの同じSHAは上書きする。"""
    conn = get_connection()
    try:
        with conn:
            conn.execute("""
                INSERT INTO projects (name, main_language) VALUES (?, ?)
                ON CONFLICT(name) DO UPDATE SET main_language = excluded.main_language
            """, (name, language))
            project_id = conn.execute("SELECT id FROM projects WHERE name = ?", (name,)).fetchone()[0]
            for commit in commits:
                info = commit["commit"]
                stats = commit["stats"]
                conn.execute("""
                    INSERT INTO commits (
                        project_id, commit_sha, repository, author, committed_at,
                        message, additions, deletions
                    ) VALUES (?, ?, ?, ?, ?, ?, ?, ?)
                    ON CONFLICT(project_id, commit_sha)
                    DO UPDATE SET repository = excluded.repository,
                                  author = excluded.author,
                                  committed_at = excluded.committed_at,
                                  message = excluded.message,
                                  additions = excluded.additions,
                                  deletions = excluded.deletions
                """, (project_id, commit["sha"], name, info["author"]["name"],
                      info["committer"]["date"], info["message"],
                      stats["additions"], stats["deletions"]))
    finally:
        conn.close()
