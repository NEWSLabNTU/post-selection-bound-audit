"""Rehearsal of follow133_08.py on 133 (CPU, read-only on real ledgers). Usage: python3 -B rehearse_follow_02.py
Runs in N/follow_tmux_20261213 (deployed there). Cases F1-F7 use stand-in scripts and a stand-in supervisor (a short bash
script that ends by itself); F0 runs copies of the two real scripts, re-pointed at the finished 07 ledger, read-only.
Everything is written under N/dryrun/follow_rehearsal_02 (new). No GPU, no signal. Prints one line per case and RESULT."""
import datetime, hashlib, json, os, subprocess, sys
from pathlib import Path

N = Path('/var/tmp/thsxw_dense08_root_20261211'); W = Path('/mnt/p5plus/thsxw/ndpnet_densetnt_evalprep_20261203')
HERE = Path(__file__).resolve().parent
R = N / 'dryrun/follow_rehearsal_02'
R.mkdir()
real = json.loads((HERE / 'follow133_real_r2.json').read_text())
env = dict(os.environ, CUDA_VISIBLE_DEVICES='')


def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


READ = '''#!/bin/bash
# stand-in for read08_root.sh: <runtime dir> <hourly|final> <windows at the end>
set -eu
c="$1/../read_count"; n=$(cat "$c" 2>/dev/null || echo 0); n=$((n+1)); echo $n > "$c"
t=$(date +%Y-%m-%dT%H:%M:%S.%6N%:z)
if [ "$2" = hourly ]; then b="{\\"seen\\": \\"$t\\", \\"windows\\": $n, \\"rows\\": $((n*100))}"; s="{\\"time\\": \\"$t\\", \\"windows\\": $n, \\"rows\\": $((n*100))}"; else b=null; s="{\\"time\\": \\"$t\\", \\"windows\\": $3, \\"rows\\": $(($3*100))}"; fi
echo "{\\"script\\": \\"standin\\", \\"ledgers\\": {\\"20261008\\": {\\"snapshot\\": $s, \\"boundary\\": $b}}}"
'''
(R / 'standin_read.sh').write_text(READ)
for res in ('PASS', 'FAIL'):
    (R / ('standin_readback_%s.sh' % res)).write_text('echo \'{"script": "standin", "result": "%s", "rows_found": 3, "metadata": {}}\'\n' % res)


def case(name, rc='0', launch=True, sleep=14, final='10', readback='PASS', chain='WAIT handoff absent', tamper=False):
    d = R / name; run = d / 'runtime'; run.mkdir(parents=True)
    (run / 'run.log').write_text('stand-in log line of %s\n' % name)
    (d / 'chain.log').write_text('2026-12-13T00:00:00+08:00 %s\n' % chain)
    if launch:
        body = 'sleep %d\n' % sleep
        if rc is not None:
            body += "printf '%%s\\n' %s > %s/exit_code.txt\ndate -Is > %s/finished_at.txt\n" % (rc, run, run)
        (run / 'supervise.sh').write_text(body)
        p = subprocess.Popen(['bash', str(run / 'supervise.sh')], stdin=subprocess.DEVNULL, stdout=subprocess.DEVNULL,
                             stderr=subprocess.DEVNULL, start_new_session=True)
        (run / 'launch.json').write_text(json.dumps(dict(
            time=datetime.datetime.now().astimezone().isoformat(), pid=p.pid, checkpoint_sha256=None,
            start_ticks=Path('/proc/%d/stat' % p.pid).read_text().split()[21],
            boot=Path('/proc/sys/kernel/random/boot_id').read_text().strip())))
    rb = R / ('standin_readback_%s.sh' % readback)
    cfg = dict(real, runtime_dir=str(run), chain_log=str(d / 'chain.log'), out_dir=str(d / 'out'), log=str(d / 'follow.log'),
               read=dict(path=str(R / 'standin_read.sh'), sha256='0' * 64 if tamper else sha(R / 'standin_read.sh')),
               readback=dict(path=str(rb), sha256=sha(rb)), read_args=[str(run), 'hourly', final], final_read_args=[str(run), 'final', final],
               windows=10, rows=1000, check_s=1, first_read_after_s=3, read_every_s=4, first_readback_after_s=2, wait_log_s=1)
    (d / 'cfg.json').write_text(json.dumps(cfg, indent=2))
    return d


