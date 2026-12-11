"""CL943: timestamp push of nuPlan held-out round-2 registration v1.1 (frozen). One fixed sequence; any failed check stops.

Usage:  python push_cl943.py --check-only     (steps 1-2 without fetch; changes nothing)
        python push_cl943.py                  (full sequence; writes REPORT_CL943_PUSH.md beside this script)
Only adds files. Never force, amend, rebase or reset. Does not repair anything.
"""
import hashlib, os, shutil, subprocess, sys

HERE = os.path.dirname(os.path.abspath(__file__))
T5 = os.path.dirname(HERE)
NAME = 'push_cl943_heldout_v1_1'
SRC = os.path.join(HERE, 'staging', NAME)
REPO = os.path.join(T5, 'cl141_timestamp_repo', 'repo')
DST = os.path.join(REPO, NAME)
VERIFY = os.path.join(HERE, 'verify')
REMOTE = 'https://github.com/YatmingLuk/agent-selection-audit-registrations.git'
START = '6a6fee3b161025b028008cfd17b1e3690ae2cca1'
SUMS = 'SHA256SUMS.txt'
SUMS_SHA = 'baf336d18403ea40a540d675380bdade2e663ced1383673387b7588463e336af'
N_LISTED = 13
FROZEN = (('cl943_keyan2_heldout_v1_1_freeze/HELDOUT_ROUND2_REGISTRATION_v1_1_SUPPLEMENT_DISPLACEMENT_FROZEN.md',
           'd6cd8d7debd80ce3bbb4ac6a8cae22d60bd281cae6ec3247beba1d1086d17052'),
          ('cl943_keyan2_heldout_v1_1_freeze/HELDOUT_ROUND2_REGISTRATION_v1_1_VERSION_PAGE_FROZEN.md',
           '3e82ce313b4b16e5aa93b10db45913297cebbf914139399c4b579f3838b26164'))
MSG1 = ('Registration records, 2026-12-05 (CL943): nuPlan held-out round-2 registration v1.1, frozen on the '
        'lead\'s ruling of 5 December 01:19 (v1.0 unchanged, plus a supplement registering descriptive '
        'displacement-share quantities for the gain of selection); with the version page, the two freeze candidates, '
        'the design page, the drafter\'s recheck and the cross-family reviews; before step 7b and before any '
        'held-out label is connected')
MSG2 = '13 files + SHA256SUMS.txt (sha256 %s); README.md states what is fixed' % SUMS_SHA
LOG = []


def stop(msg):
    LOG.append('STOP: ' + msg)
    print('STOP: ' + msg)
    report()
    sys.exit(1)


def say(msg):
    LOG.append(msg)
    print(msg)


def sha(path):
    h = hashlib.sha256()
    with open(path, 'rb') as f:
        for blk in iter(lambda: f.read(1 << 20), b''):
            h.update(blk)
    return h.hexdigest()


def git(*args, cwd=REPO, ok=True):
    r = subprocess.run(['git'] + list(args), cwd=cwd, capture_output=True, text=True, encoding='utf-8',
                       errors='replace')
    out = (r.stdout or '').strip()
    if ok and r.returncode != 0:
        stop('git %s exited %d: %s' % (' '.join(args), r.returncode, (r.stderr or '').strip()[-400:]))
    return out, r


def check_tree(root):
    if sha(os.path.join(root, SUMS)) != SUMS_SHA:
        stop('SHA256SUMS.txt digest differs in ' + root)
    rows = [ln.split('  ', 1) for ln in open(os.path.join(root, SUMS), encoding='utf-8').read().splitlines() if ln]
    if len(rows) != N_LISTED:
        stop('SHA256SUMS.txt has %d rows, not %d' % (len(rows), N_LISTED))
    for digest, rel in rows:
        p = os.path.join(root, *rel.split('/'))
        if not os.path.isfile(p) or sha(p) != digest:
            stop('missing or changed: ' + rel)
    files = [os.path.relpath(os.path.join(d, f), root).replace(os.sep, '/')
             for d, _, fs in os.walk(root) for f in fs]
    extra = sorted(set(files) - {r[1] for r in rows} - {SUMS})
    if extra or len(files) != N_LISTED + 1:
        stop('file count %d or extra files %s in %s' % (len(files), extra, root))
    listed = dict((r[1], r[0]) for r in rows)
    for rel, digest in FROZEN:
        if listed.get(rel) != digest:
            stop('frozen file digest differs: ' + rel)
    say('tree ok: %s (%d rows + sums)' % (root, N_LISTED))


def report():
    try:
        with open(os.path.join(HERE, 'REPORT_CL943_PUSH.md'), 'w', encoding='utf-8', newline='\n') as f:
            f.write('# REPORT CL943 push\n\n' + '\n'.join('- ' + x for x in LOG) + '\n')
    except OSError as e:
        print('report not written: %s' % e)


def main():
    check_only = '--check-only' in sys.argv[1:]
    check_tree(SRC)
    if git('config', 'core.autocrlf')[0] != 'false':
        stop('core.autocrlf is not false')
    if not git('config', 'user.name')[0] or not git('config', 'user.email')[0]:
        stop('git identity not configured')
    if git('status', '--porcelain')[0]:
        stop('repository not clean')
    if os.path.exists(DST):
        stop('destination folder already exists in the repository')
    if git('rev-parse', 'HEAD')[0] != START:
        stop('HEAD is not the expected start commit')
    if check_only:
        say('check-only: all pre-checks passed; nothing changed')
        return
    git('fetch', 'origin')
    if git('rev-parse', 'origin/main')[0] != START:
        stop('origin/main is not the expected start commit')
    shutil.copytree(SRC, DST)
    check_tree(DST)
    git('add', '-A')
    st = [ln for ln in git('status', '--porcelain')[0].splitlines() if ln]
    if len(st) != N_LISTED + 1 or any(not ln.startswith('A  ') or not ln[3:].strip('"').startswith(NAME + '/')
                                       for ln in st):
        stop('staged set is not exactly %d added files under %s: %s' % (N_LISTED + 1, NAME, st[:12]))
    git('commit', '-m', MSG1, '-m', MSG2)
    head = git('rev-parse', 'HEAD')[0]
    say('commit %s at %s' % (head, git('log', '-1', '--format=%cI')[0]))
    out, r = git('push', 'origin', 'HEAD', ok=False)
    say('push exit %d: %s' % (r.returncode, ((r.stderr or '') + out).strip()[-600:]))
    if r.returncode != 0:
        stop('push refused; do not retry with other credentials or flags')
    git('fetch', 'origin')
    if git('rev-parse', 'origin/main')[0] != head:
        stop('origin/main does not equal the new commit after push')
    if os.path.exists(VERIFY):
        stop('verify folder already exists; byte check of a fresh clone not done')
    _, r = git('clone', '-c', 'core.autocrlf=false', REMOTE, VERIFY, cwd=HERE, ok=False)
    if r.returncode != 0:
        stop('fresh clone failed: ' + (r.stderr or '').strip()[-300:])
    check_tree(os.path.join(VERIFY, NAME))
    say('DONE: pushed and verified from a fresh clone')
    report()


if __name__ == '__main__':
    main()
