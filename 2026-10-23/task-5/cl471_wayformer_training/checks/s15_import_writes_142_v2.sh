# CL536 package evidence, R2 prerequisite 2: what does the training runtime try to write when it is imported and the model is built?
# Read-only by construction (note 02 A.1): an audit hook refuses and records every Python-level write, rename, delete and child process,
# the file size limit is 0, no CUDA device is visible, nothing stays running.  Real functions: load_runtime, resolve_model_config, build_model.
# Not seen: writes made in C without a Python audit event, CUDA start-up, the data loader's workers, the trainer.
nvidia-smi --query-gpu=index,memory.used --format=csv,noheader
echo "NOW $(date -Iseconds)"
cd /home/thsxw/wf_train/entry || exit 4
CUDA_VISIBLE_DEVICES='' CUBLAS_WORKSPACE_CONFIG=:4096:8 OMP_NUM_THREADS=4 \
PYTHONPATH=/home/thsxw/cl464/src/MetaDrive:/home/thsxw/cl464/src/ScenarioNet \
nice -n 19 timeout 900 /home/thsxw/cl464/venv310/bin/python -B - <<'IMPORTS'
import atexit
import json
import os
import resource
import sys
import tempfile
import traceback

seen = []
MUTATE = ('os.mkdir', 'os.rename', 'os.remove', 'os.rmdir', 'os.symlink', 'os.link', 'os.truncate', 'os.chmod', 'os.utime',
          'subprocess.Popen', 'os.system', 'os.posix_spawn', 'os.fork', 'os.forkpty', 'shutil.rmtree')


def where():
    frames = [f for f in traceback.extract_stack()[:-2] if f.filename not in ('<stdin>',) and not f.filename.startswith('<frozen')]
    return ['%s:%d' % (f.filename, f.lineno) for f in frames[-3:]]


def hook(event, args):
    if event == 'open':
        path, mode, flags = args
        if isinstance(path, int) or str(path) == '/dev/null':
            return
        write = (set(mode) & set('wax+')) if isinstance(mode, str) else (flags & (os.O_WRONLY | os.O_RDWR | os.O_CREAT | os.O_TRUNC))
        if write:
            seen.append(('open', str(path), where()))
            raise PermissionError(13, 'read-only probe', str(path))
    elif event in MUTATE:
        seen.append((event, str(args[0])[:200] if args else '', where()))
        raise PermissionError(13, 'read-only probe', event)


def report():
    print('WRITE_ATTEMPTS %d' % len(seen))
    for event, path, w in seen:
        print('ATTEMPT %s %s from %s' % (event, path, ' < '.join(reversed(w))))
    print('IMPORTS_REPORT_END', flush=True)


atexit.register(report)
tempfile.tempdir = '/tmp'  # so that asking for the temp directory is not itself a test write
real_mkdtemp = tempfile.mkdtemp


def recorded_mkdtemp(suffix=None, prefix=None, dir=None):
    if 'filelock' in sys._getframe(1).f_code.co_filename or any('/filelock/' in x for x in where()):
        return real_mkdtemp(suffix, prefix, dir)  # as in v1: the hook refuses it and filelock copes
    path = '%s/%scl539-not-created-%d%s' % (dir or tempfile.gettempdir(), prefix or 'tmp', len(seen), suffix or '')
    seen.append(('tempfile.mkdtemp', path, where()))
    return path


tempfile.mkdtemp = recorded_mkdtemp
resource.setrlimit(resource.RLIMIT_CORE, (0, 0))
resource.setrlimit(resource.RLIMIT_FSIZE, (0, resource.getrlimit(resource.RLIMIT_FSIZE)[1]))
sys.addaudithook(hook)
W = '/home/thsxw/wf_train'
sys.path.insert(0, W + '/entry')
import train_entry  # noqa: E402

values = {k: v['value'] for k, v in json.load(open(W + '/configs/gate2b_s1_pin.json'))['fields'].items()}
try:
    rt = train_entry.load_runtime(values)
    print('STAGE load_runtime ok torch=%s lightning=%s' % (rt.torch.__version__, rt.pl.__version__), flush=True)
    cfg = train_entry.resolve_model_config(rt, values)
    print('STAGE resolve_model_config ok', flush=True)
    model = rt.build_model(cfg)
    print('STAGE build_model ok parameters=%d' % sum(p.numel() for p in model.parameters()), flush=True)
    print('modules loaded matplotlib=%s' % ('matplotlib' in sys.modules), flush=True)
except Exception as exc:
    print('STAGE failed %r at %s' % (exc, ' < '.join('%s:%d' % (f.filename, f.lineno) for f in reversed(traceback.extract_tb(exc.__traceback__)[-5:]))), flush=True)
    raise SystemExit(1)
IMPORTS
echo "IMPORTS_EXIT rc=$?"
