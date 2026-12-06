"""Synthetic claim decisions. Run with python3, without credentials or external services."""
import sqlite3

db = sqlite3.connect(":memory:")
db.row_factory = sqlite3.Row
db.executescript("""
    CREATE TABLE claim (
        id INTEGER PRIMARY KEY, person TEXT, dwelling TEXT, role TEXT,
        status TEXT DEFAULT 'pending', UNIQUE(person, dwelling, role)
    );
    CREATE TABLE evidence (
        ref TEXT PRIMARY KEY, person TEXT, dwelling TEXT, role TEXT, current INTEGER
    );
    CREATE TABLE decision (
        claim_id INTEGER PRIMARY KEY, reviewer TEXT, evidence_ref TEXT, outcome TEXT
    );
    CREATE TABLE relationship (
        person TEXT, dwelling TEXT, role TEXT, scope TEXT, PRIMARY KEY(person,dwelling,role)
    );
""")
# Controlled fixtures stand in for authenticated identities and independently checked evidence.
reviewers = {"reviewer"}
db.executemany("INSERT INTO evidence VALUES (?,?,?,?,?)", [
    ("lease-A", "Maya", "flat-2", "tenant", 1),
    ("lease-B", "Ben", "flat-1", "tenant", 1),
    ("old-lease", "Ben", "flat-2", "tenant", 0),
])


def submit(person, dwelling, role):
    with db:
        db.execute("INSERT INTO claim(person,dwelling,role) VALUES(?,?,?) "
                   "ON CONFLICT(person,dwelling,role) DO NOTHING", (person, dwelling, role))
    return db.execute("SELECT id FROM claim WHERE person=? AND dwelling=? AND role=?",
                      (person, dwelling, role)).fetchone()[0]


def approve(reviewer, claim_id, ref):
    with db:
        claim = db.execute("SELECT * FROM claim WHERE id=?", (claim_id,)).fetchone()
        if reviewer not in reviewers or reviewer == claim["person"]:
            return False
        previous = db.execute("SELECT * FROM decision WHERE claim_id=?", (claim_id,)).fetchone()
        if previous:
            return previous["reviewer"] == reviewer and previous["evidence_ref"] == ref
        subject = (claim["person"], claim["dwelling"], claim["role"])
        evidence = db.execute("SELECT 1 FROM evidence WHERE ref=? AND person=? AND dwelling=? "
                              "AND role=? AND current=1", (ref, *subject)).fetchone()
        if not evidence:
            return False
        db.execute("INSERT INTO decision VALUES(?,?,?,'approved')", (claim_id, reviewer, ref))
        db.execute("UPDATE claim SET status='approved' WHERE id=?", (claim_id,))
        db.execute("INSERT INTO relationship VALUES(?,?,?,'property_record_read')", subject)
        return True


def my_claims(person):
    return [tuple(r) for r in db.execute("SELECT dwelling, role, status FROM claim WHERE person=?", (person,))]


maya = submit("Maya", "flat-2", "tenant")
ben = submit("Ben", "flat-2", "owner")
assert submit("Maya", "flat-2", "tenant") == maya
assert my_claims("Maya") == [("flat-2", "tenant", "pending")]
assert my_claims("Ben") == [("flat-2", "owner", "pending")]
assert not approve("Maya", maya, "lease-A")
assert not approve("reviewer", ben, "lease-A")
assert not approve("reviewer", ben, "lease-B")
assert not approve("reviewer", ben, "old-lease")
assert db.execute("SELECT COUNT(*) FROM relationship").fetchone()[0] == 0
assert approve("reviewer", maya, "lease-A")
assert approve("reviewer", maya, "lease-A")
assert my_claims("Ben") == [("flat-2", "owner", "pending")]
assert my_claims("Maya") == [("flat-2", "tenant", "approved")]
assert [tuple(r) for r in db.execute("SELECT * FROM relationship")] == [
    ("Maya", "flat-2", "tenant", "property_record_read")]
assert db.execute("SELECT COUNT(*) FROM decision").fetchone()[0] == 1
print("PASS: private competing claims, independent review, scoped approval and idempotent replay")
