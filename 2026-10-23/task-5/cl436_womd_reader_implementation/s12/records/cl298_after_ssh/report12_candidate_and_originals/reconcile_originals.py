"""Reconcile C08 source-backed receipts with the pinned dev33 engineering records."""
import ast
import datetime as dt
import hashlib
import json
from pathlib import Path
import re
import sys

HERE = Path(__file__).resolve().parent
S12 = HERE.parents[2]
PREVIOUS = HERE.parent / 'report12_readback'
REQ = Path('originals')
CONFLICTS = []
GAPS = []
COUNT = 0
DATA = {}


def sha(data):
    return hashlib.sha256(data).hexdigest()


def compare(label, observed, expected):
    global COUNT
    COUNT += 1
    print(f'{label} | observed {observed!r} | expected {expected!r}', flush=True)
    if observed != expected:
        CONFLICTS.append(label)
    return observed == expected


def text(path):
    return path.read_bytes().decode('utf-8')


def value(rx, body):
    matches = re.findall(rx, body, re.M)
    if len(matches) != 1:
        raise ValueError(f'one match required for {rx!r}, found {len(matches)}')
    return matches[0]


def once(path, obj):
    with path.open('x', encoding='utf-8', newline='\n') as f:
        json.dump(obj, f, sort_keys=True, indent=2)
        f.write('\n')


def source_pins():
    files = {
        S12 / 'records/SSH_r18_state_at_t33s_stop.txt': '6535ddaffcb6201f81cad08d48868525e3a09636f6ff76571870c6aff6c79aa2',
        S12 / 'records/POLL_20261123_093829.txt': 'd05acd79d2515b654127a17bdb2d37765cfa89ddfc4b3530d9ca6df5be14e105',
        S12 / 'remote/master33.sh': '76486414889187834bb67e58e3567022ff57c38661f118626f6d9c1e19e640a4',
        S12 / 'tests/t33_t3.py': 'eb3adda6bacb0ace25660f7844bfbb75b118b6f9a72de3cd39f9bfdb1bad5073',
        S12 / 'tests/t33_check11.py': 'acf83fa0672aa1cc2c0008781296599143b2aa4b3dcaa561dac08fb447a7c670',
        PREVIOUS / 'VERIFIED_SUMMARY.json': '3b61cfe25e5979956f54909b76608870543bc85b8852ca146368e9e1df4e6df7',
    }
    for path, digest in files.items():
        compare('premise SHA: ' + path.name, sha(path.read_bytes()), digest)
    if CONFLICTS:
        raise ValueError('pinned input mismatch')


def historical_metadata(path):
    listing = text(S12 / 'records/SSH_r18_state_at_t33s_stop.txt')
    prefix = 'f (\\d+) (\\S+) '
    rows = re.findall(r'^' + prefix + re.escape(path) + r'\r*$', listing, re.M)
    if not rows:
        return None
    size, when = rows[0]
    stamp, fraction = when.replace('_', 'T').split('.')
    taipei = dt.timezone(dt.timedelta(hours=8))
    seconds = int(dt.datetime.fromisoformat(stamp).replace(tzinfo=taipei).timestamp())
    return int(size), seconds * 10**9 + int(fraction[:9].ljust(9, '0'))


def load_bodies(receipt):
    bodies = {}
    for path, row in receipt['artifacts'].items():
        if row.get('status') == 'missing':
            GAPS.append(path)
            continue
        match = historical_metadata(path)
        if match:
            compare(f'{path} historic #2403 size and mtime_ns', (row['size'], row['before']['mtime_ns']), match)
        else:
            print(f'{path} | no independent historical size/mtime at listing depth', flush=True)
        if 'local' in row:
            body = (HERE / REQ / path).read_bytes()
            compare(f'{path} local SHA', sha(body), row['sha256'])
            bodies[path] = body.decode('utf-8')
    return bodies


def keeper(body, heading, n, history):
    lines = body.splitlines()
    total = f'## {heading}: compared {n}, failed 0'
    compare(f'{heading} original total', lines[-1], total)
    compare(f'{heading} historical total match', sum(line.strip() == total for line in history.splitlines()), 1)
    checks = [line[5:] for line in lines if line.startswith('ok   ')]
    compare(f'{heading} success and failure lines',
            (len(checks), sum(line.startswith('FAIL') for line in lines)), (n, 0))
    return checks


