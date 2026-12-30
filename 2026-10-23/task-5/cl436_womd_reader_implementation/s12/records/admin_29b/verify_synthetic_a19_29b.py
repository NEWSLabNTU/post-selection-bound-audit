"""Exercise the exact embedded read-only verifier without calling its site entry."""

import ast
import hashlib
import json
import re
from pathlib import Path


HERE = Path(__file__).resolve().parent
REQUEST = HERE / 'a19_241_admin_read_once.sh'
WRAPPER = HERE.parents[3] / 'cl131_post_seed2_tools/phase_b/ssh_log.py'


def sha(raw):
    return hashlib.sha256(raw).hexdigest()


def compare(case, observed, expected):
    print(json.dumps({'case': case, 'observed': observed, 'expected': expected}, sort_keys=True))
    if observed != expected:
        raise AssertionError(case)


def projection_case(verify, files, expected_files, name, expected_outcome):
    opened = []

    def read(rel):
        opened.append(rel)
        if rel not in files:
            raise FileNotFoundError
        return files[rel]

    try:
        result = verify(read)
    except verify.__globals__['Hold'] as exc:
        result = list(exc.args)
    observed = {'result': result, 'reads': opened}
    expected = {'result': expected_outcome, 'reads': list(expected_files)}
    compare(name, observed, expected)


def main():
    req = REQUEST.read_bytes()
    wrapper = WRAPPER.read_bytes()
    text = req.decode('ascii')
    parsed = ast.parse(wrapper)
    guards = {node.targets[0].id: ast.literal_eval(node.value.args[0])
              for node in parsed.body if isinstance(node, ast.Assign) and isinstance(node.targets[0], ast.Name)
              and node.targets[0].id in ('DENY', 'RM')}
    compare('wrapper_guards', [bool(re.search(pattern, text)) for pattern in guards.values()], [False, False])
    payload = req.split(b"<<'PY'\n", 1)[1].rsplit(b'\nPY\n', 1)[0]
    scope = {'__name__': 'local_fabricated_fixture'}
    exec(compile(payload, REQUEST.name, 'exec'), scope)

    seeds = (20261006, 20261007, 20261008)
    files = {}
    record = {
        'mode': 'real', 'run_root': '/home/thsxw/cl436_womd_reader/formal_dev35_evo20/run-root',
        'seed_order': list(seeds), 'recorded_by_seed': seeds[0], 'release_sha256': '1' * 64,
        'code_manifest_sha256': '2' * 64, 'push_commit': '3' * 40,
    }
    scope['EXPECTED_RELEASE'] = record.copy()
    files['run/RELEASE.json'] = json.dumps(record).encode()
    status = {}
    members = ('FINAL_IDS.json', 'INPUT_STATUS.json', 'SEED_AGGREGATES.json', 'ARM_GAINS.csv',
               'original/actions.csv', 'store_{seed}.npz', 'window_quantities.csv')
    for seed in seeds:
        manifest = ''.join(f'{"4"*64}  seed/{seed}/{m.format(seed=seed)}\n' for m in members).encode()
        status[str(seed)] = {'state': 'complete', 'products_sha256': sha(manifest)}
        files[f'seed/{seed}/SHA256SUMS.txt'] = manifest
    files['run/STATUS.json'] = json.dumps({'seeds': status}).encode()
    all_reads = ('run/RELEASE.json', 'run/STATUS.json', *(f'seed/{s}/SHA256SUMS.txt' for s in seeds))
    success = {'result': 'pass', 'run_release': 'matched', 'independent_handoff': 'unverified',
               'seeds': [{'seed': seed, 'state': 'complete', 'manifest_link': 'matched',
                          'member_entries': 'present'} for seed in seeds]}
    check = scope['verify']
    projection_case(check, files, all_reads, 'one_batch', success)
    projection_case(check, dict(files, **{'run/RELEASE.json': json.dumps(
        dict(record, code_manifest_sha256='5' * 64)).encode()}), all_reads[:1],
        'different_version', ['release_code_manifest_sha256', None])

    s = str(seeds[1])
    stopped = dict(status, **{s: dict(status[s], state='stopped')})
    projection_case(check, dict(files, **{'run/STATUS.json': json.dumps({'seeds': stopped}).encode()}),
                    all_reads[:3], 'seed_incomplete', ['seed_state', seeds[1]])
    different = dict(status, **{s: dict(status[s], products_sha256='6' * 64)})
    projection_case(check, dict(files, **{'run/STATUS.json': json.dumps({'seeds': different}).encode()}),
                    all_reads[:4], 'different_manifest_digest', ['manifest_digest', seeds[1]])
    target = f'seed/{s}/SHA256SUMS.txt'
    missing = files[target].replace(f'{"4"*64}  seed/{s}/ARM_GAINS.csv\n'.encode(), b'')
    adjusted = dict(status, **{s: dict(status[s], products_sha256=sha(missing))})
    projection_case(check, dict(files, **{'run/STATUS.json': json.dumps({'seeds': adjusted}).encode(),
                                        target: missing}),
                    all_reads[:4], 'missing_member_even_with_matching_digest', ['required_members', seeds[1]])
    compare('release_has_no_handoff_claim', success['independent_handoff'], 'unverified')

    try:
        scope['read_admin'](None, f'seed/{s}/ARM_GAINS.csv')
    except scope['Hold'] as exc:
        compare('protected_member_not_opened', list(exc.args), ['out_of_scope', None])
    else:
        raise AssertionError('allowlist did not stop before I/O')


if __name__ == '__main__':
    main()
