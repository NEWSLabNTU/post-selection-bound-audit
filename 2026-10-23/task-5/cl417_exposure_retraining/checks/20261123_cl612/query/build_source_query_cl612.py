"""CL612 (answer to question 1, ANSWER_CL612_Q1_SOURCES.md 3c2d9858...): build query_sources_cl612_241.sh, one read-only script for 241
that prints the text of the library and UniTraj files the walk from train_entry.py:699 to the first training forward pass needs.

Same shape as the CL587 builder r2: bash header (nvidia-smi first, one marker line, then `exec nice -n 19 env CUDA_VISIBLE_DEVICES= "$PY" -I -B -`)
followed by the Python program as the rest of the same stream; no here-document, no temporary file, nothing written on 241.  The program
imports no torch and no Lightning; it opens only the files named below, by explicit path (no directory listing, no walk), and prints for
each: path, size, SHA-256, the bound SHA-256 where M_X v2's payload binds one (observed beside expected), then the bytes verbatim between
marker lines.  It also prints the versions read from the packages' own version files, the interpreter's real path, and the wheel RECORD of
pytorch_lightning and lightning_fabric (named from the version read), plus the lines of torch's RECORD for the files fetched here.
Expected digests come from M_X v2's job_payload.json (checked by SHA here): common.bound_import_sha256 (18 library files) and
common.bound_source_sha256 (UniTraj).  Writes one new file; sends nothing; applies ssh_log.py's DENY and rm rules to the result.

usage: python -I -B build_source_query_cl612.py OUT"""
import hashlib, importlib.util, json, sys

T5 = 'D:/Codex/2026-10-23/task-5/'
V2 = T5 + 'cl417_exposure_retraining/launch/out_r2/241/00000000_04_00.0/cl417-mx-s20261007-v2/'
WRAPPER = T5 + 'cl131_post_seed2_tools/phase_b/ssh_log.py'
WANT = {V2 + 'job_payload.json': '6ea5b9af75388eaff3bfc4f3cfbbe484ea955657405d7f18fdea13808a0f16e8',
        V2 + 'start_241.sh': '152f35991664a0a9319e4b0ae5753377777d62d9c7dda6d93f995a6cb508126e',
        WRAPPER: 'a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2'}
sha = lambda b: hashlib.sha256(b).hexdigest()
raw = {}
for p, h in WANT.items():
    with open(p, 'rb') as f:
        raw[p] = f.read()
    if sha(raw[p]) != h:
        sys.exit('STOP: %s is not %s' % (p, h))
payload = json.loads(raw[V2 + 'job_payload.json'].decode('utf-8'))
common = payload['common']
purelib = common['site_pth_bindings']['purelib']
unitraj_root = common['unitraj_root']
interpreter = payload['interpreter']
py_line = raw[V2 + 'start_241.sh'].decode('utf-8').split('\n')[8]
if py_line != 'PY=' + interpreter:
    sys.exit('STOP: start:9 is not the payload interpreter')
bound_lib = dict(common['bound_import_sha256'])
bound_src = dict(common['bound_source_sha256'])

PL = ['version.info', '__init__.py', '__version__.py', '__about__.py',
      'trainer/__init__.py', 'trainer/trainer.py', 'trainer/call.py', 'trainer/setup.py', 'trainer/states.py', 'trainer/configuration_validator.py',
      'trainer/connectors/accelerator_connector.py', 'trainer/connectors/callback_connector.py', 'trainer/connectors/checkpoint_connector.py',
      'trainer/connectors/data_connector.py', 'trainer/connectors/signal_connector.py',
      'trainer/connectors/logger_connector/logger_connector.py', 'trainer/connectors/logger_connector/result.py',
      'trainer/connectors/logger_connector/fx_validator.py',
      'loops/__init__.py', 'loops/loop.py', 'loops/fit_loop.py', 'loops/training_epoch_loop.py', 'loops/evaluation_loop.py', 'loops/progress.py',
      'loops/utilities.py', 'loops/fetchers.py', 'loops/optimization/__init__.py', 'loops/optimization/automatic.py', 'loops/optimization/closure.py',
      'strategies/strategy.py', 'strategies/single_device.py',
      'accelerators/accelerator.py', 'accelerators/cuda.py',
      'core/module.py', 'core/hooks.py', 'core/optimizer.py', 'core/mixins/hparams_mixin.py',
      'plugins/precision/precision.py',
      'callbacks/__init__.py', 'callbacks/callback.py', 'callbacks/checkpoint.py', 'callbacks/model_checkpoint.py', 'callbacks/model_summary.py',
      'callbacks/progress/__init__.py', 'callbacks/progress/progress_bar.py', 'callbacks/progress/tqdm_progress.py',
      'utilities/model_summary/__init__.py', 'utilities/model_summary/model_summary.py', 'utilities/model_helpers.py', 'utilities/data.py',
      'utilities/seed.py', 'utilities/combined_loader.py', 'utilities/signature_utils.py', 'utilities/compile.py']
