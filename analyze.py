import sqlite3
from pathlib import Path


def summarize(rows):
    with sqlite3.connect(":memory:") as db:
        db.execute("CREATE TABLE attempts(provider, stage, success, code)")
        db.executemany("INSERT INTO attempts VALUES(?,?,?,?)", rows)
        return db.execute(Path(__file__).with_name("breakdown.sql").read_text()).fetchall()


def sample():
    for provider, stage, errors in [
        ("Atlas", "Refund", ["TIMEOUT"] * 8 + [None, " "]),
        ("Birch", "Contract", ["INVALID"] * 12 + ["UNAVAILABLE"] * 3),
    ]:
        for i in range(100):
            yield provider, stage, int(i >= len(errors)), errors[i] if i < len(errors) else None


if __name__ == "__main__":
    print("Provider | Stage | Code | Hits | Attempts | Rate % | Failure mix %")
    for row in summarize(sample()):
        print(" | ".join(map(str, row)))
