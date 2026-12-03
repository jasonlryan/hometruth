"""KAN-8 discovery only: proposed relational contract, not application storage.
Run with Python 3; all data are fictional and SQLite is ephemeral.
"""
import json
import sqlite3
import unittest

SCHEMA = """
PRAGMA foreign_keys=ON;
CREATE TABLE home(id INTEGER PRIMARY KEY);
CREATE TABLE person(id INTEGER PRIMARY KEY);
CREATE TABLE relationship(home INTEGER, person INTEGER, status TEXT, starts TEXT,
 ends TEXT, PRIMARY KEY(home,person), FOREIGN KEY(home) REFERENCES home(id),
 FOREIGN KEY(person) REFERENCES person(id));
CREATE TABLE issue(home INTEGER, id TEXT, description TEXT, lifecycle TEXT,
 PRIMARY KEY(home,id), FOREIGN KEY(home) REFERENCES home(id));
CREATE TABLE source(home INTEGER, id TEXT, controller INTEGER, author TEXT,
 source_date TEXT, revision INTEGER, active INTEGER, excerpt TEXT,
 PRIMARY KEY(home,id), FOREIGN KEY(home) REFERENCES home(id),
 FOREIGN KEY(controller) REFERENCES person(id));
CREATE TABLE grant_read(home INTEGER, source TEXT, person INTEGER, purpose TEXT,
 active INTEGER, PRIMARY KEY(home,source,person,purpose),
 FOREIGN KEY(home,source) REFERENCES source(home,id));
CREATE TABLE assertion(home INTEGER, id TEXT, source TEXT, source_revision INTEGER,
 kind TEXT, statement TEXT, event_date TEXT, recorded_at TEXT, status TEXT,
 supersedes TEXT, correction_reason TEXT, PRIMARY KEY(home,id),
 FOREIGN KEY(home,source) REFERENCES source(home,id),
 FOREIGN KEY(home,supersedes) REFERENCES assertion(home,id));
CREATE TABLE issue_link(home INTEGER, issue TEXT, assertion TEXT, role TEXT
 CHECK(role IN ('observation','context','reported_cause','contradiction','completion')),
 actor INTEGER, reviewed_at TEXT, basis TEXT, review TEXT,
 PRIMARY KEY(home,issue,assertion), FOREIGN KEY(home,issue) REFERENCES issue(home,id),
 FOREIGN KEY(home,assertion) REFERENCES assertion(home,id),
 FOREIGN KEY(actor) REFERENCES person(id));
"""


