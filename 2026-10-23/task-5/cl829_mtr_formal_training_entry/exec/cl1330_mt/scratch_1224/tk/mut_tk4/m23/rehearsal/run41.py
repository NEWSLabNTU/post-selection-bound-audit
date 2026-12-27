"""Rehearsal of the first read through its formal entry, on made-up ledgers in the real file format. Test only.
Usage: run41.py <new folder> <scenario> [...]     scenarios: see SCENARIOS; each prints observed and expected values
A folder that holds generated.json = {"root", "n"} is run on that set of generated41.py; its shards are never on disk and all seeds pass.
The driver starts parent41.py exactly as on the site, plays the person where a seed holds, and then looks at what is on disk."""
import csv
import hashlib
import json
import os
import re
import socket
import subprocess
import sys
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
Q = HERE.parent
sys.path[:0] = [str(HERE), str(Q / 'code'), str(Q.parent / 'first_read_fields')]
import issue41
import paper29
import programs41
from store41 import ARMS, wire

SEEDS = ('20261006', '20261007', '20261008')
H = lambda b: hashlib.sha256(b).hexdigest()
J = lambda p: json.loads(Path(p).read_bytes())
LOG, HEARD = [], []                                      # HEARD: all that the entry itself said
WAS = {}                                                 # the records of a seed when it asked about C


def check(name, observed, expected):
    ok = observed == expected
    LOG.append(ok)
    print(('ok   ' if ok else 'FAIL ') + name + '\n       observed ' + repr(observed)[:700] + '\n       expected ' + repr(expected)[:700], flush=True)


def tree(folder):
    return {p.relative_to(folder).as_posix(): H(p.read_bytes()) for p in Path(folder).rglob('*') if p.is_file() and p.name != 'LOCK'}   # LOCK holds the last pid


def entry(release, sha, step, **more):
    env = {k: os.environ[k] for k in ('PATH', 'SYSTEMROOT', 'TEMP', 'TMP', 'HOME') if k in os.environ}
    return subprocess.Popen([sys.executable, '-B', '-s', str(Q / 'code/parent41.py'), str(release), sha, step], stdout=subprocess.PIPE, stderr=subprocess.PIPE, env=env, **more)


def call(release, sha, step):
    p = entry(release, sha, step)
    out, err = p.communicate()
    HEARD.extend((out, err))
    return p.returncode, [json.loads(x) for x in out.decode().splitlines()], err.decode()


def fractions(x, at):
    """Where a number that is not a whole one stands; in a text, one with three digits or more behind the point."""
    if isinstance(x, dict):
        return {a for k, v in x.items() for a in fractions(v, k)}
    if isinstance(x, list):
        return {a for v in x for a in fractions(v, at)}
    return {at} if isinstance(x, float) or isinstance(x, str) and re.search(r'\d\.\d{3}', x) else set()


def play(root, p, orders, ends=0):
    """The person: answers each HOLD with the scripted action. A wrong answer is tried first where the script says so."""
    seen = []
    while p.poll() is None:
        for h in sorted((root / 'admin').glob('HOLD_*.json')) if (root / 'admin').exists() else ():
            if h.name in seen:
                continue
            try:
                x = J(h)
            except ValueError:
                continue
            seen.append(h.name)
            _, seed, k = h.stem.split('_')
            script = orders.get(seed, [])
            action = script[int(k) - 1] if int(k) <= len(script) else 'end' if 'end' in x['allowed'] else x['allowed'][-1]
            if x['state'] == 'C_failed':
                WAS[h.name] = tree(root / ('records_' + seed))
            target = root / 'orders' / h.name.replace('HOLD', 'ORDER')
            print('       hold', seed, k, x['state'], x.get('open'), '->', action, flush=True)
            if action.startswith('late+'):
                action = action[5:]
                time.sleep(max(0, ends / 1e9 - time.time() + 1))
                print('       the release has ended, order given', flush=True)
            if action.startswith('wrong+'):
                action = action[6:]
                for bad in (dict(seed=int(seed), hold='0' * 64, action=action, by='rehearsal'), dict(seed=int(seed), hold=H(h.read_bytes()), action='publish', by='rehearsal')):
                    target.write_bytes(wire(bad))
                    time.sleep(2)
                    check('%s: an order with a wrong digest or an unknown action changes nothing' % seed,
                          (p.poll(), sum(b'order taken' in q.read_bytes() for q in (root / 'admin').glob(seed + '_*.out'))), (None, 0))
            tmp = target.with_suffix('.part')
            tmp.write_bytes(wire(dict(seed=int(seed), hold=H(h.read_bytes()), action=action, by='rehearsal')))
            os.replace(tmp, target)
        time.sleep(.3)
    out, err = p.communicate()
    HEARD.extend((out, err))
    return p.returncode, [json.loads(x) for x in out.decode().splitlines()], err.decode(), seen


