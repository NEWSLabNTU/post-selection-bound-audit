"""CL436, CL549 section 5 item D: sketch revision 2. dev33 is read, never written; nothing is executed.

Why a second one (review records A03_review_change.txt 05, 13, 17):
  (c) now covers the joint too (the entry passes the mode), under its own category;
  (b) counts from the start of the first state write, so an uncertain outcome of that write is treated as recorded.
(a) is unchanged. Checks here: every anchor occurs once, every result parses, every source has its dev33 digest.
Not checked: that the change works.
"""
import ast
import difflib
import hashlib
import pathlib
import sys

S = pathlib.Path(__file__).resolve().parents[1]
D = S / 'stage/dev33'
OUT = S / 'src/SKETCH_D_dev33_not_applied_r2.diff'
WANT = {x[66:]: x[:64] for x in (S / 'stage/dev33.tar.sha256').read_text(encoding='utf-8').split('\n') if len(x) > 66}


def need(cond, what):
    if not cond:
        print('STOP:', what)
        sys.exit(1)


SWAPS = {
    'womdr/writers.py': [(
        '''def stop_record(writer, stage, exc):
    """Safe failure report (spec 503; supplement 02 finding 10): bounded category and stage labels only. No exception
    message or detail text is ever written or printed."""
    if isinstance''',
        '''def stop_label(stage, exc):
    """Bounded category and stage labels of a stop. Writes nothing."""
    if isinstance'''), (
        '''    rec = {'stage': stage if _LABEL.fullmatch(str(stage)) else 'unlabelled', 'category': cat}
    try:
        writer.json('run/STOP.json', rec, 'KL')''',
        '''    return {'stage': stage if _LABEL.fullmatch(str(stage)) else 'unlabelled', 'category': cat}


def stop_record(writer, stage, exc):
    """Safe failure report (spec 503; supplement 02 finding 10): bounded category and stage labels only. No exception
    message or detail text is ever written or printed."""
    rec = stop_label(stage, exc)
    try:
        writer.json('run/STOP.json', rec, 'KL')''')],
    'womdr/release.py': [(
        'from .common import SEEDS, ReleaseRefused, now, sha256_file',
        'from .common import SEEDS, ReleaseRefused, Stop, now, sha256_file'), (
        '''def _inside(path, root):
    p, r = os.path.realpath(path)''',
        '''def check_mode(root, mode):
    """(c) A stand-in launch is refused in a root with a release record not written in stand-in mode (fails closed)."""
    p = os.path.join(root, 'run', 'RELEASE.json')
    if mode == 'standin' and os.path.exists(p):
        with open(p, encoding='utf-8') as f:
            if json.load(f).get('mode') != 'standin':
                raise Stop('standin_in_released_root', 'stand-in launch in the root of a real release')


def _inside(path, root):
    p, r = os.path.realpath(path)''')],
    'womdr/entry.py': [(
        "            st = dict(run_joint(cfg, a.root), step='joint')",
        "            st = dict(run_joint(cfg, a.root, a.mode), step='joint')")],
    'womdr/joint_main.py': [(
        'from .writers import Writer, addendum_cell, stop_record',
        '''from .release import check_mode
from .writers import Writer, addendum_cell, stop_label, stop_record'''), (
        '''def run_joint(cfg, root):
    W = Writer(root)
''',
        '''def run_joint(cfg, root, mode=None):
    try:
        check_mode(root, mode)                                             # (c) before any write
    except Stop as e:
        return {'state': 'stopped', 'stop': stop_label('joint:restart', e), 'unexpected': False}
    W = Writer(root)
''')],
    'womdr/seed_main.py': [(
        'from .writers import Writer, stop_record, suppress',
        'from .writers import Writer, stop_label, stop_record, suppress'), (
        '''    st = run_status(root)
    for s in SEEDS[:SEEDS.index(seed)]:''',
        '''    st = run_status(root)
    if seed == SEEDS[0]:                                                   # (a) no record of a later seed
        for s in SEEDS[1:]:
            if str(s) in st or os.path.exists(os.path.join(root, 'run', 'ACCESS_%d.jsonl' % s)):
                raise Stop('seed_order', 'a later seed already has a state or an access record')
    for s in SEEDS[:SEEDS.index(seed)]:'''), (
        '''def record_release(W, root, seed, verified):
    """run/RELEASE.json written once by the first registered seed; later seeds verify it (finding 11)."""
    rec = verified.record()''',
        '''def record_release(W, root, seed, verified, mode):
    """run/RELEASE.json written once by the first registered seed; later seeds verify it (finding 11)."""
    rec = dict(verified.record(), mode=mode)'''), (
        "            'push_commit', 'code_manifest_sha256')",
        "            'push_commit', 'code_manifest_sha256', 'mode')"), (
        '''    stage = 'restart'
    prov = truth = annotations = validity = seed_ctx = None''',
        '''    stage = 'restart'
    claimed = False                                                        # (b) True from the first state write on
    prov = truth = annotations = validity = seed_ctx = None'''), (
        '''        check_existing(root, seed)
        stage = 'environment\'''',
        '''        check_existing(root, seed)
        REL.check_mode(root, mode)
        stage = 'environment\''''), (
        '''        check_seed_order(root, seed)
        W.seed_state(seed, 'preflight')''',
        '''        check_seed_order(root, seed)
        claimed = True                                                     # an uncertain write counts as recorded
        W.seed_state(seed, 'preflight')'''), (
        '            record_release(W, root, seed, verified)',
        '            record_release(W, root, seed, verified, mode)'), (
        '''                    'boundary': Boundary.snapshot(), 'unexpected': False}
        rec = stop_record(W, stage, e)''',
        '''                    'boundary': Boundary.snapshot(), 'unexpected': False}
        if not claimed:                                                    # (b) no state and no stop file
            return {'seed': seed, 'state': 'stopped', 'stop': stop_label(stage, e), 'boundary': Boundary.snapshot(),
                    'unexpected': not isinstance(e, Stop)}
        rec = stop_record(W, stage, e)''')],
}
out = ['Sketch revision 2, only. Not applied, not run, not tested. Base: dev33 '
       '07f382a5455e6d9dfb0d0a4fa60fc4378c7d222369ccb7917a6163ecd0e78d7e. standin/harness.py also needs edits '
       '(changed expectations); they are listed in report 12 item D and not drawn here.\n']
for rel, pairs in sorted(SWAPS.items()):
    raw = (D / rel).read_bytes()
    need(hashlib.sha256(raw).hexdigest() == WANT.get(rel), 'dev33 digest ' + rel)
    old = new = raw.decode('utf-8')
    for a, b in pairs:
        need(new.count(a) == 1, 'anchor in %s: %r' % (rel, a[:70]))
        new = new.replace(a, b)
    ast.parse(new)
    d = list(difflib.unified_diff(old.splitlines(True), new.splitlines(True), 'a/' + rel, 'b/' + rel))
    print('%s | anchors %d | lines added %d, removed %d' % (
        rel, len(pairs), sum(1 for x in d if x.startswith('+') and not x.startswith('+++')),
        sum(1 for x in d if x.startswith('-') and not x.startswith('---'))))
    out += d
need(not OUT.exists(), 'output exists')
with open(str(OUT), 'x', encoding='utf-8', newline='\n') as f:
    f.writelines(out)
print(OUT.name, hashlib.sha256(OUT.read_bytes()).hexdigest())
