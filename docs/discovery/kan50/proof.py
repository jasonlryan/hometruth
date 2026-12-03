"""Synthetic, in-memory discovery proof; NOT application code or a database seed.
Run: python3 docs/discovery/kan50/proof.py
"""
from hashlib import sha256
import json
import unittest

def fixture():
    contents = [('survey', 1, '2026-01-10', 'Fictional Surveyor A', 'Gutter staining observed at rear bay. Cause unconfirmed; inspect gutters.'), ('invoice', 1, '2026-02-12', 'Fictional Contractor B', 'Invoice INV-1: rear bay gutter joint resealed on 2026-02-11. Payment due.'), ('inspection', 1, '2026-03-20', 'Fictional Inspector C', 'Rear bay joint dry during observed water test on 2026-03-19. No guarantee of future performance.'), ('decoy', 1, '2026-02-12', 'Fictional Contractor B', 'Invoice INV-2: front porch gutter staining repair on 2026-02-11. Payment due.'), ('lookalike', 2, '2026-02-12', 'Fictional Contractor B', 'Invoice INV-3: rear bay gutter joint resealed on 2026-02-11. Payment due.')]
    d = dict(properties=[dict(id=1), dict(id=2)], property_people=[dict(property_id=h, user_id=7, relationship_status='active', permission_level='manage') for h in (1, 2)], userDocuments=[], property_documents=[], evidence_sources=[], property_tasks=[], quote_requests=[], quote_dispatches=[], contractor_quotations=[])
    for i, (kind, home, date, author, text) in enumerate(contents, 10):
        d['userDocuments'].append(dict(id=i, user_id=7, name=kind + '.pdf', date=date, is_active=True, text_content=text))
        d['property_documents'].append(dict(id=i, property_id=home, user_document_id=i, is_active=True))
        d['evidence_sources'].append(dict(id=i, property_id=home, property_document_id=i, user_document_id=i, source_type='user_document', source_name=author, source_date=date, page_number=1, excerpt=text, locator=dict(start=0, end=len(text), digest=sha256(text.encode()).hexdigest())))
    d['property_tasks'] = [dict(id=20, property_id=1, assigned_user_id=7, source_type='manual', source_model='EvidenceSource', source_id=10, status='completed', created_at='2026-01-11')]
    d['quote_requests'] = [dict(id=30, property_id=1, task_id=20, created_by_user_id=7, evidence_source_id=10, revision=2, approved_revision=2, source_kind='survey', source_cycle='survey', scope='Inspect rear bay gutter and propose reseal', created_at='2026-01-12')]
    d['quote_dispatches'] = [dict(id=40, quote_request_id=30, revision=2, outcome='sent', created_at='2026-01-13')]
    d['contractor_quotations'] = [dict(id=50, quote_request_id=30, dispatch_id=40, synthetic=True, amount='360.00', created_at='2026-01-14')]
    # PROPOSED review context and associations: no existing database mapping.
    d['review_context'] = dict(issue='rear-bay-1', property_id=1, observation_source_id=10, event_date='2026-01-10', reviewed_by_user_id=7, reviewed_at='2026-01-11')
    d['proposed_only'] = [dict(issue='rear-bay-1', property_id=1, source_id=10, kind='observed', event_date='2026-01-10'), dict(issue='rear-bay-1', property_id=1, source_id=11, kind='recorded_as_done', event_date='2026-02-11'), dict(issue='rear-bay-1', property_id=1, source_id=12, kind='subsequently_verified', event_date='2026-03-19')]
    for association in d['proposed_only']:
        association.update(reviewed_by_user_id=7, reviewed_at='2026-03-21', approval='confirmed', basis='Fictional owner reviewed matching rear-bay subject in source')
    return d

def source(d, sid, home, user):
    s = next((s for s in d['evidence_sources'] if s['id'] == sid and s['property_id'] == home), None)
    if not s or not any((r['property_id'] == home and r['user_id'] == user and (r['relationship_status'] == 'active') and (r['permission_level'] in ('read', 'contribute', 'manage', 'admin')) for r in d['property_people'])):
        return None
    link = next((r for r in d['property_documents'] if r['id'] == s['property_document_id'] and r['property_id'] == home and (r['user_document_id'] == s['user_document_id']) and r['is_active']), None)
    doc = next((r for r in d['userDocuments'] if r['id'] == s['user_document_id'] and r['user_id'] == user and r['is_active']), None)
    if not link or not doc:
        return None
    loc = s['locator']
    text = doc['text_content']
    if loc['digest'] != sha256(text.encode()).hexdigest() or text[loc['start']:loc['end']] != s['excerpt']:
        return None
    return dict(source_id=sid, document_id=doc['id'], source_date=s['source_date'], author=s['source_name'], page=s['page_number'], locator=loc, excerpt=s['excerpt'])