FABRIC = ['version.info', '__init__.py', 'connector.py', 'utilities/device_dtype_mixin.py', 'utilities/apply_func.py', 'utilities/seed.py',
          'utilities/data.py', 'utilities/optimizer.py', 'utilities/distributed.py', 'plugins/precision/precision.py', 'plugins/io/torch_io.py',
          'accelerators/cuda.py', 'accelerators/accelerator.py']
TORCH = ['version.py', '__future__.py', 'random.py', 'cuda/random.py', 'nn/modules/module.py', 'nn/parameter.py', 'utils/data/dataloader.py',
         'utils/data/sampler.py', 'utils/data/distributed.py', 'optim/optimizer.py', 'optim/adam.py', 'optim/lr_scheduler.py', 'serialization.py']
UNITRAJ = ['unitraj/configs/config.yaml', 'unitraj/configs/method/autobot.yaml', 'unitraj/utils/utils.py', 'unitraj/utils/visualization.py']
files = []  # (label, path, expected or None)
for pkg, names in (('pytorch_lightning', PL), ('lightning_fabric', FABRIC), ('torch', TORCH)):
    for n in names:
        rel = pkg + '/' + n
        files.append(('lib:' + rel, purelib + '/' + rel, bound_lib.get(rel)))
for rel in sorted(bound_lib):  # every bound library file, even if not named above
    if not any(lab == 'lib:' + rel for lab, _, _ in files):
        files.append(('lib:' + rel, purelib + '/' + rel, bound_lib[rel]))
for rel in UNITRAJ:
    files.append(('unitraj:' + rel, unitraj_root + '/' + rel, bound_src.get(rel)))
for lab, _, exp in files:
    if exp is None and lab.startswith('unitraj:'):
        sys.exit('STOP: %s has no bound digest in the payload' % lab)
torch_record_wanted = ['torch/' + n for n in TORCH]

HEADER = r'''nvidia-smi < /dev/null
echo "R_NVSMI_RC=$?"
# CL612 (CL417): read-only print of the library and UniTraj source files the walk to the first training forward pass needs.  Built by
# build_source_query_cl612.py; sent once by send_one.py.  It creates or changes no file and signals nothing.  No here-document: the Python
# program is the rest of this stream, which bash has not read yet, so nothing goes to a temporary file.
echo "R_BEGIN cl612-sources date=$(date -Is < /dev/null) host=$(hostname < /dev/null) shell_pid=$$ bash=$BASH_VERSION"
__PYLINE__
exec nice -n 19 env CUDA_VISIBLE_DEVICES= "$PY" -I -B -
'''

