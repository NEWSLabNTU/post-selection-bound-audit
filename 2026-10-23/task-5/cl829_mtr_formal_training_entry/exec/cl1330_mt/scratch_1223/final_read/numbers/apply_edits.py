"""Puts the proposed changes into a copy of code/ and rehearsal/. Every old text must stand there exactly once. Writes the diff.
Usage: apply_edits.py <delivered first_read_parent, read only> <tree with the copies> <diff to write>"""
import difflib
import sys
from pathlib import Path

WAS, TREE, OUT = map(Path, sys.argv[1:4])
E = {}

E['code/prelabel41.py'] = [
    ("""It writes PRELABEL_<seed>.json: counts and digests, no forecast value and no result of the stand-in. The label source is asked whether its
files are there; nothing of them is opened.
""", """It writes PRELABEL_<seed>.json: counts and digests, how far the two separately written fits and the two feature sets are apart, and the distance
between S0 of F and S0 of C, as aggregates; no forecast value and no result of the stand-in. The label source is asked whether its files are there;
nothing of them is opened. A release without a label source (release41: labels.kind 'none') closes labels41 first: whatever asks for a label from then
on stops this process at once, exit 11.
"""),
    ("import ledger41\nimport projection39\n", "import ledger41\nimport measure41\nimport projection39\n"),
    ("""    t0, r, doc = time.time(), c.Run(rel), rel.doc
""", """    t0, r, doc = time.time(), c.Run(rel), rel.doc
    if rel.free:
        labels41.close(doc['labels']['closed'])
"""),
    ("""    labels41.attach(rel, src.files, seed).ready()
""", """    if not rel.free:
        labels41.attach(rel, src.files, seed).ready()
"""),
    ("""    pair, worst, unequal, made = c.paired(src, doc, seed), 0., 0, []
""", """    pair, worst, unequal, made, shift, apart = c.paired(src, doc, seed), 0., 0, [], measure41.Shift(), measure41.Apart()
"""),
    ("""            unequal += speed != common[4]
""", """            unequal += speed != common[4]
            shift.formal(raw)
"""),
    ("""            need(sid == m.sid and len(around) == len(xy), 'order_rows')
""", """            need(sid == m.sid and len(around) == len(xy), 'order_rows')
            shift.certificate(raw)
"""),
    ("""    z = c.stage(far, doc, seed, table, draws, lambda: zip(*made), Nowhere(), (tol[0] / 10, tol[1]))
    need(z.failure is None and 'C' in z.receipts and not staged.unfinished(z), 'stage_on_the_stand_in')
""", """    try:
        with apart:
            z = c.stage(far, doc, seed, table, draws, lambda: zip(*made), Nowhere(), (tol[0] / 10, tol[1]))
    except Exception:                                    # by how much, if it came to a comparison
        c.say(step='prelabel', seed=seed, state='the stage refused; so far measured', **apart.document(tol, worst))
        raise
    need(z.failure is None and 'C' in z.receipts and not staged.unfinished(z), 'stage_on_the_stand_in')
    need(apart.windows == n and apart.mm and apart.unequal == 0, 'distances_not_measured')
    spent = getattr(src.files, 'seconds', None)
"""),
    ("""               files=src.files.files, bytes=src.files.bytes, seconds=round(time.time() - t0), peak_mb=c.peak_mb())
""", """               files=src.files.files, bytes=src.files.bytes, read_seconds='not measured' if spent is None else round(spent), seconds=round(time.time() - t0), peak_mb=c.peak_mb(),
               S0_F_to_C_mm=shift.document(), label_source='none, closed' if rel.free else 'asked, not opened', **apart.document(tol, worst))
"""),
    ("""        c.say(step='prelabel', seed=seed, state='refused', **c.fault(e))
        sys.exit(10)
""", """        c.say(step='prelabel', seed=seed, state='refused', **c.fault(e))
        sys.exit(10)
    except labels41.Called as e:
        c.say(step='prelabel', seed=seed, state='stopped at once, a label source was asked for in a run without one', **c.fault(e))
        sys.exit(11)
"""),
]

