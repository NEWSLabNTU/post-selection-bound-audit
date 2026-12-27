"""One seed of the first read in its own process, from the checked release to its accepted records.
Before the label source is opened: release, prelabel receipts of all three seeds, room on disk and in memory, folders. A refusal
there spends nothing. Then the label source is asked whether its files are there, ACCESS_<seed>.jsonl is created exclusively and synced,
and only then the source is opened, once. How often a file of it had to be asked for again is noted behind it (read_again; the last such line counts). The truth
stays in this process. staged_r11.seed_stage() makes F first and C after it.
The process does not end while staged_r11.unfinished() names anything: it calls finish() on a new private folder, twice by itself,
each time with F and C opened once more through the same reader; what is then still open, a fault of the stage itself, or a record
that check_records42.py refuses is written to HOLD_<seed>_<k>.json and the process waits, with everything in memory, for
orders/ORDER_<seed>_<k>.json = {"action", "by", "hold", "seed"}; hold = the digest of that HOLD file. Actions:
  finish  finish() once more on a new folder      check   run the acceptance once more
  stage   the whole stage once more in a new folder with the truth still in memory; only where the stage itself failed, or C did
  accept  a person has judged. Where a record stays open for good: the acceptance runs and names it; not offered while F_product is
          open, for without it there is no joint step. Where the acceptance refused: the seed is handed over as it is, marked as
          judged; not offered where the acceptance gave no verdict. Where C broke off: the seed goes on without C, marked as judged
  end     end the process; what is open stays named and is lost with it
C broke off while it was read or sealed: first F is completed, then the process waits (C_failed: stage, accept). What F has sealed is not
touched. A stage given again takes the truth from memory and is handed over instead of the first one only if it has C and each record of F
says byte for byte what the first one says, the name it was written under apart. F_gain and F_pick are named where they differ,
are damaged or gone, and decide nothing, live and at a closing. If another one does not: F_differs, accept (the F it had, without C)
or end. After a fault of the stage itself, stage_failed, the stage given again is the one that counts: if a record of F says something else there
than the broken one had sealed, F_differs comes behind finish(), accept (the F given again) or end. 'counts' in the HOLD names the F that accept
hands over. Until a person has let it go C is named as open, in STATE too, so a seed that died while it waited is not closed without a person.
The label source is never scanned a second time. SIGHUP, SIGINT and SIGTERM are ignored from the access on.
STATE_<seed>_<k>.json is written when the stage is over, after every finish() and before every acceptance, HANDED_<seed>.json last. If
the process dies before HANDED, 'close' makes the hand-over from the sealed records and the last state: no label, no ledger and no reader
is touched. Where records were sealed after the last state, or there is none (death while C was read), close first writes the next STATE
from the files themselves; F_product must be among them, whole. Where something is open there, or damaged, or without its log line, or
a STATE had to be passed over, or the acceptance refuses, a person's 'accept' is orders/ORDER_<seed>_close.json, hold = the digest of that state. A seed that a person ended can be closed the same way.
Exit 0 done, 10 refused with nothing spent by this start, 20 ended by an order.
Usage (by parent41.py): seed41.py <release> <sha256> <seed> [close]"""
import json
import os
import re
import signal
import subprocess
import sys
import time
from hashlib import sha256
from pathlib import Path

import numpy as np

import common41 as c
import labels41
import ledger41
import staged_r11 as staged
from store41 import ARMS, Refused, Sink, digest, fresh, named, need, opened, put, read_json, sha, wire

BY_ITSELF = 2
BOTH = ('F_gain', 'F_pick', 'F_decision')                             # kept beside the registered records; nothing in this file waits for them, asks about them or chooses by them
ROOM_GB, MEMORY_GB = 5., 16.


