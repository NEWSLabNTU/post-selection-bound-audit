"""241 GPU1 waiter for P7 of one seed (dispatch CL1020-30 item 4, card rule per supplement CL1020-30a 1.3).
usage: waiter.py CONFIG_JSON CONFIG_SHA256      (in tmux; one waiter folder = one launch at most)

Starts the released segments, in order, when all three hold on two readings in a row; otherwise it only waits:
  1. the nuPlan fit's EXIT.json exists (its presence is looked at, the file is never opened);
  2. the card condition named in the release holds;
  3. the coordinator's release file and its .sha256 sidecar are in place, agree, and name exactly this code.
It sends no signal to any process and deletes nothing.  A segment that fails ends the waiter; nothing is run again.
Release card rules: "no_process"         - no compute process on the card;
                    "ours_absent_free"   - no compute process of this user there, and free memory >= min_free_mib.
"""
import datetime
import hashlib
import json
import os
import re
import subprocess
import sys
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
PROGRAMS = {'reference': 'ref_xy30.py'}
CONFIG = {'seed', 'gpu_uuid', 'fit_exit', 'release', 'work', 'poll_seconds', 'max_polls', 'nvidia_smi', 'python', 'output_root'}
RELEASE = {'release', 'seed', 'code_manifest_sha256', 'card', 'segments'}


def now():
    return datetime.datetime.now().astimezone().isoformat(timespec='seconds')


def sha(data):
    return hashlib.sha256(data).hexdigest()


def code_manifest():
    return b''.join(('%s  %s\n' % (sha(f.read_bytes()), f.relative_to(HERE).as_posix())).encode()
                    for f in sorted(HERE.rglob('*.py')))


def smi(cfg, query):
    done = subprocess.run([cfg['nvidia_smi'], '-i', cfg['gpu_uuid'], query, '--format=csv,noheader,nounits'],
                          stdout=subprocess.PIPE, stderr=subprocess.PIPE, timeout=60)
    if done.returncode:
        raise OSError('nvidia-smi rc %d' % done.returncode)
    return [line.strip() for line in done.stdout.decode().splitlines() if line.strip()]


def card(cfg, rule):
    """(holds, what was seen). Any reading that cannot be interpreted counts as not holding."""
    pids = [int(x) for x in smi(cfg, '--query-compute-apps=pid')]
    free = int(smi(cfg, '--query-gpu=memory.free')[0])
    seen = dict(compute_pids=pids, free_mib=free)
    if rule['rule'] == 'no_process':
        return not pids, seen
    ours = []
    for pid in pids:
        try:
            if os.stat('/proc/%d' % pid).st_uid == os.getuid():
                ours.append(pid)
        except FileNotFoundError:
            ours.append(pid)            # listed on the card but gone from /proc: not settled, wait
    seen['ours'] = ours
    return not ours and free >= rule['min_free_mib'], seen


def release(cfg):
    """(document or None, reason). Never raises on a half-copied or malformed file: that is 'not released yet'."""
    path = Path(cfg['release'])
    side = Path(str(path) + '.sha256')
    if not path.is_file() or not side.is_file():
        return None, 'no release file with sidecar'
    raw = path.read_bytes()
    if side.read_text().split()[:1] != [sha(raw)]:
        return None, 'release and sidecar disagree'
    try:
        doc = json.loads(raw)
    except ValueError:
        return None, 'release is not JSON'
    if not isinstance(doc, dict) or set(doc) != RELEASE or doc['seed'] != cfg['seed']:
        return None, 'release fields or seed differ'
    if doc['code_manifest_sha256'] != sha(code_manifest()):
        return None, 'release names other code'
    rule = doc['card']
    if not isinstance(rule, dict) or not (rule == {'rule': 'no_process'} or (
            set(rule) == {'rule', 'min_free_mib'} and rule['rule'] == 'ours_absent_free'
            and type(rule['min_free_mib']) is int and rule['min_free_mib'] > 0)):
        return None, 'card rule is not one of the two'
    root = Path(cfg['output_root'])
    if not isinstance(doc['segments'], list) or not doc['segments']:
        return None, 'no segment'
    for p in doc['segments']:
        if not isinstance(p, dict) or p.get('segment') not in PROGRAMS or p.get('seed') != cfg['seed']:
            return None, 'segment unknown or of another seed'
        if root not in Path(os.path.abspath(str(p.get('output')))).parents:
            return None, 'output is outside the P7 folder'
    doc['_sha256'] = sha(raw)
    return doc, 'ok'


