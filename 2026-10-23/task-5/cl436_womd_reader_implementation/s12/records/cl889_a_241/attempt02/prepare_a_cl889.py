"""Authorized staging substeps for A. These commands do not start the reader."""
import argparse
from pathlib import Path

from a_exec_common import (PKG, PY, SEEDS, TASK, bound, command, environment, invoke, linux, load, path, put,
                           read, ref, require, sha, verify_tools)

ORIGINAL = {
    '20261006': '/mnt/evo/thsxw/womd_eval/formal_v1/phase_b_r3/ledger_20261006',
    '20261007': '/mnt/evo/thsxw/womd_eval/formal_v1/phase_b_r3/ledger_20261007',
    '20261008': '/mnt/evo/thsxw/womd_eval/formal_v1/phase_b_s3/ledger_20261008',
}


def source_inputs(doc, approval):
    source = bound(doc['source_plan'])
    source_doc = read(source)
    require({s: v['dir'] for s, v in source_doc['inputs']['ledgers'].items()} == ORIGINAL,
            'original_ledger_binding')
    require(source_doc['purpose'] == 'CL436-A-source', 'original_source_purpose')
    work = path(TASK / 'stage')
    work.mkdir()
    extracts = work / 'extracts'
    env = environment(bound(doc['environment']))
    staged = invoke(command('r3/extract_a_s0_cl889.py', 'write', source, doc['source_plan']['sha256'], extracts),
                    PKG, env, work / 'extract.out')
    reread = invoke(command('r3/extract_a_s0_cl889.py', 'verify', source, doc['source_plan']['sha256'], extracts),
                    PKG, env, work / 'extract_verify.out')
    require(staged == reread, 'extract_recheck')
    stage, provenance = ref(extracts / 'stage.json'), ref(extracts / 'EXTRACTION_RECEIPT.json')
    require(stage['sha256'] == staged['stage_sha256'] and provenance['sha256'] == staged['extraction_sha256'],
            'extract_provenance')
    adapter_dir = work / 'adapter'
    adapter_dir.mkdir()
    adapter = adapter_dir / 'ADAPTER.npz'
    generated = invoke(command('base/generate_a_inputs.py', stage['path'], stage['sha256'], adapter),
                       PKG, env, work / 'generate.out', level='json')
    adapter_ref = ref(adapter)
    require(generated == {'sha256': adapter_ref['sha256'], 'prenative': 5867, 'cached': 5858, 'exceptions': 9},
            'generator_receipt')
    checked = invoke(command('base/check_a_inputs.py', stage['path'], stage['sha256'], adapter, adapter_ref['sha256']),
                     PKG, env, work / 'adapter_check.out')
    require((checked['prenative'], checked['cached'], checked['exceptions']) == (5867, 5858, 9), 'adapter_counts')
    return put(work / 'STAGE_RECEIPT.json', {
        'purpose': 'CL436-A-staged-r5', 'stage_approval': approval, 'source_plan': doc['source_plan'],
        'tools_manifest': doc['tools_manifest'], 'environment': doc['environment'], 'extract': provenance,
        'extract_verify': ref(work / 'extract_verify.out'), 'stage': stage, 'adapter': adapter_ref,
        'adapter_check': ref(work / 'adapter_check.out'),
    })


def release_inputs(doc, approval):
    staged = read(bound(doc['stage_receipt']))
    require(staged['purpose'] == 'CL436-A-staged-r5' and staged['tools_manifest'] == doc['tools_manifest']
            and staged['environment'] == doc['environment'], 'stage_receipt_identity')
    for key in ('stage_approval', 'source_plan', 'extract', 'extract_verify', 'stage', 'adapter', 'adapter_check'):
        bound(staged[key])
    env = environment(bound(doc['environment']))
    full = bound(doc['final_binding'])
    scope = read(full)
    cfg = read(bound(scope['config']))
    adapter = staged['adapter']
    require(cfg['standin_truth'] == [adapter['path'], adapter['sha256']] and scope['run_root'] == str(TASK / 'run')
            and scope['environment'] == doc['environment'] and cfg['task_root'] == str(TASK),
            'release_inputs')
    require(scope['mode'] == 'standin' and 'real' not in cfg, 'standin_only')
    # The later release's positive inventory includes the generated staging evidence.
    leaves = {(r['path'], r['sha256']) for r in scope['inventory']}
    for key in ('extract', 'extract_verify', 'stage', 'adapter', 'adapter_check'):
        require((staged[key]['path'], staged[key]['sha256']) in leaves, 'unbound_staged_leaf')
    work = path(TASK / 'release')
    work.mkdir()
    final_sha = doc['final_binding']['sha256']
    sc = invoke(command('base/check_a_staging.py', full, final_sha), PKG, env, work / 'staging_check.out')
    require(sc['context_full_length_mismatches'] == 0 and sc['cached'] == 5858, 'staging_context')
    rel = work / 'A_RELEASE.json'
    receipt = invoke(command('r3/build_a_release.py', full, final_sha, rel), PKG, env,
                     work / 'release_build.out', level='json')
    require(receipt['release_sha256'] == sha(rel), 'release_builder_digest')
    return put(work / 'RELEASE_RECEIPT.json', {
        'purpose': 'CL436-A-release-ready-r5', 'release_build_approval': approval,
        'tools_manifest': doc['tools_manifest'], 'environment': doc['environment'],
        'stage_receipt': doc['stage_receipt'], 'stage_check': ref(work / 'staging_check.out'),
        'final_binding': doc['final_binding'], 'config': scope['config'], 'release': ref(rel), 'adapter': adapter,
    })


if __name__ == '__main__':
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('step', choices=('source', 'release'))
    p.add_argument('approval', type=Path)
    p.add_argument('sha256')
    a = p.parse_args()
    linux()
    doc = load(a.approval, a.sha256, f'CL436-A-{a.step}-approval-r5')
    verify_tools(bound(doc['tools_manifest']))
    require(bound(doc['python'], Path('/mnt/evo/thsxw/unitraj_av2_v1')).samefile(PY), 'interpreter')
    ref_approval = {'path': str(a.approval), 'sha256': a.sha256}
    selected = source_inputs if a.step == 'source' else release_inputs
    import json
    print(json.dumps({'status': 'pass', 'receipt': selected(doc, ref_approval)}, sort_keys=True))
