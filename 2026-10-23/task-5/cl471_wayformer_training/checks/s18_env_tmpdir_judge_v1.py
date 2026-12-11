"""Judge of a saved output of checks/s18_env_tmpdir_142_v1.sh.  Expectations fixed before any run.
usage: python -B checks/s18_env_tmpdir_judge_v1.py RECORD daemon|training
  daemon:   exactly one DAEMON line; its environment holds exactly TMPDIR=/tmp3/thsxw_wf/formal_tmp; the directory is "thsxw 700 directory".
  training: the same, and at least 2 TRAIN main lines and at least 1 data line, every TRAIN line holding exactly that TMPDIR."""
import pathlib
import re
import sys

WANT = 'TMPDIR=/tmp3/thsxw_wf/formal_tmp'
t = pathlib.Path(sys.argv[1]).read_text(encoding='utf-8', errors='replace').replace('\r', '')
mode = sys.argv[2]
assert mode in ('daemon', 'training')
bad, n = [], [0]


def check(name, ok, seen=''):
    n[0] += 1
    print('%s %s | observed %s' % ('OK  ' if ok else 'DIFF', name, seen))
    if not ok:
        bad.append(name)


check('query ran to its end', 'END_ENV' in t)
d = re.findall(r'^DAEMON pid=(\d+) env=\[(.*)\]$', t, re.M)
check('one daemon, TMPDIR exactly the directory', len(d) == 1 and d[0][1].split() == [WANT], d)
check('the directory is ours, mode 700', bool(re.search(r'^TMPDIR_DIR thsxw 700 directory$', t, re.M)),
      re.findall(r'^TMPDIR_DIR .*$', t, re.M))
tr = re.findall(r'^TRAIN pid=(\d+) ppid=(\d+) role=(main|data) env=\[(.*)\]$', t, re.M)
if mode == 'training':
    check('at least two training mains and one data process', sum(r[2] == 'main' for r in tr) >= 2 and sum(r[2] == 'data' for r in tr) >= 1,
          [(r[0], r[2]) for r in tr])
check('every training process holds exactly that TMPDIR', all(r[3].split() == [WANT] for r in tr), [r[0] for r in tr if r[3].split() != [WANT]])
print('ENV_TMPDIR mode=%s items=%d differences=%d %s' % (mode, n[0], len(bad), bad))
raise SystemExit(1 if bad else 0)
