"""Generic form of make_recovery13.py + make_launch13.py: adapt the used recovery of attempt T to the next attempt N=T+1.

Night watch 2026-12-07 (user 01:45: "如果06停下来了你就赶快让它续泡"). Every old value is read from the template folder
recovery<T> (its parse receipt's resume block, its prepare script's two source assertions, its driver digest), every
new value from the facts file of the failed attempt T and, for the launch part, from the files returned by the
attempt-N stage call. Templates are read only; nothing of recovery<T> is re-executed.
Self-test: with T=12 and the real #6213 facts this must reproduce the production recovery13 files byte for byte
(selftest_recovery_next.py).

usage:
  python -B make_recovery_next.py prepare T TEMPLATE_STAGE_CALL FACTS.json [DEST]
  python -B make_recovery_next.py launch  T TEMPLATE_STAGE_CALL RECEIPT_N CONFIG06_N [DEST]
DEST defaults to recovery<T+1>; prepare creates it (must not exist), launch writes into it (exclusive files).
"""
import base64, difflib, hashlib, json, re, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ORD = {5: 'Fifth', 6: 'Sixth', 7: 'Seventh', 8: 'Eighth', 9: 'Ninth', 10: 'Tenth', 11: 'Eleventh', 12: 'Twelfth'}


def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def adapt(text, mapping):
    # Simultaneous replacement, longest key first, so an old identity is never changed twice.
    return re.sub('|'.join(re.escape(k) for k in sorted(mapping, key=len, reverse=True)), lambda m: mapping[m.group()], text)


def checked(name, text, mapping):
    missing = [k for k in mapping if k not in text]
    assert not missing, (name, missing)
    return adapt(text, mapping)


def changed_lines(a, b):
    sm = difflib.SequenceMatcher(None, a.splitlines(), b.splitlines(), autojunk=False)
    assert all(tag in ('equal', 'replace') for tag, *_ in sm.get_opcodes()), 'line count changed'
    return [i for tag, i1, i2, j1, j2 in sm.get_opcodes() if tag == 'replace' for i in range(i1, i2)]


def template(T, stage_call):
    RT = HERE / ('recovery%d' % T)
    obs = RT / 'observed' / str(stage_call)
    receipt_t, config_t = obs / 'TARGET_NAS_PARSE_RECEIPT.json', obs / 'MTR_WOMD_S20261006_NAS.json'
    resume = json.loads(receipt_t.read_bytes())[0]['resume']
    assert resume['root_id'] == 'cl829-mtr-womd-s20261006-a%04d' % (T - 1), resume
    prep = (RT / ('prepare_resume%d.py' % T)).read_text(encoding='utf-8')
    c_old, = re.findall(r"assert sha\(source\)=='([0-9a-f]{64})'", prep)
    r_old, = re.findall(r"assert sha\(old_receipt\)=='([0-9a-f]{64})'", prep)
    return RT, receipt_t, config_t, resume, prep, c_old, r_old