ALL = ['F', 'F_product', 'F_statistics', 'F_acted', 'F_decision', 'F_gain', 'F_pick', 'F_projection', 'F_profile', 'F_endpoint', 'C', 'C_product', 'C_profile']
NEVER = {'no_gain_again': ['F_gain'], 'write:F_decision:99': ['F_decision'], 'write:F_gain:99': ['F_gain'], 'unkept': ['F_gain', 'F_pick']}
TWICE = ('review', 'expires', 'beside_dies', 'beside_gone')                             # the same line is given again
SCENARIOS = {
    # name: gates, faults per step, orders per seed, exit of the parent, acceptance per seed, holds per seed, folders per seed, acceptance of the joint step
    'plain': ('ppp', {}, {}, 0, [0, 0, 0], [0, 0, 0], [1, 1, 1], (0, 2)),
    'by_itself': ('ppp', {'seed_20261006': ['write:F_product:2', 'paths_stream', 'write:F_decision:2'], 'seed_20261007': ['cert_stream', 'write:C_product:3', 'write:F_acted:2'],
                          'seed_20261008': ['bias_stream', 'ends_stream', 'write:F_statistics:2', 'write:F_decision:99']}, {}, 0, [0, 0, 0], [0, 0, 0], [2, 2, 2], (0, 2)),
    'person': ('ppp', {'seed_20261006': ['stage'], 'seed_20261007': ['paths_stream', 'F_later'], 'seed_20261008': ['refuse:1', 'receipt:1']},
               {'20261006': ['wrong+stage'], '20261007': ['finish'], '20261008': ['check', 'finish']}, 0, [0, 0, 0], [1, 1, 2], [1, 4, 1], (0, 2)),
    'no_C': ('prp', {'seed_20261006': ['C_shard']}, {'20261006': ['stage', 'accept']}, 0, [3, 0, 0], [2, 0, 0], [1, 1, 1], (3,)),
    # C breaks off once; twice, with records of F written under other names the first time; once, and then a record of C needs finish()
    'C_again': ('ppp', {'seed_20261006': ['C_breaks:1'], 'seed_20261007': ['write:C:2', 'bias_stream', 'write:F_product:1'], 'seed_20261008': ['write:C:1', 'write:C_product:2']},
                {'20261006': ['wrong+stage'], '20261007': ['stage', 'stage'], '20261008': ['stage']}, 0, [0, 0, 0], [1, 2, 1], [1, 1, 2], (0, 2)),
    # the stage given again does not give the same F, or would need the labels once more: it never counts
    'C_moved': ('ppp', {'seed_20261006': ['write:C:1', 'moved_truth'], 'seed_20261007': ['write:C:1', 'moved_table'], 'seed_20261008': ['write:C:1', 'forget']},
                {s: ['stage', 'accept'] for s in SEEDS}, 0, [3, 3, 3], [2, 2, 2], [1, 1, 1], (3,)),
    # 06: the fit fails when F is sealed, and the stage given again seals another F. 07: C breaks off once, and then one analysis of F in the stage given again
    'F_moved': ('ppp', {'seed_20261006': ['stage', 'moved_truth'], 'seed_20261007': ['write:C:1', 'second_ends']}, {'20261006': ['stage', 'accept'], '20261007': ['stage']}, 0,
                [0, 0, 0], [2, 1, 0], [1, 2, 1], (0, 2)),
    # as 'lasting', and the first acceptance refuses: 'check' runs the acceptance and does not ask about the open record again
    'let_once': ('ppp', {'seed_20261006': ['lasting', 'refuse:1']}, {'20261006': ['accept', 'check', 'accept']}, 1, [1, 0, 0], [3, 0, 0], [3, 1, 1], (1,)),
    # a stage that broke off with all its records of F sealed, given again: only F_statistics comes out otherwise; the two cannot be compared; F differs and its product needs finish()
    'F_again': ('ppp', {'seed_20261006': ['after_records', 'moved_table'], 'seed_20261007': ['stage', 'unlisted:3'], 'seed_20261008': ['stage', 'moved_truth', 'write:F_product:2']},
                {s: ['stage', 'accept'] for s in SEEDS}, 0, [0, 0, 0], [2, 2, 2], [1, 1, 2], (0, 2)),
    # 06: a person lets the endpoints through, then C makes the stage be given again: not asked about the endpoints again. 07: compared at the second try, nobody is asked
    'let_again': ('ppp', {'seed_20261006': ['lasting', 'C_breaks:1'], 'seed_20261007': ['stage', 'unlisted:1']}, {'20261006': ['accept', 'stage', 'accept'], '20261007': ['stage']}, 1,
                  [1, 0, 0], [3, 1, 0], [3, 1, 1], (1,)),
    'spent': ('ppp', {'seed_20261006': ['labels']}, {'20261006': ['end']}, 20, None, [1, 0, 0], None, None),
    # what the reviews found: 06 dies with all records sealed, 07 gets no annotations at first, 08 has a full disk below the root and a spare one
    'review': ('ppp', {'seed_20261006': ['die'], 'seed_20261007': ['marks'], 'seed_20261008': ['root_records']}, {'20261007': ['stage']}, 9,
               [0, 0, 0], [0, 1, 0], [1, 1, 3], (0, 2)),
    # the label file of 06 is not there at the first start; then the release ends while 06 waits for a person
    'expires': ('ppp', {'seed_20261006': ['absent', 'silent:1']}, {'20261006': ['late+check']}, 10, [0, 0, 0], [1, 0, 0], [1, 1, 1], (0, 2)),
    # one analysis of 06 never succeeds: a person lets the rest through, twice
    'lasting': ('ppp', {'seed_20261006': ['lasting']}, {'20261006': ['accept', 'accept']}, 1, [1, 0, 0], [2, 0, 0], [3, 1, 1], (1,)),
    # as 'lasting', and the process dies behind the first 'accept': the order for the closing lets the seed through
    'judged': ('ppp', {'seed_20261006': ['lasting', 'die']}, {'20261006': ['accept']}, 9, [1, 0, 0], [1, 0, 0], [3, 1, 1], (1,)),
    'numbers': ('ppp', {'seed_20261006': ['numbers']}, {'20261006': ['stage', 'end']}, 20, None, [2, 0, 0], None, None),
    # F_gain of 06 needs a second name, of 07 is never written, both of 08 cannot be worked out; in the joint step the supplement cannot either: the main table stands
    'beside': ('ppp', {'seed_20261006': ['write:F_gain:1'], 'seed_20261007': ['write:F_gain:99'], 'seed_20261008': ['unkept'], 'joint': ['supplement']}, {}, 1,
               [0, 0, 0], [0, 0, 0], [1, 1, 1], (1,)),
    # C breaks off, and the stage given again says another F_gain: it counts, for no table reads that record; the same after a stage that broke off itself. Joint: the executed share alone fails
    'beside_C': ('ppp', {'seed_20261006': ['C_breaks:1', 'moved_gain'], 'seed_20261007': ['after_records', 'moved_gain'], 'joint': ['executed']}, {'20261006': ['stage'], '20261007': ['stage']}, 1,
                 [0, 0, 0], [1, 1, 0], [1, 1, 1], (1,)),
    # as 06 of beside_C, and the process dies before the acceptance: the closing hands over the same stage and asks nobody. 08: C breaks off in the stage given again too, and only F_gain differs
    'beside_dies': ('ppp', {'seed_20261006': ['C_breaks:1', 'moved_gain', 'die'], 'seed_20261008': ['C_breaks:2', 'moved_gain']}, {'20261006': ['stage'], '20261008': ['stage', 'accept']}, 9,
                    [0, 0, 3], [1, 0, 2], [1, 1, 1], (3,)),
    # 06 dies before the acceptance and a byte of F_gain changes on the disk: closed without a person. 07: the stage breaks off, a registered table comes out otherwise, then C breaks off: the F handed
    # over is the one given again. 08: C breaks off and F_decision comes out otherwise: asked about, as before the change of 2026-12-25
    'beside_gone': ('ppp', {'seed_20261006': ['die'], 'seed_20261007': ['after_records', 'moved_table', 'C_breaks:1'], 'seed_20261008': ['C_breaks:1', 'moved_decision']},
                    {'20261007': ['stage', 'accept', 'accept'], '20261008': ['stage', 'accept']}, 9, [0, 3, 3], [0, 3, 2], [1, 1, 1], (3,)),
    # 06: the stage breaks off, only F_gain comes out otherwise, then C breaks off. 07: C breaks off, the stage given again cannot work out F_gain: it counts, and F_gain lies in the first one
    'beside_again': ('ppp', {'seed_20261006': ['after_records', 'moved_gain', 'C_breaks:1'], 'seed_20261007': ['C_breaks:1', 'no_gain_again']},
                     {'20261006': ['stage', 'accept'], '20261007': ['stage']}, 0, [3, 0, 0], [2, 1, 0], [1, 1, 1], (3,)),
    'archive': ('rrr', {}, {}, 0, [0, 0, 0], [0, 0, 0], [1, 1, 1], (0, 2)),
}


