"""The live process: the program's own Seed.run() with its own wait(), note(), state(), no_C(), finish(), folder(), Sink and staged_r11.keep/store/unfinished/handed/settled.
Replaced besides what lib.py names: common41.stage and staged_r11.finish (they compute; here they write the scripted stub records through the program's sink, in the program's order), time.sleep inside seed41
(there the person answers, or the process dies), and Seed.__init__ (it checks inputs that do not exist here).
A scenario: dict(gate, spare, attempts=[dict(end, arms={arm: cond}, C={arm: cond})], orders={state: [action, ...]}, die=0 or the number of the hold at which the process is gone, rc=[codes of the first acceptances],
later=[[stage number, arm, how]]: what happens to a sealed file between the death and the closing)
end: early (nothing of F sealed), fit (F sealed, then broken off), after (all records of F, then broken off), C (C breaks off), ok
cond: ok other two twoother late lateother late2 never bad badever, and after the attempt: dmg dmghead gone unread otherdmg"""
import json
import os
import time
from pathlib import Path
from types import SimpleNamespace as NS

import lib
from lib import BOTH, GATE, INDEX, SEED, THREE, WHERE, base, damaged, plainly, sha, wire


class Died(BaseException):
    pass


class Broken(Exception):
    pass


FIELD = dict(F_projection='projection', F_profile='profile', F_endpoint='endpoint', C_profile='profile_C')


