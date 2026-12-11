"""Generic zero-step recovery: attempt T failed at its first batch with no step and no checkpoint, so attempt T+1
resumes the same origin as T (a0013 epoch 35). Generalizes make_recovery15_zero.py (2026-12-07 13:2x +0800).

Template is recovery<T> (prepare script, driver, read_current, stage, launch, verify and the stage call's returned
receipt and config); recovery<T> is read only. Old values come from the template; the new failed run id is given.
usage:
  python -B make_recovery_zero_next.py prepare T TEMPLATE_STAGE_CALL FAILED_RUN_ID PROBE_CALL
  python -B make_recovery_zero_next.py launch  T TEMPLATE_STAGE_CALL RECEIPT_N CONFIG06_N
"""
import base64, difflib, hashlib, json, re, sys
from pathlib import Path
from make_recovery_next import adapt, checked, sha

HERE = Path(__file__).resolve().parent
T5 = HERE.parents[2]
ORD = {14: 'Seventh', 15: 'Eighth', 16: 'Ninth', 17: 'Tenth', 18: 'Eleventh', 19: 'Twelfth'}


def setup(T, call):
    RT, dest = HERE / ('recovery%d' % T), HERE / ('recovery%d' % (T + 1))
    obs = RT / 'observed' / str(call)
    return RT, dest, obs / 'TARGET_NAS_PARSE_RECEIPT.json', obs / 'MTR_WOMD_S20261006_NAS.json'


def put(dest, name, text, exclusive=False):
    data = text.replace('\r\n', '\n').encode()
    with (dest / name).open('xb' if exclusive else 'wb') as handle:
        handle.write(data)


def prepare(T, call, run_new, probe_call):
    N = T + 1
    RT, dest, receipt_t, config_t = setup(T, call)
    prep = (RT / ('prepare_resume%d.py' % T)).read_text(encoding='utf-8')
    run_old, = re.findall(r"^FAILED_RUN='([0-9a-f]{32})'$", prep, re.M)
    c_old, = re.findall(r"assert sha\(source\)=='([0-9a-f]{64})'", prep)
    r_old, = re.findall(r"assert sha\(old_receipt\)=='([0-9a-f]{64})'", prep)
    assert re.fullmatch('[0-9a-f]{32}', run_new) and run_new != run_old
    a = lambda k: 'a%04d' % k
    mapping = {a(T - 1): a(T), a(T): a(N), 'evo_nas_cuda_recovery%d' % (T - 1): 'evo_nas_cuda_recovery%d' % T,
               'evo_nas_cuda_recovery%d' % T: 'evo_nas_cuda_recovery%d' % N, 'fr%d' % (T - 1): 'fr%d' % T,
               run_old: run_new, c_old: sha(config_t), r_old: sha(receipt_t), '%s interruption' % ORD[T]: '%s interruption' % ORD[N]}
    new = checked('prepare', prep, mapping)
    assert "origin['root_id']=='cl829-mtr-womd-s20261006-a0013'" in new and "origin['epoch']==35" in new
    dest.mkdir(exist_ok=False)
    put(dest, 'prepare_resume%d.py' % N, new)
    driver = (RT / 'run_three_seeds_nas.py').read_text(encoding='utf-8')
    put(dest, 'run_three_seeds_nas.py', checked('driver', driver, {'evo_nas_cuda_recovery%d' % T: 'evo_nas_cuda_recovery%d' % N, 'fr%d' % T: 'fr%d' % N}))
    put(dest, 'read_current.sh', checked('read_current', (RT / 'read_current.sh').read_text(encoding='utf-8'), {'fr%d' % T: 'fr%d' % N, a(T): a(N)}))
    put(dest, 'PREPARE_DIFF.txt', ''.join(difflib.unified_diff(prep.splitlines(True), new.splitlines(True),
                                                               fromfile='prepare_resume%d.py' % T, tofile='prepare_resume%d.py' % N)))
    put(dest, 'DRIVER_DIFF.txt', ''.join(difflib.unified_diff(driver.splitlines(True), (dest / 'run_three_seeds_nas.py').read_text(encoding='utf-8').splitlines(True),
                                                              fromfile='recovery%d/run_three_seeds_nas.py' % T, tofile='recovery%d/run_three_seeds_nas.py' % N)))
    files = {}
    for name in ('prepare_resume%d.py' % N, 'run_three_seeds_nas.py'):
        raw = (dest / name).read_bytes()
        compile(raw, name, 'exec')
        files[name] = {'sha256': hashlib.sha256(raw).hexdigest(), 'base64': base64.b64encode(raw).decode()}
    stage_map = {'nas_cuda_recovery%d' % (T - 1): 'nas_cuda_recovery%d' % T, 'nas_cuda_recovery%d' % T: 'nas_cuda_recovery%d' % N,
                 'evo_nas_cuda_recovery%d' % (T - 1): 'evo_nas_cuda_recovery%d' % T, 'evo_nas_cuda_recovery%d' % T: 'evo_nas_cuda_recovery%d' % N,
                 'fr%d' % (T - 1): 'fr%d' % T, 'prepare_resume%d.py' % T: 'prepare_resume%d.py' % N, 'CL829_PREP%d' % T: 'CL829_PREP%d' % N}
    lines = (RT / ('stage_and_prepare%d.sh' % T)).read_text(encoding='utf-8').split('\n')
    at = [i for i, line in enumerate(lines) if line.startswith('files=')]
    assert len(at) == 1, at
    rest = '\n'.join(l for i, l in enumerate(lines) if i != at[0])
    assert all(k in rest for k in stage_map), [k for k in stage_map if k not in rest]
    put(dest, 'stage_and_prepare%d.sh' % N, '\n'.join('files=' + repr(files) if i == at[0] else adapt(line, stage_map) for i, line in enumerate(lines)))
    facts = json.loads((RT / ('FACTS%d_USED.json' % T)).read_bytes())
    facts.update(attempt=T, root_id='cl829-mtr-womd-s20261006-' + a(T), run_id=run_new, probe_call=probe_call,
                 probe_stdout_sha256=sha(T5 / ('cl131_post_seed2_tools/phase_b/ssh_log/%04d_10.4.42.241/stdout.txt' % probe_call)))
    put(dest, 'FACTS%d_USED.json' % N, json.dumps(facts, indent=2, sort_keys=True) + '\n')
    for p in sorted(dest.iterdir()):
        if p.is_file():
            print(p.name, sha(p))


