"""Verify this local source repair and write the replacement manifests. No A code is run."""
import ast
import hashlib
import json
from pathlib import Path, PurePosixPath
import re


HERE = Path(__file__).resolve().parent
WORKSPACE = HERE.parents[4]
DEV34 = WORKSPACE / 'cl436_womd_reader_implementation/s12/records/cl875_a_prep/candidate/dev34'
DEV35 = WORKSPACE / 'cl436_womd_reader_implementation/s12/records/cl885_candidate_and_A/candidate/dev35'
HOST_COMPARATOR = 'exec/dev34_comparator.py'
R2_PACKET = HERE / 'A_EXECUTABLE_RELEASE_DEV35_r2.md'
R2_PASS = HERE / 'CLAIMS_A_EXECUTABLE_RELEASE_DEV35_r2.txt'

# Each entry is the expected number of path-writing call sites in the pinned generator.
WRITERS = {
    'make_cohort': 14, 'make_cl429': 4, 'make_population': 2,
    'make_stage_a': 1, 'make_noise_and_gates': 25, 'make_receipts': 1,
}
RELOCATED = {
    'truth/STANDIN_TRUTH.npz': 'adapter/ADAPTER.npz',
    'noise/w1/gates/GATE_PSEUDOTRUTH.json': 'noise/w1/gates/GATE_PSEUDO_REFERENCE.json',
    'noise/w2/gates/GATE_PSEUDOTRUTH.json': 'noise/w2/gates/GATE_PSEUDO_REFERENCE.json',
}


def sha(file):
    digest = hashlib.sha256()
    with file.open('rb') as handle:
        for block in iter(lambda: handle.read(1024 * 1024), b''):
            digest.update(block)
    return digest.hexdigest()


def json_text(obj):
    return json.dumps(obj, indent=2, sort_keys=True) + '\n'


def generator_audit():
    source = (DEV34 / 'standin/cohort.py').read_text(encoding='utf-8')
    tree = ast.parse(source)
    functions = {n.name: n for n in tree.body if isinstance(n, ast.FunctionDef)}
    calls = {}
    for name, expected in WRITERS.items():
        sites = sorted((node for node in ast.walk(functions[name]) if isinstance(node, ast.Call)
                        and isinstance(node.func, ast.Name) and node.func.id in {'put', 'jput', 'fput'}),
                       key=lambda node: (node.lineno, node.col_offset))
        assert len(sites) == expected, (name, expected, len(sites))
        calls[name] = [{'line': n.lineno, 'call': n.func.id, 'path_expression': ast.unparse(n.args[0]),
                        **({'leaf_expression': ast.unparse(n.args[1])} if n.func.id == 'jput' else {})}
                       for n in sites]

    common = ast.parse((HERE / 'a_exec_common.py').read_bytes())
    denied = next(node.value.args[0].value for node in common.body
                  if isinstance(node, ast.Assign) and node.targets[0].id == 'DENIED')
    for original, target in RELOCATED.items():
        p = PurePosixPath(target)
        assert not p.is_absolute() and '..' not in p.parts and not re.search(denied, target, re.I)
        assert re.search(denied, original, re.I)

    # Both unchanged readers consume the configured path and digest, independently of the leaf name.
    assert sha(DEV34 / 'womdr/receipts.py') == sha(DEV35 / 'womdr/receipts.py')
    return calls


def main():
    pin = sha(R2_PACKET)
    prior = R2_PASS.read_text(encoding='utf-8')
    assert f'draft sha256 after fill: {pin}' in prior and prior.splitlines()[-1] == 'RESULT: PASS'
    target = HERE / 'dev34_comparator_r3.py'
    old = HERE / 'dev34_comparator.py'
    old_tree = ast.parse(old.read_bytes())
    new_tree = ast.parse(target.read_bytes())
    for a, b in zip(old_tree.body, new_tree.body):
        if isinstance(a, ast.FunctionDef) and a.name == 'make_fixture':
            assert isinstance(b, ast.FunctionDef) and b.name == a.name
        else:
            assert ast.dump(a) == ast.dump(b)
    assert len(new_tree.body) == len(old_tree.body)
    calls = generator_audit()

    bundle = json.loads((HERE / 'TRANSFER_MAP.json').read_bytes())
    old_manifest = (HERE / 'TOOLS_SHA256SUMS.txt').read_text(encoding='ascii').splitlines()
    assert old_manifest == [row['sha256'] + '  ' + row['target'] for row in bundle['files']]
    assert len(bundle['files']) == 20
    for row in bundle['files']:
        assert sha(WORKSPACE / row['workspace_source']) == row['sha256']
        if row['target'] == HOST_COMPARATOR:
            assert row['sha256'] == sha(old) and row['sha256'] in R2_PACKET.read_text(encoding='utf-8')
            row.update(workspace_source=target.relative_to(WORKSPACE).as_posix(), sha256=sha(target))
    assert sum(row['target'] == HOST_COMPARATOR for row in bundle['files']) == 1

    archive = DEV35.with_suffix('.tar')
    accepted = 'c2c407d71645e205cc03079e24e3e48a199d9089a48c16419fca93015d6acd4b'
    assert sha(archive) == accepted
    docs = {
        'TOOLS_SHA256SUMS_r3.txt': ''.join(row['sha256'] + '  ' + row['target'] + '\n' for row in bundle['files']),
        'TRANSFER_MAP_r3.json': json_text(bundle),
        'LOCAL_STATIC_RECEIPT_r3.json': json_text({
            'status': 'pass', 'mode': 'source AST and SHA-256', 'candidate_sha256': accepted,
            'r2_packet_sha256': pin, 'r2_pass_sha256': sha(R2_PASS), 'verifier_sha256': sha(Path(__file__)),
            'previous_comparator_sha256': sha(old), 'replacement_comparator_sha256': sha(target),
            'manifest_rows': len(bundle['files']), 'changed_targets': [HOST_COMPARATOR],
            'permitted_relocations': RELOCATED, 'generator_write_sites': calls,
            'generator_sha256': sha(DEV34 / 'standin/cohort.py'),
            'reader_receipts_sha256': sha(DEV34 / 'womdr/receipts.py'),
            'fixture_invocations': 0, 'candidate_rebuilds': 0, 'host_operations': 0,
        }),
    }
    for name, body in docs.items():
        with (HERE / name).open('xb') as out:
            out.write(body.encode('ascii'))
    print(json_text({name: sha(HERE / name) for name in docs}), end='')


if __name__ == '__main__':
    main()
