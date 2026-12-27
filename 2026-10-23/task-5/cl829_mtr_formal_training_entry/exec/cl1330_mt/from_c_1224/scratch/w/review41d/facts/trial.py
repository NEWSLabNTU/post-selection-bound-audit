"""Trials of the reviewer. Usage: trial.py <folder with code/ and rehearsal/> <base> <case>"""
import hashlib, json, os, subprocess, sys, time
from pathlib import Path
Q, base, case = Path(sys.argv[1]).resolve(), Path(sys.argv[2]).resolve(), sys.argv[3]
sys.argv = [str(Q / 'rehearsal/run41.py')]
sys.path[:0] = [str(Q / 'rehearsal'), str(Q / 'code')]
import run41 as R
import issue41
from store41 import wire
J, H = R.J, R.H
hooks = Q / 'rehearsal/hooks41.py'
parts = R.data(base, 'ppp')
k = 1
while (base / ('%s_%02d' % (case, k))).exists():
    k += 1
here = base / ('%s_%02d' % (case, k))
here.mkdir(mode=0o700)
note = here / 'opened_labels.txt'
root = here / 'root'
admin = root / 'admin'


def issue(root, faults, sub='issue', parts=parts, **more):
    return issue41.issue(here / sub, Q / 'code', parts, root=str(root), run=case, rehearsal=dict(root=str(base), files='disk', module=dict(path=str(hooks), sha256=H(hooks.read_bytes())),
        args=dict(faults=faults, generated='none', note=str(note))), **more)


def show(root):
    a = root / 'admin'
    for p in sorted(a.glob('HOLD_*.json')):
        x = J(p); print('  HOLD', p.name, x['state'], x['allowed'], x.get('open'), x.get('rc'))
    for s in R.SEEDS:
        p = a / ('HANDED_%s.json' % s)
        if p.exists():
            x = J(p); print('  HANDED', s, 'acceptance', x['acceptance'], 'judged', x['judged'] != 'none', 'open', x['open'], 'failure', x['handed']['failure'], 'folders', len(x['folders']), 'C' in x['handed']['receipts'])
    for p in sorted(a.glob('JOINT_step_*.json')):
        x = J(p); print('  JOINT', p.name, 'status', x['status'], 'acceptance', x['acceptance'], 'files', len(list(Path(x['folder']).iterdir())) if Path(x['folder']).exists() else None)
        for l in x['out'].splitlines():
            if l.startswith('ABSENT') or not l.startswith('HELD'):
                print('     ', l[:200])
        if x['err']:
            print('      err', x['err'][-500:])
    print('  label files opened', len(note.read_text().splitlines()) if note.exists() else 0, '| ACCESS', sorted(p.name for p in a.glob('ACCESS_*')), '| START', sorted(p.name for p in a.glob('START_*')))


def outs(root, pattern):
    for p in sorted((root / 'admin').glob(pattern)):
        print('  --', p.name); print('    ', p.read_text('utf-8')[-900:].replace('\n', '\n     '))


def go(release, sha, orders={}, root=root):
    t = time.time()
    code, said, err, seen = R.play(root, R.entry(release, sha, 'all'), orders)
    print('exit', code, '| %.0f s |' % (time.time() - t), [(x.get('step'), x.get('state'), x.get('rc'), x.get('category')) for x in said][-7:], err[-400:])
    return code


print('=====', case, time.strftime('%H:%M:%S'))
if case == 'write_C':                 # one passing disk fault while the C journal is made; then the same data under a second release
    rel, sha = issue(root, {'seed_20261006': ['write:C:1']})
    go(rel, sha); show(root)
    outs(root, '20261006_01.out')
    for p in sorted(admin.glob('CHECK_20261007*')):
        print(p.name, J(p)['out'][:1500])
    print('sids of the windows below the run folder:')
    ids = [w['meta']['window_id'].encode() for w in J(parts['inputs']['input']['path'])['windows']]
    for p in sorted(root.rglob('*')):
        if p.is_file():
            n = sum(w in p.read_bytes() for w in ids)
            if n: print('   ', p.relative_to(root).as_posix(), n, 'names')
    print('members', [p.name for p in sorted((root / 'joint/a01').iterdir())])
    print('main table, first characters', (root / 'joint/a01/MTR_F_MAIN_PRIVATE.tsv').read_text()[:300])
elif case == 'second_release':        # the labels are opened once more by another release with another root
    a, b = here / 'root', here / 'other'
    for r, sub in ((a, 'issue_a'), (b, 'issue_b')):
        rel, sha = issue(r, {'seed_20261006': ['labels']}, sub)
        go(rel, sha, {'20261006': ['end']}, r); show(r)
elif case == 'expired':               # the period ends before 06 opens the labels
    end = time.time_ns() + 4 * 10 ** 9
    rel, sha = issue(root, {}, expires_ns=end)
    go(rel, sha); show(root)
    time.sleep(3)
    go(rel, sha); go(rel, sha); show(root)
elif case == 'mended':                # an input is damaged, the pass refuses, the input is put right, the same line again
    import shutil
    new = here / 'copy'
    shutil.copytree(parts['ledgers']['20261008']['C']['root'], new)
    p = sorted((new / 'w').iterdir())[-1]
    good = p.read_bytes(); b = bytearray(good); b[len(b) // 2] ^= 1; p.write_bytes(bytes(b))
    q = json.loads(json.dumps(parts)); q['ledgers']['20261008']['C']['root'] = str(new)
    rel, sha = issue(root, {}, parts=q)
    go(rel, sha); show(root)
    p.write_bytes(good)
    go(rel, sha); show(root)
elif case.startswith('miss_'):        # one record can never be written; accept, accept
    arm = case[5:]
    rel, sha = issue(root, {'seed_20261006': ['write:%s:999' % arm]})
    go(rel, sha, {'20261006': ['accept', 'accept', 'accept']}); show(root)
elif case == 'no_rows':               # the other rule for a window without annotation, with the one-line change installed
    rel, sha = issue(root, {}, science=lambda x: dict(x, annotation_absent='no_label_rows'))
    go(rel, sha); show(root); outs(root, 'prelabel_20261006_01.out')
elif case == 'cv_other':
    rel, sha = issue(root, {}, science=lambda x: dict(x, cv_rule='last_two_valid'))
    go(rel, sha); show(root)
elif case == 'deterministic':         # a fit that fails again each time
    rel, sha = issue(root, {'seed_20261006': ['numbers']})
    go(rel, sha, {'20261006': ['stage', 'stage', 'end']}); show(root); go(rel, sha)