def fixture():
    db = sqlite3.connect(':memory:')
    db.row_factory = sqlite3.Row
    db.executescript(SCHEMA)
    db.executemany('INSERT INTO home VALUES (?)', [(1,), (2,)])
    db.executemany('INSERT INTO person VALUES (?)', [(7,), (8,), (9,)])
    db.executemany('INSERT INTO relationship VALUES (?,?,?,?,?)',
                   [(h, u, 'active', '2026-01-01', None)
                    for h, u in [(1, 7), (2, 7), (1, 8), (1, 9)]])
    for id_, description in [('roof', 'Rear roof condition'),
                             ('incident', 'Kitchen water entry investigation')]:
        db.execute('INSERT INTO issue VALUES (?,?,?,?)', (1, id_, description, 'open'))
    # Source dates and event dates deliberately differ. Author is asserted fixture
    # attribution, never inferred from uploader identity or authenticated here.
    records = [
        ('roof-owner', 1, 'Owner A', '2026-02-02', '2026-02-01', 'report',
         'Owner reports damp ceiling; roof damage unconfirmed.', 'reported', None),
        ('roof-inspect', 1, 'Inspector B', '2026-02-05', '2026-02-04', 'inspection',
         'Inspector reports broken rear tile.', 'reported', None),
        ('roof-correct', 1, 'Inspector B', '2026-02-07', '2026-02-04', 'inspection',
         'Correction: tile intact; failed flashing observed.', 'reported', 'roof-inspect'),
        ('roof-repair', 1, 'Contractor C', '2026-02-12', '2026-02-11', 'completion',
         'Contractor records flashing repair complete; payment and future performance unverified.', 'reported', None),
        ('roof-decoy', 1, 'Contractor C', '2026-02-12', '2026-02-11', 'completion',
         'Front porch flashing repair complete.', 'reported', None),
        ('street', 1, 'Utility D', '2026-03-03', '2026-03-01', 'context',
         'Utility reports street-main leak outside home; no statement of internal flooding.', 'reported', None),
        ('flood', 1, 'Owner A', '2026-03-04', '2026-03-01', 'occurrence',
         'Owner reports water entered kitchen. Cause unknown.', 'reported', None),
        ('owner-cause', 1, 'Owner A', '2026-03-04', None, 'cause',
         'Owner suspects street main caused kitchen water entry.', 'disputed', None),
        ('utility-cause', 1, 'Utility D', '2026-03-06', '2026-03-01', 'cause',
         'Utility says main leak did not reach property boundary.', 'disputed', None),
        ('utility-correct', 1, 'Utility D', '2026-03-08', '2026-03-01', 'cause',
         'Utility corrects boundary statement: water reached boundary; internal entry unestablished.', 'reported', 'utility-cause'),
        ('incident-decoy', 1, 'Owner A', '2026-03-04', '2026-03-01', 'occurrence',
         'Garden hose leaked near kitchen; separate occurrence.', 'reported', None),
        ('other-home', 2, 'Owner A', '2026-03-04', '2026-03-01', 'occurrence',
         'Water entered kitchen at second home.', 'reported', None),
    ]
    for id_, home, author, source_date, event, kind, statement, status, old in records:
        db.execute('INSERT INTO source VALUES (?,?,?,?,?,?,?,?)',
                   (home, id_, 7, author, source_date, 1, 1, statement))
        db.execute('INSERT INTO assertion VALUES (?,?,?,?,?,?,?,?,?,?,?)',
                   (home, id_, id_, 1, kind, statement, event, source_date,
                    status, old, 'Source author corrected prior statement' if old else None))
    links = [('roof', 'roof-owner', 'observation'), ('roof', 'roof-inspect', 'observation'),
             ('roof', 'roof-correct', 'contradiction'), ('roof', 'roof-repair', 'completion'),
             ('incident', 'street', 'context'), ('incident', 'flood', 'observation'),
             ('incident', 'owner-cause', 'reported_cause'),
             ('incident', 'utility-cause', 'contradiction'),
             ('incident', 'utility-correct', 'contradiction')]
    db.executemany('INSERT INTO issue_link VALUES (?,?,?,?,?,?,?,?)',
                   [(1, issue, a, role, 7, '2026-03-09',
                     'Explicit fictional owner review of exact subject and source', 'approved')
                    for issue, a, role in links])
    return db


