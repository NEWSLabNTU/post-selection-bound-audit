"""Acceptance rows 3 and 5 (launcher side).  Reads only; the launcher's own functions are run with a stand-in for Popen in a temporary folder.
usage: python -B check_launcher.py --model launch_07_a0001.py --new LAUNCHER --config CONFIG --entry DIR --resume-program auto_resume_142.py --resume-facts FACTS"""
import argparse
import ast
import difflib
import hashlib
import json
import sys
import tempfile
import types
from pathlib import Path

ap = argparse.ArgumentParser()
for k in ('model', 'new', 'config', 'entry', 'resume-program', 'resume-facts'):
    ap.add_argument('--' + k, type=Path, required=True)
a = ap.parse_args()
old, new = a.model.read_text(encoding='utf-8'), a.new.read_text(encoding='utf-8')
fields = {k: v['value'] for k, v in json.loads(a.config.read_bytes())['fields'].items()}
rows = []


def prop(name, ok, note=''):
    rows.append(bool(ok))
    print('%s %s %s' % ('HOLDS' if ok else 'VIOLATED', name, note))


delta = [x for x in difflib.unified_diff(old.splitlines(), new.splitlines(), n=0, lineterm='') if x[:1] in '+-' and x[:3] not in ('+++', '---')]
print('\n'.join(delta))
ID = 'cl829-mtr-nuplan-s20261008'
want = ["ID = '%s'" % ID, "CTRL = ROOT / 'control' / (ID + '-gpu1')", "ATTEMPT = ID + '-a0002'", "CONFIG = CTRL / '%s'" % a.config.name,
        "SHA = '%s'" % hashlib.sha256(a.config.read_bytes()).hexdigest(), "    short_tmp = ROOT / 'tmp-n08-a2'"]
added = [x[1:] for x in delta if x[0] == '+']
prop('L1 against launch_07_a0001.py only the title and six constants differ', added[1:] == want and added[0].startswith('"""') and len([x for x in delta if x[0] == '-']) == 7)
cmd = [n for n in ast.walk(ast.parse(new)) if isinstance(n, ast.Assign) and getattr(n.targets[0], 'id', '') == 'cmd']
words = [e.value for e in cmd[0].value.elts if isinstance(e, ast.Constant)] if len(cmd) == 1 else []
prop('L2 the command is --mode train with a configuration and its digest; no resume argument anywhere in the file', words == ['-I', '-S', '-B', '--mode', 'train', '--config', '--config-sha256'] and 'resume' not in new,
     json.dumps(words))
prop('L3 card, bus and output in the launcher equal the configuration', "UUID = '%s'" % fields['required_process_env']['CUDA_VISIBLE_DEVICES'] in new and "'%s','NVIDIA A100-PCIE-40GB','Disabled'" % fields['gpu_bus_id'] in new
     and fields['output_dir'] == '/tmp3/thsxw_mtr_formal/runs/' + ID + '-a0002' and "query=['nvidia-smi','-i','1']" in new)
entry = (a.entry / 'train_entry.py').read_text(encoding='utf-8')
prop('L4 the entry itself refuses resume arguments in train mode', "if flow != 'resume' and any(supplied):\n            raise Refused(EXIT_CONFIG, 'resume arguments are only for resume')" in entry
     and hashlib.sha256(entry.encode()).hexdigest() == fields['entry_code_sha256']['train_entry.py'])

calls = []


class Popen:
    pid = 1

    def __init__(self, cmd, **kw):
        calls.append(cmd)


with tempfile.TemporaryDirectory() as tmp:
    m = types.ModuleType('launcher')
    m.__file__ = str(a.new)
    src = new.replace("ROOT = Path('/tmp3/thsxw_mtr_formal')", 'ROOT = Path(%r)' % tmp)
    tree = ast.parse(src)
    main = tree.body.pop()                       # the `if __name__` block, run below with sys.argv = submit
    exec(compile(tree, 'launcher', 'exec'), m.__dict__)
    m.subprocess = types.SimpleNamespace(Popen=Popen, DEVNULL=-3, STDOUT=-2)
    m.CTRL.mkdir(parents=True)
    seen, argv = [], sys.argv
    for _ in range(2):
        sys.argv = ['launcher', 'submit']
        try:
            exec(compile(ast.Module(body=main.body, type_ignores=[]), 'launcher', 'exec'), m.__dict__)
            seen.append('started')
        except FileExistsError:
            seen.append('refused: the job folder exists')
    sys.argv = argv
prop('L5 a second submit is refused before any process is started', seen == ['started', 'refused: the job folder exists'] and len(calls) == 1, json.dumps(seen))

sys.path.insert(0, str(Path(__file__).resolve().parent))
import fcntl_standin  # noqa: F401  (PC stand-in for fcntl, needed to import the resume program)
w = types.ModuleType('watcher')
w.__file__ = str(a.resume_program)
exec(compile(a.resume_program.read_text(encoding='utf-8'), 'watcher', 'exec'), w.__dict__)
f = json.loads(a.resume_facts.read_bytes())
origin = {'checkpoint_path': fields['output_dir'] + '/checkpoints/epoch=005-x.ckpt', 'checkpoint_sha256': '0' * 64, 'run_id': 'r', 'root_id': ID + '-a0002'}
try:
    t = w.render_launcher(new, f, f['first_attempt'] + 1, '/x/c.json', '1' * 64, origin)
    ok = "ATTEMPT = ID + '-a0003'" in t and "'tmp-n08-a3'" in t and "'--mode','resume'" in t and "UUID = '%s'" % f['gpu_uuid'] in t and "(ID + '-gpu1')" in t
except w.Stop as e:
    ok = False
    print('render refused:', e.code, e.seen)
prop('L6 the auto-resume program can derive attempt a0003 from this launcher, on the same card', ok and f['gpu_uuid'] == fields['required_process_env']['CUDA_VISIBLE_DEVICES'])
job = Path(f['control']) / ('runner-%s-a%04d' % (f['identity'], f['first_attempt']))
prop('L7 its facts name this attempt only: first attempt 2, new control, state and archive, GPU1', f['first_attempt'] == 2 and f['launcher_sha256'] == hashlib.sha256(a.new.read_bytes()).hexdigest()
     and f['config_sha256'] == hashlib.sha256(a.config.read_bytes()).hexdigest() and f['control'].endswith('-gpu1') and f['nas'] == json.loads(a.config.read_bytes())['mtr']['replica']['path']
     and 'a0001' not in json.dumps(f), job.as_posix())
print('LAUNCHER_CHECK %s %d/%d' % ('PASS' if all(rows) else 'FAIL', sum(rows), len(rows)))
sys.exit(0 if all(rows) else 1)
