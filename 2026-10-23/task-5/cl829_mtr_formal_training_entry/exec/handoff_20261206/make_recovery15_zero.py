"""Build recovery15 for the zero-step a0014 failure (2026-12-07 13:0x +0800).

a0014 passed GPU1 admission at 12:56:20, then ran out of GPU memory at its first batch (another process took
21.67 GiB on GPU1); no training step and no checkpoint (#6240). The resume point stays a0013 epoch 35, so
make_recovery_next.py (which assumes a new checkpoint) does not apply. Precedent: a0007 -> a0008 (r8
prepare_cuda_resume.py) resumed the previous receipt's origin after a zero-step failure.

The prepare script is hand-written in recovery15_draft/prepare_resume15.py (from recovery14/prepare_resume14.py:
failure block replaced after the r8 precedent, origin read from the a0014 receipt). Everything else is adapted from
recovery14 with the same replacement rules as make_recovery_next.py; recovery14 is read only.

usage:
  python -B make_recovery15_zero.py prepare
  python -B make_recovery15_zero.py launch RECEIPT15 CONFIG06_15
"""
import base64, difflib, hashlib, json, sys
from pathlib import Path
from make_recovery_next import adapt, checked, sha

HERE = Path(__file__).resolve().parent
R14, DEST = HERE / 'recovery14', HERE / 'recovery15'


def put(name, text, exclusive=False):
    data = text.replace('\r\n', '\n').encode()
    if exclusive:
        with (DEST / name).open('xb') as handle:
            handle.write(data)
    else:
        (DEST / name).write_bytes(data)


def prepare():
    prep14 = (R14 / 'prepare_resume14.py').read_text(encoding='utf-8')
    prep15 = (HERE / 'recovery15_draft' / 'prepare_resume15.py').read_text(encoding='utf-8')
    DEST.mkdir(exist_ok=False)
    put('prepare_resume15.py', prep15)
    driver = (R14 / 'run_three_seeds_nas.py').read_text(encoding='utf-8')
    put('run_three_seeds_nas.py', checked('driver', driver, {'evo_nas_cuda_recovery14': 'evo_nas_cuda_recovery15', 'fr14': 'fr15'}))
    put('read_current.sh', checked('read_current', (R14 / 'read_current.sh').read_text(encoding='utf-8'), {'fr14': 'fr15', 'a0014': 'a0015'}))
    put('PREPARE_DIFF.txt', ''.join(difflib.unified_diff(prep14.splitlines(True), prep15.splitlines(True),
                                                         fromfile='prepare_resume14.py', tofile='prepare_resume15.py')))
    put('DRIVER_DIFF.txt', ''.join(difflib.unified_diff(driver.splitlines(True), (DEST / 'run_three_seeds_nas.py').read_text(encoding='utf-8').splitlines(True),
                                                        fromfile='recovery14/run_three_seeds_nas.py', tofile='recovery15/run_three_seeds_nas.py')))
    files = {}
    for name in ('prepare_resume15.py', 'run_three_seeds_nas.py'):
        raw = (DEST / name).read_bytes()
        compile(raw, name, 'exec')
        files[name] = {'sha256': hashlib.sha256(raw).hexdigest(), 'base64': base64.b64encode(raw).decode()}
    stage_map = {'nas_cuda_recovery13': 'nas_cuda_recovery14', 'nas_cuda_recovery14': 'nas_cuda_recovery15',
                 'evo_nas_cuda_recovery13': 'evo_nas_cuda_recovery14', 'evo_nas_cuda_recovery14': 'evo_nas_cuda_recovery15',
                 'fr13': 'fr14', 'prepare_resume14.py': 'prepare_resume15.py', 'CL829_PREP14': 'CL829_PREP15'}
    lines = (R14 / 'stage_and_prepare14.sh').read_text(encoding='utf-8').split('\n')
    at = [i for i, line in enumerate(lines) if line.startswith('files=')]
    assert len(at) == 1, at
    rest = '\n'.join(l for i, l in enumerate(lines) if i != at[0])
    assert all(k in rest for k in stage_map), [k for k in stage_map if k not in rest]
    put('stage_and_prepare15.sh', '\n'.join('files=' + repr(files) if i == at[0] else adapt(line, stage_map) for i, line in enumerate(lines)))
    facts = {'attempt': 14, 'root_id': 'cl829-mtr-womd-s20261006-a0014', 'run_id': '97dbd2c15f464a258e0f4df19c36c978',
             'failure': 'zero-step OutOfMemoryError at the first batch; no checkpoint', 'new_training_steps': 0,
             'resume_root_id': 'cl829-mtr-womd-s20261006-a0013', 'completed_epochs': 35, 'global_step': 66535,
             'checkpoint_path': '/home/thsxw/mtr_formal_241/runs/cl829-mtr-womd-s20261006-a0013/checkpoints/epoch=035-b90b68ba59db44c50.ckpt',
             'checkpoint_sha256': '50ff871fc68564f9eaf3bd4b1f2939dd56b99de12b1670e0bf48cd8d5f89f208',
             'probe_call': 6240, 'probe_stdout_sha256': sha(HERE.parents[2] / 'cl131_post_seed2_tools/phase_b/ssh_log/6240_10.4.42.241/stdout.txt')}
    put('FACTS15_USED.json', json.dumps(facts, indent=2, sort_keys=True) + '\n')
    for p in sorted(DEST.iterdir()):
        if p.is_file():
            print(p.name, sha(p))