BODY = r'''# CL612 Python part: read-only; standard library only; explicit paths only.
import hashlib, os, sys, time

T0 = time.time()
OUT = sys.stdout.buffer
PURELIB = __PURELIB__
INTERPRETER = __INTERPRETER__
FILES = __FILES__
TORCH_RECORD_WANTED = __TORCH_RECORD__
MARK = b'@@CL612@@'


def line(*parts):
    OUT.write(('|'.join(str(p) for p in parts) + '\n').encode('utf-8', 'backslashreplace'))
    OUT.flush()


def read(path):
    with open(path, 'rb') as f:
        return f.read()


def show(label, path, expected):
    if not os.path.isfile(path):
        line('F_ABSENT', label, path, 'observed=absent', 'expected=%s' % (expected or 'a file'))
        return
    data = read(path)
    got = hashlib.sha256(data).hexdigest()
    verdict = 'unbound' if expected is None else ('match' if got == expected else 'MISMATCH')
    line('F_BEGIN', label, path, 'observed=bytes %d sha256 %s' % (len(data), got), 'expected=%s' % (expected or 'not bound'), verdict,
         'trailing_newline=%s' % ('yes' if data.endswith(b'\n') else 'no'))
    OUT.write(MARK + b'BEGIN\n' + data + (b'' if data.endswith(b'\n') else b'\n') + MARK + b'END\n')
    line('F_END', label, got)


line('R_PY', 'observed=python %s executable %s realpath %s nice %d CUDA_VISIBLE_DEVICES=%r' % (
    sys.version.split()[0], sys.executable, os.path.realpath(sys.executable), os.nice(0), os.environ.get('CUDA_VISIBLE_DEVICES')),
    'expected=interpreter %s, nice 19' % INTERPRETER)
versions = {}
for pkg, rel in (('pytorch_lightning', 'pytorch_lightning/version.info'), ('lightning_fabric', 'lightning_fabric/version.info')):
    p = os.path.join(PURELIB, rel)
    versions[pkg] = read(p).decode('utf-8').splitlines()[0].strip() if os.path.isfile(p) else None
p = os.path.join(PURELIB, 'torch/version.py')
if os.path.isfile(p):
    for ln in read(p).decode('utf-8').splitlines():
        if ln.startswith('__version__'):
            versions['torch'] = ln.split('=', 1)[1].strip().strip('\'"')
line('R_VERSIONS', 'observed=%s' % sorted(versions.items()), 'expected=read from the packages\' own version files')
for label, path, expected in FILES:
    show(label, path, expected)
for pkg in ('pytorch_lightning', 'lightning_fabric'):
    v = versions.get(pkg)
    rec = os.path.join(PURELIB, '%s-%s.dist-info' % (pkg, v), 'RECORD') if v else None
    show('record:%s' % pkg, rec or '(no version)', None)
v = versions.get('torch')
rec = os.path.join(PURELIB, 'torch-%s.dist-info' % v, 'RECORD') if v else None
if rec and os.path.isfile(rec):
    data = read(rec)
    line('T_RECORD', rec, 'observed=bytes %d sha256 %s' % (len(data), hashlib.sha256(data).hexdigest()), 'expected=present')
    for ln in data.decode('utf-8', 'replace').splitlines():
        if ln.split(',', 1)[0] in TORCH_RECORD_WANTED:
            line('T_RECORD_LINE', ln)
else:
    line('T_RECORD', rec, 'observed=absent', 'expected=present')
line('R_END', 'observed=elapsed_s %.1f' % (time.time() - T0), 'expected=the end is reached')
'''

body = (BODY.replace('__PURELIB__', repr(purelib)).replace('__INTERPRETER__', repr(interpreter))
        .replace('__FILES__', repr(files)).replace('__TORCH_RECORD__', repr(torch_record_wanted)))
text = HEADER.replace('__PYLINE__', py_line) + body
data = text.encode('ascii')
spec = importlib.util.spec_from_file_location('ssh_log', WRAPPER)
W = importlib.util.module_from_spec(spec)
spec.loader.exec_module(W)
deny = sorted(set(m.group(0) for m in W.DENY.finditer(text)))
rms = W.RM.findall(text)
with open(sys.argv[1], 'xb') as f:
    f.write(data)
print('PY %s' % py_line)
print('FILES %d (lib %d, unitraj %d); bound library files covered %d of %d' % (
    len(files), sum(1 for l, _, _ in files if l.startswith('lib:')), sum(1 for l, _, _ in files if l.startswith('unitraj:')),
    sum(1 for l, _, e in files if l.startswith('lib:') and e is not None), len(bound_lib)))
for lab, path, exp in files:
    print('FILE %s expected=%s' % (lab, exp or 'not bound'))
print('WRAPPER_RULES deny=%s rm=%s' % (deny, rms))
print('SCRIPT %s bytes=%d sha256=%s' % (sys.argv[1], len(data), sha(data)))
sys.exit(0 if not deny and not rms else 4)