def account(db, issue, user=7, home=1, now='2026-03-10', purpose='owner_read'):
    """Fresh projection; applies illustrative policy on every read, no cache."""
    if purpose != "owner_read":
        return dict(home=home, issue=issue, claims=[], occurrence="unknown", cause="unknown", resolution="unestablished")
    rows = db.execute('''
      SELECT a.*, s.author, s.source_date, s.excerpt, l.role, l.actor,
             l.reviewed_at, l.basis FROM issue_link l
      JOIN assertion a ON a.home=l.home AND a.id=l.assertion
      JOIN source s ON s.home=a.home AND s.id=a.source
      JOIN relationship r ON r.home=l.home AND r.person=?
      WHERE l.home=? AND l.issue=? AND l.review='approved'
        AND r.status='active' AND r.starts<=? AND (r.ends IS NULL OR r.ends>?)
        AND s.active=1 AND s.revision=a.source_revision
        AND (s.controller=? OR EXISTS (SELECT 1 FROM grant_read g
          WHERE g.home=s.home AND g.source=s.id AND g.person=?
          AND g.purpose=? AND g.active=1))
      ORDER BY a.recorded_at,a.id
    ''', (user, home, issue, now, now, user, user, purpose)).fetchall()
    claims = [dict(r) for r in rows]
    # Non-content invalidation survives loss of correction-source access.
    superseded = {r[0] for r in db.execute(
        'SELECT supersedes FROM assertion WHERE home=? AND supersedes IS NOT NULL', (home,))}
    visible = {r['id'] for r in claims}
    for r in claims:
        r['superseded_in_view'] = r['id'] in superseded
        if r['supersedes'] not in visible:
            r['supersedes'] = None
    current = [r for r in claims if not r['superseded_in_view']]
    # No classification from keywords, proximity or similarity. Typed source
    # assertions remain attributed; even correction does not establish cause.
    summary = ('Owner reports kitchen water entry; cause remains disputed.'
               if issue == 'incident' and any(r['kind']=='occurrence' for r in current) and any(r['status']=='disputed' for r in current)
               else 'Owner reports kitchen water entry; cause is unestablished.'
               if issue == 'incident' and any(r['kind']=='occurrence' for r in current)
               else 'Available evidence does not establish water entry at this home.'
               if issue == 'incident' else
               'Contractor records repair complete; independent resolution remains unverified.'
               if any(r['role']=='completion' for r in current) else
               'Available evidence does not establish completed roof repair.')
    return dict(home=home, issue=issue, claims=claims, summary=summary,
                occurrence='owner_reported' if any(r['kind']=='occurrence' for r in current) else 'unknown',
                cause='disputed' if any(r['status']=='disputed' and not r['superseded_in_view'] for r in current) else 'unknown',
                resolution='recorded_as_done' if any(r['role']=='completion' for r in current) else 'unestablished')


