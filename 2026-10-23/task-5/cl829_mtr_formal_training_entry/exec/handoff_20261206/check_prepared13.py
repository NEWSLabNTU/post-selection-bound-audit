"""Materialize the files returned by the a0013 stage call (#N) and compare them with the a0012 package (#6181).

Prints every changed JSON path between the a0012 and a0013 documents, so the change can be checked to be only the
new attempt identity, the a0012 parent root/verification root, restart/registration/application bindings and the
resume origin. Writes recovery13/observed/N/ (new directory). Same as check_prepared12.py, one attempt later.

usage: python -B check_prepared13.py N
"""
import base64, hashlib, json, sys
from pathlib import Path

N = sys.argv[1]
assert N.isdecimal()
HERE = Path(__file__).resolve().parent
T5 = next(p for p in HERE.parents if (p / 'cl131_post_seed2_tools').is_dir())
STDOUT = T5 / ('cl131_post_seed2_tools/phase_b/ssh_log/%s_10.4.42.241/stdout.txt' % N)
OLD = HERE / 'recovery12/observed/6181'
NEW = HERE / 'recovery13/observed' / N


def diff(a, b, path=''):
    out = []
    if isinstance(a, dict) and isinstance(b, dict):
        for k in sorted(set(a) | set(b)):
            if k not in a:
                out.append(('added', path + '/' + k, b[k]))
            elif k not in b:
                out.append(('removed', path + '/' + k, a[k]))
            else:
                out += diff(a[k], b[k], path + '/' + k)
    elif isinstance(a, list) and isinstance(b, list) and len(a) == len(b):
        for i, (x, y) in enumerate(zip(a, b)):
            out += diff(x, y, path + '[%d]' % i)
    elif a != b:
        out.append(('changed', path, {'old': a, 'new': b}))
    return out


def main():
    line, = [l for l in STDOUT.read_text(encoding='utf-8').splitlines() if l.startswith('CL829_CUDA_FILES ')]
    files = json.loads(line.split(' ', 1)[1])
    NEW.mkdir(parents=True, exist_ok=False)
    for item in files:
        raw = base64.b64decode(item['base64'], validate=True)
        assert hashlib.sha256(raw).hexdigest() == item['sha256'] and len(raw) == item['bytes']
        (NEW / item['name']).write_bytes(raw)
        print('RETURNED', item['name'], item['bytes'], item['sha256'])
    (NEW / 'RETURNED_FILES.json').write_text(json.dumps([{k: v for k, v in i.items() if k != 'base64'} for i in files], indent=2) + '\n', encoding='utf-8')
    for item in files:
        name = item['name']
        a = json.loads((OLD / name).read_bytes())
        b = json.loads((NEW / name).read_bytes())
        changes = diff(a, b)
        print('==', name, len(changes), 'changed paths')
        for kind, path, value in changes:
            print(' ', kind, path, json.dumps(value, sort_keys=True)[:400])


if __name__ == '__main__':
    main()