def account(d, home=1, user=7, proposed=False):
    """Fail-closed proof policy; no claim this reader is implemented in HomeTruth."""
    out = []
    context = d['review_context']
    if context['property_id'] != home:
        return out
    s = source(d, context['observation_source_id'], home, user)
    if not s:
        return out
    out.append(dict(kind='observed', event_date=context['event_date'], citations=[s]))
    task = next((t for t in d['property_tasks'] if t['property_id'] == home and t['assigned_user_id'] == user and (t['source_model'] == 'EvidenceSource') and (t['source_type'] == 'manual') and (t['source_id'] == s['source_id'])), None)
    if task:
        out.append(dict(kind='task_created', event_date=task['created_at'], task_id=task['id'], citations=[s]))
        for q in d['quote_requests']:
            if q['task_id'] != task['id'] or q['property_id'] != home or q['created_by_user_id'] != user or (q['evidence_source_id'] != s['source_id']) or (q['source_kind'] != 'survey'):
                continue
            out.append(dict(kind='quote_draft_created', event_date=q['created_at'], revision=q['revision'], citations=[s], request_id=q['id']))
            for reply in d['contractor_quotations']:
                dispatch = next((r for r in d['quote_dispatches'] if r['id'] == reply['dispatch_id'] and r['quote_request_id'] == q['id'] and (r['revision'] == q['approved_revision'] == q['revision']) and (r['outcome'] == 'sent' or r.get('reconciled_outcome') == 'sent')), None)
                if reply['quote_request_id'] == q['id'] and reply['synthetic'] is True and dispatch:
                    out.append(dict(kind='synthetic_proposal', event_date=reply['created_at'], citations=[s], reply_id=reply['id'], dispatch_id=dispatch['id']))
    if proposed:
        for a in d['proposed_only']:
            if a['issue'] != context['issue'] or a['property_id'] != home or a['kind'] == 'observed' or (a.get('approval') != 'confirmed') or (not a.get('reviewed_by_user_id')) or (not a.get('reviewed_at')):
                continue
            evidence = source(d, a['source_id'], home, user)
            if evidence:
                out.append(dict(kind=a['kind'], event_date=a['event_date'], citations=[s, evidence], proposed_association=True))
    return sorted(out, key=lambda r: r['event_date'])

class Proof(unittest.TestCase):

    def test_current_schema_stops_at_proposal(self):
        a = account(fixture())
        self.assertEqual([r['kind'] for r in a], ['observed', 'task_created', 'quote_draft_created', 'synthetic_proposal'])

    def test_proposed_chain_preserves_dates_authors_and_limitations(self):
        a = account(fixture(), proposed=True)
        self.assertEqual(a[-1]['kind'], 'subsequently_verified')
        self.assertEqual(a[-1]['event_date'], '2026-03-19')
        self.assertEqual(a[-1]['citations'][-1]['source_date'], '2026-03-20')
        self.assertIn('No guarantee', a[-1]['citations'][-1]['excerpt'])
        self.assertNotIn('paid', [r['kind'] for r in a])
        self.assertNotIn('resolved', [r['kind'] for r in a])

    def test_decoys_excluded_and_unmapped_not_guessed(self):
        d = fixture()
        a = account(d, proposed=True)
        self.assertFalse({13, 14} & {c['source_id'] for r in a for c in r['citations']})
        d['review_context'] = dict(issue='rear-bay-1', property_id=1, observation_source_id=10, event_date='2026-01-10', reviewed_by_user_id=7, reviewed_at='2026-01-11')
        d['proposed_only'] = []
        self.assertEqual(account(d, proposed=True), account(d))

    def test_missing_completion(self):
        d = fixture()
        d['userDocuments'] = [r for r in d['userDocuments'] if r['id'] not in (11, 12)]
        self.assertEqual(account(d, proposed=True), account(d))

    def test_each_source_withdrawal_removes_its_assertions(self):
        for sid in (10, 11, 12):
            for table, field in [('userDocuments', 'is_active'), ('property_documents', 'is_active')]:
                d = fixture()
                next((r for r in d[table] if r['id'] == sid))[field] = False
                a = account(d, proposed=True)
                self.assertFalse(any((c['source_id'] == sid for r in a for c in r['citations'])))
                if sid == 10:
                    self.assertEqual(a, [])

    def test_access_and_content_rechecked(self):
        d = fixture()
        d['property_people'][0]['relationship_status'] = 'revoked'
        self.assertEqual(account(d, proposed=True), [])
        d = fixture()
        d['userDocuments'][0]['text_content'] = 'changed'
        self.assertEqual(account(d, proposed=True), [])
        self.assertEqual(account(fixture(), home=2, proposed=True), [])

    def test_changed_inspection_and_unapproved_association(self):
        d = fixture()
        d['userDocuments'][2]['text_content'] = 'Unsupported replacement'
        self.assertNotIn('subsequently_verified', [r['kind'] for r in account(d, proposed=True)])
        d = fixture()
        d['proposed_only'][1]['approval'] = 'pending'
        self.assertNotIn('recorded_as_done', [r['kind'] for r in account(d, proposed=True)])
        d = fixture()
        d['contractor_quotations'][0]['synthetic'] = False
        self.assertNotIn('synthetic_proposal', [r['kind'] for r in account(d)])
        d = fixture()
        d['review_context']['observation_source_id'] = 13
        self.assertEqual([r['kind'] for r in account(d)], ['observed'])

    def test_cross_home_association_and_wrong_quote_revision_rejected(self):
        d = fixture()
        d['proposed_only'][1]['source_id'] = 14
        self.assertNotIn('recorded_as_done', [r['kind'] for r in account(d, proposed=True)])
        d = fixture()
        d['quote_dispatches'][0]['revision'] = 1
        self.assertNotIn('synthetic_proposal', [r['kind'] for r in account(d)])
if __name__ == '__main__':
    print(json.dumps({'current_schema': account(fixture()), 'proposed_only': account(fixture(), proposed=True)}, indent=2))
    unittest.main(verbosity=2)
