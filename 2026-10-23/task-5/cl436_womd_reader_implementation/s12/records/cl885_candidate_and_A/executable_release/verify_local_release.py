"""Build the local transfer manifests without loading or running any A code."""
import ast
import hashlib
import json
from pathlib import Path


WORK = Path(__file__).resolve().parents[5]
OUT = Path(__file__).resolve().parent
SOURCES = {
    "exec/a_exec_common.py": "cl436_womd_reader_implementation/s12/records/cl885_candidate_and_A/executable_release/a_exec_common.py",
    "exec/prepare_a.py": "cl436_womd_reader_implementation/s12/records/cl885_candidate_and_A/executable_release/prepare_a.py",
    "exec/observe_241.py": "cl436_womd_reader_implementation/s12/records/cl885_candidate_and_A/executable_release/observe_241.py",
    "exec/launch_a.py": "cl436_womd_reader_implementation/s12/records/cl885_candidate_and_A/executable_release/launch_a.py",
    "exec/check_r5_cases.py": "cl436_womd_reader_implementation/s12/records/cl885_candidate_and_A/executable_release/check_r5_cases.py",
    "exec/cases_r5.json": "cl436_womd_reader_implementation/s12/records/cl885_candidate_and_A/executable_release/cases_r5.json",
    "exec/dev34_comparator.py": "cl436_womd_reader_implementation/s12/records/cl885_candidate_and_A/executable_release/dev34_comparator.py",
    "exec/compare_arm_choice.py": "cl436_womd_reader_implementation/s12/records/cl885_candidate_and_A/executable_release/compare_arm_choice.py",
    "base/import_walk.py": "cl436_womd_reader_implementation/s12/records/cl875_a_prep/import_walk.py",
    "base/check_a_inputs.py": "cl436_womd_reader_implementation/s12/records/cl875_a_prep/check_a_inputs.py",
    "base/generate_a_inputs.py": "cl436_womd_reader_implementation/s12/records/cl875_a_prep/generate_a_inputs.py",
    "base/check_a_staging.py": "cl436_womd_reader_implementation/s12/records/cl875_a_prep/check_a_staging.py",
    "base/check_a_outputs.py": "cl436_womd_reader_implementation/s12/records/cl875_a_prep/check_a_outputs.py",
    "r2/a_output_review.py": "cl436_womd_reader_implementation/s12/records/cl875_a_prep_r2/a_output_review.py",
    "r3/build_a_release.py": "cl436_womd_reader_implementation/s12/records/cl875_a_prep_r3/build_a_release.py",
    "r3/a_control.py": "cl436_womd_reader_implementation/s12/records/cl875_a_prep_r3/a_control.py",
    "r3/extract_a_s0.py": "cl436_womd_reader_implementation/s12/records/cl875_a_prep_r3/extract_a_s0.py",
    "dev35/check_a_endpoint_receipts.py": "cl436_womd_reader_implementation/s12/records/cl885_candidate_and_A/check_a_endpoint_receipts.py",
    "preaccess/s1_prepare_check_r2.py": "cl436_womd_reader_implementation/s12/preaccess/s1_prepare_check_r2.py",
    "exec/wording_r5.json": "cl436_womd_reader_implementation/s12/records/cl885_candidate_and_A/executable_release/wording_r5.json"
}
EXISTING = {
    "review": "cl436_womd_reader_implementation/s12/records/cl885_candidate_and_A/A_RELEASE_REVIEW_PACKET_DEV35.md",
    "review_pass": "cl436_womd_reader_implementation/s12/records/cl885_candidate_and_A/CLAIMS_A_RELEASE_REVIEW_PACKET_DEV35.txt",
    "signed": "cl436_womd_reader_implementation/s12/records/cl879_merged_amendment/SPEC_WOMD_READER_AMENDMENT_02_r5_CL884_SIGNATURE_CANDIDATE.md",
    "dev34": "cl436_womd_reader_implementation/s12/records/cl875_a_prep/candidate/dev34.tar",
    "dev34_members": "cl436_womd_reader_implementation/s12/records/cl875_a_prep/candidate/dev34.tar.sha256",
    "dev35": "cl436_womd_reader_implementation/s12/records/cl885_candidate_and_A/candidate/dev35.tar",
    "dev35_members": "cl436_womd_reader_implementation/s12/records/cl885_candidate_and_A/candidate/dev35.tar.sha256",
    "dev35_diff": "cl436_womd_reader_implementation/s12/records/cl885_candidate_and_A/candidate/dev35_vs_dev34.diff",
    "r6": "cl436_womd_reader_implementation/s12/src/SECTION_12_ITEMS_A_TO_F_r6.md",
    "b_release": "cl871_handoff_autobot_womd_access_review/RELEASE_B_241_AND_R3_RULINGS.md",
    "wording": "cl436_womd_reader_implementation/s12/records/cl885_candidate_and_A/candidate/dev35/governing/projection_sign/ADDENDUM_PROJECTION_SIGN_CONFIRMATORY_v0_10_CANDIDATE.md"
}
EXPECTED = {
    'dev35': 'c2c407d71645e205cc03079e24e3e48a199d9089a48c16419fca93015d6acd4b',
    'dev34': 'b7777a7916129f632863bd9d16067c01054069a46f1ded9c67981c009ea7b815',
    'signed': '3f0745eabdc85201bdd2d833b28a21a1702727a2d9195341272537e0ceca26d1',
    'wording': '3c21d155441b2d16d8fffd126ebc53399ba2f19e590f5030b319d6536d53e57b',
}