class Truth:
    """The one opening of the label source. scanned: every window of it was delivered; y: the annotations too."""

    def __init__(self, r, src, seed):
        self.r, self.src, self.seed, self.scanned, self.y, self.selected, self.opened = r, src, seed, None, None, None, False

    def open(self):
        need(not self.opened, 'label_source_consumed')
        r, src, doc = self.r, self.src, self.r.doc
        rows = labels41.rows(src)
        self.source = labels41.attach(r.rel, src.files, self.seed, rows)
        self.source.ready()
        need(self.seed != c.SEEDS[0] or time.time_ns() < doc['expires_ns'], 'not_valid_now')
        for s in ('SIGHUP', 'SIGINT', 'SIGTERM'):
            if hasattr(signal, s):
                signal.signal(getattr(signal, s), signal.SIG_IGN)
        try:
            put(r.path('ACCESS', self.seed), wire(dict(
                seed=self.seed, attempt=1, at=c.clock(), run=doc['run'], release=r.rel.sha, purpose=doc['kind'], labels=doc['labels'],
                ledgers={k: doc['ledgers'][str(self.seed)][k] for k in ('F', 'C', 'O', 'O_CERT')}, shared_log=doc['access_log'])))
        except FileExistsError:
            raise Refused('attempt_consumed')
        self.opened = True
        self.source.told = lambda: self.counted('a label file is asked for again')
        y = []
        for i, (sid, valid, t) in enumerate(self.source.scan(rows)):
            need(i < len(src.ids) and sid == src.ids[i] and np.shape(valid) == (30,) and np.asarray(valid).all(), 'label_window')
            t = np.array(t, dtype=np.float64)
            need(t.shape == (30, 2) and np.isfinite(t).all(), 'label_window')
            y.append(t)
        need(len(y) == len(src.ids), 'label_count')
        self.scanned = y
        if hasattr(self.source, 'fit'):                  # of the past alone: how far the source's own histories are from those the model was fed
            c.say(step='seed', seed=self.seed, state='labels scanned', **dict(self.source.fit, largest=int(np.ceil(1e9 * self.source.fit['largest'])), unit='nm'))

    def take(self):
        if self.y is None:
            try:
                self.read()
            finally:
                self.counted()
        return self.y

    def read(self):
        if self.scanned is None:
            self.open()
        ids = self.src.ids
        found = self.source.annotations(ids)
        need(set(found) <= set(ids) and all(isinstance(a['selected'], (set, frozenset)) and all(isinstance(x, str) for x in a['selected'])
                                            for a in found.values()), 'annotation_form')      # numbers would match no object, silently
        self.selected = [frozenset(found[s]['selected']) if s in found else None for s in ids]           # none: no label rows
        self.annotated = [s in found for s in ids]
        self.unannotated, self.unresolved = self.annotated.count(False), sum(a['unresolved'] for a in found.values())
        self.y = self.scanned

    def counted(self, state=None):
        """Behind the access record: at once whenever a label file is asked for again, so that the number outlives the process, and when they were
        taken, also where the source refused. What cannot be written ends nothing."""
        if self.opened:
            try:
                n = dict(seed=self.seed, state=state or ('label files read' if self.y is not None else 'label files not read to the end'), read_again=getattr(self.source, 'fit', {}).get('read_again', 0))
                c.say(step='seed', **n)
                with open(self.r.path('ACCESS', self.seed), 'rb+') as f:
                    f.seek(-1, os.SEEK_END)
                    torn = f.read(1) != b'\n'            # the note before it, cut off by a full disk
                    f.seek(0, os.SEEK_END)
                    f.write(b'\n' * torn + wire(dict(at=c.clock(), **n)))
                    f.flush()
                    os.fsync(f.fileno())
            except Exception:
                pass


def acceptance(r, seed, folders):
    k = 1 + len(list(r.admin.glob('CHECK_%d_*' % seed)))
    p = subprocess.run([sys.executable, '-B', '-s', str(c.HERE / 'check_records42.py'), *map(str, folders)], capture_output=True)
    put(r.path('CHECK', seed, k), wire(dict(rc=p.returncode, folders=[str(f) for f in folders],
                                            out=p.stdout.decode('utf-8', 'replace'), err=p.stderr.decode('utf-8', 'replace')[-4000:])))
    said = p.stdout.decode('utf-8', 'replace').split('\n')[-2:-1]                  # killed or broken off: no verdict, whatever the code
    return p.returncode if p.returncode in (0, 1, 3) and said and said[0].startswith(('F ACCEPTED, C ', 'F REFUSED, C ')) else -1


