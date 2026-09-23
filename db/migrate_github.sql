CREATE TABLE IF NOT EXISTS projects (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT UNIQUE NOT NULL,
    main_language TEXT NOT NULL,
    created_at DATE NOT NULL DEFAULT (DATE('now'))
);

CREATE TABLE IF NOT EXISTS commits (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    project_id INTEGER NOT NULL,
    commit_sha TEXT NOT NULL,
    repository TEXT NOT NULL,
    author TEXT NOT NULL,
    committed_at TEXT NOT NULL,
    message TEXT NOT NULL,
    additions INTEGER NOT NULL DEFAULT 0,
    deletions INTEGER NOT NULL DEFAULT 0,
    FOREIGN KEY (project_id) REFERENCES projects (id),
    CONSTRAINT unique_project_sha UNIQUE (project_id, commit_sha)
);