def look(cfg):
    state = dict(fit_exit=os.path.lexists(cfg['fit_exit']))
    doc, why = release(cfg)
    state['release'] = why
    if doc is None:
        return False, state, None
    try:
        holds, seen = card(cfg, doc['card'])
    except (OSError, ValueError, IndexError, subprocess.SubprocessError) as error:
        holds, seen = False, dict(error=type(error).__name__ + ': ' + str(error)[:200])
    state.update(card_holds=holds, card_rule=doc['card']['rule'])
    return bool(state['fit_exit'] and holds), state, (doc, seen)


def main():
    raw = Path(sys.argv[1]).read_bytes()
    if sha(raw) != sys.argv[2]:
        raise SystemExit('REFUSED waiter config digest differs')
    cfg = json.loads(raw)
    if set(cfg) != CONFIG or not re.fullmatch(r'GPU-[0-9a-f-]{36}', cfg['gpu_uuid']):
        raise SystemExit('REFUSED waiter config fields differ')
    work = Path(cfg['work'])
    work.mkdir(parents=True, mode=0o700)        # an existing folder refuses: one waiter, one launch
    log = (work / 'events.jsonl').open('x')

    def event(kind, **info):
        log.write(json.dumps(dict(info, kind=kind, time=now()), sort_keys=True) + '\n')
        log.flush()
        os.fsync(log.fileno())
        print(kind, json.dumps(info, sort_keys=True), flush=True)

    event('armed', pid=os.getpid(), config_sha256=sys.argv[2], code_manifest_sha256=sha(code_manifest()))
    last, beat, held, polls = None, time.monotonic(), 0, 0
    while True:
        ready, state, more = look(cfg)
        if state != last or time.monotonic() - beat > 3600:
            event('state', ready=ready, seen=more[1] if more else None, **state)
            last, beat = state, time.monotonic()
        held = held + 1 if ready else 0
        if held == 2:
            break
        polls += 1
        if cfg['max_polls'] is not None and polls >= cfg['max_polls']:
            event('test_end', polls=polls)
            return 7
        time.sleep(cfg['poll_seconds'])
    doc = more[0]
    env = dict(os.environ, CUDA_DEVICE_ORDER='PCI_BUS_ID', CUDA_VISIBLE_DEVICES=cfg['gpu_uuid'], PYTHONHASHSEED='0',
               CUBLAS_WORKSPACE_CONFIG=':4096:8', PYTHONDONTWRITEBYTECODE='1')
    event('launch', release_sha256=doc['_sha256'], seen=more[1], segments=len(doc['segments']))
    for n, p in enumerate(doc['segments']):
        params = json.dumps(p, sort_keys=True).encode()
        path = work / ('params_%02d_%s.json' % (n, p['segment']))
        with path.open('xb') as handle:
            handle.write(params)
        with (work / ('console_%02d_%s.txt' % (n, p['segment']))).open('xb') as console:
            rc = subprocess.run([cfg['python'], '-B', '-s', str(HERE / PROGRAMS[p['segment']]), str(path), sha(params)],
                                stdout=console, stderr=subprocess.STDOUT, stdin=subprocess.DEVNULL, env=env, cwd=str(work)).returncode
        sealed = (Path(p['output']) / 'SEAL.json').is_file()
        event('segment_end', n=n, segment=p['segment'], rc=rc, sealed=sealed)
        if rc or not sealed:
            event('stopped', reason='a segment failed; it is not run again and later segments are not started')
            (work / 'EXIT.json').write_text(json.dumps(dict(status='failed', segment=n, rc=rc, time=now())) + '\n')
            return 1
    event('done')
    (work / 'EXIT.json').write_text(json.dumps(dict(status='completed', time=now())) + '\n')
    return 0


if __name__ == '__main__':
    sys.exit(main())
