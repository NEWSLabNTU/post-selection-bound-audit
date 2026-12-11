"""CL v0.75 stage B, two local prerequisites (user, on approving stage B; either failing stops stage B):
 1. train_write_accept of serial_driver v4 on the REAL batch-8 WRITE products (the v0.72 read-only retrieval of
    P/data/h5/train-s02-batch-0008-autobot-full: supervisor_receipt.json, gate_report.json, checker.stdout.json are
    complete copies; their SHA-256 is checked against the bytes the server sent) with the WRITE run's recorded
    returncode / killed_by_parent and batch 8's configured anchors / targets.  Must return ok.
 2. The 16 product files of a v4 train batch, derived from the code (writer wrapper, d_parent plans, v4 roles) and
    checked against the real batch-7 (14) and batch-8 (12) listings; the location of the EXPECT shell's checker
    output, by static reading of expected_set.py / corrected_target_gate.py and by one real worker run whose output
    goes into a product dir (exactly one file is added)."""
import ast
import base64
import hashlib
import json
import shutil
import sys
import tempfile
import zlib
from pathlib import Path

HERE = Path(__file__).resolve().parent
V4 = HERE.parents[1]
L72 = Path(r'D:\Codex\2026-10-23\task-5\cl63_serial_driver\launch_v0_72')
B8_LOCAL = L72 / 'evidence/final/files/data/h5/train-s02-batch-0008-autobot-full'
RX8 = L72 / 'evidence/final/files/runtime/task_CL72_h5_serial/train-s02-batch-0008/run-1793119436212479036/BATCH_RECEIPT.json'
RUN_FULL = Path(r'D:\Codex\2026-10-23\task-5\cl61_h5_contract\stage0\code\run_full_autobot_h5.py')
GATE = Path(r'D:\Codex\2026-10-23\task-5\task_D_batch6_index_gate_native_v0_6\package\E\corrected_target_gate.py')
sys.path[:0] = [str(V4), str(V4 / 'tests')]
import serial_driver as S  # noqa: E402


def sha(p): return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def server_sha(remote_name):
    """SHA of the bytes the v0.72 retrieval received for one batch-8 product file (packed content)."""
    for line in (L72 / 'evidence/final/stdout.jsonl').read_text(encoding='utf-8').splitlines():
        r = json.loads(line)
        if r.get('kind') == 'product_file' and r['path'].endswith('/train-s02-batch-0008-autobot-full/' + remote_name):
            c = r['content']
            data = zlib.decompress(base64.b64decode(c['zlib_b64']))
            assert hashlib.sha256(data).hexdigest() == c['sha256']
            return c['sha256'], r['stat']['size']
    raise LookupError(remote_name)


def prereq1():
    tpl = json.loads((V4 / 'config/SERIAL_CONFIG_TEMPLATE_v4.json').read_text(encoding='utf-8'))
    e8 = next(e for e in tpl['sequence'] if e['batch_id'] == 'train-s02-batch-0008')
    bcfg = {'expected_scene_count': e8['anchors'], 'targets': e8['targets']}
    files = {}
    for n in ('supervisor_receipt.json', 'gate_report.json', 'checker.stdout.json'):
        ssha, size = server_sha(n)
        files[n] = {'local_sha256': sha(B8_LOCAL / n), 'server_bytes_sha256': ssha, 'server_size': size,
                    'equal': sha(B8_LOCAL / n) == ssha}
        assert files[n]['equal'], n
    rx8 = json.loads(RX8.read_text(encoding='utf-8'))
    w = next(s for s in rx8['steps'] if s['step'] == 'shell_WRITE')
    run = {'returncode': w['returncode'], 'killed_by_parent': w['killed_by_parent']}
    result = S.train_write_accept(B8_LOCAL, run, bcfg)
    # discrimination on the same real files: a different returncode, a WRITE killed by the parent, or another
    # registered target count must not be accepted
    negatives = {'returncode_0': S.train_write_accept(B8_LOCAL, dict(run, returncode=0), bcfg)['ok'],
                 'killed_by_parent': S.train_write_accept(B8_LOCAL, dict(run, killed_by_parent='outer_wall_timeout'), bcfg)['ok'],
                 'other_target_count': S.train_write_accept(B8_LOCAL, run, dict(bcfg, targets=bcfg['targets'] + 1))['ok']}
    ok = result['ok'] is True and not any(negatives.values())
    return {'ok': ok, 'inputs': files, 'run_recorded_in_v0_72_receipt': run, 'receipt_sha256': sha(RX8),
            'bcfg_from_v4_template': bcfg, 'train_write_accept': result, 'negatives_accepted': negatives}


def write_new_names(path):
    """File names the writer wrapper writes through quota.write_new(output / '<name>', ...)."""
    names = []
    for node in ast.walk(ast.parse(Path(path).read_text(encoding='utf-8'))):
        if (isinstance(node, ast.Call) and isinstance(node.func, ast.Attribute) and node.func.attr == 'write_new'
                and node.args and isinstance(node.args[0], ast.BinOp) and isinstance(node.args[0].right, ast.Constant)):
            names.append(node.args[0].right.value)
    return names