E['code/labels41.py'] = [
    ("""with a function that checks the form of the release's entry for all three seeds; and nothing else.\"\"\"
import json
import os
import stat
""", """with a function that checks the form of the release's entry for all three seeds; and nothing else.
A run of the label-free pass alone has no source: attach() refuses its release, and close() shuts this module for the rest of the process.\"\"\"
import json
import os
import stat
import sys
"""),
    ("""class MadeUp:
""", """class Called(BaseException):
    \"\"\"A label was asked for in a run without a label source. Not an Exception, so that no 'except Exception' on the way can swallow it.\"\"\"


def close(places):
    \"\"\"From here on, in this process and for good: attach(), the making of any source of this module, and every opening of a file below places,
    links resolved, raise Called. It does not see what a library written in C opens by itself (HDF5, TensorFlow).\"\"\"
    def refuse(*_, **__):
        raise Called('label_source_in_a_label_free_run')

    def watch(event, args):
        if event == 'open' and isinstance(args[0], (str, bytes, os.PathLike)):
            p = os.path.normcase(os.path.realpath(os.fsdecode(args[0])))
            if any(p == x or p.startswith(x + os.sep) for x in shut):
                refuse()
    shut = [os.path.normcase(os.path.realpath(x)) for x in places]
    for x in list(globals().values()):
        if isinstance(x, type) and x.__module__ == __name__ and x is not Called:
            x.__init__ = refuse
    globals()['attach'] = refuse
    sys.addaudithook(watch)


class MadeUp:
"""),
    ("""def attach(rel, files, seed):
""", """def attach(rel, files, seed):
    need(not rel.free, 'label_source_in_a_label_free_run')
"""),
]

