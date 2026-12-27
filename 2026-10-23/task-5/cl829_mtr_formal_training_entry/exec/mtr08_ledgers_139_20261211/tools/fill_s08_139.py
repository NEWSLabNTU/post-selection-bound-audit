"""Fill the seed-08 139 templates from a facts JSON into OUT_DIR (exclusive create); print digests. Local only.

usage: python -B fill_s08_139.py FACTS_JSON OUT_DIR
FACTS_JSON keys: attempt (aNNNN), run_sha256, checkpoint_sha256, checkpoint_name (epoch=040-b....ckpt),
source_receipt (text), runtime (/var/tmp/thsxw_mtr_womd08_139_YYYYMMDD).
"""
import hashlib
import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent.parent


def main():
    facts = json.loads(Path(sys.argv[1]).read_text(encoding='utf-8'))
    out = Path(sys.argv[2])
    assert re.fullmatch(r'a\d{4}', facts['attempt']), facts['attempt']
    for k in ('run_sha256', 'checkpoint_sha256'):
        assert re.fullmatch(r'[0-9a-f]{64}', facts[k]), k
    assert re.fullmatch(r'epoch=040-b[0-9a-f]{16}\.ckpt', facts['checkpoint_name']), facts['checkpoint_name']
    assert re.fullmatch(r'/var/tmp/thsxw_mtr_womd08_139_\d{8}', facts['runtime']), facts['runtime']
    keys = {'__ATTEMPT__': facts['attempt'], '__RUN_SHA__': facts['run_sha256'],
            '__CKPT_SHA__': facts['checkpoint_sha256'], '__CKPT_NAME__': facts['checkpoint_name'],
            '__SOURCE_RECEIPT__': facts['source_receipt'], '__RUNTIME__': facts['runtime']}
    out.mkdir(parents=True, exist_ok=True)
    for src, dst in (('womd_production_s08_139_TEMPLATE.py', 'production_s08.py'),
                     ('run_womd_s08_139_TEMPLATE.sh', 'run_s08.sh')):
        raw = (HERE / 'templates' / src).read_bytes()
        assert b'\r' not in raw, src
        text = raw.decode('utf-8')
        for k, v in keys.items():
            text = text.replace(k, v)
        left = [k for k in keys if k in text]
        assert not left, (src, left)
        data = text.encode('utf-8')
        with (out / dst).open('xb') as handle:
            handle.write(data)
        print(hashlib.sha256(data).hexdigest(), out / dst)


if __name__ == '__main__':
    main()