class Seed:
    differs = []                                         # records of F that a stage given again did not give back as they were sealed

    def __init__(self, rel, seed):
        self.r, self.seed, self.t0, self.holds, self.folders = c.Run(rel), seed, time.time(), 0, []
        self.notes, self.owed = 0, None
        r, doc = self.r, rel.doc
        need(not r.path('ACCESS', seed).exists(), 'attempt_consumed')
        for s in c.SEEDS:
            p = read_json(r.path('PRELABEL', s))
            need(p['release'] == rel.sha and p['seed'] == s, 'prelabel_receipt')
            if s < seed:
                need(read_json(r.path('HANDED', s))['release'] == rel.sha, 'order_of_seeds')
        need(c.free_gb(r.root) >= ROOM_GB, 'room_on_disk')
        need(c.available_gb() >= MEMORY_GB or rel.mode == 'made-up', 'memory')
        self.src = src = c.reader(rel, 'seed_%d' % seed)
        src.roster()
        need(src.index == p['index'] == read_json(r.path('PRELABEL', seed))['index'], 'roster_changed')
        src.histories()
        src.open(seed)
        self.table = ledger41.table(src.files, doc['tables'][str(seed)], seed)
        self.draws = c.registered(len(src.ids))
        self.truth = Truth(r, src, seed)
        self.log = c.line(r.admin / ('STORE_%d.jsonl' % seed))
        for spare in (False, True):
            if r.spare or not spare:
                r.records(seed, spare).mkdir(mode=0o700, exist_ok=True)

    def folder(self, kind, spare=False):
        base = self.r.records(self.seed, spare)
        k = 1 + sum(p.name.startswith(kind + '_') for b in {self.r.records(self.seed), base} for p in b.iterdir())
        n = 1 if kind == 'stage' else number_of_stage(self.folders[0])
        new = fresh(base, '%s_%02d%s' % (kind, k, '' if n == 1 else '_of_%02d' % n))       # last_state() must know which stage it completes
        log = c.line(self.r.spare / ('STORE_%d.jsonl' % self.seed)) if spare else self.log     # each disk carries its own line
        return Sink(new, log), new

    def stage(self):
        sink, where = self.folder('stage')
        self.folders = [where]
        return c.stage(self.src, self.r.doc, self.seed, self.table, self.draws, lambda: (self.truth.take(), self.truth.selected, self.truth.annotated), sink, c.tolerance(self.r.doc))

    def finish(self, out, spare=False):
        """Whatever finish() raises leaves the seed as it was."""
        sink, where = self.folder('finish', spare)
        self.folders.append(where)
        return staged.finish(out, sink, self.draws, c.again(self.src, self.seed, 'F'), c.again(self.src, self.seed, 'C'))

    def state(self, out):
        """Digests and states, no result: what 'close' needs if the process dies from here on."""
        return dict(release=self.r.rel.sha, seed=self.seed, handed=staged.handed(out), folders=[str(f) for f in self.folders], unannotated=self.truth.unannotated, unresolved=self.truth.unresolved,
                    open=staged.unfinished(out) + ['C'] * bool(out.failure), differs=self.differs)

    def note(self, out):
        self.notes, self.owed = self.notes + 1, None
        try:
            c.whole(self.r.path('STATE', self.seed, self.notes), wire(self.state(out)))
        except OSError:                                  # no room: wait() tries it again beside HOLD
            self.owed = out

    def wait(self, state, allowed, **more):
        """Name what is open and wait for a person. Returns the order."""
        self.holds += 1
        k = self.holds
        data = wire(dict(more, seed=self.seed, state=state, allowed=list(allowed), run=self.r.doc['run'], at=c.clock(), folders=[str(f) for f in self.folders]))
        kept, tried = False, 0.
        c.say(step='seed', seed=self.seed, state='holding', why=state, hold=sha(data), order='ORDER_%d_%02d.json' % (self.seed, k))
        while True:
            if (not kept or self.owed) and time.time() - tried > 60:         # a full disk must not end the wait, nor fill with parts
                tried = time.time()
                if self.owed:
                    self.note(self.owed)
                try:
                    put(self.r.path('HOLD', self.seed, k), data)
                    kept = True
                except FileExistsError:
                    kept = True
                except OSError:
                    pass
            try:
                x = json.loads((self.r.orders / ('ORDER_%d_%02d.json' % (self.seed, k))).read_bytes())
                if x['seed'] == self.seed and x['hold'] == sha(data) and x['action'] in allowed and x['by']:
                    c.say(step='seed', seed=self.seed, state='order taken', action=x['action'])
                    return x
            except (OSError, ValueError, KeyError, TypeError):
                pass
            time.sleep(self.r.doc['poll_seconds'])

    def told_apart(self, arms):
        """Adds to differs, which is never emptied: what came out otherwise once stays in every STATE and in the hand-over."""
        both = {*self.differs, *arms}                    # once: arms may be a generator
        self.differs = [a for a in ARMS if a in both]

    def no_C(self, out):
        """C broke off. Asks until a person lets the seed go without it, or a stage given again has C and the same F, F_gain and F_pick
        apart: (its state, None) or (None, the order). In every other case the first stage stays the one that counts."""
        first, state, words, why = self.folders, 'C_failed', ('stage', 'accept'), dict(category='C', **out.failure_at)
        keeps = 'the F %s, without C' % ('sealed first' if number_of_stage(Path(first[0])) == 1 else 'given again')      # there: the stage itself had broken off before
        while True:
            x = self.wait(state, words, fault=why, differs=self.differs, **(dict(counts=keeps) if state == 'F_differs' or self.differs else {}))
            if x['action'] != 'stage':
                return None, x
            try:
                other = []
                try:
                    new = self.stage()
                    for k in range(0 if new.failure else BY_ITSELF):
                        if staged.unfinished(new):       # a passing fault of one record, as after a first stage
                            try:
                                self.finish(new, spare=bool(self.r.spare) and k % 2 == 1)
                            except BaseException:
                                pass
                finally:                                 # also what it sealed before it broke off
                    was, now = sealed(first), sealed(self.folders)
                    other = unlike(was, now)
                    self.told_apart(other)
                if gives_back(was, now) and not new.failure:
                    return new, None
                why = dict(category='C', **new.failure_at) if new.failure else dict(
                    kind='none', category='F_differs' if weighs(other) else 'F_not_whole', where=[], records=sorted(set(said(was)) - set(said(now)) - {*staged.LOOSE}))
            except BaseException as e:
                why = c.fault(e)
            if weighs(other):
                state, words = 'F_differs', ('accept', 'end')
            self.folders, new = first, None

    def run(self):
        out, judged, without_C, let, broken = None, 'none', False, set(), []
        while out is None:
            try:
                out = self.stage()
            except BaseException as e:
                if not self.truth.opened:
                    raise
                broken += self.folders
                x = self.wait('stage_failed', ('stage', 'end') if self.truth.scanned is not None else ('end',), fault=c.fault(e), windows=getattr(self.truth.source, 'wrong', {}))
                if x['action'] == 'end':
                    return 20
        c.say(step='seed', seed=self.seed, state='stage over', open=staged.unfinished(out), C='sealed' if 'C' in out.receipts else 'absent')
        apart, cause = 'F_not_compared', dict(kind='none', where=[])
        for _ in range(3):                               # what the stage before had sealed when it broke off, against what this one says
            try:
                self.told_apart(a for f in broken for a in unlike(sealed([f]), sealed(self.folders)))
                apart, cause = 'F_differs' if weighs(self.differs) else '', dict(kind='none', where=[])
                break
            except Exception as e:                       # a passing fault of the disk is neither agreement nor the end of the seed
                cause = c.fault(e)
                time.sleep(1)
        else:
            self.told_apart(['F'])
        self.note(out)
        tries = 0
        while True:
            while set(staged.unfinished(out)) - let:
                last = 'none'
                try:
                    self.finish(out, spare=bool(self.r.spare) and tries % 2 == 1)
                except BaseException as e:
                    last = c.fault(e)
                tries += 1
                self.note(out)
                if set(staged.unfinished(out)) - let and tries >= BY_ITSELF:
                    x = self.wait('records_open', ('finish', 'accept', 'end') if staged.kept(out.receipts, 'F_product') else ('finish', 'end'), open=staged.unfinished(out), unrecorded=dict(out.unrecorded), fault=last)
                    if x['action'] == 'end':
                        return 20
                    if x['action'] == 'accept':
                        let = set(staged.unfinished(out))
            if apart:                                    # asked when F_product is sealed: a death while it waits must not lose it
                x = self.wait('F_differs', ('accept', 'end'), fault=dict(cause, category=apart), differs=self.differs, counts='the F given again')
                if x['action'] == 'end':
                    return 20
                judged, apart = sha(wire(x)), ''
            if out.failure and not without_C:            # in a live stage only C sets it
                new, x = self.no_C(out)
                if new:
                    out, tries = new, 0                  # what a person let through is not asked again
                    c.say(step='seed', seed=self.seed, state='stage over, the registered F as before', open=staged.unfinished(out), C='sealed', differs=self.differs)
                    self.note(out)
                    continue
                if x['action'] == 'end':
                    return 20
                judged, without_C = sha(wire(x)), True
            self.note(out)
            try:
                rc, why = acceptance(self.r, self.seed, self.folders), 'none'
            except BaseException as e:
                rc, why = -1, c.fault(e)
            c.say(step='seed', seed=self.seed, state='acceptance', rc=rc)
            if rc in (0, 3):
                break
            x = self.wait('acceptance_refused', ('check', 'end') if rc == -1 else ('check', 'accept', 'end'), rc=rc, fault=why)
            if x['action'] == 'end':
                return 20
            if x['action'] == 'accept':
                judged = sha(wire(x))
                break
        done = dict(self.state(out), acceptance=rc, judged=judged, closed='by the process of the read', files=self.src.files.files, bytes=self.src.files.bytes, seconds=round(time.time() - self.t0),
                    peak_mb=c.peak_mb())
        while True:                                      # the records are sealed; only this receipt keeps the process
            try:
                c.whole(self.r.path('HANDED', self.seed), wire(done))
                break
            except OSError as e:
                if self.r.path('HANDED', self.seed).exists():        # whole and in place, only the folder could not be synced
                    break
                self.wait('receipt_not_written', ('finish',), fault=c.fault(e))
        c.say(step='seed', seed=self.seed, state='handed', seconds=done['seconds'], peak_mb=done['peak_mb'])
        return 0


