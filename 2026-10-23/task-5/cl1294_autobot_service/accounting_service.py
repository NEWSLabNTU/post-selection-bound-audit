"""CL1294. Site-side transaction draft, plus the narrow client for CL1252.
No listeners, connections, key loading, database creation or live service configuration.
"""
from contextlib import contextmanager
from dataclasses import asdict
import json
import re
from site_entry import QUOTA, need, canonical, digest


class Counter:
    """Constructed by the independent site only, over an existing dedicated connection.
    Peer binding, trusted time, rollback protection and ledger custody are external.
    The parent and collector never receive this object, the database, or the signing handle.
    """
    def __init__(self, db, grant):
        self.db, self.g = db, grant
        self.b, self.p = grant.binding, grant.plan
        self.r = self.b.verify(grant.identity, self.p, grant.independent_run)
        need(db.isolation_level == 'IMMEDIATE' and not db.in_transaction)
        need(db.execute('PRAGMA synchronous').fetchone()[0] >= 2)
        need(db.execute('PRAGMA foreign_keys').fetchone()[0] == 1)
        need(db.execute('PRAGMA journal_mode').fetchone()[0].lower() in ('delete', 'persist', 'wal'))

    @contextmanager
    def transaction(self, peer):
        need(self.g.attest_peer(peer, self.b) is True)
        need(self.g.verify_authority_and_clock(QUOTA, self.b) is True)
        with self.db:
            self.db.execute('BEGIN IMMEDIATE')
            yield  # SQLite commit must succeed before any acknowledgment can leave this call.

    def state(self, *allowed):
        row = self.db.execute('SELECT state,mkdir_ticket,file_ticket FROM evaluation '
            'WHERE quota=? AND binding=? AND run=?',
            (QUOTA, self.b.fingerprint(), self.b.run)).fetchone()
        need(row is not None and row[0] in allowed)
        return row

    def record(self, tag, body, ack, state, link=None, receipt=None):
        proof = self.g.sign_counter(canonical(ack))
        self.db.execute('INSERT INTO journal(run,tag,body,acknowledgment,proof) VALUES(?,?,?,?,?)',
                        (self.b.run, tag, body, canonical(ack), proof))
        n = self.db.execute('UPDATE evaluation SET state=?,reader_link=COALESCE(?,reader_link),'
            'receipt=COALESCE(?,receipt) WHERE run=? AND binding=?',
            (state, link, receipt, self.b.run, self.b.fingerprint())).rowcount
        need(n == 1)
        return ack, proof

    def start(self, peer, messages):
        # This is the same evaluation as the pre-recorded second line, not a second quota.
        b, p = self.b, self.p
        need(len(messages) == len(self.g.signatures) == 2)
        for i, (op, target) in enumerate((('mkdir', p.leaf), ('exclusive', p.leaf+'/WINDOW_ERRORS_MAIN.npz'))):
            need(messages[i] == canonical(dict(domain='CL1230-Q6-v1', plan=asdict(p),
                 count=1, op=op, target=target, expiry=self.g.expiry)))
            need(self.g.owner_key.verify(self.g.signatures[i], messages[i]) is None)
        line = self.r['shared_log_start_line_sha256']
        with self.transaction(peer):
            need(self.g.check_closed_first_and_exclusive_second(QUOTA, line) is True)
            tickets = [digest(m) for m in messages]
            self.db.execute('INSERT INTO evaluation(quota,identity,run,binding,plan,start_line,'
                'mkdir_ticket,file_ticket,state) VALUES (?,?,?,?,?,?,?,?,?)',
                (QUOTA, b.identity, b.run, b.fingerprint(), b.plan_hash, line, *tickets, 'registered'))
            ack = dict(binding=b.fingerprint(), state='registered', line=line, tickets=tickets)
            result = self.record('evaluation', canonical(ack), ack, 'registered')
        return result

    def link_reader(self, peer, record):
        with self.transaction(peer):
            self.state('registered')
            need(self.g.confirm_original_log_and_access_marker(self.b, record) is True)
            raw = canonical(record)
            ack = dict(binding=self.b.fingerprint(), state='reader-linked', event=digest(raw))
            result = self.record('link', raw, ack, 'reader-linked', link=digest(raw))
        return result

    def reserve_once(self, peer, msg, signature):
        with self.transaction(peer):
            stage, a, b = self.state('reader-linked', 'directory-created')
            i = int(stage == 'directory-created')
            op = ('mkdir', 'exclusive')[i]
            need(digest(msg) == (a, b)[i] and signature == self.g.signatures[i])
            need(self.g.owner_key.verify(signature, msg) is None)
            need(self.g.verify_isolation_and_expiry(self.p, self.g.expiry) is True)
            seq = self.db.execute('INSERT INTO counted(run,operation,ticket) VALUES(?,?,?)',
                                  (self.b.run, op, digest(msg))).lastrowid
            ack = dict(sequence=seq, reservation=digest(msg), status='counted-pending', count=1)
            result = self.record('reserve-'+op, msg, ack, 'pending-'+op)
        return result

    def acknowledge(self, peer, body):
        e = json.loads(body)
        need(canonical(e) == body and e['run'] == self.b.run)
        tag, receipt = e['status'], None
        with self.transaction(peer):
            ids = [row[0] for row in self.db.execute(
                'SELECT sequence FROM counted WHERE run=? ORDER BY sequence', (self.b.run,))]
            if tag == 'directory-created':
                self.state('pending-mkdir')
                need(type(e['sequence']) is int and ids == [e['sequence']])
                state = tag
            elif tag == 'written':
                self.state('pending-exclusive')
                receipt = e.pop('receipt_sha256')
                need(len(ids) == 2 and canonical(ids) == canonical(e['counts']))
                need(e['plan_sha256'] == self.b.plan_hash and e['expiry'] == self.g.expiry)
                need(e['readback'] is False and e['directory_sync'] == 'not attempted')
                need(all(type(e[k]) is int for k in ('written', 'bytes', 'bytes_supplied')))
                need(e['written'] == e['bytes'] == e['bytes_supplied'] > 0)
                need(all(e[k] is True for k in ('write_complete', 'file_sync', 'close_complete')))
                need(re.fullmatch('[a-f0-9]{64}', e['write_sha256']))
                # Hash of the exterior receipt only. No operation on the retained leaf.
                need(receipt == digest(canonical(e)) == self.g.exterior_receipt_sha256(self.p.receipt))
                state = 'written'
            else:
                need(tag == 'unknown-stop')
                self.state('reader-linked','pending-mkdir','directory-created','pending-exclusive','written')
                state = 'held'  # even a lost final response cannot reissue the operation
            result = self.record(tag, body, dict(event=digest(body), status='durable'),
                                 state, receipt=receipt)
        return result


