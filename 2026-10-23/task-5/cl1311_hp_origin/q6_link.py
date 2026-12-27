"""Separate proposed Q6 accounting boundary. No issuer, keys, storage or launcher.
Inject as site.accounting only in a separately authorized and bound parent.
The external desktop must authenticate the history, transact durably and prevent
replay across process death. In-memory sequencing cannot provide these properties.
"""
import json
from dataclasses import asdict


def need(ok):
    if not ok:
        raise ValueError('Q6 LOCK')


class Accounting:
    """CL1260 start and CL1252 PinnedAuthority callbacks. No extra start."""
    def __init__(self, q6, identity, plan, desktop, counter_key):
        self.q, self.identity, self.plan, self.desktop = q6, identity, plan, desktop
        self.counter_key = counter_key
        self.phase = 'new'
        self.ids = []

    def start(self, identity, plan, messages):
        old, self.phase = self.phase, 'locked'
        need(old == 'new' and identity == self.identity and plan == self.plan)
        need(plan.host == '241' and len(messages) == 2)
        self.messages = tuple(messages)
        for raw, op, target in zip(self.messages, ('mkdir','exclusive'),
                                  (plan.leaf, plan.leaf+'/WINDOW_ERRORS_MAIN.npz')):
            m = json.loads(raw)
            need(raw == self.q.canonical(dict(domain='CL1230-Q6-v1', plan=asdict(plan),
                 count=1, op=op, target=target, expiry=m['expiry'])))
        need(self.desktop.start(identity, plan, self.messages) is None)
        self.phase = 'mkdir'

    def reserve_once(self, message, signature):
        old, self.phase = self.phase, 'locked'
        i = len(self.ids)
        need(i < 2 and old == ('mkdir','exclusive')[i] and message == self.messages[i])
        # The existing external authority verifies the separate current ticket
        # and its predecessor before durably assigning the sequence.
        record, proof = self.desktop.reserve_once(message, signature)
        seq = record['sequence']
        need(type(seq) is int and seq > (self.ids[-1] if i else 0))
        need(type(record['count']) is int and record == dict(sequence=seq, count=1,
             status='counted-pending', reservation=self.q.digest(message)))
        need(self.counter_key.verify(proof, self.q.canonical(record)) is None)
        self.ids.append(seq)
        self.phase = 'pending-'+old
        return record, proof  # Session.consume checks proof before the syscall.

    def acknowledge(self, body):
        old, self.phase = self.phase, 'locked'
        e = json.loads(body)
        need(self.q.canonical(e) == body and e['run'] == self.plan.run)
        if e['status'] == 'unknown-stop':
            # Preserve uncertainty. Notification cannot close a reservation.
            return self.desktop.acknowledge(body)
        if old == 'pending-mkdir':
            need(type(e['sequence']) is int and e == dict(run=self.plan.run,
                 sequence=self.ids[0], status='directory-created'))
            after = 'exclusive'
        else:
            need(old == 'pending-exclusive' and e['status'] == 'written')
            need(e['counts'] == self.ids and all(type(v) is int for v in e['counts']))
            need(e['plan_sha256'] == self.q.digest(self.q.canonical(asdict(self.plan))))
            need(e['readback'] is False and e['directory_sync'] == 'not attempted')
            need(all(e[k] is True for k in ('write_complete','file_sync','close_complete')))
            need(all(type(e[k]) is int for k in ('written','bytes_supplied','bytes')))
            need(e['written'] == e['bytes_supplied'] == e['bytes'] > 0)
            receipt_sha = e.pop('receipt_sha256')
            need(receipt_sha == self.q.digest(self.q.canonical(e)))
            after = 'closed'
        record, proof = self.desktop.acknowledge(body)
        need(record == dict(event=self.q.digest(body), status='durable'))
        need(self.counter_key.verify(proof, self.q.canonical(record)) is None)
        self.phase = after
        return record, proof  # Session.acknowledge must verify before moving on.


def pc_history(desktop, history):
    """Only authenticated desktop administration, never retained bytes.
    Accept complete histories ending at a partial step. An unresolved dispatch
    cannot be inferred absent. Preserve the external original even on failure.
    """
    need(history.authenticated is True and history.complete_history is True)
    need(history.unresolved is False)
    plan, reader = history.plan, history.reader
    need(all(type(reader[k]) is int for k in ('parents','lifetimes','access_count')))
    # Pre-signature alone is not a reservation. The desktop checks prefixes.
    for t in history.tickets:
        need(type(t['count']) is int and t['id'])
    for e in history.records:
        need(type(e['sequence']) is int)
    if len(history.records) == 4:
        final = history.records[-1]
        need(all(type(n) is int for n in
                 (final['written'], final['bytes_supplied'], reader['serialized_length'])))
        h = final['write_sha256']
        need(type(h) is str and len(h) == 64 and bytes.fromhex(h).hex() == h and int(h,16))
    return desktop.reconcile(plan, history.tickets, history.records, reader)