def data(base, gates):
    """One made-up build per pattern of gates, kept beside the runs."""
    if (base / 'generated.json').exists():
        import generated41
        return generated41.Generated(**J(base / 'generated.json')).entries()
    import varied41
    folder = base / ('varied_' + gates)
    if not (folder / 'parts.json').exists():
        varied41.build(folder, gates)
    return J(folder / 'parts.json')


def scenario(base, name):
    gates, faults, orders, rc, accepted, holds, folders, joint = SCENARIOS[name]
    print('==', name, flush=True)
    HEARD.clear()
    WAS.clear()
    made = J(base / 'generated.json') if (base / 'generated.json').exists() else 'none'
    if made != 'none':
        gates = 'ppp'
    parts = data(base, gates)
    k = 1
    while (base / ('%s_%02d' % (name, k))).exists():
        k += 1
    here = base / ('%s_%02d' % (name, k))
    here.mkdir(mode=0o700)
    hooks, more, ends = HERE / 'hooks41.py', {}, time.time_ns() + (100 if name == 'expires' else 172800) * 10 ** 9
    if name == 'review':
        (here / 'spare').mkdir(mode=0o700)
        more = dict(spare_root=str(here / 'spare'))
    release, sha = issue41.issue(here / 'issue', Q / 'code', parts, root=str(here / 'root'), run=name, expires_ns=ends, **more, rehearsal=dict(
        root=str(base), files='disk' if made == 'none' else 'generated', module=dict(path=str(hooks), sha256=H(hooks.read_bytes())), args=dict(faults=faults, generated=made, note=str(here / 'opened_labels.txt'))))
    note = here / 'opened_labels.txt'
    t = time.time()
    root = here / 'root'
    code, said, err, _ = play(root, entry(release, sha, 'all'), orders, ends)
    if name in TWICE:
        a = root / 'admin'
        check('first exit; access and hand-over then', (code, (a / 'ACCESS_20261006.jsonl').exists(), (a / 'HANDED_20261006.json').exists()), (rc, name != 'expires', False))
        if name == 'beside_gone':
            p = root / 'records_20261006/stage_01/F_gain'
            p.write_bytes(p.read_bytes()[:-1] + bytes([p.read_bytes()[-1] ^ 1]))
        code, said, err, _ = play(root, entry(release, sha, 'all'), orders, ends)
        rc = 0
        x = J(a / 'HANDED_20261006.json')['closed']
        check('how 06 was closed', x.startswith('from the sealed'), name != 'expires')
        check('the release had ended before 07 began', J(a / 'START_20261007_01.json')['at'] > time.strftime('%Y-%m-%dT%H:%M:%S%z', time.localtime(ends / 1e9)), name == 'expires')
    if name == 'judged':
        a = root / 'admin'
        check('the process of 06 is gone, its records are there', (code, (a / 'HANDED_20261006.json').exists(), len(list(a.glob('STATE_20261006_*.json')))), (rc, False, 4))
        for hold in ('0' * 64, H(sorted(a.glob('STATE_20261006_*.json'))[-1].read_bytes())):
            code, said, err = call(release, sha, 'all')
            last = [json.loads(x) for x in sorted(a.glob('20261006_*.out'))[-1].read_text().splitlines()]
            check('without the right order the closing is refused and says what it needs', (code, [x['state'] for x in last], (a / 'HANDED_20261006.json').exists()),
                  (10, ['a person may let it through', 'refused; an earlier start opened the labels of this seed'], False))
            (root / 'orders/ORDER_20261006_close.json').write_bytes(wire(dict(seed=20261006, hold=hold, action='accept', by='rehearsal')))
        code, said, err = call(release, sha, 'all')
        rc, x = 1, J(a / 'HANDED_20261006.json')
        check('closed by the order of a person', (x['closed'][:15], x['judged'] != 'none', x['open']), ('from the sealed', True, ['F_endpoint']))
    print('       %.0f s' % (time.time() - t), '| parent said', [(x.get('step'), x.get('state'), x.get('rc')) for x in said][-6:])
    if err:
        print('       parent stderr:', err[-1500:])
    for p in sorted((root / 'admin').glob('*.err')):
        if p.stat().st_size:
            print('      ', p.name, p.read_text('utf-8', 'replace')[-1500:])
    if code != rc:
        for p in sorted((root / 'admin').glob('*.out')):
            print('      ', p.name, p.read_text('utf-8', 'replace')[-1200:])
    check('exit of the entry', code, rc)
    labels = note.read_text().splitlines() if note.exists() else []
    ran = [s for s in SEEDS if (root / 'admin' / ('ACCESS_%s.jsonl' % s)).exists()]
    check('every label file opened at most once, and only when its access record was there', (len(labels), len({x for x in labels if x.endswith(' recorded')}), sorted(ran)),
          ({'spent': 1, 'numbers': 2}.get(name, 6),) * 2 + (list(SEEDS) if accepted else list(SEEDS[:1]),))
    check('holds per seed', [len(list((root / 'admin').glob('HOLD_%s_*' % s))) for s in SEEDS], holds)
    may = {('records_open', None): ['finish', 'accept', 'end'], ('acceptance_refused', 1): ['check', 'accept', 'end'], ('acceptance_refused', -1): ['check', 'end'],
           ('stage_failed', None): ['end'] if name == 'spent' else ['stage', 'end'], ('receipt_not_written', None): ['finish'],
           ('C_failed', None): ['stage', 'accept'], ('F_differs', None): ['accept', 'end']}
    asked = [J(p) for p in sorted((root / 'admin').glob('HOLD_*'))]
    check('what each hold allows', [x['allowed'] for x in asked], [may[x['state'], x.get('rc')] for x in asked])
    check('states of the holds without a verdict', sum(x.get('rc') == -1 for x in asked), int(name == 'expires'))
    if not accepted:
        print('       held for', [J(p)['fault'].get('category') for p in sorted((root / 'admin').glob('HOLD_*'))])
        check('no later seed was started', [p.name for p in (root / 'admin').glob('START_2026*')], ['START_20261006_01.json'])
        c2, said, _ = call(release, sha, 'all')
        check('the same line again: the seed is not started a second time', (c2, said[-1]['category'], len(list((root / 'admin').glob('START_2026*')))), (10, 'attempt_consumed', 1))
        c3, said, _ = call(release, sha, '20261007')
        check('nor is a later seed', (c3, len(list((root / 'admin').glob('ACCESS_*')))), (10, 1))
        return
    handed = [J(root / 'admin' / ('HANDED_%s.json' % s)) for s in SEEDS]
    read, not_read = ('label files read', 0), ('label files not read to the end', 0)
    behind = [[(x['state'], x['read_again']) for x in map(json.loads, (root / 'admin' / ('ACCESS_%s.jsonl' % s)).read_bytes().splitlines()[1:])] for s in SEEDS]
    check('behind each access record: how often a label file was asked for again', behind,          # the source made to be asked once more, and refusing; the annotations read at the second try
          [[read], [not_read, read] if name == 'review' else [read], [read, not_read] if name == 'C_moved' else [read]])
    check('acceptance of the records', [x['acceptance'] for x in handed], accepted)
    check('record folders', [len(x['folders']) for x in handed], folders)
    for s, x, g in zip(SEEDS, handed, gates):
        names = {}
        for f in x['folders']:
            for p in Path(f).iterdir():
                names[p.name] = H(p.read_bytes())
        r = x['handed']['receipts']
        check(s + ': every receipt is a file with that digest, but what is named as changed', [k for k in r if names.get(k) != r[k]], x.get('changed', []))
        due = ALL if g == 'p' and x['acceptance'] != 3 else ALL[:10]
        due = [k for k in due if k not in [a for f in faults.get('seed_' + s, []) for a in NEVER.get(f, [])]]
        check(s + ': the records that are due', sorted({k.rstrip('0123456789').rstrip('_') if k[-1].isdigit() else k for k in r}), sorted(due))
        print('       written:', sorted(k for k in r if k[-1].isdigit()), '| unrecorded:', x['handed']['unrecorded'])
    if name == 'let_again':
        check('the questions of 06; of 07', [[x['state'] for x in asked if x['seed'] == int(s)] for s in SEEDS[:2]], [['records_open', 'C_failed', 'acceptance_refused'], ['stage_failed']])
        check('handed over', [([Path(f).name for f in x['folders']], x['open'], x['judged'] != 'none', x['differs']) for x in handed[:2]],
              [(['stage_02', 'finish_03_of_02', 'finish_04_of_02'], ['F_endpoint'], True, []), (['stage_02'], [], False, [])])
    if name in ('no_C', 'C_again', 'C_moved', 'F_moved', 'F_again'):
        now = {h: tree(root / ('records_' + h.split('_')[1])) for h in WAS}
        check('what lay there when C was asked about is there unchanged', [h for h in WAS if {k: now[h].get(k) for k in WAS[h]} != WAS[h]], [])
        check('questions, and why', [[(x['state'], x['fault']['category'], x.get('differs', [])) for x in asked if x['seed'] == int(s)] for s in SEEDS], dict(
            no_C=[[('C_failed', 'C', []), ('C_failed', 'C', [])], [], []], C_again=[[('C_failed', 'C', [])], [('C_failed', 'C', [])] * 2, [('C_failed', 'C', [])]],
            C_moved=[[('C_failed', 'C', []), ('F_differs', 'F_differs', sorted(ALL[:10], key=ARMS.index))], [('C_failed', 'C', []), ('F_differs', 'F_differs', ['F_statistics'])], [('C_failed', 'C', []), ('C_failed', 'label_source_consumed', [])]],
            F_moved=[[('stage_failed', 'none', []), ('F_differs', 'F_differs', ['F'])], [('C_failed', 'C', [])], []],
            F_again=[[('stage_failed', 'none', []), ('F_differs', *x)] for x in (('F_differs', ['F_statistics']), ('F_not_compared', ['F']), ('F_differs', ['F']))])[name])
        check('where C broke off is said', [(x['fault']['kind'], x['fault']['word'], bool(x['fault']['where'])) for x in asked if x['fault'].get('category') == 'C'],
              dict(no_C=[('Refused', 'file_digest', True)] * 2, F_moved=[('OSError', 'none', True)], F_again=[]).get(name, [('OSError', 'none', True)] * {'C_again': 4, 'C_moved': 3}.get(name, 0)))
        check('handed over: folders, open, let through by a person', [([Path(f).name for f in x['folders']], x['open'], x['judged'] != 'none') for x in handed], dict(
            no_C=[(['stage_01'], ['C'], True)] + [(['stage_01'], [], False)] * 2, C_again=[(['stage_02'], [], False), (['stage_03'], [], False), (['stage_02', 'finish_01_of_02'], [], False)],
            C_moved=[(['stage_01'], ['C'], True)] * 3, F_moved=[(['stage_02'], [], True), (['stage_02', 'finish_01_of_02'], [], False), (['stage_01'], [], False)],
            F_again=[(['stage_02'], [], True)] * 2 + [(['stage_02', 'finish_01_of_02'], [], True)])[name])
        check('what came out otherwise is named in the hand-over', [x['differs'] for x in handed], dict(C_moved=[sorted(ALL[:10], key=ARMS.index), ['F_statistics'], []], F_moved=[['F'], [], []], F_again=[['F_statistics'], ['F'], ['F']]).get(name, [[]] * 3))
    if name == 'by_itself':                             # the record nobody waits for: made up for by finish() in 06, never there in 08
        said = [J(sorted((root / 'admin').glob('CHECK_%s_*' % s))[-1])['out'] for s in SEEDS]
        check('F_decision: which seeds have it, and what the acceptance says of the one that has not', ([any(k.startswith('F_decision') for k in x['handed']['receipts']) for x in handed],
              ['F_decision: absent' in x for x in said], 'F_decision' in handed[2]['handed']['unrecorded'], handed[2]['open']), ([True, True, False], [False, False, True], True, []))
    if name == 'beside':                                 # nobody waits for the two records; the joint acceptance names the supplement and nothing else
        said = [J(sorted((root / 'admin').glob('CHECK_%s_*' % s))[-1])['out'] for s in SEEDS]
        check('F_gain and F_pick: unrecorded, and what the acceptance says', [(x['handed']['unrecorded'], x['open'], [w for w in t.splitlines() if re.match(r'(HELD|REFUSED) (NOT TO BE USED, )?F_(gain|pick)', w)]) for x, t in zip(handed, said)],
              [({'F_gain': 'OSError'}, [], []), ({'F_gain': 'OSError', 'F_gain_2': 'OSError'}, [], ['HELD F_gain: absent, not in these folders']),
               ({k: 'ValueError' for k in ('F_gain', 'F_gain_2', 'F_pick', 'F_pick_2')}, [], ['HELD F_gain: absent, not in these folders', 'HELD F_pick: absent, not in these folders'])])
    if name == 'beside_C':
        check('the stage given again counts, and what came out otherwise is named', [([Path(f).name for f in x['folders']], x['open'], x['judged'] != 'none', x['differs']) for x in handed],
              [(['stage_02'], [], False, ['F_gain'])] * 2 + [(['stage_01'], [], False, [])])
        check('nobody was asked about it', [(x['state'], x['fault']['category']) for x in asked], [('C_failed', 'C'), ('stage_failed', 'none')])
        lines = [json.loads(q) for p in (root / 'admin').glob('20261006_*.out') for q in p.read_text('utf-8').splitlines()]
        check('the line of the process says that the registered F is as before, and what is not', [x['differs'] for x in lines if x['state'] == 'stage over, the registered F as before'], [['F_gain']])
    if name == 'beside_gone':
        check('06 closed by nobody though F_gain is damaged; the stage that counts, what is open, who judged, what came out otherwise, what changed',
              [([Path(f).name for f in x['folders']], x['open'], x['judged'] != 'none', x['differs'], x.get('changed', [])) for x in handed],
              [(['stage_01'], [], False, [], ['F_gain']), (['stage_02'], ['C'], True, ['F_statistics'], []), (['stage_01'], ['C'], True, ['F_decision'], [])])
        check('the questions, what differs, and which F accept hands over', [[(x['state'], x.get('differs', []), x.get('counts')) for x in asked if x['seed'] == int(s)] for s in SEEDS[1:]],
              [[('stage_failed', [], None), ('F_differs', ['F_statistics'], 'the F given again'), ('C_failed', ['F_statistics'], 'the F given again, without C')],
               [('C_failed', [], None), ('F_differs', ['F_decision'], 'the F sealed first, without C')]])
    if name == 'beside_again':
        check('the stage that counts, what is open, who judged, what came out otherwise', [([Path(f).name for f in x['folders']], x['open'], x['judged'] != 'none', x['differs']) for x in handed],
              [(['stage_02'], ['C'], True, ['F_gain']), (['stage_02'], [], False, []), (['stage_01'], [], False, [])])
        check('the questions, what differs, and which F accept hands over', [[(x['state'], x.get('differs', []), x.get('counts')) for x in asked if x['seed'] == int(s)] for s in SEEDS[:2]],
              [[('stage_failed', [], None), ('C_failed', ['F_gain'], 'the F given again, without C')], [('C_failed', [], None)]])
        check('07: F_gain is not in the stage that counts and lies whole in the first one, of the same F', ('F_gain' in handed[1]['handed']['receipts'], (root / 'records_20261007/stage_01/F_gain').is_file(),
              H((root / 'records_20261007/stage_01/F').read_bytes()) == handed[1]['handed']['receipts']['F']), (False, True, True))
    if name == 'beside_dies':
        check('06 closed by nobody, 08 let go without C: the stage that counts, what is open, who judged, what came out otherwise', [([Path(f).name for f in x['folders']], x['open'], x['judged'] != 'none', x['differs']) for x in handed],
              [(['stage_02'], [], False, ['F_gain']), (['stage_01'], [], False, []), (['stage_01'], ['C'], True, ['F_gain'])])
        check('the questions of 08: the second names the difference and which F accept hands over', [(x['state'], x['differs'], x.get('counts')) for x in asked if x['seed'] == 20261008],
              [('C_failed', [], None), ('C_failed', ['F_gain'], 'the F sealed first, without C')])
    if name in ('beside', 'beside_C'):
        x = J(sorted((root / 'admin').glob('JOINT_step_*.json'))[-1])
        files = sorted(p.name for p in Path(x['folder']).iterdir())
        named = [w for w in x['out'].splitlines() if not w.startswith('HELD')]
        with open(Path(x['folder']) / 'MTR_F_SUPPLEMENT_PRIVATE.tsv', newline='') as f:
            cells = list(csv.DictReader(f, delimiter='\t'))
        blank = [k for k, v in cells[0].items() if v == '' and k != 'empty_double_fallback']
        check('what of the supplement is blank: all but W2 or the executed share alone', (len(cells), len({tuple(k for k, v in c.items() if v == '' and k != 'empty_double_fallback') for c in cells}), set(blank) <= set(paper29.SIGNED), {c['D_A_status'] for c in cells}),
              (4, 1, name == 'beside_C', {'absent:no supplement' if name == 'beside' else 'absent:ZeroDivisionError'}))
        out = [json.loads(q) for p in (root / 'admin').glob('*.out') for q in p.read_text('utf-8').splitlines() if '"written"' in q]
        kind = 'ValueError' if name == 'beside' else 'ZeroDivisionError'
        check('why it is blank: class and places, in the line and in the receipt', ([w.get('supplement', {}).get('kind') for w in out], x['supplement']['kind'], x['supplement']['where'][0][0]), ([kind], kind, 'staged_r11.py'))
        check('the joint acceptance names the supplement alone', (x['acceptance'], {w.split(':')[0] for w in named[1:-1]}, named[0], named[-1], 'MTR_F_MAIN_PRIVATE.tsv' in files),
              (1, {'ABSENT MTR_F_SUPPLEMENT_PRIVATE.tsv'}, 'ABSENT exit record: supplement', 'REFUSED', True))
    which = lambda x: 'the F sealed first, without C' if Path(x['folders'][0]).name == 'stage_01' else 'the F given again' + ', without C' * (x['state'] == 'C_failed')
    check('which F the word accept hands over is said where F differs', [x.get('counts') for x in asked], [which(x) if x['state'] == 'F_differs' or x.get('differs') else None for x in asked])
    j = [J(p) for p in sorted((root / 'admin').glob('JOINT_step_*.json'))]
    # mtr_parent29.close() writes no main table and no supplement when no seed passed
    check('one joint folder, its members, accepted', (len(j), len(list(Path(j[0]['folder']).iterdir())), j[0]['acceptance'] in joint), (1, 8 if 'p' in gates else 6, True))
    print('       joint', j[0]['status'], j[0]['note'], j[0]['acceptance'], j[0]['out'].splitlines()[-1:])
    texts = b''.join(p.read_bytes() for x in ('*.out', '*.err', 'START*', 'EXIT*', 'HOLD*', 'STORE*', 'PRELABEL*', 'HANDED*', 'JOINT*', 'CHECK*', 'ACCESS*', 'STATE*') for p in (root / 'admin').glob(x)) + b''.join(HEARD)
    ids = [w['meta']['window_id'] for w in J(parts['inputs']['input']['path'])['windows']]
    check('no window name in any administrative file', sum(w.encode() in texts for w in ids), 0)
    if name in ('person', 'no_C'):                      # a shard that passed the digest and broke the arithmetic would give another kind
        check('the damaged shard was refused by its digest', b'"file_digest"' in texts if name == 'person' else handed[0]['handed']['failure'], True if name == 'person' else 'Refused')
    found = set()
    for p in (root / 'admin').iterdir():
        if p.suffix in ('.out', '.json', '.jsonl') and p.name != 'RELEASE.json':
            found |= {(p.name.split('_')[0], k) for x in p.read_text('utf-8').splitlines() for k in fractions(json.loads(x), 'text')}
    may = {('EXIT', 'seconds')} | {('PRELABEL', k) for k in ('cuts', 'threshold_N6', 'threshold_S', 'C', 'W4', 'W1', 'W2', 'apart_feature', 'mean', 'median', 'largest')}
    check('numbers that are not whole stand nowhere but here', found - may, set())
    if name in ('lasting', 'judged', 'let_once', 'let_again', 'beside', 'beside_C'):
        check('what the last acceptance names', ['endpoint 20261006' in j[0]['out'], j[0]['out'].count('endpoint 2026100')], [name[:6] != 'beside', int(name[:6] != 'beside')])
        was = tree(root)
        again, said, _ = call(release, sha, 'all')
        now = tree(root)
        check('the same line once more: the joint step alone, in a new folder, nothing old changed',
              (again, [x['step'] for x in said if x['state'] == 'started'], sorted(p.name for p in (root / 'joint').iterdir()), {k: now.get(k) for k in was} == was, len(note.read_text().splitlines())),
              (1, ['joint'], ['a01', 'a02'], True, 6))
        return
    was = tree(root)
    again, said, _ = call(release, sha, 'all')
    check('the same line once more: everything already done, nothing written', (again, [x['state'] for x in said], tree(root) == was), (0, ['already done'] * 5 + ['complete'], True))
    return root