def launch(T, call, receipt_n, config_n):
    N = T + 1
    RT, dest, receipt_t, config_t = setup(T, call)
    res_t, res_n = json.loads(receipt_t.read_bytes())[0], json.loads(Path(receipt_n).read_bytes())[0]
    assert res_n['resume'] == res_t['resume'], 'resume origin must stay the same'
    assert res_n['config']['sha256'] == sha(Path(config_n))
    text_t = (RT / ('launch_resume%d.sh' % T)).read_text(encoding='utf-8')
    scope_old, = re.findall(r"'scope':'([^']*)'", text_t)
    scope_new = '%s recovery (zero-step a%04d out of GPU memory); resume complete epoch35 with short private fr%d; retain failure and all checkpoints; no native-code/recipe or hardware change or automatic training restart' % (ORD[N], T, N)
    launch_map = {'evo_nas_cuda_recovery%d' % (T - 1): 'evo_nas_cuda_recovery%d' % T, 'evo_nas_cuda_recovery%d' % T: 'evo_nas_cuda_recovery%d' % N,
                  'nas_cuda_recovery%d' % (T - 1): 'nas_cuda_recovery%d' % T, 'nas_cuda_recovery%d' % T: 'nas_cuda_recovery%d' % N,
                  'fr%d' % (T - 1): 'fr%d' % T, 'fr%d' % T: 'fr%d' % N,
                  sha(receipt_t): sha(Path(receipt_n)), sha(RT / 'run_three_seeds_nas.py'): sha(dest / 'run_three_seeds_nas.py'), scope_old: scope_new}
    text = checked('launch', text_t, launch_map)
    put(dest, 'launch_resume%d.sh' % N, text, True)
    verify_map = {'fr%d' % T: 'fr%d' % N, 'a%04d' % T: 'a%04d' % N, 'evo_nas_cuda_recovery%d' % (T - 1): 'evo_nas_cuda_recovery%d' % T, sha(config_t): sha(Path(config_n))}
    verify = checked('verify', (RT / ('verify_progress%d.sh' % T)).read_text(encoding='utf-8'), verify_map)
    put(dest, 'verify_progress%d.sh' % N, verify, True)
    put(dest, 'launch_verify%d.sh' % N, text + 'echo CL829_SUBMIT%d_DONE\n' % N + verify + 'echo CL829_VERIFY%d_END\n' % N, True)
    for n in ('launch_resume%d.sh' % N, 'verify_progress%d.sh' % N, 'launch_verify%d.sh' % N):
        print(n, sha(dest / n))


if __name__ == '__main__':
    mode, T, call = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
    if mode == 'prepare':
        prepare(T, call, sys.argv[4], int(sys.argv[5]))
    elif mode == 'launch':
        launch(T, call, sys.argv[4], sys.argv[5])
    else:
        raise SystemExit('mode must be prepare or launch')
