# CL221 poll segment: wait / poll 243 read-only for seed-1 training end.
# Usage: python poll_243.py <segment_max_minutes>
# Exit codes: 0 finished-detected (normal-looking terminal.json + epoch 100 last line) -> caller verifies;
#             10 segment ended, not finished; 20 abnormal/unclear (stop); 30 VPN failure (stop); 40 deadline 12:00 passed.
import datetime as dt, json, os, re, subprocess, sys, time

HERE = os.path.dirname(os.path.abspath(__file__))
TZ = dt.timezone(dt.timedelta(hours=8))
START_POLL = dt.datetime(2026, 11, 16, 1, 30, tzinfo=TZ)
DEADLINE = dt.datetime(2026, 11, 16, 12, 0, tzinfo=TZ)
INTERVAL_S = 600
HOST243 = 'thsxw@10.4.42.243'
SSH = [r'C:\Windows\System32\OpenSSH\ssh.exe', '-i', r'C:\Users\12254\.ssh\id_ed25519', '-o', 'BatchMode=yes',
       '-o', 'StrictHostKeyChecking=yes', '-o', r'UserKnownHostsFile=C:\Users\12254\.ssh\known_hosts',
       '-o', 'ConnectTimeout=20']
TERM = '/mnt/disk1/thsxw/unitraj_av2_v1/code/task_CL107_formal_v3/job/terminal.json'
LIN = '/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL107_formal_v3/formal-s20261006-v3/RUN_LINEAGE.jsonl'
REMOTE = ("ionice -c2 -n7 nice -n 19 sh -c '"
          "if stat " + TERM + " >/dev/null 2>&1; then echo TERM_EXISTS; stat -c \"%s %Y\" " + TERM + "; cat " + TERM + "; echo; else echo TERM_ABSENT; fi; "
          "echo LIN_TAIL; tail -n 1 " + LIN + "'")


def now():
    return dt.datetime.now(TZ)


def log(name, rec):
    rec = dict(time=now().isoformat(timespec='seconds'), **rec)
    with open(os.path.join(HERE, name), 'a', encoding='utf-8') as f:
        f.write(json.dumps(rec, ensure_ascii=False) + '\n')


def ssh_true(host):
    try:
        return subprocess.run(SSH + [host, 'true'], stdin=subprocess.DEVNULL, capture_output=True, timeout=60).returncode
    except subprocess.TimeoutExpired:
        return 'timeout'


def rasdial(args):
    try:
        cp = subprocess.run(['rasdial'] + args, stdin=subprocess.DEVNULL, capture_output=True, timeout=180)
        out = (cp.stdout + cp.stderr).decode('gbk', 'replace')
        return cp.returncode, out
    except subprocess.TimeoutExpired:
        return 'timeout', ''


AUTH_PAT = re.compile(r'691|703|用户名|密码|验证|password|user ?name|authenticat|credential', re.I)


def ensure_vpn(host):
    """Return True if host reachable (possibly after reconnect), False => stop."""
    rc = ssh_true(host)
    if rc == 0:
        return True
    log('VPN_LOG.jsonl', dict(event='detect_fail', n=1, host=host, rc=rc))
    time.sleep(60)
    rc = ssh_true(host)
    if rc == 0:
        log('VPN_LOG.jsonl', dict(event='detect_ok_on_second', host=host))
        return True
    log('VPN_LOG.jsonl', dict(event='detect_fail', n=2, host=host, rc=rc, verdict='disconnected'))
    t0 = time.time()
    for attempt in range(1, 4):
        r0, o0 = rasdial([])
        r1, o1 = rasdial(['NEWSLAB442', '/disconnect'])
        r2, o2 = rasdial(['NEWSLAB442'])
        log('VPN_LOG.jsonl', dict(event='reconnect', attempt=attempt, status_rc=r0, status_out=o0.strip()[-300:],
                                  disc_rc=r1, conn_rc=r2, conn_out=o2.strip()[-400:]))
        if r2 != 0 and AUTH_PAT.search(o2 or ''):
            log('VPN_LOG.jsonl', dict(event='auth_or_prompt_stop', attempt=attempt))
            return False
        rc = ssh_true(host)
        if rc == 0:
            log('VPN_LOG.jsonl', dict(event='reconnected_ok', attempt=attempt, host=host))
            return True
        log('VPN_LOG.jsonl', dict(event='post_reconnect_detect_fail', attempt=attempt, rc=rc))
        if time.time() - t0 > 3600:
            break
        if attempt < 3:
            time.sleep(120)
    log('VPN_LOG.jsonl', dict(event='give_up', minutes=round((time.time() - t0) / 60, 1)))
    return False


def check():
    try:
        cp = subprocess.run(SSH + [HOST243, REMOTE], stdin=subprocess.DEVNULL, capture_output=True, timeout=120)
        rc, out = cp.returncode, cp.stdout.decode('utf-8', 'replace')
    except subprocess.TimeoutExpired:
        rc, out = 'timeout', ''
    rec = dict(ssh_rc=rc)
    term = None
    if rc == 0:
        exists = 'TERM_EXISTS' in out
        rec['terminal_exists'] = exists
        head, _, tail = out.partition('LIN_TAIL')
        if exists:
            body = head.split('TERM_EXISTS', 1)[1].strip().split('\n', 1)
            rec['terminal_stat'] = body[0]
            try:
                term = json.loads(body[1])
                rec['terminal_state'] = term.get('state'); rec['terminal_terminal_state'] = term.get('terminal_state')
                rec['terminal_completed_epochs'] = term.get('completed_epochs')
            except Exception as e:
                rec['terminal_parse_error'] = repr(e)[:200]
        try:
            last = json.loads(tail.strip())
            rec['lineage_last_epoch'] = last.get('epoch'); rec['lineage_last_kind'] = last.get('kind')
        except Exception as e:
            rec['lineage_parse_error'] = repr(e)[:200]
    return rc, rec, term


def main():
    seg_end = time.time() + float(sys.argv[1]) * 60
    while True:
        t = now()
        if t >= DEADLINE:
            log('POLL_LOG.jsonl', dict(event='deadline_passed')); return 40
        if t < START_POLL:
            wait = min((START_POLL - t).total_seconds(), seg_end - time.time())
            if wait <= 0:
                return 10
            time.sleep(wait)
            continue
        if time.time() > seg_end:
            return 10
        if not ensure_vpn(HOST243):
            return 30
        rc, rec, term = check()
        log('POLL_LOG.jsonl', rec)
        if rc != 0:
            # one failed read after detection passed; next loop re-runs detection
            time.sleep(60)
            continue
        if rec.get('terminal_exists'):
            if ('terminal_state' in rec and rec.get('terminal_terminal_state') == 'finished'
                    and rec.get('terminal_state') == 'completed_finished'
                    and rec.get('lineage_last_epoch') == 100 and rec.get('lineage_last_kind') == 'checkpoint_complete'):
                return 0
            return 20
        if rec.get('lineage_parse_error'):
            return 20
        time.sleep(INTERVAL_S)


if __name__ == '__main__':
    code = main()
    log('POLL_LOG.jsonl', dict(event='segment_exit', code=code))
    print('exit', code)
    sys.exit(code)
