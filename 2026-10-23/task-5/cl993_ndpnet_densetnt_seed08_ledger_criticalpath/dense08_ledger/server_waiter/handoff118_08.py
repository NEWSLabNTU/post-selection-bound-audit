"""DenseTNT 08 handoff on 118 (CL1017-16 item 1). Runs in tmux; stdlib only (python3 >= 3.8).

Usage: python3 -B handoff118_08.py <config.json>
Every interval_s until cap: if the completion receipt exists, read it and the weight (read-only), check the receipt
(exit_code, epoch, adam_max_step, run fields with the seed-08 order digest, checkpoint_sha256 and bytes equal to the
weight), and on success copy both to handoff_dir on the lab NAS (mounted on 118 and 133 at the same path), then write
handoff.json (digests and checks) last. Each file is written to a temporary name, synced and hard-linked to its final
name (never overwritten), then read back and its SHA-256 checked. Nothing is moved, renamed or locked on 118.
Exit codes (written to the log as 'EXIT <n> <NAME>'):
  0 HANDOFF_DONE     files and handoff.json on the NAS, read back equal
  3 RECEIPT_BAD      checks failed on bad_retries consecutive polls (nothing is written to the NAS)
  4 TRAINING_GONE    no receipt and none of the training PIDs alive (checked twice, one interval apart)
  6 CAP              cap reached while waiting
  7 HANDOFF_EXISTS   handoff_dir exists already (nothing is overwritten)
  1 ERROR            unexpected exception (traceback in the log)
It sends no signal and reads no other user's files.
"""
import datetime
import hashlib
import json
import os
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


def alive(pid):
    try:
        return Path('/proc/%d/stat' % pid).exists()
    except OSError:
        return False


def write_new(path, data):
    tmp = path.parent / ('.%s.tmp.%d' % (path.name, os.getpid()))
    with open(tmp, 'xb') as f:
        f.write(data); f.flush(); os.fsync(f.fileno())
    try:
        os.link(tmp, path)
    finally:
        os.unlink(tmp)
    back = path.read_bytes()
    assert sha(back) == sha(data), ('read-back differs', str(path))


def main():
    global CFG_PATH, CFG, LOG
    CFG_PATH = Path(sys.argv[1]).resolve()
    CFG = json.loads(CFG_PATH.read_text())
    LOG = open(CFG['log'], 'x', buffering=1)
    cap = (now() + datetime.timedelta(seconds=CFG['cap_after_s'])) if 'cap_after_s' in CFG else datetime.datetime.fromisoformat(CFG['cap'])
    put('START', 'pid', os.getpid(), 'host', os.uname().nodename, 'config', CFG_PATH, 'config_sha256', sha(CFG_PATH.read_bytes()),
        'script_sha256', sha(Path(__file__).read_bytes()), 'interval_s', CFG['interval_s'], 'cap', cap.isoformat())
    src_w, src_r, out = Path(CFG['source_weight']), Path(CFG['source_receipt']), Path(CFG['handoff_dir'])
    bad, gone = 0, 0
    while True:
        if now() >= cap:
            done(6, 'CAP')
        if src_r.exists():
            gone = 0
            try:
                rb = src_r.read_bytes(); wb = src_w.read_bytes()
                checks = check_receipt(rb, len(wb), sha(wb), CFG['expected'])
            except (OSError, ValueError) as e:
                checks = [dict(name='read or parse', observed=repr(e), expected='readable JSON receipt and weight', ok=False)]
            if all(c['ok'] for c in checks):
                if out.exists():
                    done(7, 'HANDOFF_EXISTS', str(out))
                out.mkdir()
                write_new(out / src_w.name, wb)
                write_new(out / src_r.name, rb)
                manifest = dict(seed=CFG['expected']['run']['seed'], weight_name=src_w.name, weight_bytes=len(wb),
                                weight_sha256=sha(wb), receipt_name=src_r.name, receipt_bytes=len(rb), receipt_sha256=sha(rb),
                                checks=checks, source_weight=str(src_w), source_receipt=str(src_r), host=os.uname().nodename,
                                time=now().isoformat())
                write_new(out / 'handoff.json', json.dumps(manifest, indent=2).encode('utf-8'))
                put('HANDOFF', json.dumps(dict(dir=str(out), weight_sha256=sha(wb), weight_bytes=len(wb), receipt_sha256=sha(rb))))
                done(0, 'HANDOFF_DONE')
            bad += 1
            put('RECEIPT_CHECK_FAIL', bad, json.dumps([c for c in checks if not c['ok']]))
            if bad >= CFG['bad_retries']:
                done(3, 'RECEIPT_BAD')
        else:
            bad = 0
            live = [p for p in CFG['train_pids'] if alive(p)]
            gone = gone + 1 if not live else 0
            put('WAIT', 'receipt absent', 'training pids alive', live)
            if gone >= 2:
                done(4, 'TRAINING_GONE')
        time.sleep(CFG['interval_s'])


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
