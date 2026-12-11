"""Save the files a seed-07/08 stage call returned (CL829_S0708_FILES line) into a new local folder (r1, 2026-12-08 19:3x).

usage: python -B save_stage_files.py STAGE_N OUT_DIR
Checks each file's SHA-256 against the line, writes them (exclusive create) and prints name, bytes, digest.
Needed by the next recovery's base facts (old_receipt_local) and as the local copy of the configs the attempt runs under.
"""
import base64
import hashlib
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
T5 = next(p for p in HERE.parents if (p / 'cl131_post_seed2_tools').is_dir())


def main():
    n, out = sys.argv[1], Path(sys.argv[2])
    stdout = T5 / ('cl131_post_seed2_tools/phase_b/ssh_log/%04d_10.4.42.241/stdout.txt' % int(n))
    line, = [l for l in stdout.read_text(encoding='utf-8').splitlines() if l.startswith('CL829_S0708_FILES ')]
    out.mkdir(parents=False, exist_ok=False)
    for f in json.loads(line.split(' ', 1)[1]):
        raw = base64.b64decode(f['base64'])
        assert hashlib.sha256(raw).hexdigest() == f['sha256'] and len(raw) == f['bytes'], f['name']
        with (out / f['name']).open('xb') as handle:
            handle.write(raw)
        print(f['name'], len(raw), f['sha256'])


if __name__ == '__main__':
    main()
