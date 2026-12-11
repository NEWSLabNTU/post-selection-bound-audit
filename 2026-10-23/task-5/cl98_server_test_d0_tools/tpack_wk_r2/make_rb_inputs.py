# -*- coding: utf-8 -*-
"""CL v0.98 WK part A: the inputs of the T8 read-back, taken from what T8's fifth status read brought back and from the final roots table, each by its SHA, into RB_INPUTS.json.
Nothing here is new: the run tree is the job's own run_tree row (every file of the T8 root by size and SHA, server side), the lineage rows are the file read back, the roots are T8_ROOTS_FINAL.json.
Run: python -B make_rb_inputs.py [--check]  (--check only compares the file with a fresh build and writes nothing)"""
import hashlib
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
import runner_common_cl98 as C  # noqa: E402  (the project root from the shared runner: a private copy of this file still finds T8)

TOOLS = C.T5 / 'cl98_server_test_d0_tools'
T8 = TOOLS / 'tpack_t8r2'
READ = T8 / 'evidence' / 't8_status' / 'read_05' / 'attempt_01'
NAME = 'RB_INPUTS.json'
SOURCES = {  # what this file is built from, each held to the SHA it had when the report d41904c5... was written
    'tpack_t8r2/STATUS_READ_05_REPORT_T8_CL_v0_98.md': 'd41904c5a5d9aa6116df4e3c50039de0abbbdb6a3060c91bb6e26ff241af2d81',
    'tpack_t8r2/evidence/t8_status/read_05/attempt_01/stdout.jsonl': '361089a96e888afc93f1e673847091b7181ca2748a00744d080ff8761e20a3b9',
    'tpack_t8r2/evidence/t8_status/read_05/attempt_01/T8_STATUS_JUDGEMENT.json': '166b2f481e0ec2d393f980babd0854351710c25d1e80a059e2bc85f83e50e326',
    'tpack_t8r2/evidence/t8_status/read_05/attempt_01/files/678ce90e578546aa_rows.jsonl': '01b9357d881a89e54021b0a251f26b4813d9974b3a6c55c2f154e157b79b0b32',
    'tpack_t8r2/evidence/t8_status/read_05/attempt_01/files/7af1ec8b0ecd47f0_RUN_LINEAGE.jsonl': '8bd0d51542a06264ece4294a1ce12ddac270d925c87a804835ed00b7bc1d88f6',
    'tpack_t8r2/evidence/t8_status/read_05/attempt_01/files/d4bb70a8c7b02e6a_job_started.json': 'ed1a2670de3c787bf03bda5263b96046b4a96515d2ec63717b4380f1c2767060',
    'tpack_t8r2/evidence/t8_status/read_05/attempt_01/files/22d2eac3e31d7cdd_terminal.json': 'b6a8a62db27f3ab005e1cf7d7a29a7ef6c377d171fa7ad7b34af62fb99f02259',
    'tpack_t8r2/T8_ROOTS_FINAL.json': '8b6c1a8ad9ce68eb6e216540193e2c8782286b1a6facf4fe9f67251c971a0f67'}
T8_DEPLOY = '/mnt/disk1/thsxw/unitraj_av2_v1/code/task_CL98_t8'
T8_ROOT = '/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL98_t8/t8-full'
SEED = 20261006  # run_t8.py base_fields
RNG_SOURCES = ('python', 'numpy', 'torch', 'loader_generator', 'cuda')  # run_t8.py line 87: what the GPU path saves
N, STEPS = 705832, 5515


def sha(data):
    return hashlib.sha256(data).hexdigest()


