"""DenseTNT 08 chain on 133 (CL1017-16 items 2-3). Runs in tmux; stdlib only (python3 >= 3.8).

Usage: python3 -B chain133_08.py <config.json>
Every interval_s until cap: look for handoff.json in handoff_dir (lab NAS). When present, read the weight and receipt
there, recompute their SHA-256 and length on 133 and require them equal to handoff.json; check the receipt again
(exit_code, epoch, adam_max_step, run fields; the seed-08 order digest must also equal the one in the entry copy on
133); place both files in checkpoint_dir (temporary name, sync, hard link, read back; an existing file must be
byte-identical). Then, while free memory of the bound GPU is below threshold_free_mib, keep waiting.
Launch once: create lock_dir with mkdir (atomic, only once; if it exists, do not launch), record whether a process of
this account named mtr_ runs, then run the digest-checked launch script (launch08_05.sh: entry digests, weight and
receipt, free memory, disk, output and runtime absent; detached ledger). Then read first progress with the read script.
If an MTR process was there at launch (launch.json corun.own_or_unknown not empty, or pgrep found one), wait until the
first boundary + rate_wait_s, read again, list the processes on the card (poll script) and write RATE_1H.json with the
write script (five fields, never overwritten). The cap bounds only the wait before the launch.
Exit codes ('EXIT <n> <NAME>' in the log): 0 DONE; 2 SCRIPT_DIGEST (a bound script differs; nothing done);
3 HANDOFF_BAD (bad_retries consecutive bad polls; no lock, no launch); 6 CAP; 7 LOCK_EXISTS (no launch);
8 LAUNCH_FAILED (lock removed only if the runtime folder was not created); 9 NO_FIRST_PROGRESS (ledger runs on);
10 RATE_READ_FAILED (ledger runs on); 11 RATE_WRITE_FAILED (ledger runs on); 1 ERROR.
It sends no signal and touches no process; reads of the card are nvidia-smi queries.
"""
import base64
import datetime
import hashlib
import json
import os
import re
import subprocess
import sys
import time
import traceback
from pathlib import Path

CFG_PATH, CFG, LOG = None, {}, None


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


def check_receipt(receipt_bytes, weight_len, weight_sha, exp):
    r = json.loads(receipt_bytes)
    wanted = [('exit_code', r.get('exit_code'), exp['exit_code']),
              ('epoch', r.get('epoch'), exp['epoch']),
              ('adam_max_step', r.get('adam_max_step'), exp['adam_max_step']),
              ('run', r.get('run'), exp['run']),
              ('checkpoint_sha256 equals weight digest', r.get('checkpoint_sha256'), weight_sha),
              ('bytes equals weight length', r.get('bytes'), weight_len)]
    return [dict(name=n, observed=o, expected=e, ok=o == e) for n, o, e in wanted]


def entry_order_digest(entry_path, seed):
    m = re.search(r"%d:'([0-9a-f]{64})'" % seed, Path(entry_path).read_text(encoding='utf-8'))
    return m.group(1) if m else None


def handoff_state(cfg):
    """('absent', None) | ('bad', reasons) | ('ok', dict(weight=bytes, receipt=bytes, manifest=dict, checks=list))."""
    d = Path(cfg['handoff_dir'])
    m = d / 'handoff.json'
    if not m.exists():
        return 'absent', None
    man = json.loads(m.read_bytes())
    wb = (d / man['weight_name']).read_bytes()
    rb = (d / man['receipt_name']).read_bytes()
    reasons = []
    if man['weight_name'] != cfg['weight_name'] or man['receipt_name'] != cfg['receipt_name']:
        reasons.append('file names %s %s' % (man['weight_name'], man['receipt_name']))
    if len(wb) != man['weight_bytes'] or sha(wb) != man['weight_sha256']:
        reasons.append('weight on 133 %d %s != handoff.json %d %s' % (len(wb), sha(wb), man['weight_bytes'], man['weight_sha256']))
    if len(rb) != man['receipt_bytes'] or sha(rb) != man['receipt_sha256']:
        reasons.append('receipt on 133 %d %s != handoff.json' % (len(rb), sha(rb)))
    try:
        checks = check_receipt(rb, len(wb), sha(wb), cfg['expected'])
    except ValueError as e:
        checks = [dict(name='receipt JSON', observed=repr(e), expected='JSON', ok=False)]
    reasons += ['%s observed %s expected %s' % (c['name'], json.dumps(c['observed']), json.dumps(c['expected']))
                for c in checks if not c['ok']]
    entry = entry_order_digest(cfg['entry_path'], cfg['expected']['run']['seed'])
    if entry != cfg['expected']['run']['order_sha256']:
        reasons.append('order digest in %s is %s' % (cfg['entry_path'], entry))
    if reasons:
        return 'bad', reasons
    return 'ok', dict(weight=wb, receipt=rb, manifest=man, checks=checks)


