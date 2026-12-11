"""CL250 supplement 04 section 0: unattended local wait for the end of the seed-20261008 training (v2).

Polls 241 with ssh/p01_poll_training_end.sh through the CL250 ssh_log wrapper: every 15 min while the latest
checkpoint is below epoch=095, every 5 min from epoch=095 (kept after a failed poll). Each reading and the local
clock go to records/WAIT_LOG_seed3.jsonl. After 3 consecutive failed connections it tries `rasdial NEWSLAB442` (at
most once per hour). Leaves nothing on 241.

"Entry gone" means /proc/588710 is no longer this run's train_entry.py (241 reuses PIDs quickly; the bare ps -p
reading is logged as pid_exists). terminal.json is written by the job wrapper (job_formal_local.py, launch.json
job_pid) after the entry exits, so an entry-gone reading without terminal.json while the wrapper is still running is
not yet a verdict: polling continues every 2 min.

Exit codes:
  0  normal end: entry gone; terminal completed_finished; exactly one epoch=100-*.ckpt listed and it is the lineage's
     last checkpoint; checkpoint_complete == 100 with last epoch 100; console out of memory/Traceback/nan/killed all 0.
     (The checkpoint SHA against lineage is checked by the read-only preflight p03 and again by run_b B0.)
 10  abnormal end, confirmed by a second successful reading 120 s later: entry gone and the state is settled
     (terminal.json present, or the wrapper gone) but an item above fails.
 11  the 24 h limit reached.
"""
import datetime, json, os, pathlib, re, subprocess, sys, time

HERE = pathlib.Path(__file__).resolve().parent
SSH_LOG = HERE.parent / 'phase_b' / 'ssh_log.py'
POLL = HERE / 'ssh' / 'p01_poll_training_end.sh'
LOG = HERE / 'records' / 'WAIT_LOG_seed3.jsonl'
LIMIT_S = 24 * 3600
ENV = dict(os.environ, PYTHONIOENCODING='utf-8')


def now():
    return datetime.datetime.now().astimezone().isoformat(timespec='seconds')


def log(rec):
    rec = dict(local_time=now(), **rec)
    with open(LOG, 'a', encoding='utf-8') as f:
        f.write(json.dumps(rec, ensure_ascii=False) + '\n')
    print(json.dumps(rec, ensure_ascii=False), flush=True)


def poll():
    try:
        p = subprocess.run([sys.executable, str(SSH_LOG), '10.4.42.241', '--script', str(POLL), '--timeout', '120'],
                           capture_output=True, timeout=300, env=ENV, stdin=subprocess.DEVNULL)
    except Exception as exc:  # a poll that cannot run is a failed connection, never a verdict
        return {'ok': False, 'tail': 'local %s: %s' % (type(exc).__name__, exc)}
    out = p.stdout.decode('utf-8', 'replace').replace('\r', '')
    m = re.search(r'\[ssh_log\] #(\d+) host=\S+ rc=(\S+)', out)
    j = re.search(r'^CL250_S3_POLL (.*)$', out, re.M)
    rec = {'ssh_log_n': int(m.group(1)) if m else None, 'rc': m.group(2) if m else None}
    if not j or not m or m.group(2) != '0' or '=== end' not in out:
        rec.update(ok=False, tail=(out + p.stderr.decode('utf-8', 'replace'))[-300:])
        return rec
    try:
        rec.update(ok=True, **json.loads(j.group(1)))
    except ValueError as exc:
        rec.update(ok=False, tail='unparseable poll line: %s' % exc)
        return rec
    rec['gpus'] = [line for line in out.splitlines() if re.match(r'^\d+, GPU-', line)]
    return rec


def normal_end(r):
    return (not r['entry_alive'] and r['terminal_exists'] and r.get('terminal_state') == 'completed_finished'
            and len(r['epoch100_ckpts']) == 1 and r['checkpoint_complete'] == 100 and r['last_ckpt_epoch'] == 100
            and pathlib.PurePosixPath(r['last_ckpt_path']).name == r['epoch100_ckpts'][0]
            and pathlib.PurePosixPath(r['last_ckpt_path']).parent.name == 'checkpoints'
            and all(v == 0 for v in r['console'].values()))


def settled(r):
    """Entry gone and the run's outcome is fixed: terminal.json written, or the wrapper is gone too."""
    return not r['entry_alive'] and (r['terminal_exists'] or not r['job_alive'])


def epoch_of(r):
    m = re.match(r'epoch=(\d{3})-', r.get('latest_ckpt') or '')
    return int(m.group(1)) if m else None


def main():
    # the 24 h limit counts from the first wait start (v1, 2026-11-20 00:43:59 +08:00) when CL250_WAIT_T0 is given
    t0 = float(os.environ.get('CL250_WAIT_T0', time.time()))
    log({'event': 'wait_start', 'version': 2, 'limit_h': 24, 'pid': os.getpid(),
         't0': datetime.datetime.fromtimestamp(t0).astimezone().isoformat(timespec='seconds')})
    fails, last_rasdial, last_epoch = 0, -1e9, None
    while True:
        r = poll()
        r['event'] = 'poll'
        log(r)
        interval = 900
        if r.get('ok'):
            fails = 0
            last_epoch = epoch_of(r) if epoch_of(r) is not None else last_epoch
            if not r['entry_alive']:
                if normal_end(r):
                    log({'event': 'end_a_normal', 'reading': r})
                    sys.exit(0)
                if settled(r):
                    time.sleep(120)
                    r2 = poll()
                    r2['event'] = 'poll_confirm'
                    log(r2)
                    if r2.get('ok') and normal_end(r2):
                        log({'event': 'end_a_normal', 'reading': r2})
                        sys.exit(0)
                    if r2.get('ok') and settled(r2):
                        log({'event': 'end_b_abnormal', 'reading': r2})
                        sys.exit(10)
                    log({'event': 'note', 'text': 'confirm reading did not settle the outcome; polling continues'})
                else:
                    log({'event': 'note', 'text': 'entry gone, terminal.json not yet written, job wrapper still running'})
                interval = 120
        else:
            fails += 1
            if fails >= 3 and time.time() - last_rasdial >= 3600:
                last_rasdial = time.time()
                try:
                    q = subprocess.run(['rasdial', 'NEWSLAB442'], capture_output=True, timeout=120, stdin=subprocess.DEVNULL)
                    log({'event': 'rasdial', 'rc': q.returncode, 'out': q.stdout.decode('gbk', 'replace')[-200:]})
                except Exception as exc:
                    log({'event': 'rasdial', 'error': '%s: %s' % (type(exc).__name__, exc)})
        if last_epoch is not None and last_epoch >= 95:
            interval = min(interval, 300)
        if time.time() - t0 + interval > LIMIT_S:
            log({'event': 'end_c_24h'})
            sys.exit(11)
        time.sleep(interval)


if __name__ == '__main__':
    main()