def number_of(state):
    return int(state.stem.split('_')[2])


def number_of_stage(folder):
    """Of stage_02, or of finish_01_of_02, which completes it; finish_01 completes the first."""
    kind, k, *more = Path(folder).name.split('_')
    return int(k) if kind == 'stage' else int(more[-1]) if more else 1


def told(r, seed):
    """The lines both disks carry about sealed and failed records. A line cut off by the death or by a full disk, or damaged, is passed over."""
    for a in (r.admin, r.spare):
        p = a and a / ('STORE_%d.jsonl' % seed)
        for line in p.read_bytes().split(b'\n') if p and p.exists() else ():
            try:
                e = json.loads(line)
                if named(e['arm']) and (e['event'] == 'sealed' and digest(e['sha256']) or e['event'] == 'failed' and type(e['kind']) is str):
                    yield e
            except (ValueError, KeyError, TypeError):
                pass


def first_line(p):
    """(header line, digest, digest without the name it was written under) of one sealed record, read in pieces of 1 MB. Three times None if it
    cannot be read."""
    try:
        with opened(p) as f:
            line = bare = f.readline()
            try:
                bare = wire(dict(json.loads(line), arm='any'))
            except (ValueError, TypeError):
                pass
            d, e = sha256(line), sha256(bare)
            for b in iter(lambda: f.read(1 << 20), b''):
                d.update(b)
                e.update(b)
        return line, d.hexdigest(), e.hexdigest()
    except (OSError, Refused):
        return None, None, None