def place(cfg, name, data):
    d = Path(cfg['checkpoint_dir'])
    d.mkdir(parents=True, exist_ok=True)
    p = d / name
    if p.exists():
        assert p.read_bytes() == data, ('existing file differs', str(p))
        return 'present, identical'
    tmp = d / ('.%s.tmp.%d' % (name, os.getpid()))
    with open(tmp, 'xb') as f:
        f.write(data); f.flush(); os.fsync(f.fileno())
    try:
        os.link(tmp, p)
    finally:
        os.unlink(tmp)
    assert sha(p.read_bytes()) == sha(data), ('read-back differs', str(p))
    return 'written'


def free_mib(cfg):
    if cfg.get('free_mib_override') is not None:
        return int(cfg['free_mib_override'])
    out = subprocess.run(['nvidia-smi', '--id=' + cfg['gpu_uuid'], '--query-gpu=memory.free', '--format=csv,noheader,nounits'],
                         capture_output=True, text=True, check=True, timeout=60).stdout.strip()
    return int(out)


def own_mtr_procs():
    r = subprocess.run(['pgrep', '-u', str(os.getuid()), '-af', 'mtr_'], capture_output=True, text=True, timeout=60)
    return [x for x in r.stdout.splitlines() if x.strip() and not x.startswith('%d ' % os.getpid())]


def run_bound(cfg, key, *args, timeout=1200):
    path, digest = cfg[key]['path'], cfg[key]['sha256']
    raw = Path(path).read_bytes()
    assert sha(raw) == digest, ('bound script differs', key, path)
    r = subprocess.run(['bash', path, *args], capture_output=True, timeout=timeout)
    return r.returncode, r.stdout.decode('utf-8', 'replace'), r.stderr.decode('utf-8', 'replace')


def last_json(text, need=None):
    for line in reversed(text.splitlines()):
        if line.startswith('{'):
            j = json.loads(line)
            if need is None or need in j:
                return j
    return None


def boundary(j, seed):
    b = (((j or {}).get('ledgers') or {}).get(str(seed)) or {}).get('boundary')
    if not b or b.get('rows') is None:
        return None
    return datetime.datetime.fromisoformat(b['seen']), int(b['rows']), int(b['windows'])


def gpu_processes(poll_text, writer_pid=None):
    out = []
    for m in re.finditer(r'^APP pid=(\d+) uid=(\S+) user=(\S+) mem=(\d+)\s*MiB gpu=(\S+) name=\s*(.*)$', poll_text, re.M):
        out.append(dict(pid=int(m.group(1)), user=m.group(3), uid=m.group(2), used_mib=int(m.group(4)),
                        name=m.group(6).strip(), dense08_writer=writer_pid is not None and int(m.group(1)) == writer_pid))
    assert len(re.findall(r'^APP ', poll_text, re.M)) == len(out) and 'APPS_END' in poll_text, 'poll not parsed'
    return out


def rate_doc(p1, p2, solo, procs):
    r = (p2[1] - p1[1]) / (p2[0] - p1[0]).total_seconds()
    return dict(rows_per_s=round(r, 3), solo_rows_per_s=round(solo, 3), ratio=round(r / solo, 4), time=p2[0].isoformat(),
                gpu_processes=procs)


def scripts_ok(cfg):
    bad = []
    for key in ('launch', 'read', 'poll', 'write'):
        raw = Path(cfg[key]['path']).read_bytes()
        if sha(raw) != cfg[key]['sha256']:
            bad.append((key, cfg[key]['path'], sha(raw)))
    return bad