def attempts(base, name):
    k = 1
    while (base / ('%s_%02d' % (name, k))).exists():
        k += 1
    return '%s_%02d' % (name, k)


def generated_rehearsal(base, here):
    hooks = HERE / 'hooks41.py'
    return dict(root=str(base), files='generated', module=dict(path=str(hooks), sha256=H(hooks.read_bytes())),
                args=dict(faults={}, generated=J(base / 'generated.json'), note=str(here / 'opened_labels.txt')))


def refuse(base):
    """Releases that must not start anything, given to the entry itself. Each differs from a good one in one place."""
    print('== refuse', flush=True)
    parts = data(base, 'ppp')
    home = base / attempts(base, 'refuse')
    home.mkdir(mode=0o700)

    def case(label, category, step='all', release=None, sha=None, left=False, **changes):
        name = '%s/%02d' % (home.name, sum(1 for _ in home.iterdir()))
        here = base / name
        here.mkdir(mode=0o700)
        if release is None:
            release, right = issue41.issue(here / 'issue', Q / 'code', parts, **dict(good, run='refuse', root=str(here / 'root'), **changes))
            sha = sha or right
        rc, said, err = call(release, sha, step)
        check(label, (rc, said[-1].get('category') if said else err[-200:], (here / 'root').exists()), (10, category, left) if category else (0, None, left))
        return here / 'root'
    good = dict(rehearsal=generated_rehearsal(base, home)) if (base / 'generated.json').exists() else {}
    case('the good one passes the check and writes nothing', None, step='check')
    case('another digest on the command line', 'digest', sha='ab' * 32)
    case('valid only later', 'not_valid_now', valid_from_ns=time.time_ns() + 10 ** 13, expires_ns=time.time_ns() + 10 ** 14)
    case('no longer valid', 'not_valid_now', valid_from_ns=1, expires_ns=2)
    case('another host', 'host', host='elsewhere')
    case('a tolerance left open', 'open_field', science=dict(tolerance=['TO_BE_FILLED', 1e-9], cv_rule='latest_consecutive_pair', annotation_absent='no_label_rows'))
    case('the other rule for the constant speed', 'science', science=lambda x: dict(x, cv_rule='last_two_valid'))
    case('an empty set for a window without an annotation', 'science', science=lambda x: dict(x, annotation_absent='empty_set'))
    case('one word of the conditions changed', 'conditions', conditions=lambda c: [c[0].replace('不能', '可以')] + c[1:])
    case('one word of the order paragraph changed', 'order_control', order_control=lambda x: x.replace('双算', '单算'))
    case('no disclosure of 08B', 'disclosures', disclosures=lambda x: {'20261007': x['20261007']})
    case('a code digest changed', 'code_digest', code=lambda x: dict(x, **{'staged_r11.py': 'cd' * 32}))
    case('a code file missing in the list', 'code_files', code=lambda x: {k: v for k, v in x.items() if k != 'store41.py'})
    case('the registration page without its digest', 'no_digest', registration=lambda x: dict(x, page=dict(x['page'], sha256='none yet')))
    case('no source is attached: real mode', 'keys', mode='real')
    # elsewhere it is not the host; on the host itself the made-up counts are not those of the read
    site = socket.gethostname() == issue41.release41.HOST
    case('real mode, all fields of a real release', 'counts' if site else 'host', mode='real', rehearsal=issue41.DROP)
    here = home / 'template'
    here.mkdir(mode=0o700)
    path, sha = issue41.save(here, issue41.release41.TEMPLATE())
    rc, said, _ = call(path, sha, 'all')
    check('the empty template', (rc, said[-1]['category'], [x.name for x in here.iterdir()]), (10, 'open_field', ['RELEASE.json']))
    was = J(base / 'generated.json') if good else 'none'
    hooks = HERE / 'hooks41.py'
    for label, faults, tolerance, where in (('the stage list has other words for the kinds of objects', {'prelabel_%s' % s: ['types'] for s in SEEDS}, 1e-8, 'stage_object_types'),
                                            ('a tolerance the two fits do not meet', {}, 1e-13, 'compare_fold')):
        here = home / where
        here.mkdir(mode=0o700)
        root = here / 'root'
        half = here / 'root.making_1'
        half.mkdir()                                     # as a start that was broken off would leave it
        release, sha = issue41.issue(here / 'issue', Q / 'code', parts, run='refuse', root=str(root), science=lambda x: dict(x, tolerance=[tolerance, 1e-9]), rehearsal=dict(
            root=str(base), files='generated' if good else 'disk', module=dict(path=str(hooks), sha256=H(hooks.read_bytes())), args=dict(faults=faults, generated=was, note=str(here / 'opened_labels.txt'))))
        rc, said, _ = call(release, sha, 'all')
        texts = [p.read_text() for p in sorted((root / 'admin').glob('prelabel*.out'))]
        check(label + ': all three label-free passes say so, no seed is started', (rc, [where in x for x in texts], [p.name for p in (root / 'admin').glob('START_2026*')], (here / 'opened_labels.txt').exists()), (10, [True] * 3, [], False))
        os.rename(root, here / 'root_kept')
        rc, said, _ = call(release, sha, 'all')
        check('the root was moved away: this release makes no second one', (rc, said[-1].get('category'), root.exists()), (10, 'root_was_made_before', False))
    if good:
        return
    import shutil
    for label, seed, arm, what, category in (('one byte of one shard of the last seed', '20261008', 'C', 'shard', 'file_digest'),
                                             ('one byte of the ledger list of the last seed', '20261008', 'O', 'LEDGER.jsonl', 'file_digest')):
        old = Path(parts['ledgers'][seed][arm]['root'])
        new = home / ('copy_%s_%s' % (seed, arm))
        shutil.copytree(old, new)
        p = sorted((new / 'w').iterdir())[-1] if what == 'shard' else new / what
        b = bytearray(p.read_bytes())
        b[len(b) // 2] ^= 1
        p.write_bytes(bytes(b))
        changed = json.loads(json.dumps(parts['ledgers']))
        changed[seed][arm]['root'] = str(new)
        here = home / ('damaged_' + arm)
        here.mkdir(mode=0o700)
        release, sha = issue41.issue(here / 'issue', Q / 'code', parts, run='refuse', root=str(here / 'root'), ledgers=changed)
        rc, said, _ = call(release, sha, 'all')
        admin = here / 'root/admin'
        words = [json.loads(x)['category'] for p in admin.glob('prelabel*.out') for x in p.read_text().splitlines() if 'category' in x] if admin.exists() else [said[-1]['category']]
        check(label + ': no seed is started, no access record', (rc, words, len(list(admin.glob('ACCESS*'))) + len(list(admin.glob('START_2026*')))), (10, [category], 0))


def parents(base):
    """Two parents, and a parent that dies while a seed is computing."""
    print('== parents', flush=True)
    parts = data(base, 'ppp')
    here = base / attempts(base, 'parents')
    here.mkdir(mode=0o700)
    good = dict(rehearsal=generated_rehearsal(base, here)) if (base / 'generated.json').exists() else {}
    release, sha = issue41.issue(here / 'issue', Q / 'code', parts, run='parents', root=str(here / 'root'), **good)
    admin = here / 'root/admin'

    def until(name, seconds=400):                        # the label-free pass alone takes a minute on the PC
        t = time.time()
        while not (admin / name).exists():
            need = time.time() - t < seconds
            assert need, name
            time.sleep(.05)
    p = entry(release, sha, 'all')
    until('ACCESS_20261006.jsonl')
    rc, said, _ = call(release, sha, 'all')
    check('the same line while the first is running', (rc, said[-1]['category'], p.poll()), (10, 'another_parent_is_running', None))
    p.kill()                                             # this driver's own parent; the seed goes on alone
    p.communicate()
    rc, said, _ = call(release, sha, 'all')
    check('parent dead, seed computing: not started again', (rc, said[-1]['category'], len(list(admin.glob('START_20261006*')))), (10, 'seed_is_running', 1))
    until('HANDED_20261006.json')
    rc, said, _ = call(release, sha, 'all')
    check('once the seed has handed over, the same line goes on with the next', (rc, [(x['step'], x['state']) for x in said][:2], [len(list(admin.glob('START_%s*' % s))) for s in SEEDS]),
          (0, [('prelabel', 'already done'), ('20261006', 'already done')], [1, 1, 1]))


if __name__ == '__main__':
    base = Path(sys.argv[1]).resolve()
    base.mkdir(parents=True, exist_ok=True)
    print(programs41.text(), flush=True)
    for name in sys.argv[2:]:
        dict(refuse=refuse, parents=parents).get(name, lambda b: scenario(b, name))(base)
    print('checks=%d failed=%d' % (len(LOG), LOG.count(False)))
    sys.exit(1 if LOG.count(False) else 0)