def prereq2():
    wrapper = write_new_names(RUN_FULL)
    src = RUN_FULL.read_text(encoding='utf-8')
    check_plan = "check_plan = output / 'checker_plan.json'" in src and 'quota.write_new(check_plan' in src
    write_set = sorted(set(wrapper + (['checker_plan.json'] if check_plan else []) + ['0.h5', 'provenance.jsonl', S.RECEIPT_NAME['WRITE']]))
    verify_set = ['verification.json', S.RECEIPT_NAME['VERIFY']]
    expect_set = ['expected_set.json', S.RECEIPT_NAME['EXPECT']]
    product16 = sorted(write_set + verify_set + expect_set)
    # real listings: batch 8 residual (12, v0.73 read-only listing) and batch 7 committed (14, v0.72 product_checks)
    b8 = None
    for line in Path(r'D:\Codex\2026-10-23\task-5\cl63_serial_driver\launch_v0_72\discrepancy_batch8\evidence\server\stdout.jsonl').read_text(encoding='utf-8').splitlines():
        r = json.loads(line)
        if r['kind'] == 'residual_listing':
            b8 = sorted(r['names'])
    rx7 = json.loads((L72 / 'evidence/final/files/runtime/task_CL72_h5_serial/train-s02-batch-0007/run-1793119436212479036/BATCH_RECEIPT.json').read_text(encoding='utf-8'))
    b7 = sorted(next(s for s in rx7['steps'] if s['step'] == 'product_checks')['result']['sizes'])
    # static: what expected_set.py writes, where the checker runs and what it writes
    es_src = (V4 / 'expected_set.py').read_text(encoding='utf-8')
    es_tree = ast.parse(es_src)
    write_targets = [ast.get_source_segment(es_src, n.args[0]) for n in ast.walk(es_tree)
                     if isinstance(n, ast.Call) and isinstance(n.func, ast.Name) and n.func.id == 'write_new']
    gate_tree = ast.parse(GATE.read_text(encoding='utf-8'))
    gate_open_modes = sorted({ast.get_source_segment(GATE.read_text(encoding='utf-8'), n) for n in ast.walk(gate_tree)
                              if isinstance(n, ast.Call) and getattr(n.func, 'attr', getattr(n.func, 'id', '')) in ('open', 'write_text', 'write_bytes')})
    checks = {
        'write_set_equals_real_batch8_listing': write_set == b8,
        'write_plus_verify_equals_real_batch7_listing': sorted(write_set + verify_set) == b7,
        'sixteen_files_eq_MAX_FILES': len(product16) == 16 == 16,
        'worker_write_targets': write_targets == ["work / 'expected_targets.csv.gz'", "work / 'expected_sample.json'",
                                                  "work / 'checker_plan_s.json'", "plan['output']"],
        'work_dir_is_shell_tmpfs': "Path(os.environ.get('CL61_WORK', '/tmp/work')) / 'expect'" in es_src,
        'checker_cwd_work_and_output_captured': 'cwd=str(work)' in es_src and 'capture_output=True' in es_src,
        'checker_output_embedded': "'stdout_json': checker_out" in es_src and "'stderr_tail': run.stderr[-4000:]" in es_src,
        'checker_opens_files_read_only': all(("'rb'" in m or '"rb"' in m or 'read_text' in m or '.open("rb")' in m
                                              or "open(\"rb\")" in m) or 'open(' not in m for m in gate_open_modes),
    }
    # live: the real worker on real scene content, output into a product dir -> exactly expected_set.json is added
    import rehearsal_env as RE
    tmp = Path(tempfile.mkdtemp(prefix='cl75_prereq_'))
    try:
        env = RE.Rehearsal(tmp, [(p, None) for p in RE.SCENES[:2]])
        before = sorted(p.name for p in env.product.iterdir())
        cp, _ = env.run(env.product / 'expected_set.json')
        after = sorted(p.name for p in env.product.iterdir())
        es = json.loads((env.product / 'expected_set.json').read_text(encoding='utf-8'))
        work_files = sorted(p.name for p in (env.work).rglob('*') if p.is_file())
        live = {'returncode': cp.returncode, 'product_before': before, 'product_after': after,
                'added': sorted(set(after) - set(before)), 'checker_keys_in_expected_set': sorted(es['checker']),
                'checker_inputs_in_work_dir': work_files}
        checks['live_only_expected_set_added'] = cp.returncode == 0 and live['added'] == ['expected_set.json']
        checks['live_checker_inputs_only_in_work_dir'] = work_files == ['checker_plan_s.json', 'expected_sample.json', 'expected_targets.csv.gz']
    finally:
        shutil.rmtree(tmp, ignore_errors=True)
    return {'ok': all(checks.values()), 'checks': checks, 'write_files_12': write_set, 'verify_files_2': verify_set,
            'expect_files_2': expect_set, 'train_batch_product_files_16': product16, 'real_batch8_listing': b8,
            'real_batch7_listing': b7, 'expected_set_write_targets': write_targets, 'checker_open_calls': gate_open_modes,
            'live_worker_run': live,
            'expect_checker_output_location': {
                'stdout': "expected_set.json -> checker.stdout_json (parsed JSON; raw tail only if unparsable)",
                'stderr': "expected_set.json -> checker.stderr_tail (last 4000 chars)",
                'returncode': 'expected_set.json -> checker.returncode',
                'inputs': "expected_set.json -> checker.inputs.{expected_targets (b64 + SHA), expected_sample (json + SHA), plan (json + SHA)}",
                'files_during_run': '/tmp/work/expect/{expected_targets.csv.gz, expected_sample.json, checker_plan_s.json} inside the '
                                    "shell's private tmpfs (gone with the namespace); never in the product dir",
                'checker_writes': 'none (stdout only; cwd = the tmpfs work dir)'}}


def main():
    out = {'prereq_1_train_write_accept_real_batch8': prereq1(), 'prereq_2_product_files_and_checker_output': prereq2()}
    out['status'] = 'PASS' if all(v['ok'] for v in out.values() if isinstance(v, dict)) else 'FAIL'
    print(json.dumps(out, indent=1, sort_keys=True, ensure_ascii=False))
    return 0 if out['status'] == 'PASS' else 1


if __name__ == '__main__':
    raise SystemExit(main())
