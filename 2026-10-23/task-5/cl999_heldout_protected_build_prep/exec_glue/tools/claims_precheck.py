"""Own pre-check of a report's ```claims block (sha / line / output rows), before the owner's commit gate runs.
Not the commit gate: it only re-computes what each row states, so a wrong row is found before delivery.
usage: python -I -B tools/claims_precheck.py REPORT.md      (prints only)
"""
import hashlib
import re
import sys
from pathlib import Path

T5 = Path(__file__).resolve().parents[3]


def resolve(text):
    text = text.strip()
    if text.startswith('T5\\'):
        return T5.joinpath(*text[3:].split('\\'))
    return Path(text)


def main(report):
    sys.stdout.reconfigure(errors='backslashreplace')
    body = Path(report).read_text(encoding='utf-8')
    block = re.search(r'```claims\n(.*?)\n```', body, re.S)
    if not block:
        print('no claims block'); return 1
    bad = 0
    tags_in_text = set(re.findall(r'\[([CN]\d+[a-z]?)\]', body[:block.start()]))
    rows = {}
    for line in block.group(1).splitlines():
        parts = [p.strip() for p in line.split(' | ')]
        tag, kind = parts[0], parts[1]
        rows[tag] = parts
        if kind in ('nocode', 'nonacceptance'):
            print(tag, kind, 'NOTE'); continue
        path = resolve(parts[2])
        if not path.is_file():
            print(tag, 'MISSING', path); bad += 1; continue
        data = path.read_bytes()
        if kind == 'sha':
            ok = hashlib.sha256(data).hexdigest() == parts[3]
        elif kind == 'line':
            lines = data.decode('utf-8', errors='replace').splitlines()
            n = int(parts[3])
            want = re.fullmatch(r'contains "(.*)"', parts[4]).group(1)
            ok = 0 < n <= len(lines) and want in lines[n - 1]
        elif kind == 'output':
            pattern = re.fullmatch(r'regex (.*)', parts[3]).group(1)
            count = int(re.fullmatch(r'exactly (\d+)', parts[4]).group(1))
            found = sum(1 for ln in data.decode('utf-8', errors='replace').splitlines() if re.search(pattern, ln))
            ok = found == count
        else:
            ok = False
        bad += not ok
        print(tag, kind, 'MATCH' if ok else 'MISMATCH', path.name)
    unused = sorted(set(rows) - tags_in_text)
    undefined = sorted(tags_in_text - set(rows))
    print('rows', len(rows), 'unused rows', unused, 'tags without a row', undefined)
    bad += len(undefined)
    print('PRECHECK', 'PASS' if not bad else f'FAIL {bad}')
    return 1 if bad else 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1]))