def sha(p):
    h = hashlib.sha256()
    with p.open('rb') as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b''):
            h.update(chunk)
    return h.hexdigest()


def json_text(obj):
    return json.dumps(obj, indent=2, sort_keys=True, ensure_ascii=True) + '\n'


def work():
    fn = OUT / 'LOCAL_STATIC_RECEIPT.json'
    static = json.loads(fn.read_bytes())
    for name, loc in EXISTING.items():
        have = sha(WORK / loc)
        assert have == static['existing'][name]['sha256']
        if name in EXPECTED:
            assert have == EXPECTED[name]
    prior = (WORK / EXISTING['review_pass']).read_text(encoding='utf-8')
    assert prior.splitlines()[-1] == 'RESULT: PASS' and static['existing']['review']['sha256'] in prior

    entries = []
    counts = {'py': 0, 'json': 0}
    for dest, source in sorted(SOURCES.items()):
        p = WORK / source
        raw = p.read_bytes()
        suffix = p.suffix[1:]
        if suffix == 'py':
            ast.parse(raw, filename=source)
        else:
            json.loads(raw)
        counts[suffix] += 1
        entries.append({'target': dest, 'workspace_source': source, 'sha256': hashlib.sha256(raw).hexdigest()})
    assert counts == {'py': 18, 'json': 2}
    static.update({'python_files': counts['py'], 'json_files': counts['json'],
                   'deployed_manifest_members': len(entries), 'verifier_sha256': sha(Path(__file__))})
    docs = {
        'TOOLS_SHA256SUMS.txt': ''.join(e['sha256'] + '  ' + e['target'] + '\n' for e in entries),
        'TRANSFER_MAP.json': json_text({'target_root': '/mnt/evo/thsxw/cl436_a_dev35/tools', 'files': entries}),
        fn.name: json_text(static),
    }
    for name, body in docs.items():
        (OUT / name).write_bytes(body.encode('ascii'))
    return {'status': 'pass', 'new': {k: sha(OUT / k) for k in docs}, 'inventory': entries,
            'existing': static['existing'], 'verify_sha': sha(Path(__file__))}


if __name__ == '__main__':
    print(json_text(work()), end='')
