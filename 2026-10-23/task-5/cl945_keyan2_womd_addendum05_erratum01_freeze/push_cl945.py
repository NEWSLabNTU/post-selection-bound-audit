"""CL945: timestamp push of erratum 01 to WOMD registration addendum 05 (frozen). One fixed sequence; any failed check stops.

Usage:  python push_cl945.py --check-only     (steps 1-2 without fetch; changes nothing)
        python push_cl945.py                  (full sequence; writes REPORT_CL945_PUSH.md beside this script)
Only adds files. Never force, amend, rebase or reset. Does not repair anything.
"""
import hashlib, os, shutil, subprocess, sys

HERE = os.path.dirname(os.path.abspath(__file__))
T5 = os.path.dirname(HERE)
NAME = 'push_cl945_womd_addendum05_erratum01'
SRC = os.path.join(HERE, 'staging', NAME)
REPO = os.path.join(T5, 'cl141_timestamp_repo', 'repo')
DST = os.path.join(REPO, NAME)
VERIFY = os.path.join(HERE, 'verify')
REMOTE = 'https://github.com/YatmingLuk/agent-selection-audit-registrations.git'
PARENT = '6a6fee3b161025b028008cfd17b1e3690ae2cca1'      # the addendum 05 commit; HEAD must be its child
PREV = 'push_cl943_heldout_v1_1'                          # folder the preceding push added
SUMS = 'SHA256SUMS.txt'
SUMS_SHA = 'a354df1e0c51256efafaf640f72ad441c41ff96e3695e2a71af5ddeafe0ac158'
N_LISTED = 5
FROZEN = (('cl945_keyan2_womd_addendum05_erratum01_freeze/WOMD_REGISTRATION_ADDENDUM_05_ERRATUM_01_FROZEN.md',
           '2cc536e03e1240c8b570f2809c4ce9d61ed68aa11a04f193a1f45c091d467634'),)
MSG1 = ('Registration records, 2026-12-05 (CL945): erratum 01 to WOMD training-and-evaluation registration v1.0, '
        'addendum 05, frozen on the lead\'s ruling of 5 December 01:28 (five inaccurate factual statements in '
        'sections 0, 6 and 7 of the pushed addendum, each with source and correction; registered definitions, '
        'bands, readings, checks and gates unaffected); before any WOMD evaluation label is read and before the '
        'reader is released')
MSG2 = '5 files + SHA256SUMS.txt (sha256 %s); README.md states what is fixed' % SUMS_SHA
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
        with open(os.path.join(HERE, 'REPORT_CL945_PUSH.md'), 'w', encoding='utf-8', newline='\n') as f:
            f.write('# REPORT CL945 push\n\n' + '\n'.join('- ' + x for x in LOG) + '\n')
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
    if git('rev-parse', 'HEAD^')[0] != PARENT:
        stop('the parent of HEAD is not the addendum 05 commit')
    if not os.path.isfile(os.path.join(REPO, PREV, SUMS)):
        stop('the preceding push folder is not in the repository')
    say('start commit %s' % start)
    if check_only:
        say('check-only: all pre-checks passed; nothing changed')
        return
    git('fetch', 'origin')
    if git('rev-parse', 'origin/main')[0] != start:
        stop('origin/main is not the local start commit')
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
