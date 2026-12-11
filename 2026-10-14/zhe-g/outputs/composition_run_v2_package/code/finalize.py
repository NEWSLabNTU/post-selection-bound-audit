"""Final manifest of composition_run_v2 (hashes and stage status only; no result values)."""
import hashlib, json, time
from pathlib import Path

R = Path('/root/autodl-tmp/composition_run_v2')


def sha(p):
    h = hashlib.sha256()
    with open(p, 'rb') as f:
        for b in iter(lambda: f.read(1 << 20), b''):
            h.update(b)
    return h.hexdigest()


def main():
    sums = R / 'SHA256SUMS'
    if sums.exists():
        raise SystemExit('SHA256SUMS exists')
    lines = [f'{sha(p)}  {p.relative_to(R)}' for p in sorted(R.rglob('*'))
             if p.is_file() and p.name not in ('SHA256SUMS', 'FINAL_STATUS.json') and not p.name.endswith('.partial')]
    sums.write_text('\n'.join(lines) + '\n', encoding='utf-8')
    status = dict(utc=time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime()), state='GPU_FORMAL_COMPLETE_ANALYSIS_PENDING',
                  note='analysis waits for protocol/Q2_core_lock.md, then code/analysis.sh; copy back after checking',
                  freeze_sha256=sha(R / 'FREEZE.json'), ledger=json.loads((R / 'LEDGER.json').read_text()),
                  snapshot=json.loads((R / 'snapshots' / 'compare.json').read_text())['result'],
                  files=len(lines), sha256sums=sha(sums))
    (R / 'FINAL_STATUS.json').write_text(json.dumps(status, indent=1), encoding='utf-8')
    print('FINAL', status['state'], 'files', len(lines), 'snapshot', status['snapshot'])


if __name__ == '__main__':
    main()