def prepare(T, stage_call, facts_path, dest):
    N = T + 1
    RT, receipt_t, config_t, resume, prep, c_old, r_old = template(T, stage_call)
    facts = json.loads(Path(facts_path).read_bytes())
    E0, S0 = resume['epoch'], resume['global_step']
    E, S = facts['completed_epochs'], facts['global_step']
    assert facts['attempt'] == T and facts['root_id'] == 'cl829-mtr-womd-s20261006-a%04d' % T, facts
    assert isinstance(E, int) and E0 < E < 40 and isinstance(S, int) and S > S0, (E0, E, S0, S)
    assert re.fullmatch('[0-9a-f]{32}', facts['run_id']) and re.fullmatch('[0-9a-f]{64}', facts['checkpoint_sha256'])
    dest.mkdir(exist_ok=False)

    def put(name, text):
        (dest / name).write_bytes(text.replace('\r\n', '\n').encode())

    a = lambda k: 'a%04d' % k
    mapping = {
        'evo_nas_cuda_recovery%d' % (T - 1): 'evo_nas_cuda_recovery%d' % T,
        'evo_nas_cuda_recovery%d' % T: 'evo_nas_cuda_recovery%d' % N,
        a(T - 1): a(T), a(T): a(N), 'fr%d' % (T - 1): 'fr%d' % T,
        resume['run_id']: facts['run_id'], c_old: sha(config_t), r_old: sha(receipt_t),
        resume['sha256']: facts['checkpoint_sha256'],
        '==%d' % E0: '==%d' % E, "'epoch':%d" % E0: "'epoch':%d" % E, "'completed_epoch':%d" % E0: "'completed_epoch':%d" % E,
        str(S0): str(S), 'epoch=%03d' % (E0 + 1): 'epoch=%03d' % (E + 1),
        '%s CUDA launch-timeout interruption' % ORD[T - 7]: '%s CUDA launch-timeout interruption' % ORD[N - 7],
        'epoch%d, repeat incomplete epoch%d' % (E0, E0 + 1): 'epoch%d, repeat incomplete epoch%d' % (E, E + 1)}
    new = checked('prepare', prep, mapping)
    # The lines that change must be the lines that changed one attempt earlier (same template structure).
    prev = (HERE / ('recovery%d' % (T - 1)) / ('prepare_resume%d.py' % (T - 1))).read_text(encoding='utf-8')
    assert changed_lines(prep, new) == changed_lines(prev, prep), 'prepare: changed lines differ from the previous step'
    put('prepare_resume%d.py' % N, new)
    driver = (RT / 'run_three_seeds_nas.py').read_text(encoding='utf-8')
    put('run_three_seeds_nas.py', checked('driver', driver, {'evo_nas_cuda_recovery%d' % T: 'evo_nas_cuda_recovery%d' % N,
                                                             'fr%d' % T: 'fr%d' % N}))
    put('read_current.sh', checked('read_current', (RT / 'read_current.sh').read_text(encoding='utf-8'),
                                   {'fr%d' % T: 'fr%d' % N, a(T): a(N)}))
    put('PREPARE_DIFF.txt', ''.join(difflib.unified_diff(prep.splitlines(True), new.splitlines(True),
                                                         fromfile='prepare_resume%d.py' % T, tofile='prepare_resume%d.py' % N)))
    put('DRIVER_DIFF.txt', ''.join(difflib.unified_diff(driver.splitlines(True), (dest / 'run_three_seeds_nas.py').read_text(encoding='utf-8').splitlines(True),
                                                        fromfile='recovery%d/run_three_seeds_nas.py' % T, tofile='recovery%d/run_three_seeds_nas.py' % N)))
    files = {}
    for name in ('prepare_resume%d.py' % N, 'run_three_seeds_nas.py'):
        raw = (dest / name).read_bytes()
        compile(raw, name, 'exec')
        files[name] = {'sha256': hashlib.sha256(raw).hexdigest(), 'base64': base64.b64encode(raw).decode()}
    stage_map = {'nas_cuda_recovery%d' % (T - 1): 'nas_cuda_recovery%d' % T, 'nas_cuda_recovery%d' % T: 'nas_cuda_recovery%d' % N,
                 'evo_nas_cuda_recovery%d' % (T - 1): 'evo_nas_cuda_recovery%d' % T, 'evo_nas_cuda_recovery%d' % T: 'evo_nas_cuda_recovery%d' % N,
                 'fr%d' % (T - 1): 'fr%d' % T, 'prepare_resume%d.py' % T: 'prepare_resume%d.py' % N, 'CL829_PREP%d' % T: 'CL829_PREP%d' % N}
    stage_lines = (RT / ('stage_and_prepare%d.sh' % T)).read_text(encoding='utf-8').split('\n')
    at = [i for i, line in enumerate(stage_lines) if line.startswith('files=')]
    assert len(at) == 1, at
    rest = '\n'.join(l for i, l in enumerate(stage_lines) if i != at[0])
    assert all(k in rest for k in stage_map), [k for k in stage_map if k not in rest]
    put('stage_and_prepare%d.sh' % N, '\n'.join('files=' + repr(files) if i == at[0] else adapt(line, stage_map) for i, line in enumerate(stage_lines)))
    put('FACTS%d_USED.json' % N, json.dumps(facts, indent=2, sort_keys=True) + '\n')
    for p in sorted(dest.iterdir()):
        if p.is_file():
            print(p.name, sha(p))