def t1(bodies, history):
    evidence = bodies.get('t1/rehearsal_real/REHEARSAL_EVIDENCE.json')
    check = bodies.get('out/t1_check.txt')
    time = bodies.get('t1/rehearsal.time')
    checks = keeper(check, 'T1, the 24 rehearsal items on dev32', 28, history) if check is not None else None
    if evidence is not None:
        ev = json.loads(evidence)
        named = ev['checks']
        compare('T1 original evidence count and values', (len(named), all(v is True for v in named.values())),
                (23, True))
        DATA['t1_rehearsal_checks'] = named
        if checks is not None:
            actual_names = {line for line in checks if line.startswith('item rehearsal_')}
            expected_names = {f'item rehearsal_{name}' for name in named}
            compare('T1 observed check lines vs evidence names, plus timer rc',
                    sorted(actual_names), sorted(expected_names | {'item rehearsal_rc0'}))
            for field in ('data', 'A', 'B'):
                compare(f'T1 check {field} note matches original JSON', json.loads(value(rf'^note {field} (.*)$', check)),
                        ev[field])
    if checks is not None:
        compare('T1 additional comparison names', [line.split(' | ', 1)[0] for line in checks[-4:]], [
            'number of items', 'against stored dev29: names, data, counts of A, categories of B, access records',
            'rehearsal release carries the projection-sign identity', 'rehearsal release binds freeze record and amendment',
        ])
        DATA['t1_producer_items'] = [line.split(' | ', 1)[0] for line in checks]
    if time is not None:
        command = value(r'^\s*Command being timed: (.*)$', time)
        compare('T1 timer has dev33 rehearsal package and root', (
            '-m standin.rehearse_real' in command,
            '/home/thsxw/cl436_womd_reader/t33s/t1/rehearsal_real' in command,
            '/home/thsxw/cl436_womd_reader/dev_33' in command,
        ), (True, True, True))
        compare('T1 timer exit status', int(value(r'^\s*Exit status: (\d+)$', time)), 0)
        kib = int(value(r'^\s*Maximum resident set size \(kbytes\): (\d+)$', time))
        DATA['t1_peak'] = {'kib': kib, 'bytes': kib * 1024}
        if checks is not None:
            compare('T1 checker reported peak versus timer bytes', int(value(r'^note process peak bytes (\d+)$', check)),
                    DATA['t1_peak']['bytes'])


def expected_cases():
    harness = ast.parse(text(S12 / 'tests/t33_t3.py'))
    names = {'SEEDS', 'OK', 'GONE', 'GOOD', 'NO_IMPORT', 'BAD_DIGEST', 'QUIET', 'CASES'}
    nodes = [node for node in harness.body if
             (isinstance(node, ast.Assign) and isinstance(node.targets[0], ast.Name) and node.targets[0].id in names)
             or (isinstance(node, ast.FunctionDef) and node.name in {'hook_child', 'joint_child'})]
    pure = {'__builtins__': {'dict': dict}}
    exec(compile(ast.Module(body=nodes, type_ignores=[]), 'pinned case definitions', 'exec'), pure)
    return pure['CASES']