def sealed(folders):
    return {p.name: first_line(p) for f in folders for p in Path(f).iterdir() if named(p.name)}


def said(seen):
    """{record of F: its digest without the name it was written under}, None if it cannot be read. An analysis stored as failed says nothing yet."""
    out = {}
    for arm in (a for a in ARMS if a[0] == 'F' and staged.kept(seen, a)):
        line, _, bare = seen[staged.kept(seen, arm)]
        try:
            if arm not in staged.WHERE or staged.settled(json.loads(line)['document']):
                out[arm] = bare
        except (ValueError, KeyError, TypeError):
            out[arm] = None
    return out


def unlike(one, two):
    """The records of F that both stages sealed and that do not say the same."""
    one, two = said(one), said(two)
    return [a for a in one if a in two and (one[a] is None or one[a] != two[a])]


def weighs(arms):
    """Those of these record or file names that decide anything here: all but F_gain and F_pick, with a number behind them or without."""
    return {a for a in arms if re.sub(r'_\d+$', '', a) not in BOTH}


def gives_back(one, two):
    """May the stage given again stand for the first? All that one has of F is there and says the same, F_gain and F_pick apart. F_decision is waited for nowhere."""
    return not weighs(unlike(one, two)) and set(said(one)) - {*staged.LOOSE} <= set(said(two))