E['code/release41.py'] = [
    ("""  - a made-up release keeps its data,""", """  - labels.kind 'none' makes it the release of the label-free pass alone: another kind, none of the signed pages (they need not exist yet), no
    label source, and the places that may not be opened; parent41 takes only 'check' and 'prelabel' with it. It has its own root
  - a made-up release keeps its data,"""),
    ("""PAIR = {'path', 'sha256'}
""", """PAIR = {'path', 'sha256'}
SIGNED = {'registration', 'science_lock', 'owner_ruling', 'access_log'}  # what the release of a label-free pass does not have
LABEL_PLACES = ('/mnt/evo/thsxw/womd_probe/raw/causal_labels.tfrecord', '/mnt/evo/thsxw/womd_eval/formal_v1/converted')
"""),
    ("""    keys(d, KEYS if real else KEYS | {'rehearsal'}, 'keys')
    filled(d)
    need(same([d['kind'], d['version']], ['MTR_WOMD_FIRST_READ', 1]), 'kind')
""", """    free = type(d.get('labels')) is dict and d['labels'].get('kind') == 'none'
    keys(d, (KEYS if real else KEYS | {'rehearsal'}) - (SIGNED if free else set()), 'keys')
    filled(d)
    need(same([d['kind'], d['version']], ['MTR_WOMD_LABEL_FREE_PASS' if free else 'MTR_WOMD_FIRST_READ', 1]), 'kind')
"""),
    ("""    x = d['access_log']
    keys(x, ('path', 'instruction'), 'access_log')
    absolute(x['path'])
    need(text(x['instruction']), 'access_log')

    files, inputs = Files(), Files()
    x = d['registration']
    keys(x, ('page', 'signature', 'signed_by'), 'registration')
    need(text(x['signed_by']), 'registration')
    for v in (x['page'], x['signature'], d['science_lock'], d['owner_ruling']):
        files.pair(v)
""", """    files, inputs = Files(), Files()
    if not free:
        x = d['access_log']
        keys(x, ('path', 'instruction'), 'access_log')
        absolute(x['path'])
        need(text(x['instruction']), 'access_log')
        x = d['registration']
        keys(x, ('page', 'signature', 'signed_by'), 'registration')
        need(text(x['signed_by']), 'registration')
        for v in (x['page'], x['signature'], d['science_lock'], d['owner_ruling']):
            files.pair(v)
"""),
    ("""    need(type(d['labels']) is dict and text(d['labels'].get('kind')), 'labels')
    if not real:
        need(d['labels']['kind'] == 'made-up', 'labels')
""", """    need(type(d['labels']) is dict and text(d['labels'].get('kind')), 'labels')
    closed = []
    if free:
        keys(d['labels'], ('kind', 'closed'), 'labels')
        need(type(d['labels']['closed']) is list and (not real or set(LABEL_PLACES) <= set(d['labels']['closed'])), 'labels')
        closed = [absolute(x) for x in d['labels']['closed']]
        need(not any(p == x or p.is_relative_to(x) for p in used for x in closed), 'input_below_a_closed_place')
    if not real:
        need(free or d['labels']['kind'] == 'made-up', 'labels')
"""),
    ("""for p in used + label_entry(d['labels'])), 'outside_rehearsal')
""", """for p in used + (closed if free else label_entry(d['labels']))), 'outside_rehearsal')
"""),
    ("""    x = d['registration']
    page, signature = (Path(x[k]['path']).read_bytes() for k in ('page', 'signature'))
    need((sha(page), sha(signature)) == (x['page']['sha256'], x['signature']['sha256']), 'file_digest')
    need(all(k in d['code'] and d['code'][k].encode() in page for k in BOUND), 'registration_page')
    need(x['page']['sha256'].encode() in signature, 'registration_signature')
    if real:                                                             # before any seed is read, for all three
        need(d['labels']['kind'] in ATTACHED, 'label_source_not_attached')
        ATTACHED[d['labels']['kind']](d['labels'], SEEDS)
    return SimpleNamespace(doc=d, sha=expected, mode=d['mode'])
""", """    if not free:
        x = d['registration']
        page, signature = (Path(x[k]['path']).read_bytes() for k in ('page', 'signature'))
        need((sha(page), sha(signature)) == (x['page']['sha256'], x['signature']['sha256']), 'file_digest')
        need(all(k in d['code'] and d['code'][k].encode() in page for k in BOUND), 'registration_page')
        need(x['page']['sha256'].encode() in signature, 'registration_signature')
    if real and not free:                                                # before any seed is read, for all three
        need(d['labels']['kind'] in ATTACHED, 'label_source_not_attached')
        ATTACHED[d['labels']['kind']](d['labels'], SEEDS)
    return SimpleNamespace(doc=d, sha=expected, mode=d['mode'], free=free)
"""),
    ("""def TEMPLATE():
""", """def TEMPLATE(free=False):
"""),
    ("""    del d['ledgers'][s][arm]['pins']['READBACK.json']
    return d
""", """    del d['ledgers'][s][arm]['pins']['READBACK.json']
    if free:
        d = {k: v for k, v in d.items() if k not in SIGNED}
        d.update(kind='MTR_WOMD_LABEL_FREE_PASS', labels=dict(kind='none', closed=list(LABEL_PLACES)))
    return d
"""),
    ("""    if sys.argv[1:] != ['template']:
        sys.exit('usage: release41.py template')
    sys.stdout.buffer.write(wire(TEMPLATE()))""", """    if sys.argv[1:] not in (['template'], ['template', 'label-free']):
        sys.exit('usage: release41.py template [label-free]')
    sys.stdout.buffer.write(wire(TEMPLATE(sys.argv[2:] == ['label-free'])))"""),
]

E['code/parent41.py'] = [
    ("""        c.say(step='check', state='accepted', mode=rel.mode, release=rel.sha)
        return 0
""", """        c.say(step='check', state='accepted', mode=rel.mode, release=rel.sha, **(dict(only='the label-free pass') if rel.free else {}))
        return 0
    need(not rel.free or what == 'prelabel', 'label_free_release')       # 'all' too: nothing behind the pass may be started with it
"""),
]

