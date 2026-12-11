"""Fills STAGE_B2_REPORT.md: the evidence-file SHA table and the full server text of vehicle_parameters.py (from
evidence/vehicle_parameters.py.server, whose SHA is checked against the B-2 stdout)."""
import hashlib
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
EV = HERE / 'evidence'
REPORT = HERE / 'STAGE_B2_REPORT.md'


def sha(p): return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def main():
    rows = [json.loads(l) for l in (EV / 'stdout.jsonl').read_text(encoding='utf-8').splitlines() if l.startswith('{')]
    full = next(r for r in rows if r['kind'] == 'vehicle_parameters_full')
    raw = (EV / 'vehicle_parameters.py.server').read_bytes()
    assert sha(EV / 'vehicle_parameters.py.server') == full['sha256'] == 'abef0f3869261467dec6d5641d0554efe99d9314d0338ccc77cbc6be9b3705d5'
    assert raw.decode('utf-8') == full['text'] and '```' not in full['text']
    ev = ['| 文件 | 字节 | SHA-256 |', '|---|---:|---|']
    for p in sorted(EV.iterdir()):
        ev.append('| `stage_b2\evidence\%s` | %s | `%s` |' % (p.name, format(p.stat().st_size, ','), sha(p)))
    ev.append('| `stage_b2\fill_stage_b2_report.py` | %s | `%s` |' % (format(Path(__file__).stat().st_size, ','), sha(__file__)))
    text = REPORT.read_text(encoding='utf-8')
    for mark, value in (('<!-- EVIDENCE -->', '\n'.join(ev)), ('<!-- FULLTEXT -->', '```python\n' + full['text'].rstrip('\n') + '\n```')):
        assert text.count(mark) == 1, mark
        text = text.replace(mark, value)
    REPORT.write_text(text, encoding='utf-8')
    print(json.dumps({'report': str(REPORT), 'sha256': sha(REPORT)}))


if __name__ == '__main__':
    main()