def launch(receipt_n, config_n):
    receipt_t, config_t = R14 / 'observed/6235/TARGET_NAS_PARSE_RECEIPT.json', R14 / 'observed/6235/MTR_WOMD_S20261006_NAS.json'
    res_t, res_n = json.loads(receipt_t.read_bytes())[0], json.loads(Path(receipt_n).read_bytes())[0]
    assert res_n['resume'] == res_t['resume'], 'resume origin must stay a0013 epoch 35'
    assert res_n['config']['sha256'] == sha(Path(config_n))
    launch_map = {'evo_nas_cuda_recovery13': 'evo_nas_cuda_recovery14', 'evo_nas_cuda_recovery14': 'evo_nas_cuda_recovery15',
                  'nas_cuda_recovery13': 'nas_cuda_recovery14', 'nas_cuda_recovery14': 'nas_cuda_recovery15',
                  'fr13': 'fr14', 'fr14': 'fr15',
                  sha(receipt_t): sha(Path(receipt_n)), sha(R14 / 'run_three_seeds_nas.py'): sha(DEST / 'run_three_seeds_nas.py'),
                  'Seventh CUDA-timeout recovery; resume complete epoch35 with short private fr14':
                  'Eighth recovery (zero-step a0014 out of GPU memory); resume complete epoch35 with short private fr15'}
    text = checked('launch', (R14 / 'launch_resume14.sh').read_text(encoding='utf-8'), launch_map)
    put('launch_resume15.sh', text, True)
    verify_map = {'fr14': 'fr15', 'a0014': 'a0015', 'evo_nas_cuda_recovery13': 'evo_nas_cuda_recovery14', sha(config_t): sha(Path(config_n))}
    verify = checked('verify', (R14 / 'verify_progress14.sh').read_text(encoding='utf-8'), verify_map)
    put('verify_progress15.sh', verify, True)
    put('launch_verify15.sh', text + 'echo CL829_SUBMIT15_DONE\n' + verify + 'echo CL829_VERIFY15_END\n', True)
    for n in ('launch_resume15.sh', 'verify_progress15.sh', 'launch_verify15.sh'):
        print(n, sha(DEST / n))


if __name__ == '__main__':
    if sys.argv[1] == 'prepare':
        prepare()
    elif sys.argv[1] == 'launch':
        launch(sys.argv[2], sys.argv[3])
    else:
        raise SystemExit('mode must be prepare or launch')
