"""Gate before reading any donor result: formal run finalized, Q2 core lock present, every frozen hash unchanged.

Writes ANALYSIS_START.json (Q2 lock hash, freeze hash, UTC). Reads no forward record.
"""
import hashlib, json, time
from pathlib import Path

R = Path('/root/autodl-tmp/composition_run_v3')


def check(c, m):
    if not c:
        raise SystemExit('CHECK FAILED: ' + m)


def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def main():
    check((R / 'FINAL_STATUS.json').is_file(), 'formal run not finalized')
    lock = R / 'protocol' / 'Q2_core_lock.md'
    check(lock.is_file(), 'protocol/Q2_core_lock.md missing: lock the Q2 primary comparison first')
    target = R / 'ANALYSIS_START.json'
    check(not target.exists(), 'analysis already started once')
    f = json.loads((R / 'FREEZE.json').read_text(encoding='utf-8'))
    bad = [p for p, h in f['files'].items() if sha(R / p) != h]
    check(not bad, 'frozen files changed: ' + ', '.join(bad))
    target.write_text(json.dumps(dict(utc=time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime()),
                                      q2_core_lock_sha256=sha(lock), freeze_sha256=sha(R / 'FREEZE.json'),
                                      frozen_files_checked=len(f['files'])), indent=1), encoding='utf-8')
    print('ANALYSIS gate passed', len(f['files']), 'frozen files')


if __name__ == '__main__':
    main()
