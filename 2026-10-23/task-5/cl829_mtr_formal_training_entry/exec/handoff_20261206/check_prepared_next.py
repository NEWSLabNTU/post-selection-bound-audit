"""Generic check_prepared13.py + check_prepared13_roots.py (night watch 2026-12-07): materialize the files returned by
the attempt-N stage call into recovery<N>/observed/<call>/ and compare them with the attempt-(N-1) stage return.
usage: python -B check_prepared_next.py files N OLD_STAGE_CALL NEW_STAGE_CALL [OBSERVED_ROOT]
       python -B check_prepared_next.py roots N OLD_STAGE_CALL NEW_STAGE_CALL [OBSERVED_ROOT]
OBSERVED_ROOT defaults to recovery<N>/observed (another root only for self-tests). Output format equals the
attempt-13 scripts, so CHECK_PREPARED13_1.txt / CHECK_PREPARED13_ROOTS_1.txt are reproducible.
"""
import base64, hashlib, json, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
T5 = next(p for p in HERE.parents if (p / 'cl131_post_seed2_tools').is_dir())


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
    mode, N, c_old, c_new = sys.argv[1], int(sys.argv[2]), sys.argv[3], sys.argv[4]
    assert c_old.isdecimal() and c_new.isdecimal()
    OLD = HERE / ('recovery%d/observed' % (N - 1)) / c_old
    NEW = (Path(sys.argv[5]) if len(sys.argv) > 5 else HERE / ('recovery%d/observed' % N)) / c_new
    if mode == 'files':
        stdout = T5 / ('cl131_post_seed2_tools/phase_b/ssh_log/%s_10.4.42.241/stdout.txt' % c_new)
        line, = [l for l in stdout.read_text(encoding='utf-8').splitlines() if l.startswith('CL829_CUDA_FILES ')]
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
            changes = diff(json.loads((OLD / name).read_bytes()), json.loads((NEW / name).read_bytes()))
            print('==', name, len(changes), 'changed paths')
            for kind, path, value in changes:
                print(' ', kind, path, json.dumps(value, sort_keys=True)[:400])
    elif mode == 'roots':
        old = json.loads((OLD / 'MTR_WOMD_S20261006_NAS.json').read_bytes())
        new = json.loads((NEW / 'MTR_WOMD_S20261006_NAS.json').read_bytes())
        for key in ('parent_roots', 'verification_roots'):
            a, b = old['fields'][key]['value'], new['fields'][key]['value']
            print(key, 'old', len(a), 'new', len(b), 'prefix_equal', b[:len(a)] == a, 'added', json.dumps(b[len(a):]))
        ro = json.loads((OLD / 'restart_s20261006_nas.json').read_bytes())
        rn = json.loads((NEW / 'restart_s20261006_nas.json').read_bytes())
        print('replica_migration_equal', ro['replica_migration'] == rn['replica_migration'], 'basis_equal', ro['basis'] == rn['basis'])
    else:
        raise SystemExit('mode must be files or roots')


if __name__ == '__main__':
    main()
