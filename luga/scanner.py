import hashlib
import os
from pathlib import Path

from .classifier import classify
from .manifest import connect, old_hash, save

def digest_file(path, block=1024 * 1024):
    digest = hashlib.sha256()
    with open(path, "rb") as stream:
        for chunk in iter(lambda: stream.read(block), b""):
            digest.update(chunk)
    return digest.hexdigest()

def scan(root, db_path):
    root = Path(root).expanduser().resolve()
    if not root.is_dir():
        raise ValueError(f"Not a directory: {root}")

    db = connect(db_path)
    count = hashed = total = 0
    try:
        for base, dirs, names in os.walk(root):
            dirs[:] = [name for name in dirs if name not in {".git", "__pycache__"}]
            for name in names:
                path = Path(base) / name
                try:
                    stat = path.stat()
                    relative = str(path.relative_to(root))
                    total += stat.st_size
                    cached = old_hash(db, relative, stat.st_size, stat.st_mtime_ns)
                    digest = cached if cached else digest_file(path)
                    if not cached:
                        hashed += 1
                    save(db, relative, stat.st_size, stat.st_mtime_ns, digest, classify(relative))
                    count += 1
                    if count % 100 == 0:
                        db.commit()
                        print(f"{count} files inventoried; {total / 1024**3:.2f} GiB")
                except OSError as error:
                    print(f"SKIP {path}: {error}")
        db.commit()
    finally:
        db.close()

    return {"files": count, "hashed_this_run": hashed, "bytes": total}
