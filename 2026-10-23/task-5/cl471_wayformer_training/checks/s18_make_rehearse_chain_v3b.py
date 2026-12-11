"""v3b of checks/s18_make_rehearse_chain_v3.py (never run): its last added item listed the namespace's /tmp, which the world
library rules out (walks only of the two task directories and /proc); dropped, since each data record's pymp- path is checked.
CL555 ruling 1: build checks/s18_rehearse_chain_v3.py from checks/s16_rehearse_chain_v2.py by asserted replacements.
Kept: every item of the three modes with its expectation; watcher v5.2 and alarm v2.1 as before (the "as-is" rerun with r3).
Changed: start and release are the r3 files.  Added (expectations fixed here before the first run):
  - after the start: the daemon's environment holds exactly TMPDIR=/tmp3/thsxw_wf/formal_tmp, and that directory has mode 700;
  - modes launch and third: a stand-in numpy on the formal config's first PYTHONPATH entry (inside the namespace's own /home) records the
    environment of each entry process and of one data process it forks (TMPDIR, tempfile.gettempdir(), a mkdtemp('pymp-') as torch's
    resource sharer makes), then fails as the missing numpy does;  addition 3 of CL555 ruling 1, with stand-ins;
  - mode third: the stand-in prints, for seed 20261006, a finish line of the entry's real shape (train_entry.py:884-885, :1004) and exits 0;
    the daemon must then start seed 20261008 on the card that seed freed."""
import difflib
import hashlib
import pathlib

H = pathlib.Path(__file__).resolve().parent.parent
SRC, DST = 'checks/s16_rehearse_chain_v2.py', 'checks/s18_rehearse_chain_v3.py'
text = (H / SRC).read_text(encoding='utf-8')
before = text

STANDIN = r'''"""Rehearsal stand-in for numpy (CL555 ruling 1 addition 3).  Records the environment of the entry and of one forked data process, then
fails as the real missing numpy does, or, for a seed listed in FINISH, prints a finish line of the entry's real shape and exits 0."""
import json
import os
import sys
import tempfile


def _rid():
    a = sys.argv
    cfg = a[a.index('--config') + 1] if '--config' in a else ''
    return os.path.basename(cfg)[:-5] if cfg.endswith('.json') else 'unknown'


def _record(role):
    if role == 'data':
        tempfile.tempdir = None  # computed afresh from this process's own environment
    where = tempfile.gettempdir()
    made = tempfile.mkdtemp(prefix='pymp-') if role == 'data' else None
    rec = {'role': role, 'pid': os.getpid(), 'ppid': os.getppid(), 'rid': _rid(), 'TMPDIR': os.environ.get('TMPDIR'),
           'gettempdir': where, 'mkdtemp': made}
    with open('/out/standin_%s_%s_%d.jsonl' % (rec['rid'], role, os.getpid()), 'a') as f:
        f.write(json.dumps(rec, sort_keys=True) + '\n')


_record('entry')
_child = os.fork()
if _child == 0:
    try:
        _record('data')
    finally:
        os._exit(0)
os.waitpid(_child, 0)
with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'FINISH')) as _f:
    _finish = _f.read().split()
if any(_rid().startswith('formal-s%s-' % s) for s in _finish):
    _payload = {'status': 'finished', 'run_id': 'stand-in', 'branch_id': 'stand-in', 'root_id': 'stand-in', 'run_dir': 'stand-in',
                'lineage': 'stand-in', 'completed_epochs': 150, 'settlement': 'stand-in',
                'notice': 'finishing a run is not a verified environment'}
    sys.stdout.write(json.dumps(dict(_payload, exit_code=0), ensure_ascii=False, sort_keys=True) + '\n')
    sys.stdout.flush()
    os._exit(0)
raise ModuleNotFoundError("No module named 'numpy'", name='numpy')
'''


def once(old, new):
    global text
    assert text.count(old) == 1, (old, text.count(old))
    text = text.replace(old, new)


once('"""CL528 package: the chain from the switch',
     '"""CL555 r3 (built by checks/s18_make_rehearse_chain_v3.py from s16_rehearse_chain_v2.py; see that file for what was added): the chain from the switch')
once('s15_rehearse_chain_v1.py MODE      MODE: launch | checker_refuses | freeze_fails',
     's18_rehearse_chain_v3.py MODE      MODE: launch | checker_refuses | freeze_fails | third')
once("assert MODE in ('launch', 'checker_refuses', 'freeze_fails')", "assert MODE in ('launch', 'checker_refuses', 'freeze_fails', 'third')")
once("w.fresh(prods=P, full=(MODE != 'freeze_fails'))\nhome = w.snapshot(W)\n",
     "w.fresh(prods=P, full=(MODE != 'freeze_fails'))\n"
     "TMPD = T + '/formal_tmp'\n"
     "STANDIN = " + repr(STANDIN) + "\n"
     "_gate = json.loads(w.text('records/s11_fixtures/home/thsxw/wf_train/configs/gate2b_s1_pin.json'))['fields']\n"
     "STANDIN_DIR = _gate['required_process_env']['value']['PYTHONPATH'].split(':')[0]\n"
     "if MODE in ('launch', 'third'):\n"
     "    w.room_on_home()\n"
     "    w.put(STANDIN_DIR + '/numpy/__init__.py', STANDIN)\n"
     "    w.put(STANDIN_DIR + '/numpy/FINISH', '20261006\\n' if MODE == 'third' else '')\n"
     "    w.fill_home()\n"
     "home = w.snapshot(W)\n")
