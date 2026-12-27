"""States of sealed records at a closing: how a state is described, put on the disk, and asked of close().
A state: dict(gate, spare, stages=[dict(arms={arm: cond}, C=cond, fin='main'|'spare')], states=which STATE files, unl=whether a STATE names a record without a log line, rc=None|-1)
Conditions of one record in one stage (they are the same words for registered records and for the two):
  never           nothing was tried (the process was gone before)
  absent          two tries failed: two 'failed' lines, no file
  ok, other       sealed under its own name; other = one number moved by 1e-9, so another digest
  two, twoother   the first try failed, sealed as <arm>_2
  late, lateother two tries failed, sealed as <arm>_3 in the finish folder of that stage
  dmg, twodmg, latedmg, otherdmg   sealed, logged, then one byte of the body changed      dmghead   one byte of the header line, no JSON any more
  unread          sealed and logged; what stands under the name cannot be opened as a file (a folder is there)
  unlogged, unlother  sealed, but no log line
  gone            sealed and logged, the file is not there
  unsealed        the bytes stand under <arm>.unsealed, one 'failed' line
  bad             an analysis stored as failed                badlate   stored as failed, and complete as <arm>_2 in the finish folder
  swap            sealed as A, and the bytes of content B stand there (by hand)          dupe   the same name in the stage and in its finish folder (by hand)"""
import json
import os
from pathlib import Path

import lib
from lib import BOTH, ORDER, REG, SEED, THREE, WHERE, damaged, plainly, record, sha, wire

OPEN = ('F_product', 'F_statistics', 'F_acted') + THREE


def places(arm, cond, F, C, gate):
    """[(folder kind, file name, bytes or None for a folder)], [(event, name, digest or kind, folder kind)], {name: (digest as sealed, content, settled)}"""
    x = 'B' if 'other' in cond or cond == 'unlother' else 'A'
    doc = 'bad' if cond in ('bad', 'badlate') else 'gate' if gate == 'f' and arm in ('F_projection',) else 'ok'
    files, events, sealed = [], [], {}
    failed = lambda name, at='stage': events.append(('failed', name, 'OSError', at))

    def seal(name, at, x=x, doc=doc, log=True, there=True, how=None):
        b = record(arm, name, F, x, doc, C, gate)
        if log:
            events.append(('sealed', name, sha(b), at))
        sealed[name] = (sha(b), x, doc != 'bad', at)
        if there:
            files.append((at, name, None if how == 'unread' else damaged(b, how) if how else b))
    if cond == 'never':
        pass
    elif cond == 'absent':
        failed(arm), failed(arm + '_2')
    elif cond in ('ok', 'other', 'bad'):
        seal(arm, 'stage')
    elif cond in ('two', 'twoother', 'twodmg'):
        failed(arm)
        seal(arm + '_2', 'stage', how='body' if cond == 'twodmg' else None)
    elif cond in ('late', 'lateother', 'latedmg'):
        failed(arm), failed(arm + '_2')
        seal(arm + '_3', 'finish', how='body' if cond == 'latedmg' else None)
    elif cond in ('dmg', 'otherdmg'):
        seal(arm, 'stage', how='body')
    elif cond == 'dmghead':
        seal(arm, 'stage', how='head')
    elif cond == 'unread':
        seal(arm, 'stage', how='unread')
    elif cond in ('unlogged', 'unlother'):
        seal(arm, 'stage', log=False)
    elif cond == 'gone':
        seal(arm, 'stage', there=False)
    elif cond == 'unsealed':
        failed(arm)
        files.append(('stage', arm + '.unsealed', record(arm, arm, F, x, doc, C, gate)[:-1]))
    elif cond == 'badlate':
        seal(arm, 'stage')
        seal(arm + '_2', 'finish', x='A', doc='ok')
    elif cond == 'swap':
        b = record(arm, arm, F, 'B', doc, C, gate)
        seal(arm, 'stage', x='A', there=False)
        files.append(('stage', arm, b))
    elif cond == 'dupe':
        seal(arm, 'stage')
        files.append(('finish', arm, record(arm, arm, F, 'A', doc, C, gate)))
    else:
        raise ValueError(cond)
    return files, events, sealed