def f0():
    d = R / 'F0_real07'; d.mkdir()
    made = {}
    for key, n in (('read', 'read08_root.sh'), ('readback', 'readback08_root.sh')):
        t = Path(real[key]['path']).read_text()
        t2 = t.replace("N = Path('/var/tmp/thsxw_dense08_root_20261211')", "N = Path('%s')" % W).replace('20261008', '20261007')
        assert t2 != t and "N = Path('%s')" % W in t2
        (d / n).write_text(t2); made[key] = dict(path=str(d / n), sha256=sha(d / n))
    (d / 'chain.log').write_text('WAIT\n')
    cfg = dict(real, seed=20261007, runtime_dir=str(W / 'runtime/full_densetnt_20261007'), chain_log=str(d / 'chain.log'),
               out_dir=str(d / 'out'), log=str(d / 'follow.log'), check_s=1, **made)
    (d / 'cfg.json').write_text(json.dumps(cfg, indent=2))
    return d


cases = [('F0_real07', f0(), 0, ['LAUNCH_SEEN', 'LEDGER_EXIT 0', '"windows": 5858, "rows": 3299254', '"result": "PASS"', 'EXIT 0 DONE'], ['READ_FAILED']),
         ('F1_normal', case('F1_normal'), 0, ['"kind": "hourly"', '"rows_per_s"', '"kind": "after launch"', '"kind": "final"', 'EXIT 0 DONE'], ['READ_FAILED']),
         ('F2_ledger_rc1', case('F2_ledger_rc1', rc='1', final='7'), 8, ['LEDGER_EXIT 1', 'RUN_LOG_TAIL', 'stand-in log line', 'windows 7', 'EXIT 8 LEDGER_FAILED'], ['readback_final']),
         ('F3_chain_ended', case('F3_chain_ended', launch=False, chain='EXIT 6 CAP'), 5, ['EXIT 5 CHAIN_ENDED_NO_LAUNCH'], ['LAUNCH_SEEN']),
         ('F4_supervisor_gone', case('F4_supervisor_gone', rc=None), 4, ['RUN_LOG_TAIL', 'EXIT 4 SUPERVISOR_GONE'], ['LEDGER_EXIT', 'readback_final']),
         ('F5_digest', case('F5_digest', tamper=True, sleep=1), 2, ['EXIT 2 SCRIPT_DIGEST'], ['READING', 'LAUNCH_SEEN']),
         ('F6_readback_fail', case('F6_readback_fail', readback='FAIL'), 9, ['EXIT 9 READBACK_FAIL'], [' EXIT 0 DONE']),
         ('F7_incomplete', case('F7_incomplete', final='9'), 10, ['EXIT 10 INCOMPLETE'], [' EXIT 0 DONE'])]
before = {p: (p.stat().st_size, p.stat().st_mtime_ns) for p in sorted((W / 'ledger_densetnt_20261007').iterdir()) if p.is_file()}
ps = [(c, subprocess.Popen([sys.executable, '-B', str(HERE / 'follow133_08.py'), str(c[1] / 'cfg.json')], env=env)) for c in cases]
ok = []
for (name, d, want, must, mustnot), p in ps:
    rc = p.wait(timeout=600)
    log = (d / 'follow.log').read_text()
    good = rc == want and all(m in log for m in must) and not any(m in log for m in mustnot)
    ok.append(good)
    print('PASS' if good else 'FAIL', name, 'exit', rc, 'expected', want, '|', log.strip().splitlines()[-1][:160], flush=True)
    if not good:
        print(log[-3000:])
after = {p: (p.stat().st_size, p.stat().st_mtime_ns) for p in sorted((W / 'ledger_densetnt_20261007').iterdir()) if p.is_file()}
ok.append(before == after and len(before) > 0)
print('PASS' if ok[-1] else 'FAIL', 'X1 07 ledger folder unchanged (names, sizes, mtimes)', len(before), 'files')
absent = [p for p in (N / 'launch08.lock', N / 'runtime/full_densetnt_20261008', N / 'ledger_densetnt_20261008', N / 'RATE_1H.json', Path(real['out_dir'])) if p.exists()]
ok.append(not absent)
print('PASS' if ok[-1] else 'FAIL', 'X2 real 08 paths still absent', [str(p) for p in absent])
print('F0 log:'); print((R / 'F0_real07/follow.log').read_text()[:2500])
print('F1 log:'); print('\n'.join(x[:330] for x in (R / 'F1_normal/follow.log').read_text().splitlines()))
print('RESULT', 'PASS' if all(ok) else 'FAIL')
sys.exit(0 if all(ok) else 1)
