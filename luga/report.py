from .manifest import connect

def report(path):
    db = connect(path)
    total = db.execute(
        "SELECT COUNT(*), COALESCE(SUM(size), 0) FROM files"
    ).fetchone()
    rows = db.execute(
        "SELECT category, COUNT(*), SUM(size) FROM files GROUP BY category ORDER BY SUM(size) DESC"
    ).fetchall()
    db.close()

    print(f"Files: {total[0]} | Total: {total[1] / 1024**3:.3f} GiB")
    for category, count, size in rows:
        print(f"{category:14} {count:7} files {size / 1024**3:9.3f} GiB")
