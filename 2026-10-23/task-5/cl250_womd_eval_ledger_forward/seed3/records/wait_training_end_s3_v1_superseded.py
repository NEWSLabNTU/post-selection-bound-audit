"""CL250 supplement 04 section 0: unattended local wait for the end of the seed-20261008 training.

Polls 241 with ssh/p01_poll_training_end.sh through the CL250 ssh_log wrapper: every 15 min while the latest
checkpoint is below epoch=095, every 5 min from epoch=095. Each reading and the local clock go to
records/WAIT_LOG_seed3.jsonl. After 3 consecutive failed connections it tries `rasdial NEWSLAB442` (at most once per
hour). Exit codes: 0 normal end (PID 588710 gone, terminal completed_finished, epoch=100 ckpt listed,
checkpoint_complete == 100 with last epoch 100, console counts all 0); 10 PID gone but any item not met; 11 the 24 h
limit reached. The full B0 (checkpoint SHA against lineage) runs on 241 inside run_b_cl250_s3.py after deployment.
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
    p = subprocess.run([sys.executable, str(SSH_LOG), '10.4.42.241', '--script', str(POLL), '--timeout', '120'],
                       capture_output=True, timeout=300, env=ENV)
    out = p.stdout.decode('utf-8', 'replace').replace('\r', '')
    m = re.search(r'\[ssh_log\] #(\d+) host=\S+ rc=(\S+)', out)
    rec = {'ssh_log_n': int(m.group(1)) if m else None, 'rc': m.group(2) if m else None}
    if '=== end' not in out or not m or m.group(2) != '0':
        rec['ok'] = False
        rec['tail'] = (out + p.stderr.decode('utf-8', 'replace'))[-300:]
        return rec
    get = lambda k: ((re.search(r'^%s ?(.*)$' % k, out, re.M) or [None, None])[1] or '').strip()
    num = lambda k: int(get(k)) if re.fullmatch(r'-?\d+', get(k)) else None
    rec.update(ok=True, remote_time=get('REMOTE_TIME'), pid_alive=get('PID_ALIVE') == '1',
               terminal_exists=get('TERMINAL_EXISTS') == '1', terminal_json=get('TERMINAL_JSON') or None,
               latest_ckpt=get('LATEST_CKPT'), epoch100_ckpt=get('EPOCH100_CKPT'),
               checkpoint_complete=num('CKPT_COMPLETE'), last_ckpt_epoch=num('LAST_CKPT_EPOCH'),
               console=dict(oom=num('CONSOLE_OOM'), traceback=num('CONSOLE_TRACEBACK'),
                            nan=num('CONSOLE_NAN'), killed=num('CONSOLE_KILLED')),
               gpus=[line for line in out.splitlines() if line.startswith(('0, ', '1, '))])
    try:
        rec['terminal_state'] = json.loads(rec['terminal_json']).get('state') if rec['terminal_json'] else None
    except ValueError:
        rec['terminal_state'] = 'UNPARSEABLE'
    return rec


def normal_end(r):
    return (not r['pid_alive'] and r['terminal_exists'] and r.get('terminal_state') == 'completed_finished'
            and r['epoch100_ckpt'] != '' and r['checkpoint_complete'] == 100 and r['last_ckpt_epoch'] == 100
            and all(v == 0 for v in r['console'].values()))


def main():
    t0 = time.time()
    log({'event': 'wait_start', 'limit_h': 24, 'pid': os.getpid()})
    fails, last_rasdial = 0, 0.0
    while True:
        try:
            r = poll()
        except subprocess.TimeoutExpired:
            r = {'ok': False, 'tail': 'local timeout'}
        r['event'] = 'poll'
        log(r)
        interval = 900
        if r.get('ok'):
            fails = 0
            ep = re.match(r'epoch=(\d{3})-', r.get('latest_ckpt') or '')
            if ep and int(ep.group(1)) >= 95:
                interval = 300
            if not r['pid_alive']:
                normal = normal_end(r)
                if not normal:
                    # terminal.json may land a moment after the entry PID exits: re-read once
                    time.sleep(120)
                    r2 = poll()
                    r2['event'] = 'poll_confirm'
                    log(r2)
                    if r2.get('ok'):
                        r = r2
                        normal = normal_end(r)
                log({'event': 'end_a_normal' if normal else 'end_b_abnormal', 'reading': r})
                sys.exit(0 if normal else 10)
        else:
            fails += 1
            if fails >= 3 and time.time() - last_rasdial >= 3600:
                last_rasdial = time.time()
                q = subprocess.run(['rasdial', 'NEWSLAB442'], capture_output=True)
                log({'event': 'rasdial', 'rc': q.returncode, 'out': q.stdout.decode('gbk', 'replace')[-200:]})
        if time.time() - t0 + interval > LIMIT_S:
            log({'event': 'end_c_24h'})
            sys.exit(11)
        time.sleep(interval)


if __name__ == '__main__':
    main()