KEYS = {'seed', 'index', 'receipts', 'failure', 'record_error', 'unrecorded', 'item12'}


def last_state(r, seed):
    """(state, number). The last one on disk if it still tells what is there; otherwise the next one, made from the files: the store gives a
    file its own name only after it was read back whole. A record keeps the digest the last state or its log line gave it, a journal the one
    in the header of its product: a file that does not have it, or is gone, is named in 'changed'. A file without a line is named in
    'unlogged', a STATE that is damaged or contradicts a file and its line in 'passed_over'. Only F_product has to be whole. Of two stages the
    first counts; the one given again for C only if it has the product of C and the same F, F_gain and F_pick apart. Where their F differ, 'differs' names it."""
    states = sorted(r.admin.glob('STATE_%d_*.json' % seed), key=number_of)
    index = read_json(r.path('PRELABEL', seed))['index']
    number = lambda f: int(f.name.split('_')[1])
    homes = [b for b in (r.records(seed), r.records(seed, True) if r.spare else None) if b and b.is_dir()]
    away = bool(r.spare) and len(homes) < 2              # its folder was made there before the labels were opened
    stages = sorted((f for f in r.records(seed).glob('stage_*')), key=number, reverse=True)
    later = sorted((f for b in homes for f in b.glob('finish_*')), key=number)
    logged, failed = {}, {}
    for e in told(r, seed):
        if e['event'] == 'sealed':
            logged.setdefault(e['arm'], []).append(e['sha256'])
        else:
            failed[e['arm']] = e['kind']
    every = []
    for where in stages:
        folders, at = [where] + [f for f in later if number_of_stage(f) == number(where)], {}
        for p in (p for f in folders for p in sorted(f.iterdir()) if named(p.name)):
            need(p.name not in at, 'records_changed')
            at[p.name] = p
        every.append((folders, {arm: first_line(p) for arm, p in at.items()}))
    found = [y for y in every if staged.kept(y[1], 'F_product')]
    need(found, 'spare_disk_absent' if away else 'nothing_to_close')

    def fit(path):                                       # (state, its folders, what lies there)
        try:
            x = read_json(path)
            h = x['handed']
            right = (x['release'], x['seed'], h['seed'], h['index']) == (r.rel.sha, seed, seed, index) and KEYS <= set(h) and type(x['open']) is list and 'unannotated' in x
            f, s = [y for y in found if str(y[0][0]) == x['folders'][0]][0]
            against = [a for a, d in h['receipts'].items() if a in s and s[a][1] != d and s[a][1] in logged.get(a, [])]
            return (x, f, s) if right and not against and all(digest(d) for d in h['receipts'].values()) else None
        except (OSError, Refused, KeyError, TypeError, AttributeError, IndexError):
            return None
    over = []
    for p in reversed(states):
        y = fit(p)
        if y:
            x, folders, seen = y
            break
        over.append(p.name)
    else:
        x, (folders, seen) = None, found[0]
        for f, s in found[1:]:                           # a stage given again that died early: the one before may hold more of the same
            if len(weighs(s)) > len(weighs(seen)) or weighs(unlike(s, seen)):
                folders, seen = f, s
    for f, s in found:                                   # given again for C, whole, and gone before its first STATE
        if number(f[0]) > number(folders[0]) and staged.kept(s, 'C_product') and not staged.kept(seen, 'C_product') and gives_back(seen, s):
            x, folders, seen = None, f, s
            break
    differs = sorted({a for f, s in every if f[0] != folders[0] for a in unlike(seen, s)})      # also of a stage that broke off without a product
    got, changed = dict(x['handed']['receipts']) if x else {}, []
    for arm, (_, h, _) in seen.items():
        pins = [got[arm]] if arm in got else logged.get(arm, [h])
        if h is None or h not in pins:
            changed.append(arm)
            h = pins[-1]
        if h:
            got[arm] = h
    changed = sorted(changed + [arm for arm in got if arm not in seen])
    need(staged.kept(got, 'F_product') not in changed, 'records_changed')

    def head(arm):                                       # None: not there, or not as it was sealed
        a = staged.kept(got, arm)
        return None if a is None or a in changed else json.loads(seen[a][0])
    for arm in 'FC':                                     # the product was made from this journal and no other
        pin = (head(arm + '_product') or {}).get('source')
        if pin:
            got[arm] = pin
            changed = sorted(set(changed) - {arm} | ({arm} if seen.get(arm, (None, None))[1] != pin else set()))
    due = ('F_product', 'F_statistics', 'F_acted') + staged.THREE + (('C_product', 'C_profile') if 'C' in got else ())
    still = [a for a in due if staged.kept(got, a) is None or a in staged.WHERE and head(a) and not staged.settled(head(a)['document'])]
    lost = head('F_product')['gate']['pass'] and 'C' not in got
    spare = 'absent' if away and (still or weighs(changed) or lost) else 'there or not needed'
    if x and not over and x['handed']['receipts'] == got and x.get('changed', []) == changed and x.get('spare', 'there or not needed') == spare \
            and sorted(x.get('differs', [])) == differs:
        return x, number_of(states[-1])
    donors = ((head('F_projection') or dict(document={}))['document'].get('donor_sequence') or {}).get('item12_sha256')
    ended = None if not lost or staged.kept(got, 'C_product') else failed.get('C', 'the_process_ended')
    base = x['handed'] if x else dict(seed=seed, index=index, record_error=None, item12=None, unrecorded={}, failure=ended)
    base = dict(base, receipts=got, item12=base['item12'] or donors, failure=ended if base['failure'] == 'the_process_ended' else base['failure'],
                unrecorded={a: k for a, k in {**failed, **base['unrecorded']}.items() if named(a) and a != 'C' and a not in got})
    return dict(release=r.rel.sha, seed=seed, handed=base, folders=[str(f) for f in folders], unannotated=x['unannotated'] if x else 'not known', unresolved=x.get('unresolved', 'not known') if x else 'not known',
                open=still + ['C'] * lost, changed=changed, spare=spare, differs=differs,
                passed_over=sorted(over + (x.get('passed_over', []) if x else [])),
                unlogged=sorted(set(seen) - set(logged)), made='from the sealed files; failed tries only as far as the logs name them'), None