def launch(T, stage_call, receipt_n, config_n, dest):
    N = T + 1
    RT, receipt_t, config_t, resume, prep, c_old, r_old = template(T, stage_call)
    E0, S0 = resume['epoch'], resume['global_step']
    facts = json.loads((dest / ('FACTS%d_USED.json' % N)).read_bytes())
    E, S = facts['completed_epochs'], facts['global_step']
    receipt_n, config_n = Path(receipt_n), Path(config_n)
    res_n = json.loads(receipt_n.read_bytes())[0]
    assert res_n['resume']['epoch'] == E and res_n['resume']['global_step'] == S and res_n['resume']['sha256'] == facts['checkpoint_sha256']
    assert res_n['config']['sha256'] == sha(config_n)

    def put(name, text):
        with (dest / name).open('xb') as handle:
            handle.write(text.replace('\r\n', '\n').encode())

    launch_map = {
        'evo_nas_cuda_recovery%d' % (T - 1): 'evo_nas_cuda_recovery%d' % T, 'evo_nas_cuda_recovery%d' % T: 'evo_nas_cuda_recovery%d' % N,
        'nas_cuda_recovery%d' % (T - 1): 'nas_cuda_recovery%d' % T, 'nas_cuda_recovery%d' % T: 'nas_cuda_recovery%d' % N,
        'fr%d' % (T - 1): 'fr%d' % T, 'fr%d' % T: 'fr%d' % N,
        sha(receipt_t): sha(receipt_n), sha(RT / 'run_three_seeds_nas.py'): sha(dest / 'run_three_seeds_nas.py'),
        '%s CUDA-timeout' % ORD[T - 7]: '%s CUDA-timeout' % ORD[N - 7], 'epoch%d' % E0: 'epoch%d' % E}
    text = checked('launch', (RT / ('launch_resume%d.sh' % T)).read_text(encoding='utf-8'), launch_map)
    put('launch_resume%d.sh' % N, text)
    verify_map = {
        'fr%d' % T: 'fr%d' % N, 'a%04d' % T: 'a%04d' % N, 'evo_nas_cuda_recovery%d' % (T - 1): 'evo_nas_cuda_recovery%d' % T,
        "step['epoch']==%d" % (E0 + 1): "step['epoch']==%d" % (E + 1), str(S0 + 2): str(S + 2), str(S0): str(S),
        "first['epoch']==%d" % (E0 + 1): "first['epoch']==%d" % (E + 1),
        "at_completed_epoch']==%d" % E0: "at_completed_epoch']==%d" % E, sha(config_t): sha(config_n)}
    verify = checked('verify', (RT / ('verify_progress%d.sh' % T)).read_text(encoding='utf-8'), verify_map)
    put('verify_progress%d.sh' % N, verify)
    put('launch_verify%d.sh' % N, text + 'echo CL829_SUBMIT%d_DONE\n' % N + verify + 'echo CL829_VERIFY%d_END\n' % N)
    for n in ('launch_resume%d.sh' % N, 'verify_progress%d.sh' % N, 'launch_verify%d.sh' % N):
        print(n, sha(dest / n))


def main():
    mode, T, call = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
    if mode == 'prepare':
        dest = Path(sys.argv[5]) if len(sys.argv) > 5 else HERE / ('recovery%d' % (T + 1))
        prepare(T, call, sys.argv[4], dest)
    elif mode == 'launch':
        dest = Path(sys.argv[6]) if len(sys.argv) > 6 else HERE / ('recovery%d' % (T + 1))
        launch(T, call, sys.argv[4], sys.argv[5], dest)
    else:
        raise SystemExit('mode must be prepare or launch')


if __name__ == '__main__':
    main()
