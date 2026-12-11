"""Append only the signed CL788 construction events to the metadata ledger."""
import argparse
from datetime import datetime
from hashlib import sha256
import json
import os
from pathlib import Path

T5 = Path(__file__).resolve().parents[2]
TASK = T5 / 'cl788_wayformer_ledger_stage_b'
OUT = TASK / 'records/rehearsal_r4_exec_01'
LOG = T5 / 'cl149_seed2_usability_gate/DEV_TRUTH_ACCESS_LOG.md'
REG = 'bf5d440d84df6598ffc631d8bb7caccf670683ce4683a4363fff1bdc76402e63'
SIG = '31fb0c55588c63702eb5cdfe763ec8ead818b841ffece1505fb47929a998ecf4'
REL = '5b0c3be9836e4b99105ddf62ed141bc6b393b99b728eef0d9f9d7ef27d9e9c3b'

def sha(data):
    return sha256(data).hexdigest()

def main():
    p = argparse.ArgumentParser()
    p.add_argument('scope', choices=('rehearsal','full'))
    p.add_argument('phase', choices=('start','end'))
    p.add_argument('--remote-receipt', type=Path)
    a = p.parse_args()
    save = OUT / f'{a.scope}_access_log_{a.phase}.json'
    if save.exists():
        raise ValueError('append receipt already exists')
    source = OUT / f'build_log_{a.scope}.json'
    doc = json.loads(source.read_bytes())
    if (doc['registration_sha256'], doc['signature_sha256'], doc['release_sha256'], doc['scope']) != (REG,SIG,REL,a.scope):
        raise ValueError('build log is outside the signed registration')
    build = sha(source.read_bytes())
    key = f'CL788-Rehearsal-R2-20261130/{a.scope}'
    if a.phase == 'start':
        when = datetime.now().astimezone().isoformat(timespec='seconds')
        state = 'before opening on 241'
        details = f'H5 SHA-256 {doc["h5_sha256"]}.'
    else:
        if not a.remote_receipt:
            raise ValueError('end requires the remote cache terminal readback')
        started = json.loads((OUT / f'{a.scope}_access_log_start.json').read_bytes())
        if not started['ok'] or started['build_log_sha256'] != build:
            raise ValueError('beginning append receipt does not bind this end')
        rows = [json.loads(line.split(' ', 1)[1]) for line in a.remote_receipt.read_text(encoding='utf-8').splitlines()
                if line.startswith('CL788_STEP_END ')]
        terminal, = rows
        if (terminal['host'], terminal['scope'], terminal['step']) != (241,a.scope,'cache'):
            raise ValueError('terminal receipt does not match the build attempt')
        when = terminal['time']
        state = f"after child exit, rc={terminal['rc']}"
        details = f'Cache receipt SHA-256 {terminal["receipt"]["sha256"]}.' if 'receipt' in terminal else 'No completed cache receipt was emitted.'
    row = (f'- {when} | {key} | build, not a read | {a.phase} | {state}. '
           f'Registration r2 SHA-256 {REG}. Signature SHA-256 {SIG}. '
           f'Build log SHA-256 {build}. {details}')
    before = LOG.read_bytes()
    prefix = f'| {key} | build, not a read | {a.phase} |'.encode()
    if prefix in before:
        raise ValueError('this build and phase already has a log entry')
    newline = b'\r\n' if b'\r\n' in before[-4000:] else b'\n'
    add = (b'' if before.endswith(b'\n') else newline)+row.encode()+newline
    with LOG.open('ab') as f:
        f.write(add)
        f.flush()
        os.fsync(f.fileno())
    after = LOG.read_bytes()
    ok = after.startswith(before) and after.count(prefix) == 1 and add in after[len(before):]
    result = dict(ok=ok, scope=a.scope, phase=a.phase, time=when, entry=row, build_log_sha256=build,
                  sha256_before=sha(before), sha256_after=sha(after), append_sha256=sha(add))
    with save.open('x', encoding='utf-8', newline='\n') as f:
        json.dump(result, f, ensure_ascii=False, sort_keys=True)
        f.write('\n')
    print(f'ACCESS_LOG_APPEND {a.scope} {a.phase} {when} ok={ok} receipt={sha(save.read_bytes())}')
    if not ok:
        raise ValueError('append byte readback differs')

if __name__ == '__main__':
    main()