class Live(lib.World):
    def seal(self, sink, name, b):
        h = sink.begin_exclusive(SEED, name)
        h.write(b)
        h.seal_and_verify(sha(b))
        return sha(b)

    def build(self, out, arm, cond, phase):
        """(head, arrays) as the program's record() wants them, or a fault. phase: 0 in the stage, k in the k-th finish of it."""
        tries = out.tries[arm] = out.tries.get(arm, 0) + 1
        if cond == 'never' or cond in ('two', 'twoother') and tries == 1 or cond in ('late', 'lateother') and phase < 1 or cond == 'late2' and phase < 2:
            raise OSError('made-up')
        move = 1e-9 if 'other' in cond else 0.
        h = dict(source=out.receipts[arm[0]], index=INDEX)
        if arm == 'C_product':
            return dict(h, formal=out.receipts['F']), dict(locked=[[1. + move, 1, 1, 1, 1]], transfer=[1.])
        h['gate'] = GATE[self.gate]
        if arm == 'F_product':
            if self.gate == 'f':
                return h, dict(errors=[1. + move])
            return dict(h, eps=1e-8, native27={}, executed={}, item_12a={}), dict(errors=[1. + move], W1=[1.], W2=[1.], W3=[1.], W4=[1.], main=[[1., 1.]], second=[[1., 1.]])
        return h, dict(v=[1. + move, 2.])

    def keep(self, out, sink, arm, conds, phase):
        cond = conds.get(arm, 'ok')
        if arm not in WHERE:
            return self.staged.keep(out, sink, arm, lambda: self.build(out, arm, cond, phase))
        if not self.staged.settled(getattr(out, FIELD[arm])):    # worked out, or worked out again
            bad = cond == 'badever' or cond == 'bad' and phase < 1
            doc = dict(status='failed', failure=dict(category='made_up')) if bad else dict(status='complete', note='5' if 'other' in cond else '0')
            if arm == 'F_projection' and not bad:
                doc['donor_sequence'] = dict(item12_sha256=sha(b'donors'))
                out.item12 = sha(b'donors')
            if arm == 'F_projection' and self.gate == 'f':
                doc = dict(status='failed', failure=dict(category='usability_gate'))
            setattr(out, FIELD[arm], doc)
        doc, right = getattr(out, FIELD[arm]), self.staged.supplement_record

        def faulty(*a):
            self.build(NS(tries=out.tries, receipts=out.receipts), arm, cond, phase)
            return right(*a)
        self.staged.supplement_record = faulty
        try:
            self.staged.store(out, sink, [arm])
        finally:
            self.staged.supplement_record = right

    def two(self, out, sink, conds, phase):
        for arm in BOTH:
            if arm in conds and self.staged.kept(out.receipts, arm) is None:
                self.keep(out, sink, arm, conds, phase)

    def stage(self, src, doc, seed, table, draws, truth, sink, tolerance):
        a = self.x['attempts'][min(self.k, len(self.x['attempts']) - 1)]
        self.k += 1
        conds = dict(a['arms'], **a['C'])
        try:
            if a['end'] == 'early':
                sink.begin_exclusive(SEED, 'F').write(b'part')
                sink.failed(SEED, 'F', 'Broken')
                raise Broken()
            out = NS(seed=SEED, index=INDEX, receipts={'F': self.seal(sink, 'F', lib.record('F', 'F', x='B' if 'other' in conds.get('F', '') else 'A'))}, unrecorded={}, stored={}, tries={}, finishes=0, conds=conds,
                     product=NS(gate=GATE[self.gate]), failure=None, failure_at=None, record_error=None, item12=None, projection=None, profile=None, profile_C=None, endpoint=None, held=1)
            if a['end'] == 'fit':
                sink.failed(SEED, 'fit', 'Broken')
                raise Broken()
            for arm in ('F_product', 'F_statistics', 'F_acted', 'F_decision') + THREE:
                self.keep(out, sink, arm, conds, 0)
            self.two(out, sink, conds, 0)
            if a['end'] == 'after':
                raise Broken()
            if self.gate == 'f':
                return out
            if a['end'] == 'C':
                sink.begin_exclusive(SEED, 'C').write(b'part')
                sink.failed(SEED, 'C', 'OSError')
                out.failure, out.failure_at = 'OSError', dict(kind='OSError', word='none', where=[])
                return out
            out.receipts['C'] = self.seal(sink, 'C', lib.record('C', 'C', F='B' if 'other' in conds.get('F', '') else 'A'))
            self.keep(out, sink, 'C_product', conds, 0)
            self.keep(out, sink, 'C_profile', conds, 0)
            return out
        finally:
            for arm, cond in conds.items():
                if cond in ('dmg', 'dmghead', 'gone', 'unread', 'otherdmg') and (sink.folder / arm).exists():
                    self.spoil(sink.folder / arm, cond)

    def spoil(self, p, how):
        if how in ('dmg', 'otherdmg', 'dmghead'):
            b = damaged(p.read_bytes(), 'head' if how == 'dmghead' else 'body')
            self.slots.back(p)
            self.slots.write(p, b)
        else:
            self.slots.back(p)
            if how == 'unread':
                self.slots.folder(p)

    def finish(self, out, sink, draws, again, certificate):
        out.finishes += 1
        if out.finishes in self.x.get('finish_breaks', []):
            raise OSError('made-up')
        open_ = self.staged.unfinished(out)
        for arm in ('F_product', 'F_statistics', 'F_acted', 'C_product'):
            if arm in open_:
                self.keep(out, sink, arm, out.conds, out.finishes)
        if self.staged.kept(out.receipts, 'F_decision') is None:
            self.keep(out, sink, 'F_decision', out.conds, out.finishes)
        for arm in open_:
            if arm in WHERE:
                self.keep(out, sink, arm, out.conds, out.finishes)
        self.two(out, sink, out.conds, out.finishes)
        return self.staged.unfinished(out)

    def accept(self, r, seed, folders):
        self.accepted += 1
        if self.accepted <= len(self.x['rc']):
            return self.x['rc'][self.accepted - 1]
        lines, files = {}, {}
        for a in (r.admin, r.spare):
            p = a and a / ('STORE_%d.jsonl' % SEED)
            for e in map(json.loads, p.read_bytes().splitlines()) if p and p.exists() else ():
                if e['event'] == 'sealed':
                    lines.setdefault(e['arm'], []).append(e['sha256'])
        for f in folders:
            for p in Path(f).iterdir():
                if '.' not in p.name and base(p.name) not in BOTH:
                    b = p.read_bytes() if p.is_file() else b''
                    files[p.name] = sha(b) in lines.get(p.name, []) and b'"status":"failed","' not in b and (b'"made_up"' not in b)
        return lib.verdict(files, self.gate)

    def person(self, seconds):
        holds = self.admin('HOLD_*')
        done = {p.name for p in self.r.orders.iterdir()}
        new = [p for p in holds if p.name.replace('HOLD', 'ORDER') not in done]
        if not new:
            return                                       # the program waits a second before it compares again
        p, = new
        b = p.read_bytes()
        h = json.loads(b)
        if self.x['die'] == len(holds):
            self.answers.append(('died', self.k))
            raise Died()
        script = self.orders.setdefault(h['state'], list(self.x['orders'].get(h['state'], [])))
        want = script.pop(0) if script else dict(stage_failed='stage').get(h['state'], 'accept')
        if want not in h['allowed']:
            want = [a for a in ('accept', 'check', 'stage', 'end') if a in h['allowed']][0]
        if len(holds) > 14:
            want = 'end' if 'end' in h['allowed'] else 'accept'
        self.answers.append((want, self.k))
        self.slots.write(self.r.orders / p.name.replace('HOLD', 'ORDER'), wire(dict(seed=SEED, hold=sha(b), action=want, by='test')))

    def go(self, x):
        self.empty()
        self.x, self.gate, self.k, self.accepted, self.orders, self.answers = x, x['gate'], 0, 0, {}, []
        M = self.M
        self.common.say = lambda **w: self.said.append(json.loads(json.dumps(w)))
        self.store.create = self.slots.take
        self.common.stage, self.staged.finish, M.acceptance = self.stage, self.finish, self.accept
        M.time = NS(time=time.time, time_ns=time.time_ns, sleep=self.person)
        self.slots.write(self.r.admin / ('STORE_%d.jsonl' % SEED), b'')
        if self.has_spare:
            self.slots.write(self.r.spare / ('STORE_%d.jsonl' % SEED), b'')
        s = object.__new__(M.Seed)
        s.r, s.seed, s.t0, s.holds, s.folders, s.notes, s.owed = self.r, SEED, time.time(), 0, [], 0, None
        s.table = s.draws = None
        s.src = NS(files=NS(files=1, bytes=1), formal=lambda *a, **k: (), certificate=lambda *a, **k: ())
        s.truth = NS(opened=True, scanned=[1], unannotated=0, unresolved=0, source=NS())
        s.log = self.common.line(self.r.admin / ('STORE_%d.jsonl' % SEED))
        left, right = x.get('unlisted', 0), M.sealed
        if left:                                         # the folders cannot be listed, the first n times they are compared
            box = [left]

            def sealed(folders):
                if box[0]:
                    box[0] -= 1
                    raise OSError('made-up')
                return right(folders)
            M.sealed = sealed
        self.said.clear()
        try:
            end = s.run()
        except Died:
            end = 'died'
        except Exception as e:
            end = 'EXCEPTION %s %s' % (type(e).__name__, e)
        finally:
            M.sealed = right
        holds = []
        for p, (a, given) in zip(self.admin('HOLD_*'), self.answers):
            h = plainly(json.loads(p.read_bytes()), self.where)
            f = h.get('fault') or {}
            f = f if isinstance(f, dict) else dict(kind=f)
            holds.append(dict({k: h[k] for k in ('state', 'allowed', 'differs', 'open', 'unrecorded', 'folders', 'counts', 'rc') if k in h}, kind=f.get('kind'), category=f.get('category'), records=f.get('records'), answer=a, given=given))
        lines = [{k: v for k, v in w.items() if k in ('state', 'open', 'C', 'rc', 'why', 'action', 'differs')} for w in self.said]
        out = dict(end=end, holds=holds, lines=lines, states=[plainly(json.loads(p.read_bytes()), self.where) for p in self.admin('STATE_*')], stages=self.k)
        if self.r.path('HANDED', SEED).exists():
            out['handed'] = self.handed()
        elif end in ('died', 20):
            for n, arm, how in x['later']:
                p = self.records() / ('stage_%02d' % n) / arm
                if p.is_file():
                    self.spoil(p, how)
            out['close'] = self.close()
        return out

    def handed(self):
        x = plainly(json.loads(self.r.path('HANDED', SEED).read_bytes()), self.where)
        x['judged'] = x['judged'] != 'none'
        return {k: v for k, v in x.items() if k not in ('seconds', 'peak_mb')}

    def close(self):
        def once():
            self.said.clear()
            try:
                assert self.M.close(self.rel, SEED) == 0
                return 'done'
            except self.store.Refused as e:
                return str(e)
            except Exception as e:
                return 'EXCEPTION %s %s' % (type(e).__name__, e)
        was = len(self.admin('STATE_*'))
        out = dict(first=once())
        out['question'] = [{k: v for k, v in w.items() if k not in ('hold', 'order')} for w in self.said if 'hold' in w]
        hold = [w['hold'] for w in self.said if 'hold' in w]
        out['new'] = len(self.admin('STATE_*')) - was
        if hold:
            self.slots.write(self.r.orders / ('ORDER_%d_close.json' % SEED), wire(dict(seed=SEED, hold=hold[-1], action='accept', by='test')))
            out['second'] = once()
            out['asked_again'] = any('hold' in w for w in self.said)
        if self.r.path('HANDED', SEED).exists():
            out['handed'] = self.handed()
        return out

    def empty(self):
        self.clean()
        for d in (self.r.records(SEED), self.r.spare / ('records_%d' % SEED) if self.has_spare else None):
            for p in list(os.scandir(d)) if d else ():
                self.slots.folder_back(p.path)
        p = self.r.spare and self.r.spare / ('STORE_%d.jsonl' % SEED)
        if p and p.exists():
            self.slots.back(p)
