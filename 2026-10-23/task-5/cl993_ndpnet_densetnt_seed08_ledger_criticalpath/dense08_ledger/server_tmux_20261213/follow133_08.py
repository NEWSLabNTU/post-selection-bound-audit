"""DenseTNT 08 ledger on 133: the read-only follow-up that the PC did over SSH (SUPPLEMENT_CL1017_02 section 3: about one
reading every 60 min until the exit record and the readback), moved into tmux on 133 (owner request 2026-12-13).

Usage: python3 -B follow133_08.py <config.json>      (stdlib only)
It runs the digest-checked read08_root.sh and readback08_root.sh unchanged, saves every raw output in out_dir and logs one
line per event. It starts nothing else, launches no ledger, sends no signal, writes nothing outside out_dir and its log,
reads no label. It does not touch the chain program; it only looks at its log for an EXIT line.
Wait for runtime_dir/launch.json (written by launch08_05.sh); then, every check_s: exit_code.txt and the supervisor's
/proc identity (pid + start_ticks + boot); a reading at launch + first_read_after_s and every read_every_s; one readback of
the first window at launch + first_readback_after_s (as done for 07) and one at the end.
Exit codes ('EXIT <n> <NAME>' in the log): 0 DONE (ledger exit 0, all windows and rows, readback PASS);
2 SCRIPT_DIGEST; 4 SUPERVISOR_GONE (no exit_code.txt); 5 CHAIN_ENDED_NO_LAUNCH; 6 CAP (no launch by cap_launch; after the
launch the program ends with the supervisor, so no cap is set there); 8 LEDGER_FAILED (exit code not 0: log tail, committed
windows; nothing is rerun); 9 READBACK_FAIL; 10 INCOMPLETE (exit 0 but windows or rows differ); 1 ERROR.
"""
import datetime
import hashlib
import json
import os
import subprocess
import sys
import time
import traceback
from pathlib import Path

LOG = None


def now():
    return datetime.datetime.now().astimezone()


def put(*parts):
    LOG.write(now().isoformat() + ' ' + ' '.join(str(p) for p in parts) + '\n')


def done(code, name, *extra):
    put('EXIT', code, name, *extra)
    LOG.close()
    sys.exit(code)


def sha(b):
    return hashlib.sha256(b).hexdigest()


def last_json(text):
    for line in reversed(text.splitlines()):
        if line.startswith('{'):
            try:
                return json.loads(line)
            except ValueError:
                return None
    return None


def run_saved(cfg, key, args, name):
    """Run a bound script; save stdout and stderr as out_dir/name; return (rc, parsed last JSON line or None)."""
    path = cfg[key]['path']
    assert sha(Path(path).read_bytes()) == cfg[key]['sha256'], ('bound script differs', key, path)
    try:
        r = subprocess.run(['bash', path, *args], stdin=subprocess.DEVNULL, capture_output=True, timeout=cfg['script_timeout_s'])
        rc, out, err = r.returncode, r.stdout, r.stderr
    except subprocess.TimeoutExpired as e:
        rc, out, err = 'timeout', e.stdout or b'', e.stderr or b''
    with open(Path(cfg['out_dir']) / name, 'xb') as f:
        f.write(out + b'\n--- stderr\n' + err + ('\n--- rc %s\n' % rc).encode())
    return rc, last_json(out.decode('utf-8', 'replace'))


def alive(L):
    """The supervisor started by launch08_05.sh, by pid + start_ticks + boot."""
    try:
        s = Path('/proc/%d/stat' % L['pid']).read_text()
    except (FileNotFoundError, ProcessLookupError):
        return False
    rest = s[s.rindex(')') + 2:].split()
    return rest[0] != 'Z' and rest[19] == str(L['start_ticks']) \
        and Path('/proc/sys/kernel/random/boot_id').read_text().strip() == L['boot']


class Reader:
    def __init__(self, cfg):
        self.cfg, self.n, self.prev = cfg, 0, None

    def read(self, args, kind):
        self.n += 1
        name = 'read_%03d.txt' % self.n
        rc, j = run_saved(self.cfg, 'read', args, name)
        led = ((j or {}).get('ledgers') or {}).get(str(self.cfg['seed'])) or {}
        snap, b = led.get('snapshot'), led.get('boundary')
        if rc != 0 or not (snap or b):
            put('READ_FAILED', kind, name, 'rc', rc)
            return None
        doc = dict(kind=kind, file=name, windows=(b or snap)['windows'], rows=(b or snap)['rows'],
                   at=b['seen'] if b else snap['time'], boundary=bool(b), of_windows=self.cfg['windows'], of_rows=self.cfg['rows'],
                   sqlite_bytes=led.get('sqlite_bytes'), available_bytes=(j or {}).get('available_bytes'))
        if b:
            t = datetime.datetime.fromisoformat(b['seen'])
            if self.prev and t > self.prev[0]:
                r = (b['rows'] - self.prev[1]) / (t - self.prev[0]).total_seconds()
                doc['rows_per_s'] = round(r, 3)
                if r > 0:
                    doc['est_end'] = (t + datetime.timedelta(seconds=(self.cfg['rows'] - b['rows']) / r)).isoformat(timespec='minutes')
            self.prev = (t, b['rows'])
        put('READING', json.dumps(doc))
        return doc