def build():
    base = TOOLS
    for rel, want in SOURCES.items():
        got = sha((base / rel).read_bytes())
        if got != want:
            raise SystemExit('%s: %s, bound %s' % (rel, got, want))
    rows = [json.loads(x) for x in (READ / 'files' / '678ce90e578546aa_rows.jsonl').read_bytes().decode('utf-8').splitlines() if x.strip()]
    tree = [r for r in rows if r.get('section') == 'run_tree']
    terminal = json.loads((READ / 'files' / '22d2eac3e31d7cdd_terminal.json').read_bytes().decode('utf-8'))
    started = json.loads((READ / 'files' / 'd4bb70a8c7b02e6a_job_started.json').read_bytes().decode('utf-8'))
    lineage = [json.loads(x) for x in (READ / 'files' / '7af1ec8b0ecd47f0_RUN_LINEAGE.jsonl').read_bytes().decode('utf-8').splitlines() if x.strip()]
    roots = json.loads((T8 / 'T8_ROOTS_FINAL.json').read_bytes().decode('utf-8'))['roots']
    if len(tree) != 1 or tree[0]['root'] != T8_ROOT or terminal.get('state') != 'stopped_disturbed' or terminal.get('finished_runs') != ['t8-full']:
        raise SystemExit('the read does not show the ended T8 run')
    done = [r for r in lineage if r.get('kind') == 'checkpoint_complete']
    starts = [r for r in lineage if r.get('kind') == 'run_start']
    if len(done) != 1 or len(starts) != 1 or done[0]['epoch'] != 1 or done[0]['global_step'] != STEPS:
        raise SystemExit('the lineage is not one start and one completion at epoch 1, step 5,515')
    files = {f['path']: {'size': f['size'], 'sha256': f['sha256']} for f in tree[0]['files']}
    run_dir = T8_ROOT + '/runs/' + done[0]['run_id']
    named = {'lineage': T8_ROOT + '/RUN_LINEAGE.jsonl', 'checkpoint': done[0]['checkpoint_path'], 'run_events': run_dir + '/run_events.jsonl', 'run_record': run_dir + '/run_record.json', 'sample_manifest': run_dir + '/sample_manifest.jsonl'}
    for key, path in named.items():
        if path not in files:
            raise SystemExit('%s is not in the run tree' % path)
    if files[named['checkpoint']]['sha256'] != done[0]['checkpoint_sha256']:
        raise SystemExit('the checkpoint in the tree differs from its completion line')
    if sum(r['h_count'] for r in roots) != N or len(roots) != 20:
        raise SystemExit('the roots table does not hold 20 roots and N')
    doc = {'schema': 'cl98-wk-rb-inputs-v1', 'notice': 'Inputs of the T8 read-back, from T8 status read_05 and T8_ROOTS_FINAL.json; nothing measured anew.',
           't8_deploy_dir': T8_DEPLOY, 't8_root': T8_ROOT, 'run_dir': run_dir, 'seed': SEED, 'rng_sources': list(RNG_SOURCES), 'samples': N, 'steps': STEPS,
           't8_job': {'terminal': {'path': T8_DEPLOY + '/job/terminal.json', 'sha256': SOURCES['tpack_t8r2/evidence/t8_status/read_05/attempt_01/files/22d2eac3e31d7cdd_terminal.json'], 'state': terminal['state']},
                      'started': {'path': T8_DEPLOY + '/job/job_started.json', 'sha256': SOURCES['tpack_t8r2/evidence/t8_status/read_05/attempt_01/files/d4bb70a8c7b02e6a_job_started.json']},
                      'pid': started['pid'], 'start_ticks': started['start_ticks']},
           'named': {k: dict(files[v], path=v) for k, v in named.items()}, 'tree': [dict(v, path=k) for k, v in sorted(files.items())], 'tree_total_bytes': tree[0]['total_bytes'],
           'checkpoint_row': done[0], 'run_start_row': starts[0],
           'roots': [{'root_id': r['root_id'], 'file_list': r['h5_dir'] + '/file_list.pkl', 'file_list_sha256': r['file_list_sha256'], 'h_count': r['h_count']} for r in roots],
           'sources': SOURCES}
    return (json.dumps(doc, ensure_ascii=False, sort_keys=True, indent=1) + '\n').encode('utf-8')


def main(argv):
    data = build()
    path = HERE / NAME
    if '--check' in argv:
        same = path.is_file() and path.read_bytes() == data
        print(json.dumps({'file': NAME, 'equal': same, 'sha256': sha(data)}))
        return 0 if same else 1
    if path.exists():
        raise SystemExit('%s exists; it is bound and never rewritten' % path)
    path.write_bytes(data)
    print(json.dumps({'file': NAME, 'sha256': sha(data)}))
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
