"""DenseTNT 08: one-shot recovery of the 118 -> NAS handoff after handoff118_08.py ended with 'EXIT 1 ERROR'.
PREPARED, NOT DEPLOYED (2026-12-13): runs only after that exit and a release by the coordinator. stdlib only.

Usage: python3 -B recover118_08.py <config.json>
It refuses unless the original log's last line is 'EXIT 1 ERROR' and the original process is gone, and refuses when the
original folder is complete after all (the chain on 133 uses it by itself). It checks the receipt and the weight with the
original program's own check_receipt (bound by digest). It then writes weight, receipt and handoff.json into a new folder
<final_dir>.attempt_NN, reads every file back, and renames that folder to <final_dir>: the chain on 133 sees either nothing
or the complete folder. On an I/O error it waits retry_s and uses the next attempt number. It deletes nothing, anywhere;
the original folder and failed attempts stay as they are. It sends no signal and starts nothing.
Exit codes ('EXIT <n> <NAME>' in the log): 0 RECOVERED; 2 SCRIPT_DIGEST; 3 RECEIPT_BAD; 6 CAP; 7 FINAL_EXISTS;
8 ORIGINAL_NOT_FAILED; 9 ORIGINAL_USABLE; 1 ERROR. Only 0 writes a usable folder.
"""
import datetime
import hashlib
import importlib.util
import json
import os
import re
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


def original_failed(log_path):
    """(True, '') when the original log ends with 'EXIT 1 ERROR' and its process is gone; else (False, reason)."""
    lines = [x for x in Path(log_path).read_text(errors='replace').splitlines() if x.strip()]
    if not lines or not re.search(r'^\S+ EXIT 1 ERROR$', lines[-1]):
        return False, 'last line: ' + (lines[-1][:200] if lines else 'none')
    pid = re.search(r'^\S+ START pid (\d+) ', lines[0]).group(1)
    try:
        cmd = Path('/proc/%s/cmdline' % pid).read_bytes()
    except (FileNotFoundError, ProcessLookupError):
        cmd = b''
    if b'handoff118_08.py' in cmd:
        return False, 'process %s still runs' % pid
    return True, ''


def problems(folder, check_receipt, exp, names):
    """None when the folder passes the same checks as the chain on 133; else the reason. OSError passes through, except
    for a missing file."""
    d = Path(folder)
    try:
        man = json.loads((d / 'handoff.json').read_bytes())
        wb, rb = (d / man['weight_name']).read_bytes(), (d / man['receipt_name']).read_bytes()
        if [man['weight_name'], man['receipt_name']] != names:
            return 'names'
        if [len(wb), sha(wb), len(rb), sha(rb)] != [man[k] for k in ('weight_bytes', 'weight_sha256', 'receipt_bytes', 'receipt_sha256')]:
            return 'digests differ from handoff.json'
        bad = [c['name'] for c in check_receipt(rb, len(wb), sha(wb), exp) if not c['ok']]
        return ('receipt: ' + ', '.join(bad)) if bad else None
    except FileNotFoundError as e:
        return 'missing ' + Path(e.filename or '?').name
    except (ValueError, KeyError) as e:
        return repr(e)


def write_direct(path, data):
    with open(path, 'xb') as f:
        f.write(data); f.flush(); os.fsync(f.fileno())
    if sha(path.read_bytes()) != sha(data):
        raise OSError('read-back differs: %s' % path)


def main():
    global LOG
    cfg_path = Path(sys.argv[1]).resolve()
    cfg = json.loads(cfg_path.read_text())
    LOG = open(cfg['log'], 'x', buffering=1)
    cap = datetime.datetime.fromisoformat(cfg['cap'])
    put('START', 'pid', os.getpid(), 'host', os.uname().nodename, 'config_sha256', sha(cfg_path.read_bytes()),
        'script_sha256', sha(Path(__file__).read_bytes()), 'final_dir', cfg['final_dir'], 'cap', cap.isoformat())
    o = cfg['original_script']
    if sha(Path(o['path']).read_bytes()) != o['sha256']:
        done(2, 'SCRIPT_DIGEST', o['path'])
    spec = importlib.util.spec_from_file_location('handoff118_08_original', o['path'])
    mod = importlib.util.module_from_spec(spec); spec.loader.exec_module(mod)
    failed, why = original_failed(cfg['original_log'])
    if not failed:
        done(8, 'ORIGINAL_NOT_FAILED', why)
    src_w, src_r, exp = Path(cfg['source_weight']), Path(cfg['source_receipt']), cfg['expected']
    wb, rb = src_w.read_bytes(), src_r.read_bytes()
    checks = mod.check_receipt(rb, len(wb), sha(wb), exp)
    if not all(c['ok'] for c in checks):
        done(3, 'RECEIPT_BAD', json.dumps([c for c in checks if not c['ok']]))
    names, final = [src_w.name, src_r.name], Path(cfg['final_dir'])
    man = dict(seed=exp['run']['seed'], weight_name=src_w.name, weight_bytes=len(wb), weight_sha256=sha(wb),
               receipt_name=src_r.name, receipt_bytes=len(rb), receipt_sha256=sha(rb), checks=checks,
               source_weight=str(src_w), source_receipt=str(src_r), host=os.uname().nodename, recovery_of=cfg['original_handoff_dir'])
    renamed, n = False, 0
    while True:
        try:
            if renamed and final.exists():  # an earlier rename may have worked although it reported an error
                why = problems(final, mod.check_receipt, exp, names)
                if why is None:
                    break
                done(7, 'FINAL_EXISTS', why)
            why = problems(cfg['original_handoff_dir'], mod.check_receipt, exp, names)
            if why is None:
                done(9, 'ORIGINAL_USABLE', cfg['original_handoff_dir'])
            if final.exists():
                done(7, 'FINAL_EXISTS', str(final))
            n += 1
            a = Path('%s.attempt_%02d' % (final, n))
            put('ATTEMPT', n, a.name, 'original folder:', why)
            os.mkdir(a)
            write_direct(a / src_w.name, wb)
            write_direct(a / src_r.name, rb)
            write_direct(a / 'handoff.json', json.dumps(dict(man, attempt=n, time=now().isoformat()), indent=2).encode('utf-8'))
            renamed = True
            os.rename(a, final)
            why = problems(final, mod.check_receipt, exp, names)
            if why is None:
                break
            raise OSError('final folder: ' + why)
        except OSError as e:
            put('NAS_ERROR', repr(e))
        if now() >= cap:
            done(6, 'CAP')
        time.sleep(cfg['retry_s'])
    put('HANDOFF', json.dumps(dict(dir=str(final), attempt=n, weight_sha256=sha(wb), weight_bytes=len(wb), receipt_sha256=sha(rb))))
    done(0, 'RECOVERED')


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