def readback(cfg, name, kind):
    rc, j = run_saved(cfg, 'readback', [str(cfg['seed'])], name)
    result = (j or {}).get('result')
    put('READBACK', json.dumps(dict(kind=kind, file=name, rc=rc, result=result, rows_found=(j or {}).get('rows_found'),
                                    metadata=(j or {}).get('metadata')))[:3000])
    return rc == 0 and result == 'PASS'


def main():
    global LOG
    cfg_path = Path(sys.argv[1]).resolve()
    cfg = json.loads(cfg_path.read_text())
    Path(cfg['out_dir']).mkdir()  # a new folder per run; never overwritten
    LOG = open(cfg['log'], 'x', buffering=1)
    cap = datetime.datetime.fromisoformat(cfg['cap_launch'])
    put('START', 'pid', os.getpid(), 'host', os.uname().nodename, 'config_sha256', sha(cfg_path.read_bytes()),
        'script_sha256', sha(Path(__file__).read_bytes()), 'cap_launch', cap.isoformat(), 'read_every_s', cfg['read_every_s'])
    bad = [(k, cfg[k]['path']) for k in ('read', 'readback') if sha(Path(cfg[k]['path']).read_bytes()) != cfg[k]['sha256']]
    if bad:
        done(2, 'SCRIPT_DIGEST', json.dumps(bad))
    run = Path(cfg['runtime_dir'])

    last_wait = None
    while True:
        try:
            L = json.loads((run / 'launch.json').read_text())
            break
        except (FileNotFoundError, ValueError):
            pass
        ended = [x for x in Path(cfg['chain_log']).read_text(errors='replace').splitlines() if ' EXIT ' in x]
        if ended and not (run / 'launch.json').exists():
            done(5, 'CHAIN_ENDED_NO_LAUNCH', ended[-1])
        if now() >= cap:
            done(6, 'CAP')
        if last_wait is None or (now() - last_wait).total_seconds() >= cfg['wait_log_s']:
            put('WAIT', 'no launch.json yet'); last_wait = now()
        time.sleep(cfg['check_s'])

    t0 = datetime.datetime.fromisoformat(L['time'])
    put('LAUNCH_SEEN', json.dumps(dict(pid=L['pid'], time=L['time'], checkpoint_sha256=L.get('checkpoint_sha256'))))
    reader = Reader(cfg)
    next_read = t0 + datetime.timedelta(seconds=cfg['first_read_after_s'])
    early = t0 + datetime.timedelta(seconds=cfg['first_readback_after_s'])
    gone = 0
    while True:
        live = alive(L)  # before exit_code.txt, so that a normal end is never taken for a lost supervisor
        code_file = run / 'exit_code.txt'
        if code_file.exists() and code_file.read_text().strip():
            break
        gone = 0 if live else gone + 1
        if gone >= 3:
            reader.read(cfg['final_read_args'], 'supervisor_gone')
            put('RUN_LOG_TAIL', json.dumps((run / 'run.log').read_bytes()[-4000:].decode('utf-8', 'replace')))
            done(4, 'SUPERVISOR_GONE', 'no exit_code.txt; nothing rerun')
        if early is not None and now() >= early:
            early = None
            readback(cfg, 'readback_first.txt', 'after launch')
        if now() >= next_read:
            next_read = now() + datetime.timedelta(seconds=cfg['read_every_s'])
            reader.read(cfg['read_args'], 'hourly')
        time.sleep(cfg['check_s'])

    code = (run / 'exit_code.txt').read_text().strip()
    fin = run / 'finished_at.txt'
    put('LEDGER_EXIT', code, 'finished_at', fin.read_text().strip() if fin.exists() else None)
    doc = reader.read(cfg['final_read_args'], 'final')
    if code != '0':
        put('RUN_LOG_TAIL', json.dumps((run / 'run.log').read_bytes()[-4000:].decode('utf-8', 'replace')))
        done(8, 'LEDGER_FAILED', 'exit code', code, 'windows', doc and doc['windows'], 'nothing rerun')
    ok = readback(cfg, 'readback_final.txt', 'final')
    if doc is None or doc['windows'] != cfg['windows'] or doc['rows'] != cfg['rows']:
        done(10, 'INCOMPLETE', json.dumps(doc))
    if not ok:
        done(9, 'READBACK_FAIL')
    done(0, 'DONE')


if __name__ == '__main__':
    try:
        main()
    except SystemExit:
        raise
    except BaseException:
        if LOG is None:
            raise
        put('TRACEBACK', traceback.format_exc().replace('\n', ' | '))
        done(1, 'ERROR')
