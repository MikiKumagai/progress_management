-- 1. 進捗単位マスタ
CREATE TABLE progress_units (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL
);

-- 2. 進捗形式マスタ
CREATE TABLE progress_types (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL
);

-- 3. 学習課題
CREATE TABLE tasks (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT UNIQUE NOT NULL,
    progress_unit_id INTEGER NOT NULL,
    progress_type_id INTEGER NOT NULL,
    total_count INTEGER NOT NULL,
    progress INTEGER NOT NULL DEFAULT 0,
    active BOOLEAN NOT NULL DEFAULT TRUE,
    is_wordbook BOOLEAN NOT NULL DEFAULT FALSE,
    created_at DATE NOT NULL DEFAULT (DATE('now')),
    FOREIGN KEY (progress_unit_id) REFERENCES progress_units (id),
    FOREIGN KEY (progress_type_id) REFERENCES progress_types (id)
);

-- 4. 進捗記録
CREATE TABLE progresses (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    task_id INTEGER NOT NULL,
    progress_value INTEGER NOT NULL,
    progress_date DATE NOT NULL DEFAULT (DATE('now')),
    FOREIGN KEY (task_id) REFERENCES tasks (id),
    CONSTRAINT unique_task_date UNIQUE (task_id, progress_date)
);

-- 6. 各単語（単語帳の中身）
CREATE TABLE wordbook_entries (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    task_id INTEGER NOT NULL,
    word TEXT NOT NULL,
    meaning TEXT,
    word_learned_at DATE,
    meaning_learned_at DATE,
    FOREIGN KEY (task_id) REFERENCES tasks (id)
);

-- 7. 個人開発
CREATE TABLE projects (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT UNIQUE NOT NULL,
    active BOOLEAN NOT NULL DEFAULT TRUE,
    main_language TEXT NOT NULL,
    created_at DATE NOT NULL DEFAULT (DATE('now'))
);

-- 8. コミット記録
CREATE TABLE commits (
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
