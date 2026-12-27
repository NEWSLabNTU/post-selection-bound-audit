"""241, in tmux: after P7 segment 1 of a seed and the input gates, make and place the release of the later segments (CL1020-32 section 3.2).
usage: handover.py CONFIG_JSON CONFIG_SHA256        one attempt per work folder

Waits for three files: segment 1's waiter EXIT.json with status completed, segment 1's SEAL.json, the input gates' SEAL.json.
Then, once: checks both receipts, forms the threshold = measured peak of reserved memory + the CUDA context + the margin, in MiB,
rounded up to a multiple of 16, calls make_p7g_release.py with the two seal digests, and runs the script that tool wrote, which
places the release and starts the waiter.  If segment 1 failed or anything differs it stops and places nothing.
It sends no signal to any process, deletes nothing and does not look at the card.
"""
import datetime
import hashlib
import json
import os
import subprocess
import sys
import time
from pathlib import Path

CONFIG = {'ss', 'seed', 'segment_1_exit', 'reference', 'input_gates', 'input_gates_code_sha256', 'tool', 'tool_sha256', 'p6_manifest', 'p6_manifest_sha256',
          'fit_exit', 'context_mib', 'margin_mib', 'site', 'work', 'release_out', 'later_waiter', 'poll_seconds', 'max_polls'}


def now():
    return datetime.datetime.now().astimezone().isoformat(timespec='seconds')


def sha(data):
    return hashlib.sha256(data).hexdigest()


def need(good, why):
    if not good:
        raise ValueError(why)


def threshold(peak_bytes, context_mib, margin_mib):
    return (-(-peak_bytes // 2 ** 20) + context_mib + margin_mib + 15) // 16 * 16


def exit_status(path):
    """None until the file is there and whole."""
    try:
        return json.loads(Path(path).read_bytes())['status']
    except (FileNotFoundError, ValueError):
        return None


def is_sealed(folder):
    """The programs write SEAL.json last and then make it read-only."""
    path = Path(folder) / 'SEAL.json'
    return path.is_file() and path.stat().st_mode & 0o777 == 0o444


def receipt(folder):
    """(seal digest, HEADER.json as the seal lists it)"""
    raw, head = ((Path(folder) / n).read_bytes() for n in ('SEAL.json', 'HEADER.json'))
    doc = json.loads(raw)
    need(doc['status'] == 'sealed' and doc['files']['HEADER.json']['sha256'] == sha(head), 'HEADER.json is not the sealed one: ' + str(folder))
    return sha(raw), json.loads(head)


def main():
    raw = Path(sys.argv[1]).read_bytes()
    if sha(raw) != sys.argv[2]:
        raise SystemExit('REFUSED config digest differs')
    c = json.loads(raw)
    if set(c) != CONFIG:
        raise SystemExit('REFUSED config fields differ')
    work = Path(c['work'])
    work.mkdir(parents=True, mode=0o700)
    log = (work / 'events.jsonl').open('x')

    def event(kind, **info):
        log.write(json.dumps(dict(info, kind=kind, time=now()), sort_keys=True) + '\n')
        log.flush()
        os.fsync(log.fileno())
        print(kind, json.dumps(info, sort_keys=True), flush=True)

    event('armed', pid=os.getpid(), config_sha256=sys.argv[2])
    last, beat, polls = None, time.monotonic(), 0
    while True:
        state = dict(segment_1=exit_status(c['segment_1_exit']), reference_sealed=is_sealed(c['reference']), input_gates_sealed=is_sealed(c['input_gates']))
        if state != last or time.monotonic() - beat > 3600:
            event('state', **state)
            last, beat = state, time.monotonic()
        if state['segment_1'] not in (None, 'completed'):
            event('stopped', reason='segment 1 did not complete; nothing is placed')
            return 1
        if all(state.values()):
            break
        polls += 1
        if c['max_polls'] is not None and polls >= c['max_polls']:
            event('test_end', polls=polls)
            return 7
        time.sleep(c['poll_seconds'])
    try:
        need(sha(Path(c['tool']).read_bytes()) == c['tool_sha256'], 'the release tool differs')
        need(sha(Path(c['p6_manifest']).read_bytes()) == c['p6_manifest_sha256'], 'the P6 manifest differs')
        ref_seal, ref = receipt(c['reference'])
        gates_seal, gates = receipt(c['input_gates'])
        need(ref['seed'] == c['seed'], 'segment 1 is of another seed')
        need(gates['segment'] == 'input_gates' and gates['code_sha256'] == c['input_gates_code_sha256'], 'the input gates were run on other code')
        peak = ref['peak_reserved_bytes']
        need(type(peak) is int and peak > 0, 'segment 1 reports no peak of reserved memory')
        free = threshold(peak, c['context_mib'], c['margin_mib'])
        event('threshold', peak_reserved_bytes=peak, context_mib=c['context_mib'], margin_mib=c['margin_mib'], min_free_mib=free,
              reference_seal_sha256=ref_seal, input_gates_seal_sha256=gates_seal)
        command = [sys.executable, '-I', '-B', c['tool'], c['release_out'], c['ss'], c['p6_manifest'], ref_seal, gates_seal, str(free), c['fit_exit']]
        for name, run in (('make', command + ([c['site']] if c['site'] else [])), ('arm', ['bash', c['release_out'] + '/arm_and_place_241.sh'])):
            with (work / (name + '_console.txt')).open('xb') as console:
                rc = subprocess.run(run, stdout=console, stderr=subprocess.STDOUT, stdin=subprocess.DEVNULL).returncode
            event(name, rc=rc)
            need(rc == 0, name + ' ended with rc %d' % rc)
        need((Path(c['later_waiter']) / 'events.jsonl').is_file(), 'the later waiter did not start')
    except Exception as error:
        event('stopped', reason=type(error).__name__ + ': ' + str(error)[:500])
        return 1
    event('done')
    return 0


if __name__ == '__main__':
    sys.exit(main())