once("step('remote/start_v3_2_r2.sh', 0, 'STARTED_V32')\n",
     "step('remote/start_v3_2_r3.sh', 0, 'STARTED_V32')\n"
     "_d = w.daemons(2)\n"
     "_env = [e for e in open('/proc/%d/environ' % _d[0], 'rb').read().split(b'\\0') if e.startswith(b'TMPDIR=')] if len(_d) == 1 else None\n"
     "item('r3: the daemon has TMPDIR=%s, once' % TMPD, _env == [b'TMPDIR=' + TMPD.encode()], _env)\n"
     "item('r3: %s is a directory of mode 700' % TMPD, os.path.isdir(TMPD) and not os.path.islink(TMPD) and os.stat(TMPD).st_mode & 0o777 == 0o700,\n"
     "     oct(os.stat(TMPD).st_mode) if os.path.exists(TMPD) else 'absent')\n")
once("step('remote/release_hold_r2.sh', 0, 'RELEASED')", "step('remote/release_hold_r3.sh', 0, 'RELEASED')")
once("else:\n    where = {'checker_refuses': 'first', 'freeze_fails': 'prepare'}[MODE]\n",
     "elif MODE == 'third':\n"
     "    wait('seed 20261007 and the third seed were interrupted twice', lambda: all(os.path.isfile('%s/ALERT_%s.txt' % (OUT, s))\n"
     "                                                                            for s in ('20261007', '20261008')), 2400)\n"
     "else:\n    where = {'checker_refuses': 'first', 'freeze_fails': 'prepare'}[MODE]\n")
once("step('checks/s11_acceptance_compare_142_v3.sh', 3, 'DIFFERENT')  # expected",
     "if MODE == 'third':\n"
     "    rids = ['formal-s20261006-v1', 'formal-s20261007-v1', 'formal-s20261007-v2', 'formal-s20261008-v1', 'formal-s20261008-v2']\n"
     "    runs = s.get('runs', {})\n"
     "    item('five runs: 20261006 once, 20261007 and 20261008 twice', sorted(runs) == rids, sorted(runs))\n"
     "    item('20261006 finished, the other four interrupted', [runs.get(r, {}).get('state') for r in rids]\n"
     "         == ['finished'] + ['interrupted_unused'] * 4, {r: i.get('state') for r, i in runs.items()})\n"
     "    item('the third seed started, on the card 20261006 freed', s.get('third_started') is True\n"
     "         and [runs.get(r, {}).get('card') for r in rids] == ['gpu1', 'mig0', 'mig0', 'gpu1', 'gpu1'], [(r, i.get('card')) for r, i in runs.items()])\n"
     "    fin = log.find('finished formal-s20261006-v1')\n"
     "    third = re.search(r'launched formal-s20261008-v1 pid \\d+ card gpu1', log)\n"
     "    item('daemon log: the finish of 20261006, then the third seed launched on gpu1', fin >= 0 and third is not None and third.start() > fin,\n"
     "         (fin, third and third.group(0)))\n"
     "    item('alerts for 20261007 and 20261008 only', sorted(n for n in names(OUT) if n.startswith('ALERT_')) == ['ALERT_20261007.txt', 'ALERT_20261008.txt'],\n"
     "         [n for n in names(OUT) if n.startswith('ALERT_')])\n"
     "    item('configs and applications in the new root', configs == sorted([r + '.json' for r in rids] + ['application_%s.json' % r for r in rids]), len(configs))\n"
     "    expect_last = {'alert', 'frozen', 'run_started', 'second_run_version', 'interruption'}\n"
     "if MODE in ('launch', 'third'):\n"
     "    recs = {}\n"
     "    for name in names('/out'):\n"
     "        if name.startswith('standin_') and name.endswith('.jsonl'):\n"
     "            for x in open('/out/' + name):\n"
     "                r = json.loads(x)\n"
     "                recs.setdefault((r['rid'], r['role']), []).append(r)\n"
     "    for r in rids:\n"
     "        doc = json.loads(w.read('%s/configs/%s.json' % (R, r)))['fields']\n"
     "        first = doc['required_process_env']['value']['PYTHONPATH'].split(':')[0]\n"
     "        e, dp = recs.get((r, 'entry'), []), recs.get((r, 'data'), [])\n"
     "        ok = (first == STANDIN_DIR and len(e) == 1 and len(dp) == 1 and e[0]['TMPDIR'] == TMPD and e[0]['gettempdir'] == TMPD\n"
     "              and dp[0]['TMPDIR'] == TMPD and dp[0]['gettempdir'] == TMPD and dp[0]['ppid'] == e[0]['pid']\n"
     "              and str(dp[0]['mkdtemp']).startswith(TMPD + '/pymp-') and os.path.isdir(dp[0]['mkdtemp']))\n"
     "        item('stand-ins of %s: entry and one forked data process saw TMPDIR, gettempdir and pymp- in %s' % (r, TMPD), ok,\n"
     "             (first, [(x['role'], x['TMPDIR'], x['gettempdir'], x['mkdtemp']) for x in e + dp]))\n"
     "\n"
     "step('checks/s11_acceptance_compare_142_v3.sh', 3, 'DIFFERENT')  # expected")

assert '\r' not in text
compile(text, DST, 'exec')
with open(H / DST, 'x', encoding='utf-8', newline='\n') as f:
    f.write(text)
d = difflib.unified_diff(before.splitlines(), text.splitlines(), SRC, DST, lineterm='', n=0)
with open(H / 'records/s18_rehearse_chain_v2_v3.diff', 'x', encoding='utf-8', newline='\n') as f:
    f.write('\n'.join(d) + '\n')
print('GENERATED %s %s' % (hashlib.sha256(text.encode('utf-8')).hexdigest(), DST))