E['code/seed41.py'] = [
    ("""        rel = c.release(sys.argv[1], sys.argv[2])
        before = c.Run(rel).path('ACCESS', seed).exists()
""", """        rel = c.release(sys.argv[1], sys.argv[2])
        need(not rel.free, 'label_free_release')
        before = c.Run(rel).path('ACCESS', seed).exists()
"""),
]

E['code/ledger41.py'] = [
    ("""import stat
from collections""", None),
    ("""        self.files = self.bytes = 0

    def get""", """        self.files = self.bytes = 0
        self.seconds = 0.                                # in the reading call alone, without digests and arithmetic

    def get"""),
    ("""                b = os.fstat(f.fileno())
                data = f.read()
""", """                b, t = os.fstat(f.fileno()), perf_counter()
                data = f.read()
                self.seconds += perf_counter() - t
"""),
    ("""from pathlib import Path
from types import SimpleNamespace as NS
from zipfile""", """from pathlib import Path
from time import perf_counter
from types import SimpleNamespace as NS
from zipfile"""),
]
E['code/ledger41.py'] = [x for x in E['code/ledger41.py'] if x[1] is not None]

E['rehearsal/hooks41.py'] = [
    ("""  silent:<n>           the same, without a word: no verdict
""", """  silent:<n>           the same, without a word: no verdict
  asks, opens          in a run without a label source the tenth window asks for one, or opens a file below a closed place, and swallows any Exception
"""),
    ("""        self.labels = {e['path'] for s in doc['labels']['seeds'].values() for e in s.values()}
""", """        self.labels = {e['path'] for s in doc['labels'].get('seeds', {}).values() for e in s.values()}
"""),
    ("""    bytes = property(lambda self: self.inner.bytes)
""", """    bytes = property(lambda self: self.inner.bytes)
    seconds = property(lambda self: getattr(self.inner, 'seconds', None))
"""),
    ("""            elif name == 'lasting':
""", """            elif name in ('asks', 'opens'):
                context, asked = ledger41.context, []

                def nosy(m, context=context, asked=asked, name=name):
                    asked.append(1)
                    if len(asked) == 10:
                        try:
                            labels41.attach(None, None, 20261006) if name == 'asks' else open(doc['labels']['closed'][0], 'rb').read(1)
                        except Exception:
                            pass
                    return context(m)
                ledger41.context = nosy
            elif name == 'lasting':
"""),
]

E['rehearsal/run41.py'] = [
    ("""    check('numbers that are not whole stand nowhere but here', found - {('EXIT', 'seconds'), ('PRELABEL', 'cuts')}, set())
""", """    may = {('EXIT', 'seconds')} | {('PRELABEL', k) for k in ('cuts', 'threshold_N6', 'threshold_S', 'C', 'W4', 'W1', 'W2', 'apart_feature', 'mean', 'median', 'largest')}
    check('numbers that are not whole stand nowhere but here', found - may, set())
"""),
]

diff = []
for name, changes in E.items():
    old = (WAS / name).read_bytes().decode('utf-8')
    new = old
    for a, b in changes:
        assert new.count(a) == 1, (name, new.count(a), a[:80])
        new = new.replace(a, b)
    (TREE / name).write_bytes(new.encode('utf-8'))
    diff += difflib.unified_diff(old.splitlines(True), new.splitlines(True), 'a/' + name, 'b/' + name, n=2)
new = (TREE / 'code/measure41.py').read_text('utf-8')
diff += difflib.unified_diff([], new.splitlines(True), '/dev/null', 'b/code/measure41.py')
OUT.write_bytes(''.join(x if x.endswith('\n') else x + '\n\\ No newline at end of file\n' for x in diff).encode('utf-8'))
print('files', len(E) + 1, 'lines of the diff', len(diff))
