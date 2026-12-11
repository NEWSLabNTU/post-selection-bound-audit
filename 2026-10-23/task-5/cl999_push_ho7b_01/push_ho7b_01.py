"""push_ho7b_01: timestamp push of the held-out round-2 supplementary-analysis plan and four records, before the label-free apply run.
One fixed sequence; any failed check stops.

Usage:  python push_ho7b_01.py --check-only     (pre-checks without fetch; changes nothing)
        python push_ho7b_01.py                (full sequence; writes REPORT_PUSH_HO7B_01.md beside this script)
Only adds files. Never force, amend, rebase or reset. Does not repair anything.
Body taken from push_cl998.py (run successfully on 2026-12-06); only the constants and the report name differ.
"""
import hashlib, os, shutil, subprocess, sys

HERE = os.path.dirname(os.path.abspath(__file__))
T5 = os.path.dirname(HERE)
NAME = 'push_ho7b_01_2026-12-08'
SRC = os.path.join(HERE, 'staging', NAME)
REPO = os.path.join(T5, 'cl141_timestamp_repo', 'repo')
DST = os.path.join(REPO, NAME)
VERIFY = os.path.join(HERE, 'verify')
REMOTE = 'https://github.com/YatmingLuk/agent-selection-audit-registrations.git'
ANCESTOR = '2b65bf7603e95f86f300170f3a2d47d97af52c51'    # local HEAD on 2026-12-08 12:5x; HEAD must descend from it
SUMS = 'SHA256SUMS_push_ho7b_01.txt'
SUMS_SHA = '7c21508b2307c5ba742ffdbb020cdd1896965ca9343559c52e257920bf7d4fca'
N_LISTED = 6
FROZEN = (('plan/PLAN_HO7B_SUPPLEMENTARY_ANALYSES_v1.md', '02e6fcfd8e03dd8ecbe0285b2148709e692a2650806547966150adf0db39886d'),
          ('records/DISCLOSURE_HO7B_HANDOFF_COPY_CTIME.md', '0f99057b85db29bb56cdde138887678622e68a12b9556754fbb2baccc869a3c3'),
          ('records/ERRATUM_7B_STATEMENT_ITEM12_15_NOT_20.md', '996951b7c9afe876fe49e16a5637a19bab16ca0d33157d5f78aecde4bd2d12f0'))
MSG1 = ('Registration records, 2026-12-08 (push_ho7b_01): nuPlan held-out round 2, AutoBot - supplementary-analysis plan v1 '
        '(owner request of 2026-12-07 13:03), 7b item-12 erratum, actual input manifest record, anchor-timestamp disclosure '
        'and handoff-copy disclosure; before the label-free apply run and before any held-out label is joined')
MSG2 = '6 files + SHA256SUMS_push_ho7b_01.txt (sha256 %s); README_push_ho7b_01.md states what is fixed; no data, predictions, labels or truth' % SUMS_SHA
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
        stop('%s digest differs in %s' % (SUMS, root))
    rows = [ln.split('  ', 1) for ln in open(os.path.join(root, SUMS), encoding='utf-8').read().splitlines() if ln]
    if len(rows) != N_LISTED:
        stop('%s has %d rows, not %d' % (SUMS, len(rows), N_LISTED))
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
            stop('bound file digest differs: ' + rel)
    say('tree ok: %s (%d rows + sums)' % (root, N_LISTED))


def only_additions(a, b):
    out = git('diff', '--name-status', a, b)[0]
    rows = [ln for ln in out.splitlines() if ln]
    return all(ln.startswith('A\t') for ln in rows), rows


def report():
    try:
        with open(os.path.join(HERE, 'REPORT_PUSH_HO7B_01.md'), 'w', encoding='utf-8', newline='\n') as f:
            f.write('# REPORT push_ho7b_01\n\n' + '\n'.join('- ' + x for x in LOG) + '\n')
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
    start = git('rev-parse', 'HEAD')[0]
    _, r = git('merge-base', '--is-ancestor', ANCESTOR, 'HEAD', ok=False)
    if r.returncode != 0:
        stop('commit %s is not an ancestor of HEAD' % ANCESTOR)
    ok, rows = only_additions(ANCESTOR, 'HEAD')
    if not ok:
        stop('commits after %s change or delete files: %s' % (ANCESTOR, rows[:12]))
    say('start commit %s (%d files added since %s)' % (start, len(rows), ANCESTOR[:8]))
    if check_only:
        say('check-only: all pre-checks passed; nothing changed')
        return
    git('fetch', 'origin')
    remote = git('rev-parse', 'origin/main')[0]
    if remote != start:
        _, r = git('merge-base', '--is-ancestor', start, 'origin/main', ok=False)
        if r.returncode != 0:
            stop('origin/main %s is not a descendant of the local start commit' % remote)
        ok, rows = only_additions(start, 'origin/main')
        if not ok:
            stop('new remote commits change or delete files: %s' % rows[:12])
        git('merge', '--ff-only', 'origin/main')
        start = git('rev-parse', 'HEAD')[0]
        if start != remote or os.path.exists(DST):
            stop('fast-forward did not reach origin/main, or destination now exists')
        say('fast-forwarded to %s (%d files added remotely)' % (start, len(rows)))
    shutil.copytree(SRC, DST)
    check_tree(DST)
    git('add', '-A')
    st = [ln for ln in git('status', '--porcelain')[0].splitlines() if ln]
    if len(st) != N_LISTED + 1 or any(not ln.startswith('A  ') or not ln[3:].strip('"').startswith(NAME + '/')
                                       for ln in st):
        stop('staged set is not exactly %d added files under %s: %s' % (N_LISTED + 1, NAME, st[:20]))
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
