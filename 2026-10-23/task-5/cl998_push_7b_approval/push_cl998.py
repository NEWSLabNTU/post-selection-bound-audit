"""CL998: timestamp push of the owner's 7b approval for the held-out round 2.
One fixed sequence; any failed check stops.

Usage:  python push_cl998.py --check-only     (pre-checks without fetch; changes nothing)
        python push_cl998.py                  (full sequence; writes REPORT_CL998_PUSH.md beside this script)
Only adds files. Never force, amend, rebase or reset. Does not repair anything.
Body taken from push_cl995.py (run successfully on 2026-12-06); only the constants differ.
"""
import hashlib, os, shutil, subprocess, sys

HERE = os.path.dirname(os.path.abspath(__file__))
T5 = os.path.dirname(HERE)
NAME = 'push_cl998_2026-12-06'
SRC = os.path.join(HERE, 'staging', NAME)
REPO = os.path.join(T5, 'cl141_timestamp_repo', 'repo')
DST = os.path.join(REPO, NAME)
VERIFY = os.path.join(HERE, 'verify')
REMOTE = 'https://github.com/YatmingLuk/agent-selection-audit-registrations.git'
ANCESTOR = 'e552bae008d7974fd07dac318ab85fe31464300f'    # the CL995 commit; HEAD must descend from it
SUMS = 'SHA256SUMS_push_cl998.txt'
SUMS_SHA = '1ac9dc71a7ed36ff3b87142ff60a3e7e92e523b29819809a852c78fd4f4f89a3'
N_LISTED = 13
FROZEN = (('approval/APPROVAL_RECORD_7B_DRAFT_v3.md', '816d8a181895559d414bc02c273c9560529da8ec8d71855f975a89e69a49e11f'),
          ('approval/APPROVAL_RECORD_7B_SIGNED.md', '14ecc30ad46600b984a77e89b26554b3bd3d8b1878e371c6709e08e9adb04e8a'),
          ('approval/OWNER_SIGNATURE_7B_2026-12-06_2312.txt', '8140c2f980e0af084e84c03d786ab40d7577b713c483ed0cea55f339635479b6'))
MSG1 = ('Registration records, 2026-12-06 (CL998): owner approval (7b) to open the nuPlan held-out round-2 set, '
        'signed 2026-12-06 23:12 UTC+08:00 (approval record v3 with the item-12 declaration), the 7b credential status '
        'table v4 and its new credential files, and the cross-family final review with its disposition; before any '
        'held-out input is built or read')
MSG2 = '13 files + SHA256SUMS_push_cl998.txt (sha256 %s); README_push_cl998.md states what is fixed; no data, predictions, labels or truth' % SUMS_SHA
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
        with open(os.path.join(HERE, 'REPORT_CL998_PUSH.md'), 'w', encoding='utf-8', newline='\n') as f:
            f.write('# REPORT CL998 push\n\n' + '\n'.join('- ' + x for x in LOG) + '\n')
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