class Contract(unittest.TestCase):
    def test_roof_and_incident_use_same_stable_links(self):
        db = fixture()
        roof, incident = account(db, 'roof'), account(db, 'incident')
        self.assertEqual(roof['resolution'], 'recorded_as_done')
        self.assertEqual(incident['occurrence'], 'owner_reported')
        self.assertEqual(incident['cause'], 'disputed')
        self.assertEqual(incident['resolution'], 'unestablished')
        self.assertEqual(len(roof['claims']), 4)
        self.assertEqual(len(incident['claims']), 5)

    def test_proximity_never_proves_home_flooding(self):
        db = fixture()
        db.execute("UPDATE source SET active=0 WHERE id!='street'")
        result = account(db, 'incident')
        self.assertEqual([r['id'] for r in result['claims']], ['street'])
        self.assertEqual(result['occurrence'], 'unknown')
        self.assertEqual(result['cause'], 'unknown')

    def test_attribution_dates_and_corrections_survive(self):
        for issue, old, new, author in [('roof','roof-inspect','roof-correct','Inspector B'),
                                      ('incident','utility-cause','utility-correct','Utility D')]:
            rows = {r['id']: r for r in account(fixture(),issue)['claims']}
            self.assertTrue(rows[old]['superseded_in_view'])
            self.assertEqual(rows[new]['supersedes'], old)
            self.assertEqual(rows[old]['author'], author)
            self.assertNotEqual(rows[old]['event_date'], rows[old]['source_date'])
        rows = {r['id']:r for r in account(fixture(),'incident')['claims']}
        self.assertIsNone(rows['owner-cause']['event_date'])
        self.assertEqual(rows['flood']['author'], 'Owner A')

    def test_decoys_and_unreviewed_links_excluded(self):
        db = fixture()
        self.assertNotIn('roof-decoy', [r['id'] for r in account(db,'roof')['claims']])
        self.assertNotIn('incident-decoy', [r['id'] for r in account(db,'incident')['claims']])
        db.execute("UPDATE issue_link SET review='pending'")
        self.assertEqual(account(db,'incident')['claims'], [])

    def test_cross_home_constraints(self):
        db=fixture()
        with self.assertRaises(sqlite3.IntegrityError):
            db.execute("INSERT INTO issue_link VALUES (1,'incident','other-home','observation',7,'2026-03-09','lookalike','approved')")
        with self.assertRaises(sqlite3.IntegrityError):
            db.execute("INSERT INTO assertion VALUES (1,'bad','other-home',1,'cause','bad',NULL,'2026-03-09','reported',NULL,NULL)")
        self.assertEqual(account(db,'incident',home=2)['claims'], [])

    def test_property_relationship_is_not_document_entitlement(self):
        db=fixture()
        self.assertEqual(account(db,'incident',user=8)['claims'], [])
        db.execute("INSERT INTO grant_read VALUES (1,'street',8,'owner_read',1)")
        self.assertEqual(len(account(db,'incident',user=8)['claims']),1)
        self.assertEqual(account(db,'incident',user=8,purpose='buyer_disclosure')['claims'], [])
        db.execute('UPDATE grant_read SET active=0')
        self.assertEqual(account(db,'incident',user=8)['claims'], [])

    def test_move_and_revocation_do_not_move_property_history(self):
        db=fixture()
        db.execute("UPDATE relationship SET ends='2026-03-10' WHERE home=1 AND person=7")
        self.assertEqual(account(db,'incident')['claims'], [])
        self.assertEqual(account(db,'incident',user=9)['claims'], [])
        self.assertEqual(db.execute('SELECT COUNT(*) FROM assertion WHERE home=1').fetchone()[0],11)
        self.assertEqual(account(db,'incident',home=2)['claims'], [])

    def test_next_read_denies_revoked_deleted_or_changed_source(self):
        for mutation in ["UPDATE source SET active=0", "UPDATE source SET revision=2",
                         "UPDATE relationship SET status='revoked'"]:
            db=fixture()
            self.assertTrue(account(db,'incident')['claims'])
            db.execute(mutation)
            self.assertEqual(account(db,'incident')['claims'], [])

    def test_independent_source_remains_after_withdrawal(self):
        db=fixture()
        db.execute("UPDATE source SET active=0 WHERE id='utility-correct'")
        rows={r['id']:r for r in account(db,'incident')['claims']}
        self.assertIn('flood',rows)
        self.assertNotIn('utility-correct',rows)
        self.assertTrue(rows['utility-cause']['superseded_in_view'])

    def test_withdrawn_correction_invalidates_completion_and_hides_refs(self):
        db=fixture()
        db.execute("INSERT INTO source VALUES (1,'repair-correction',7,'Contractor C','2026-02-15',1,0,'Work was not complete')")
        db.execute("INSERT INTO assertion VALUES (1,'repair-correction','repair-correction',1,'correction','Work was not complete','2026-02-11','2026-02-15','reported','roof-repair','Corrected completion')")
        result=account(db,'roof')
        self.assertEqual(result['resolution'],'unestablished')
        self.assertNotIn('repair-correction',[r['id'] for r in result['claims']])
        db.execute("UPDATE source SET active=0 WHERE id='roof-inspect'")
        correction=next(r for r in account(db,'roof')['claims'] if r['id']=='roof-correct')
        self.assertIsNone(correction['supersedes'])
        self.assertEqual(account(db,'roof',purpose='buyer_disclosure')['claims'],[])

    def test_initially_missing_evidence_and_retrieval_failure(self):
        for issue in ['roof','incident']:
            db=fixture()
            db.execute('UPDATE source SET active=0')
            self.assertEqual(account(db,issue)['claims'], [])
            self.assertEqual(account(db,issue)['resolution'],'unestablished')
            # Synthetic arrival of authorised evidence, not an external fetch.
            db.execute('UPDATE source SET active=1')
            self.assertTrue(account(db,issue)['claims'])


if __name__=='__main__':
    print(json.dumps({i:account(fixture(),i) for i in ['roof','incident']}, indent=2))
    unittest.main(verbosity=2)