def opens(x):
    """What the joint step will do with this hand-over, tried before it is final: it opens no journal and no label."""
    def read(arm):
        p, = [Path(f) / arm for f in x['folders'] if (Path(f) / arm).exists()]
        return p.read_bytes()
    try:
        staged.restore(x['handed'], read, x['handed']['index'])
    except Exception as e:
        c.say(step='seed', seed=x['seed'], state='the joint step could not open this hand-over', **c.fault(e))
        raise Refused('joint_step_would_refuse') from None


def close(rel, seed):
    """The process of the read is gone and its records are there. Nothing is computed; an acceptance that refuses is left to a person."""
    r = c.Run(rel)
    need(r.path('ACCESS', seed).exists() and not r.path('HANDED', seed).exists(), 'nothing_to_close')
    x, k = last_state(r, seed)
    need(x['release'] == rel.sha and x['seed'] == seed, 'nothing_to_close')
    if k is None:
        c.whole(r.path('STATE', seed, 1 + max([number_of(p) for p in r.admin.glob('STATE_%d_*.json' % seed)], default=0)), wire(x))
    rc, judged = acceptance(r, seed, x['folders']), 'none'
    asks = {a: x[a] for a in ('open', 'changed', 'unlogged', 'passed_over', 'differs') if weighs(x.get(a) or ())}
    if rc not in (0, 3) or asks:
        hold, order = sha(wire(x)), r.orders / ('ORDER_%d_close.json' % seed)
        need(rc != -1, 'acceptance_gave_no_verdict')     # killed or broken off: the same line may be given again
        need(staged.kept(x['handed']['receipts'], 'F_product'), 'acceptance_refused')
        try:
            o = json.loads(order.read_bytes())
            right = o['seed'] == seed and o['hold'] == hold and o['action'] == 'accept' and o['by']
        except (OSError, ValueError, KeyError, TypeError):
            right = False
        if not right:
            c.say(step='seed', seed=seed, state='the spare disk is not there: put it back and give the line again; only if it is lost, a person may let it through' if x.get('spare') == 'absent' else 'a person may let it through', rc=rc, **asks, hold=hold, order=order.name)
        need(right, 'acceptance_refused')
        judged = sha(wire(o))
    opens(x)
    try:
        c.whole(r.path('HANDED', seed), wire(dict(x, acceptance=rc, judged=judged, closed='from the sealed records, after the process of the read had died')))
    except OSError:
        if not r.path('HANDED', seed).exists():          # in place, only the folder could not be synced: done
            raise
    c.say(step='seed', seed=seed, state='handed, closed from the sealed records', rc=rc)
    return 0


if __name__ == '__main__':
    seed, s, before = int(sys.argv[3]), None, False
    try:
        need(seed in c.SEEDS and sys.argv[4:] in ([], ['close']), 'seed')
        rel = c.release(sys.argv[1], sys.argv[2])
        need(not rel.free, 'label_free_release')
        before = c.Run(rel).path('ACCESS', seed).exists()
        alive = c.lock(c.Run(rel).admin / ('ALIVE_%d' % seed), 'seed_is_running')
        if sys.argv[4:]:
            rc = close(rel, seed)
        else:
            s = Seed(rel, seed)
            rc = s.run()
    except BaseException as e:
        if s and s.truth.opened:
            s.wait('unexpected', ('end',), fault=c.fault(e))
            sys.exit(20)
        c.say(step='seed', seed=seed, state='refused; an earlier start opened the labels of this seed' if before else 'refused, nothing spent', **c.fault(e))
        sys.exit(10)
    sys.exit(rc)