def lay(state):
    """The whole state as {relative path: bytes or None}, folders, log lines per disk, STATE documents, and per stage what counts for the verdict."""
    gate, tree, dirs, logs, stages, number = state['gate'], {}, set(), dict(main=[], spare=[]), [], 0
    for n, s in enumerate(state['stages'], 1):
        F = 'B' if 'other' in s['arms'].get('F', 'ok') or s['arms'].get('F') == 'unlother' else 'A'
        Cx = 'B' if s['C'].get('C', 'never') == 'other' else 'A'
        home, files, events, sealed = 'main/stage_%02d' % n, [], [], {}
        for arm in ORDER:
            cond = s['arms'].get(arm, 'never') if arm[0] == 'F' else s['C'].get(arm, 'never')
            if arm == 'F':                               # its own content decides F; the word 'other' is F == 'B'
                a, b, c = places('F', cond, F, 'A', gate)
            else:
                a, b, c = places(arm, cond, F, Cx, gate)
            files += a
            events += b
            sealed.update(c)
        fin = None
        if s['made'] or any(x[0] == 'finish' for x in files):
            number += 1
            fin = '%s/finish_%02d%s' % (s['fin'], number, '' if n == 1 else '_of_%02d' % n)
        dirs.add(home)
        if fin:
            dirs.add(fin)
        for at, name, b in files:
            tree['%s/%s' % (home if at == 'stage' else fin, name)] = b
        for kind, name, what, at in events:
            logs[s['fin'] if at == 'finish' else 'main'].append(dict(event='sealed', arm=name, sha256=what, bytes=1) if kind == 'sealed' else dict(event='failed', arm=name, kind=what))
        stages.append(dict(n=n, home=home, fin=fin, sealed=sealed, events=events, F=F, files=files))
    return tree, dirs, logs, stages


def last(sealed, arm):
    return max((k for k in sealed if k == arm or k[:len(arm) + 1] == arm + '_' and k[len(arm) + 1:].isdigit()), key=lambda k: (len(k), k), default=None)


def differing(one, two, F1, F2):
    """The records of F both stages sealed (and settled) whose contents were not the same when they were sealed."""
    out = []
    for arm in ORDER:
        if arm[0] == 'F':
            a, b = last(one, arm), last(two, arm)
            if a and b and one[a][2] and two[b][2] and (one[a][1] != two[b][1] or F1 != F2):
                out.append(arm)
    return out


def state_file(state, stages, k, stale, path):
    """What the program writes for stage k as the one that counts."""
    s, gate = stages[k], state['gate']
    unlogged = {n for n in s['sealed']} - {n for e, n, _, _ in s['events'] if e == 'sealed'}
    got = {n: v for n, v in s['sealed'].items() if not (stale and v[3] == 'finish') and (state['unl'] or n not in unlogged)}
    receipts = {n: v[0] for n, v in got.items()}
    C = 'C' in receipts
    still = [a for a in OPEN + (('C_product', 'C_profile') if C else ()) if last(got, a) is None or a in WHERE and not got[last(got, a)][2]]
    failure = None if C or gate == 'f' else 'OSError'
    differs = sorted({a for j in range(len(stages)) if j != k for a in differing(stages[j]['sealed'], s['sealed'], stages[j]['F'], s['F'])}, key=ORDER.index)
    return dict(release=lib.REL, seed=SEED, folders=[path(f) for f in (s['home'], None if stale else s['fin']) if f], unannotated=0, unresolved=0, open=still + ['C'] * bool(failure), differs=differs,
                handed=dict(seed=SEED, index=lib.INDEX, receipts=receipts, failure=failure, record_error=None, unrecorded={n: w for e, n, w, at in s['events'] if e == 'failed' and n != 'C' and not (stale and at == 'finish')},
                            item12=sha(b'donors') if gate == 'p' and last(got, 'F_projection') and got[last(got, 'F_projection')][2] else None))


VARIANTS = ('none', 'first', 'last', 'both', 'firstcut', 'bothcut', 'lastcut', 'laststale', 'firststale')


