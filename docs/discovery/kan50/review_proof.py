"""KAN-50 supplemental discovery checks. Pure memory; no app or DB access.
Run beside proof.py: python3 review_proof.py
These prove a projection's behaviour and known gaps, not runtime authorization.
"""
import unittest
from hashlib import sha256
from proof import fixture, account


class ReviewProof(unittest.TestCase):
    def test_source_ownership_loss_with_property_rights_retained(self):
        for source_id, removed_kind in [(10, 'observed'), (11, 'recorded_as_done'), (12, 'subsequently_verified')]:
            d = fixture()
            next(row for row in d['userDocuments'] if row['id'] == source_id)['user_id'] = 8
            self.assertEqual(d['property_people'][0]['relationship_status'], 'active')
            result = account(d, proposed=True)
            self.assertNotIn(removed_kind, [row['kind'] for row in result])
            self.assertFalse(any(c['source_id'] == source_id for row in result for c in row['citations']))
            if source_id == 10:
                self.assertEqual(result, [])

    def test_other_occupant_has_home_rights_but_not_private_upload(self):
        d = fixture()
        d['property_people'].append(dict(property_id=1, user_id=8, relationship_status='active', permission_level='manage'))
        self.assertEqual(account(d, user=8, proposed=True), [])

    def test_relationship_or_permission_loss_denies_next_read(self):
        for change in [('relationship_status', 'ended'), ('permission_level', 'none')]:
            d = fixture()
            d['property_people'][0][change[0]] = change[1]
            self.assertEqual(account(d, proposed=True), [])

    def test_revalidation_after_prior_success(self):
        d = fixture()
        self.assertEqual(len(account(d, proposed=True)), 6)
        next(row for row in d['property_documents'] if row['id'] == 11)['is_active'] = False
        result = account(d, proposed=True)
        self.assertNotIn('recorded_as_done', [row['kind'] for row in result])
        self.assertIn('subsequently_verified', [row['kind'] for row in result])
        # An inspection observation is not proof that the withdrawn invoice's work happened.

    def test_no_documents_then_evidence_becomes_available(self):
        d = fixture()
        for row in d['userDocuments']:
            row['is_active'] = False
        self.assertEqual(account(d, proposed=True), [])
        # Fixture discovery only: restoring availability is not an import/save flow.
        next(row for row in d['userDocuments'] if row['id'] == 10)['is_active'] = True
        self.assertEqual([row['kind'] for row in account(d, proposed=True)], ['observed', 'task_created', 'quote_draft_created', 'synthetic_proposal'])
        next(row for row in d['userDocuments'] if row['id'] == 11)['is_active'] = True
        self.assertEqual(account(d, proposed=True)[-1]['kind'], 'recorded_as_done')

    def test_invoice_source_and_event_dates_are_distinct(self):
        invoice = next(row for row in account(fixture(), proposed=True) if row['kind'] == 'recorded_as_done')
        self.assertEqual(invoice['event_date'], '2026-02-11')
        self.assertEqual(invoice['citations'][-1]['source_date'], '2026-02-12')
        self.assertIn('Payment due.', invoice['citations'][-1]['excerpt'])

    def test_inspection_does_not_verify_internal_damp_or_payment(self):
        d = fixture()
        text = 'Rear bay joint dry during observed water test on 2026-03-19. Internal damp not inspected. No guarantee of future performance.'
        next(row for row in d['userDocuments'] if row['id'] == 12)['text_content'] = text
        source = next(row for row in d['evidence_sources'] if row['id'] == 12)
        source['excerpt'] = text
        source['locator'] = dict(start=0, end=len(text), digest=sha256(text.encode()).hexdigest())
        result = account(d, proposed=True)
        self.assertEqual(result[-1]['citations'][-1]['excerpt'], text)
        self.assertFalse({'paid', 'resolved', 'internal_damp_verified'} & {row['kind'] for row in result})
        # This preserves qualified evidence; it does not test an LLM's generated wording.

    def test_completed_task_without_invoice_proves_workflow_only(self):
        d = fixture()
        self.assertEqual(d['property_tasks'][0]['status'], 'completed')
        result = account(d)
        self.assertFalse({'recorded_as_done', 'subsequently_verified', 'paid', 'resolved'} & {row['kind'] for row in result})

    def test_known_contract_gap_arbitrary_association_kind_is_not_validated(self):
        d = fixture()
        d['proposed_only'][1]['kind'] = 'resolved'
        self.assertIn('resolved', [row['kind'] for row in account(d, proposed=True)])
        # Deliberate counterexample: production MUST validate typed assertions and scope.

    def test_known_contract_gap_review_basis_not_required(self):
        d = fixture()
        del d['proposed_only'][1]['basis']
        self.assertIn('recorded_as_done', [row['kind'] for row in account(d, proposed=True)])
        # Deliberate counterexample: production MUST require evidence association basis.


if __name__ == '__main__':
    unittest.main(verbosity=2)