class Accounting:
    """Reader-side capability over one authenticated, non-retrying connection.
    The peer identity comes from that connection. Only four calls are exposed.
    """
    def __init__(self, binding, counter_key, channel):
        self.binding, self.key, self.channel = binding, counter_key, channel
        self.phase = 'new'

    def confirmed(self, result, expected, phase):
        ack, proof = result
        need(canonical(ack) == canonical(expected))
        need(self.key.verify(proof, canonical(ack)) is None)
        self.phase = phase

    def start(self, identity, plan, messages):
        need(self.phase == 'new')
        self.phase = 'uncertain'
        r = self.binding.verify(identity, plan, self.binding.run)
        self.confirmed(self.channel.start(messages), dict(binding=self.binding.fingerprint(),
            state='registered', line=r['shared_log_start_line_sha256'],
            tickets=[digest(m) for m in messages]), 'registered')

    def link_reader(self, record):
        need(self.phase == 'registered')
        self.phase = 'uncertain'
        self.confirmed(self.channel.link_reader(record), dict(binding=self.binding.fingerprint(),
            state='reader-linked', event=digest(canonical(record))), 'reader-linked')

    def reserve_once(self, message, signature):
        need(self.phase == 'reader-linked')
        return self.channel.reserve_once(message, signature)

    def acknowledge(self, event):
        need(self.phase == 'reader-linked')
        return self.channel.acknowledge(event)
