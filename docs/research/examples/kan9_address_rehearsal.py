"""Run with python3. Synthetic discovery model using an empty in-memory SQLite DB."""
import sqlite3

db = sqlite3.connect(":memory:")
db.executescript("""
    CREATE TABLE object(id TEXT PRIMARY KEY, parent TEXT, kind TEXT);
    CREATE TABLE revision(
        id TEXT, version INTEGER, label TEXT, postcode TEXT, live INTEGER,
        delivery TEXT, PRIMARY KEY (id, version)
    );
    CREATE VIEW current_address AS
        SELECT r.* FROM revision r
        WHERE version = (SELECT MAX(version) FROM revision WHERE id = r.id);
    CREATE TABLE claim(person TEXT, id TEXT, status TEXT, PRIMARY KEY(person,id));
    CREATE TABLE grant_record(person TEXT, id TEXT, PRIMARY KEY(person,id));
    CREATE TABLE successor(old_id TEXT, new_id TEXT, PRIMARY KEY(old_id,new_id));
""")


def candidates(postcode, label=None):
    rows = db.execute("""
        SELECT id FROM current_address JOIN object USING(id)
        WHERE postcode = ? AND live = 1 AND kind = 'dwelling'
          AND (? IS NULL OR label = ?) ORDER BY id
    """, (postcode, label, label))
    return [row[0] for row in rows]


def ingest(rows):
    db.executemany("INSERT INTO revision VALUES (?,?,?,?,?,?) "
                   "ON CONFLICT(id,version) DO NOTHING", rows)


def count(table):
    return db.execute("SELECT COUNT(*) FROM " + table).fetchone()[0]


db.executemany("INSERT INTO object VALUES (?,?,?)", [
    ("B", None, "building"), ("F1", "B", "dwelling"),
    ("F2", "B", "dwelling"), ("H", None, "dwelling")
])
initial = [
    ("B", 1, "Elm House", "TEST1", 1, "D1"),
    ("F1", 1, "Flat 1, Elm House", "TEST1", 1, "D1"),
    ("F2", 1, "Flat 2, Elm House", "TEST1", 1, "D1"),
    ("H", 1, "7 Demo Road", "TEST2", 1, "D2")
]
ingest(initial)
assert candidates("TEST1") == ["F1", "F2"]
assert candidates("TEST1", "Flat 2, Elm House") == ["F2"]
assert candidates("UNKNOWN") == []
assert count("grant_record") == 0

ingest([("H", 3, "9 Demo Road", "TEST2", 1, "D2")])
ingest(initial)
ingest([("H", 2, "8 Demo Road", "TEST2", 1, "D2")])
assert count("revision") == 6
assert candidates("TEST2", "9 Demo Road") == ["H"]
assert candidates("TEST2", "7 Demo Road") == []

db.executemany("INSERT INTO claim VALUES (?, 'H', 'pending')", [("A",), ("B",)])
assert count("claim") == 2 and count("grant_record") == 0
# Model an independently authorised decision as setup for the succession case.
db.execute("UPDATE claim SET status='approved' WHERE person='A' AND id='H'")
db.execute("INSERT INTO grant_record VALUES ('A','H')")
ingest([("H", 4, "9 Demo Road", "TEST2", 0, "D2")])
for flat in ("N1", "N2"):
    db.execute("INSERT INTO object VALUES (?,NULL,'dwelling')", (flat,))
    db.execute("INSERT INTO successor VALUES ('H',?)", (flat,))
    ingest([(flat, 1, flat + ", 9 Demo Road", "TEST2", 1, "D2")])
assert candidates("TEST2") == ["N1", "N2"]
assert count("successor") == 2
assert list(db.execute("SELECT * FROM grant_record")) == [("A", "H")]
print("PASS: shared delivery, exact flat, no match, rename, replay, late update, "
      "competing claims and split without inherited access")
