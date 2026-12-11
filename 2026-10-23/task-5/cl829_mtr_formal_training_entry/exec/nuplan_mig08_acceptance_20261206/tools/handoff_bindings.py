"""Check the digests named in HANDOFF_CL829_A0002.md's claims block (observed vs expected)."""
import hashlib
import sys
from pathlib import Path

T5 = Path(r'D:\Codex\2026-10-23\task-5')
HANDOFF = T5 / 'cl829_mtr_formal_training_entry/exec/records/nuplan_142_formal06_run/a0002/HANDOFF_CL829_A0002.md'


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest() if path.is_file() else 'missing'


def main():
    print(f'HANDOFF sha256={sha(HANDOFF)}')
    lines = HANDOFF.read_text(encoding='utf-8').splitlines()
    rows = [s for s in lines if s.startswith('C') and ' | sha | ' in s]
    bad = 0
    for row in rows:
        cid, _, rel, want = [x.strip() for x in row.split('|')]
        got = sha(T5 / rel)
        ok = got == want
        bad += not ok
        print(f'{cid} {rel} observed={got} expected={want} {"MATCH" if ok else "DIFF"}')
    print(f'TOTAL rows={len(rows)} diff={bad}')
    return 1 if bad else 0


if __name__ == '__main__':
    sys.exit(main())
