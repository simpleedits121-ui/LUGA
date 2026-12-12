import sqlite3

SCHEMA = """
CREATE TABLE IF NOT EXISTS files (
    path TEXT PRIMARY KEY,
    size INTEGER NOT NULL,
    mtime_ns INTEGER NOT NULL,
    sha256 TEXT,
    category TEXT NOT NULL
);
"""

def connect(path):
    db = sqlite3.connect(path)
    db.executescript(SCHEMA)
    db.commit()
    return db

def old_hash(db, path, size, mtime):
    row = db.execute(
        "SELECT size, mtime_ns, sha256 FROM files WHERE path = ?", (path,)
    ).fetchone()
    return row[2] if row and row[0] == size and row[1] == mtime else None

def save(db, path, size, mtime, digest, category):
    db.execute(
        """INSERT INTO files VALUES (?, ?, ?, ?, ?)
        ON CONFLICT(path) DO UPDATE SET
        size=excluded.size, mtime_ns=excluded.mtime_ns,
        sha256=excluded.sha256, category=excluded.category""",
        (path, size, mtime, digest, category),
    )
