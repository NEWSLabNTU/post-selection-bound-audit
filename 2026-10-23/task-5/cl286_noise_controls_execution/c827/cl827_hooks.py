"""Test-only observations outside the revision 11 candidate."""
import hashlib
import time


def install(truth):
    original_exchange = truth.FileJournal.exchange
    original_recover = truth.recover_role_result

    def observe_exchange(journal, payload, role):
        session = journal.session
        generation = session.generation
        if generation == 1 and role == 'A2':
            hours = session.transport['ack_wait_hours']
            try:
                session.transport['ack_wait_hours'] = 2 / 3600
                return original_exchange(journal, payload, role)
            finally:
                session.transport['ack_wait_hours'] = hours
        if role != 'A1':
            return original_exchange(journal, payload, role)
        receipt = journal.directory / ('%03d_%s.receipt.json' % (journal.sequence(role), role))
        marker = session.directory / ('F3_G%d_A1_exchange.json' % generation)
        evidence = dict(identity=session.identity, generation=generation, role=role,
                        existed_before=receipt.exists(), at_entry=time.time(),
                        received_sha256=hashlib.sha256(truth.document_bytes(payload)).hexdigest())
        acknowledged = original_exchange(journal, payload, role)
        envelope = truth.load(receipt)
        evidence.update(accepted_at=time.time(), published_sha256=envelope['payload_sha256'],
                        acknowledged=acknowledged)
        truth.atomic_record(marker, evidence)
        return acknowledged

    def observe_recover(directory, receipt, cfg, auth):
        result = original_recover(directory, receipt, cfg, auth)
        if receipt['role'] == 'A1':
            launch = truth.load(directory / 'launch.json')
            truth.atomic_record(directory / 'F3_A1_recovered.json',
                                dict(generation=launch['generation'], run_id=launch['run_id'],
                                     role=receipt['role'], at=time.time()))
        return result

    truth.FileJournal.exchange = observe_exchange
    truth.recover_role_result = observe_recover
