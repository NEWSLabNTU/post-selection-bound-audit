"""CL308 resume-2 section 0: unattended local wait for the end of the seed-20261008 training (dispatch 0a09d25a).

Polls 241 with ssh/s20_poll_training.sh through run_ssh.py (ssh_log): every 15 min while the latest checkpoint is
below epoch=095, every 5 min from epoch=095.  Logs each reading with the local clock to
records/WAIT_TRAINING_END_w1r2.jsonl.  After 3 consecutive failed connections tries `rasdial NEWSLAB442` (at most once
per hour).  Ends with exit code 0 on (a) normal end, 10 on (b) PID gone but not a normal end, 11 on (c) 24 h elapsed.
"""
import datetime, json, pathlib, re, subprocess, sys, time

HERE = pathlib.Path(__file__).resolve().parent
LOG = HERE.parent / 'records' / 'WAIT_TRAINING_END_w1r2.jsonl'
LIMIT_S = 24 * 3600


def now():
    return datetime.datetime.now().astimezone().isoformat(timespec='seconds')


def log(rec):
    rec = dict(local_time=now(), **rec)
    with open(LOG, 'a', encoding='utf-8') as f:
        f.write(json.dumps(rec, ensure_ascii=False) + '\n')
    print(json.dumps(rec, ensure_ascii=False), flush=True)


def poll():
    p = subprocess.run([sys.executable, str(HERE / 'run_ssh.py'), str(HERE / 's20_poll_training.sh'), '--timeout', '120'],
                       capture_output=True, timeout=300)
    out = p.stdout.decode('utf-8', 'replace').replace(chr(13), '')
    m = re.search(r'\[ssh_log\] #(\d+) host=\S+ rc=(\S+)', out)
    rec = {'ssh_log_n': int(m.group(1)) if m else None, 'rc': m.group(2) if m else None}
    if '=== end' not in out or not m or m.group(2) != '0':
        rec['ok'] = False
        rec['tail'] = (out + p.stderr.decode('utf-8', 'replace'))[-300:]
        return rec
    get = lambda k: (re.search(r'^%s ?(.*)$' % k, out, re.M) or [None, None])[1]
    rec.update(ok=True, remote_time=get('REMOTE_TIME'), pid_alive=get('PID_ALIVE') == '1',
               terminal_exists=get('TERMINAL_EXISTS') == '1', terminal_json=get('TERMINAL_JSON'),
               latest_ckpt=get('LATEST_CKPT'), epoch100_ckpt=(get('EPOCH100_CKPT') or '').strip(),
               checkpoint_complete=int(get('CKPT_COMPLETE') or -1))
    try:
        rec['terminal_state'] = json.loads(rec['terminal_json']).get('state') if rec['terminal_json'] else None
    except ValueError:
        rec['terminal_state'] = 'UNPARSEABLE'
    return rec


def main():
    t0 = time.time()
    log({'event': 'wait_start', 'limit_h': 24})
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
                normal = (r['terminal_exists'] and r.get('terminal_state') == 'completed_finished'
                          and r['epoch100_ckpt'] != '' and r['checkpoint_complete'] == 100)
                if not normal:
                    # the job wrapper may write terminal.json a moment after the training PID exits: re-read once
                    time.sleep(120)
                    r2 = poll()
                    r2['event'] = 'poll_confirm'
                    log(r2)
                    if r2.get('ok'):
                        r = r2
                        normal = (not r['pid_alive'] and r['terminal_exists']
                                  and r.get('terminal_state') == 'completed_finished'
                                  and r['epoch100_ckpt'] != '' and r['checkpoint_complete'] == 100)
                log({'event': 'end_a_normal' if normal else 'end_b_abnormal', 'reading': r})
                sys.exit(0 if normal else 10)
        else:
            fails += 1
            if fails >= 3 and time.time() - last_rasdial >= 3600:
                last_rasdial = time.time()
                q = subprocess.run(['rasdial', 'NEWSLAB442'], capture_output=True)
                log({'event': 'rasdial', 'rc': q.returncode,
                     'out': q.stdout.decode('gbk', 'replace')[-200:]})
        if time.time() - t0 + interval > LIMIT_S:
            log({'event': 'end_c_24h'})
            sys.exit(11)
        time.sleep(interval)


if __name__ == '__main__':
    main()