def main():
    global CFG_PATH, CFG, LOG
    CFG_PATH = Path(sys.argv[1]).resolve()
    CFG = cfg = json.loads(CFG_PATH.read_text())
    LOG = open(cfg['log'], 'x', buffering=1)
    cap = (now() + datetime.timedelta(seconds=cfg['cap_after_s'])) if 'cap_after_s' in cfg else datetime.datetime.fromisoformat(cfg['cap'])
    put('START', 'pid', os.getpid(), 'host', os.uname().nodename, 'config', CFG_PATH, 'config_sha256', sha(CFG_PATH.read_bytes()),
        'script_sha256', sha(Path(__file__).read_bytes()), 'interval_s', cfg['interval_s'], 'cap', cap.isoformat(),
        'threshold_free_mib', cfg['threshold_free_mib'], 'free_mib_override', cfg.get('free_mib_override'))
    bad_scripts = scripts_ok(cfg)
    if bad_scripts:
        done(2, 'SCRIPT_DIGEST', json.dumps(bad_scripts))
    bad = 0
    while True:
        if now() >= cap:
            done(6, 'CAP')
        try:
            state, info = handoff_state(cfg)
        except (OSError, ValueError, KeyError) as e:
            state, info = 'error', repr(e)
        if state == 'absent':
            bad = 0
            put('WAIT', 'handoff absent')
        elif state == 'error':
            put('NAS_READ_ERROR', info)
        elif state == 'bad':
            bad += 1
            put('HANDOFF_CHECK_FAIL', bad, json.dumps(info))
            if bad >= cfg['bad_retries']:
                done(3, 'HANDOFF_BAD')
        else:
            bad = 0
            how_w = place(cfg, cfg['weight_name'], info['weight'])
            how_r = place(cfg, cfg['receipt_name'], info['receipt'])
            free = free_mib(cfg)
            put('HANDOFF_OK', json.dumps(dict(weight_sha256=sha(info['weight']), weight_bytes=len(info['weight']),
                                               receipt_sha256=sha(info['receipt']), placed=[how_w, how_r], free_mib=free)))
            if free >= cfg['threshold_free_mib']:
                break
            put('WAIT_FREE', free, '<', cfg['threshold_free_mib'])
        time.sleep(cfg['interval_s'])

    lock = Path(cfg['lock_dir'])
    try:
        os.mkdir(lock)
    except FileExistsError:
        done(7, 'LOCK_EXISTS', str(lock))
    (lock / 'owner.json').write_text(json.dumps(dict(pid=os.getpid(), host=os.uname().nodename, time=now().isoformat(),
                                                     config=str(CFG_PATH))))
    mtr = own_mtr_procs()
    put('LOCK', str(lock), 'own mtr_ processes', json.dumps(mtr))
    rc, out, err = run_bound(cfg, 'launch', *cfg.get('launch_args', []))
    put('LAUNCH_OUTPUT', 'rc', rc, json.dumps(out[-6000:]), 'stderr', json.dumps(err[-2000:]))
    launch = last_json(out, need='pid')
    if rc != 0 or launch is None:
        if not Path(cfg['runtime_dir']).exists():
            (lock / 'owner.json').unlink(); os.rmdir(lock)
            put('LOCK_REMOVED', 'runtime folder was not created')
        done(8, 'LAUNCH_FAILED', 'rc', rc)
    corun = bool((launch.get('corun') or {}).get('own_or_unknown')) or bool(mtr)
    put('LAUNCHED', json.dumps(dict(pid=launch['pid'], time=launch.get('time'), corun_with_mtr=corun)))

    rc, out, err = run_bound(cfg, 'read', *cfg['read_args'])
    j1 = last_json(out, need='ledgers')
    p1 = boundary(j1, cfg['expected']['run']['seed'])
    if rc != 0 or p1 is None:
        put('READ_OUTPUT', rc, json.dumps(out[-3000:]), json.dumps(err[-1000:]))
        done(9, 'NO_FIRST_PROGRESS')
    put('FIRST_PROGRESS', json.dumps(dict(seen=p1[0].isoformat(), rows=p1[1], windows=p1[2])), 'reading', json.dumps(j1)[:4000])
    if not corun:
        done(0, 'DONE', 'no MTR process at launch: no rate reading (SUPPLEMENT_CL1017_12 section 3)')

    wake = p1[0] + datetime.timedelta(seconds=cfg['rate_wait_s'])
    while now() < wake:
        time.sleep(min(60.0, max(1.0, (wake - now()).total_seconds())))
    rc, out, err = run_bound(cfg, 'read', *cfg['read_args'])
    j2 = last_json(out, need='ledgers')
    p2 = boundary(j2, cfg['expected']['run']['seed'])
    rcp, poll, errp = run_bound(cfg, 'poll')
    if rc != 0 or p2 is None or rcp != 0:
        put('RATE_READ_OUTPUT', rc, json.dumps(out[-3000:]), rcp, json.dumps(poll[-3000:]))
        done(10, 'RATE_READ_FAILED')
    writer = (j2['ledgers'][str(cfg['expected']['run']['seed'])] or {}).get('writer_pid')
    doc = rate_doc(p1, p2, cfg['solo_rows_per_s'], gpu_processes(poll, writer))
    put('SECOND_READING', json.dumps(dict(seen=p2[0].isoformat(), rows=p2[1], windows=p2[2], writer_pid=writer)))
    data = json.dumps(doc, indent=2).encode('utf-8')
    rc, out, err = run_bound(cfg, 'write', cfg['rate_target_dir'], base64.b64encode(data).decode('ascii'))
    put('WRITE_OUTPUT', rc, json.dumps(out[-3000:]), json.dumps(err[-1000:]))
    if rc != 0 or ('WROTE %s/RATE_1H.json %d %s' % (cfg['rate_target_dir'], len(data), sha(data))) not in out:
        done(11, 'RATE_WRITE_FAILED')
    put('RATE_1H_WRITTEN', json.dumps(doc))
    done(0, 'DONE')


if __name__ == '__main__':
    try:
        main()
    except SystemExit:
        raise
    except BaseException:
        if LOG is not None:
            put('TRACEBACK', traceback.format_exc().replace('\n', ' | '))
            done(1, 'ERROR')
        raise