def t3(bodies, history):
    check = bodies.get('out/t3.txt')
    checks = keeper(check, 'T3, rehearsal of the pre-access self-check, revision 2', 32, history) if check is not None else None
    cases = expected_cases()
    DATA['t3_cases'] = {}
    if checks is not None:
        DATA['t3_producer_items'] = checks
    for name, spec in cases.items():
        path = 't3/' + name + '.json'
        body = bodies.get(path)
        if body is None:
            continue
        obj = json.loads(body.strip().splitlines()[-1])
        compare(name + ' top-level verdict, category and phases', (obj['pass'], obj['category'], sorted(obj['phases'])),
                (spec['rc'] == 0, None, sorted(spec['phases'])))
        opened = {}
        for phase, expected in spec['phases'].items():
            sample = dict(obj['phases'][phase])
            opened[phase] = sample.pop('opened')
            compare(name + ' ' + phase + ' original fields vs predeclared expectations', sample, expected)
            compare(name + ' ' + phase + ' audit observed opens', type(opened[phase]) is int and opened[phase] > 0, True)
            if checks is not None:
                compare(name + ' ' + phase + ' producer logged the positive audit count',
                        sum(line == f'{name} | {phase} | the open audit saw files: {opened[phase]}' for line in checks), 1)
                rendered = json.dumps(sample, ensure_ascii=False, sort_keys=True, default=str)
                rendered = rendered if len(rendered) <= 420 else rendered[:420] + '...'
                compare(name + ' ' + phase + ' producer fields vs raw JSON',
                        sum(line == f'{name} | {phase} | expected and actual {rendered}' for line in checks), 1)
        if checks is not None:
            for label, rendered in [('return code', str(spec['rc'])), ('verdict', json.dumps(obj['pass'])),
                                    ('the check itself ran', 'null'), ('children', json.dumps(sorted(obj['phases'])))]:
                compare(f'{name} producer {label}',
                        sum(line == f'{name} | {label} | expected and actual {rendered}' for line in checks), 1)
        DATA['t3_cases'][name] = {'joint_core': obj['phases']['joint']['joint_core'],
                                 'joint_wording': obj['phases']['joint']['joint_wording'],
                                 'pass': obj['pass'], 'opened': opened}


def budget(bodies, receipt):
    prior = json.loads((PREVIOUS / 'VERIFIED_SUMMARY.json').read_bytes())
    expected = prior['budget']
    high = {key: max(row['maxrss'], row['process_phase']['peak_upper']) for key, row in prior['memory'].items()}
    compare('prior independent RUN peak basis', high, expected['peaks'])
    provider = DATA.get('t1_peak', {}).get('bytes')
    if provider is not None:
        compare('provider primary bytes vs stored downstream value', provider, expected['provider_peak'])
    release = bodies.get('out/release_overhead.txt')
    release_data = json.loads(release.strip().splitlines()[-1]) if release is not None else None
    layout = receipt['artifacts']['layout.json'].get('prenative')
    if release_data is not None:
        compare('release primary measurement fields', sorted(release_data), ['file_bytes', 'held', 'peak_increase', 'scenes'])
        compare('release primary peak increase vs stored downstream value', release_data['peak_increase'],
                expected['release_bytes'])
        DATA['release_measurement'] = release_data
    if layout is not None:
        compare('layout source count vs prior scale assertion', layout,
                int(re.search(r'(\d+)$', prior['release_scale_check']).group(1)))
        DATA['layout_prenative'] = layout
    if layout is not None and release_data is not None:
        compare('independent same-run release/layout count agreement', release_data['scenes'], layout)
    if provider is not None and release_data is not None:
        seed = max(v for k, v in high.items() if k != 'joint')
        seed_sum = seed + provider + release_data['peak_increase']
        gib = 1 << 30
        top = max(seed_sum, high['joint'])
        amount = ((5 * top + 4 * gib - 1) // (4 * gib)) * gib
        compare('recomputed seed sum', seed_sum, expected['seed_with_provider_and_release'])
        compare('budget from primary overheads and verified process peaks', amount, expected['ram_bytes'])
        DATA['ram_bytes'] = amount


def main():
    source_pins()
    receipt = json.loads((HERE / 'ORIGINALS_RECEIPT.json').read_bytes())
    history = text(S12 / 'records/POLL_20261123_093829.txt')
    compare('original dev33 part-2 mark', 'present t33s/PART2_DONE' in history, True)
    for step in ('t1_run', 't1_check', 'config_smoke', 'release_overhead', 't3'):
        compare(f'original dev33 part-2 {step} rc observation',
                len(re.findall(rf' end {step} rc 0\r*$', history, re.M)), 1)
    bodies = load_bodies(receipt)
    for step in (t1, t3, budget):
        if CONFLICTS:
            break
        try:
            step(bodies, receipt if step is budget else history)
        except (ValueError, KeyError, TypeError, IndexError) as error:
            CONFLICTS.append(f'{step.__name__}: {type(error).__name__}: {error}')
    once(HERE / 'RECONCILED.json', dict(observations=DATA, comparisons=COUNT, conflicts=CONFLICTS, missing=GAPS))
    print(f'COMPARISONS {COUNT}; CONFLICTS {len(CONFLICTS)}; MISSING {len(GAPS)}', flush=True)
    return 1 if CONFLICTS else 0


if __name__ == '__main__':
    sys.exit(main())
