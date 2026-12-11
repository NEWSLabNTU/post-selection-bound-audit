"""CL268 stage-2 trigger (PROMPT_CL268_STAGE2_TRIGGER.md f3c1b294...), section 0: unattended local wait.

Polls 241 with ssh/p01_cl268s2_poll.sh through the CL131 ssh_log wrapper. Every 15 min while the latest seed-3
checkpoint is below epoch=095, every 5 min from epoch=095. Each reading and the local clock go to
records/WAIT_LOG_CL268S2.jsonl. After 3 consecutive failed connections it tries `rasdial NEWSLAB442`, at most once
per hour. Leaves nothing on 241.

Start condition (both): (1) seed 20261008 ended normally: terminal completed_finished, checkpoint_complete == 100
with last epoch 100, one epoch=100 checkpoint listed, PID 588710 gone; (2) CL250 seed-3 DONE_ledger_20261008 exists.
Exit codes: 0 start; 10 seed 3 ended abnormally (PID gone, terminal written, an item failing; confirmed 120 s later);
12 CL250 STOP_phase_b_s3 present; 11 the 24 h limit.
"""
import datetime, json, os, pathlib, re, subprocess, sys, time

HERE = pathlib.Path(__file__).resolve().parent
SSH_LOG = pathlib.Path(r'D:\Codex\2026-10-23\task-5\cl131_post_seed2_tools\phase_b\ssh_log.py')
POLL = HERE / 'ssh' / 'p01_cl268s2_poll.sh'
LOG = HERE / 'records' / 'WAIT_LOG_CL268S2.jsonl'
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
    except Exception as exc:
        return {'ok': False, 'tail': 'local %s: %s' % (type(exc).__name__, exc)}
    out = p.stdout.decode('utf-8', 'replace').replace('\r', '')
    m = re.search(r'\[ssh_log\] #(\d+) host=\S+ rc=(\S+)', out)
    j = re.search(r'^CL268S2_POLL (.*)$', out, re.M)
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


def seed3_normal(r):
    return (not r['pid_exists'] and r['terminal_exists'] and r.get('terminal_state') == 'completed_finished'
            and len(r['epoch100_ckpts']) == 1 and r['checkpoint_complete'] == 100 and r['last_ckpt_epoch'] == 100)


def epoch_of(r):
    m = re.match(r'epoch=(\d{3})-', r.get('latest_ckpt') or '')
    return int(m.group(1)) if m else None


def main():
    t0 = time.time()
    log({'event': 'wait_start', 'limit_h': 24, 'pid': os.getpid()})
    fails, last_rasdial, last_epoch = 0, -1e9, None
    while True:
        r = poll()
        r['event'] = 'poll'
        log(r)
        interval = 900
        if r.get('ok'):
            fails = 0
            last_epoch = epoch_of(r) if epoch_of(r) is not None else last_epoch
            if r['cl250_stop_phase_b_s3']:
                log({'event': 'end_cl250_stop'})
                sys.exit(12)
            if not r['pid_exists']:
                if seed3_normal(r):
                    if r['cl250_done_ledger_20261008']:
                        log({'event': 'end_a_start'})
                        sys.exit(0)
                elif r['terminal_exists']:
                    time.sleep(120)
                    r2 = poll()
                    r2['event'] = 'poll_confirm'
                    log(r2)
                    if r2.get('ok') and not r2['pid_exists'] and r2['terminal_exists'] and not seed3_normal(r2):
                        log({'event': 'end_b_abnormal'})
                        sys.exit(10)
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