def state_files(state, stages, path):
    v, n, end = state['states'], state['gate'], len(stages) - 1
    doc = lambda k, stale=False: wire(state_file(state, stages, k, stale, path))
    cut = lambda b: b[:len(b) // 2]
    return dict(none=lambda: [], first=lambda: [doc(0)], last=lambda: [doc(end)], both=lambda: [doc(0), doc(end)], firstcut=lambda: [cut(doc(0))], bothcut=lambda: [doc(0), cut(doc(end))],
                lastcut=lambda: [cut(doc(end))], laststale=lambda: [doc(end, True)], firststale=lambda: [doc(0, True)])[v]()


class Closing(lib.World):
    def __init__(self, *a):
        self.now, self.here, self.stock = {}, set(), {}      # stock: parked files by what they hold, taken again as they are
        super().__init__(*a)

    def path(self, rel):
        disk, rest = rel.split('/', 1)
        return self.records(disk == 'spare') / rest

    def put(self, state):
        """The state on the disk; only what differs from the last one is touched."""
        self.clean()
        if (self.where / 'spare_off').exists():
            os.rename(self.where / 'spare_off', self.spare)
        tree, dirs, logs, stages = lay(state)
        for rel in [r for r, b in self.now.items() if r not in tree or tree[r] != b]:
            b = self.now.pop(rel)
            if b is None:
                self.slots.folder_back(self.path(rel))
            else:
                self.slots.back(self.path(rel))
                self.stock.setdefault(b, []).append(self.slots.free.pop())
        for d in self.here - dirs:
            self.slots.folder_back(self.path(d))
        for d in dirs - self.here:
            self.slots.folder(self.path(d))
        self.here = dirs
        for rel, b in tree.items():
            if rel not in self.now:
                if b is None:
                    self.slots.folder(self.path(rel))
                elif self.stock.get(b):
                    os.rename(self.stock[b].pop(), self.path(rel))
                else:
                    self.slots.write(self.path(rel), b)
                self.now[rel] = b
        for disk, lines in logs.items():
            if disk == 'main' or self.has_spare:
                self.slots.write((self.r.admin if disk == 'main' else self.r.spare) / ('STORE_%d.jsonl' % SEED), b''.join(wire(dict(x, at='made-up')) for x in lines))
        docs = state_files(state, stages, lambda f: str(self.path(f)))
        for k, b in enumerate(docs, 1):
            self.slots.write(self.r.path('STATE', SEED, k), b)
        self.docs, self.whole = len(docs), {}
        for s in stages:
            for at, name, b in s['files']:
                if '.' not in name:
                    self.whole[str(self.path(s['home'] if at == 'stage' else s['fin'])), name] = b is not None and sha(b) == s['sealed'].get(name, (None,))[0] and s['sealed'][name][2]
        if state['spare'] == 'gone':
            os.rename(self.spare, self.where / 'spare_off')
        self.gate, self.rc = state['gate'], state['rc']
        self.M.acceptance = self.accept

    def clean(self):
        super().clean()
        off = self.where / 'spare_off'
        for d in (self.spare, off):
            p = d / 'run' / ('STORE_%d.jsonl' % SEED)
            if p.exists():
                self.slots.back(p)

    def accept(self, r, seed, folders):
        if self.rc is not None:
            return self.rc
        files = {}
        for f in folders:
            files.update({name: ok for (d, name), ok in self.whole.items() if d == str(Path(f))})
        return lib.verdict(files, self.gate)

    def once(self):
        self.said.clear()
        word = 'done'
        try:
            assert self.M.close(self.rel, SEED) == 0
        except self.store.Refused as e:
            word = str(e)
        except Exception as e:
            word = 'EXCEPTION %s %s' % (type(e).__name__, e)
        return word

    def ask(self, state):
        """close() as a session gives it: once; if it asks, the order with the digest it named, and once more."""
        self.put(state)
        first = self.once()
        said = plainly(self.said, self.where)
        new = [plainly(json.loads(p.read_bytes()), self.where) for p in self.admin('STATE_*')[self.docs:]]
        out = dict(first=first, question=[{k: v for k, v in x.items() if k not in ('hold', 'order')} for x in said if 'hold' in x], new=new)
        hold = [x['hold'] for x in self.said if 'hold' in x]
        if hold:
            self.slots.write(self.r.orders / ('ORDER_%d_close.json' % SEED), wire(dict(seed=SEED, hold=hold[-1], action='accept', by='test')))
            out['second'] = self.once()
            again = [x['hold'] for x in self.said if 'hold' in x]
            out['asked_again'] = bool(again)
            out['more_states'] = len(self.admin('STATE_*')) - self.docs - len(new)
        p = self.r.path('HANDED', SEED)
        if p.exists():
            x = plainly(json.loads(p.read_bytes()), self.where)
            x['judged'] = x['judged'] != 'none'
            out['handed'] = x
        return out
