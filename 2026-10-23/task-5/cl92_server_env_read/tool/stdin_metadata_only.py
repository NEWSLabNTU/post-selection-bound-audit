PLAN = {"listing_note": "Listed is not accepted. The batch-0001 root is a CLOSED_RESIDUAL residue (C-2R run report 307af6c5...); the old train-s02-batch-0003-autobot-full is a CLOSED_RESIDUAL residue (CL87). Which 0003 root enters the training set is decided by the frozen record, not by this read.", "note": "Copied from CL v0.89 and amended by CL v0.92 P1; prepared only. Root names come from cl88_1_c2r_tools/config/SERIAL_CONFIG_C2R_v4_1_B.json; both batch-0003 names are listed because which one is the training root is not for this read to decide. dev-v1 is deliberately absent and the pattern cannot match it.", "packages": ["torch", "pytorch-lightning", "lightning", "lightning-fabric", "torchmetrics", "numpy", "h5py", "hydra-core", "omegaconf", "scipy", "wandb", "natten", "torch-scatter", "torch-cluster", "waymo-open-dataset-tf-2-12-0", "metadrive-simulator", "scenarionet", "tqdm", "PyYAML", "nvidia-cudnn-cu12", "nvidia-cublas-cu12", "nvidia-cuda-runtime-cu12", "nvidia-cuda-nvrtc-cu12"], "purelib_expected": "/mnt/disk1/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/lib/python3.10/site-packages", "root_pattern": "/mnt/disk1/thsxw/unitraj_av2_v1/data/h5/train-s02-batch-[0-9]{4}-autobot-full(-r[0-9]+)?", "roots": ["/mnt/disk1/thsxw/unitraj_av2_v1/data/h5/train-s02-batch-0001-autobot-full", "/mnt/disk1/thsxw/unitraj_av2_v1/data/h5/train-s02-batch-0002-autobot-full", "/mnt/disk1/thsxw/unitraj_av2_v1/data/h5/train-s02-batch-0003-autobot-full", "/mnt/disk1/thsxw/unitraj_av2_v1/data/h5/train-s02-batch-0003-autobot-full-r2", "/mnt/disk1/thsxw/unitraj_av2_v1/data/h5/train-s02-batch-0004-autobot-full", "/mnt/disk1/thsxw/unitraj_av2_v1/data/h5/train-s02-batch-0005-autobot-full", "/mnt/disk1/thsxw/unitraj_av2_v1/data/h5/train-s02-batch-0006-autobot-full-r2", "/mnt/disk1/thsxw/unitraj_av2_v1/data/h5/train-s02-batch-0007-autobot-full", "/mnt/disk1/thsxw/unitraj_av2_v1/data/h5/train-s02-batch-0008-autobot-full", "/mnt/disk1/thsxw/unitraj_av2_v1/data/h5/train-s02-batch-0009-autobot-full", "/mnt/disk1/thsxw/unitraj_av2_v1/data/h5/train-s02-batch-0010-autobot-full", "/mnt/disk1/thsxw/unitraj_av2_v1/data/h5/train-s02-batch-0011-autobot-full", "/mnt/disk1/thsxw/unitraj_av2_v1/data/h5/train-s02-batch-0012-autobot-full", "/mnt/disk1/thsxw/unitraj_av2_v1/data/h5/train-s02-batch-0013-autobot-full", "/mnt/disk1/thsxw/unitraj_av2_v1/data/h5/train-s02-batch-0014-autobot-full", "/mnt/disk1/thsxw/unitraj_av2_v1/data/h5/train-s02-batch-0015-autobot-full", "/mnt/disk1/thsxw/unitraj_av2_v1/data/h5/train-s02-batch-0016-autobot-full", "/mnt/disk1/thsxw/unitraj_av2_v1/data/h5/train-s02-batch-0017-autobot-full", "/mnt/disk1/thsxw/unitraj_av2_v1/data/h5/train-s02-batch-0018-autobot-full", "/mnt/disk1/thsxw/unitraj_av2_v1/data/h5/train-s02-batch-0019-autobot-full", "/mnt/disk1/thsxw/unitraj_av2_v1/data/h5/train-s02-batch-0020-autobot-full"], "schema": "cl92-server-env-read-plan-v1", "site_files": ["pytorch_lightning/trainer/trainer.py", "pytorch_lightning/callbacks/checkpoint.py", "pytorch_lightning/callbacks/model_checkpoint.py", "pytorch_lightning/loops/fit_loop.py", "pytorch_lightning/loops/training_epoch_loop.py", "pytorch_lightning/trainer/connectors/callback_connector.py", "pytorch_lightning/trainer/connectors/checkpoint_connector.py", "pytorch_lightning/trainer/connectors/data_connector.py", "pytorch_lightning/plugins/io/checkpoint_plugin.py", "pytorch_lightning/plugins/io/torch_plugin.py", "pytorch_lightning/utilities/data.py", "lightning_fabric/utilities/seed.py", "lightning_fabric/utilities/data.py", "lightning_fabric/plugins/io/torch_io.py", "lightning/pytorch/trainer/trainer.py", "lightning/pytorch/callbacks/checkpoint.py", "lightning/pytorch/callbacks/model_checkpoint.py", "lightning/pytorch/loops/fit_loop.py", "lightning/pytorch/loops/training_epoch_loop.py", "lightning/pytorch/trainer/connectors/data_connector.py", "torch/utils/data/dataloader.py", "torch/utils/data/sampler.py", "torch/utils/data/distributed.py", "torch/optim/lr_scheduler.py", "torch/optim/adam.py", "torch/serialization.py"], "site_text_files": ["torch/version.py"], "source_files": ["/mnt/disk1/thsxw/unitraj_av2_v1/isolation/task_E_read_acceptance_v0_10/source/UniTraj_dea7c744_worker_patch/unitraj/train.py", "/mnt/disk1/thsxw/unitraj_av2_v1/isolation/task_E_read_acceptance_v0_10/source/UniTraj_dea7c744_worker_patch/unitraj/datasets/__init__.py", "/mnt/disk1/thsxw/unitraj_av2_v1/isolation/task_E_read_acceptance_v0_10/source/UniTraj_dea7c744_worker_patch/unitraj/datasets/base_dataset.py", "/mnt/disk1/thsxw/unitraj_av2_v1/isolation/task_E_read_acceptance_v0_10/source/UniTraj_dea7c744_worker_patch/unitraj/datasets/autobot_dataset.py", "/mnt/disk1/thsxw/unitraj_av2_v1/isolation/task_E_read_acceptance_v0_10/source/UniTraj_dea7c744_worker_patch/unitraj/datasets/common_utils.py", "/mnt/disk1/thsxw/unitraj_av2_v1/isolation/task_E_read_acceptance_v0_10/source/UniTraj_dea7c744_worker_patch/unitraj/models/__init__.py", "/mnt/disk1/thsxw/unitraj_av2_v1/isolation/task_E_read_acceptance_v0_10/source/UniTraj_dea7c744_worker_patch/unitraj/models/autobot/autobot.py", "/mnt/disk1/thsxw/unitraj_av2_v1/isolation/task_E_read_acceptance_v0_10/source/UniTraj_dea7c744_worker_patch/unitraj/models/base_model/base_model.py", "/mnt/disk1/thsxw/unitraj_av2_v1/isolation/task_E_read_acceptance_v0_10/source/UniTraj_dea7c744_worker_patch/unitraj/utils/utils.py", "/mnt/disk1/thsxw/unitraj_av2_v1/isolation/task_E_read_acceptance_v0_10/source/UniTraj_dea7c744_worker_patch/unitraj/configs/config.yaml", "/mnt/disk1/thsxw/unitraj_av2_v1/isolation/task_E_read_acceptance_v0_10/source/UniTraj_dea7c744_worker_patch/unitraj/configs/method/autobot.yaml"], "source_root": "/mnt/disk1/thsxw/unitraj_av2_v1/isolation/task_E_read_acceptance_v0_10/source/UniTraj_dea7c744_worker_patch"}
ALLOW_IMPORT_TORCH = False
# CL v0.92 read-only server environment read: the body of the stdin script.  NOT RUN against the server in P1.
#
# run_env_read.py prepends PLAN and ALLOW_IMPORT_TORCH and feeds the result to `<interpreter> -B -I -` over stdin.
# It runs nvidia-smi, date and uname -r, reads package metadata and hashes listed files under roots the plan names, reads
# torch/version.py as bounded text, and lists each listed training root one level (names and sizes, never file contents).
# It writes no file of its own and calls no CUDA function of torch.
#
# With ALLOW_IMPORT_TORCH false this script does not itself import torch, Lightning or h5py.  It still starts Python with
# site on, so .pth import lines in site-packages run before the first line here: the env and startup rows record what could
# be seen.  The heavy module check sees sys.modules only, not a library loaded without a module entry.  nvidia-smi talks to
# the driver through NVML, so it is not a plain file read.  Whether the import variant may be used is the user's call.
import errno
import hashlib
import importlib.metadata
import itertools
import json
import os
import re
import stat
import subprocess
import sys
import sysconfig

STATUSES = ('ok', 'absent', 'denied', 'unchecked', 'truncated')
HASH_CAP = 16 * 1024 * 1024
TEXT_CAP = 64 * 1024
PTH_TEXT_CAP = 4 * 1024
PTH_FILE_CAP = 64
ENTRY_CAP = 5000
COMMAND_CAP = 64 * 1024
COMMAND_TIMEOUT = 30
HEAVY = ('torch', 'pytorch_lightning', 'lightning', 'h5py', 'lightning_fabric', 'hydra', 'omegaconf', 'numpy')
STARTUP_NAMES = ('sitecustomize.py', 'usercustomize.py')
NVIDIA_SMI = ['nvidia-smi', '--query-gpu=index,name,driver_version,memory.total,memory.used', '--format=csv']
DATE = ['date', '--iso-8601=seconds']
UNAME = ['uname', '-r']
BOOT_ID = '/proc/sys/kernel/random/boot_id'


def emit(row):
    if row.get('status') not in STATUSES:
        raise ValueError('row without a known status: %r' % (row.get('kind'),))
    sys.stdout.write(json.dumps(row, ensure_ascii=True, sort_keys=True) + '\n')  # ascii: a raw file name cannot break stdout
    sys.stdout.flush()


def failure(exc):
    """Confirmed absent is ENOENT only; every other OSError is a failed read and says nothing about existence."""
    return {'status': 'absent' if exc.errno == errno.ENOENT else 'denied',
            'error': '%s: %s' % (errno.errorcode.get(exc.errno, exc.errno), exc.strerror)}


def heavy_modules():
    return sorted({name.split('.')[0] for name in sys.modules} & set(HEAVY))


def relative_problem(rel):
    if os.path.isabs(rel) or '\\' in rel or '..' in rel.split('/') or os.path.normpath(rel) != rel:
        return 'must be relative, normalized and without ..: %s' % rel
    return None


def check_plan(plan):
    """Every root must match the plan's pattern and name no dev or validation data; a bad plan reads nothing at all."""
    problems = []
    pattern = re.compile(plan['root_pattern'])
    for root in plan['roots']:
        if not pattern.fullmatch(root):
            problems.append('root outside the allowed pattern: %s' % root)
        if re.search(r'(^|[-_/])(dev|val|validation)([-_/]|$)', root, re.I):
            problems.append('root names dev or validation data: %s' % root)
        if os.path.normpath(root) != root or not os.path.isabs(root):
            problems.append('root must be absolute and normalized: %s' % root)
    for base in (plan['purelib_expected'], plan['source_root']):
        if os.path.normpath(base) != base or not os.path.isabs(base):
            problems.append('base must be absolute and normalized: %s' % base)
    for rel in plan['site_files'] + plan['site_text_files']:
        problem = relative_problem(rel)
        if problem:
            problems.append(problem)
    for full in plan['source_files']:
        if os.path.normpath(full) != full or not full.startswith(plan['source_root'] + '/'):
            problems.append('source file outside source_root: %s' % full)
    return problems


def verify_components(path):
    """Walk an authorized path from / with lstat.  None means every component is a real directory.  The plan's literal path
    is what is authorized, never wherever it resolves today, so one link anywhere refuses the whole path."""
    current = '/'
    for part in path.split('/')[1:]:
        current = os.path.join(current, part)
        try:
            info = os.lstat(current)
        except OSError as exc:
            return dict(failure(exc), failed_component=current)
        if stat.S_ISLNK(info.st_mode):
            return {'status': 'unchecked', 'refused': 'symlink_component', 'failed_component': current,
                    'link_target': os.readlink(current)}
        if not stat.S_ISDIR(info.st_mode):
            return {'status': 'unchecked', 'refused': 'component_not_directory', 'failed_component': current}
    return None


def check_file(base, full):
    """Row fields and the path to open (None: do not open).  A link is fine only if it lands inside the verified base."""
    fields = {'is_symlink': os.path.islink(full)}
    if fields['is_symlink']:
        fields['link_target'] = os.readlink(full)
    real = os.path.realpath(full)
    if real != full:
        fields['resolved'] = real
    if not real.startswith(base + '/'):
        return dict(fields, status='unchecked', refused='outside_verified_base'), None
    try:
        info = os.lstat(real)
    except OSError as exc:
        return dict(fields, **failure(exc)), None
    if not stat.S_ISREG(info.st_mode):
        return dict(fields, status='unchecked', refused='not_a_regular_file'), None
    fields['size'] = info.st_size
    if info.st_size > HASH_CAP:
        return dict(fields, status='truncated', complete=False, refused='over_hash_cap'), None
    return fields, real


def read_capped(real, keep):
    """(sha256 or None past the hash cap, first keep bytes, bytes read).  Opens no link and stops at the cap."""
    digest = hashlib.sha256()
    total = 0
    head = b''
    with os.fdopen(os.open(real, os.O_RDONLY | os.O_NOFOLLOW), 'rb') as handle:
        while total <= HASH_CAP:
            block = handle.read(1 << 20)
            if not block:
                break
            if len(head) < keep:
                head += block[:keep - len(head)]
            total += len(block)
            digest.update(block)
    return (digest.hexdigest() if total <= HASH_CAP else None), head, total


def hash_listed(kind, base, base_problem, paths):
    for full in paths:
        row = {'kind': kind, 'path': full, 'sha256': None}
        if base_problem:
            emit(dict(row, status='unchecked', refused='base_unverified'))
            continue
        try:
            fields, real = check_file(base, full)
            row.update(fields)
            if real:
                sha, _head, total = read_capped(real, 0)
                row.update(sha256=sha, size=total, status='ok' if sha else 'truncated')
        except OSError as exc:
            row.update(failure(exc))
        emit(row)


def read_text_file(kind, base, base_problem, full, cap):
    """Bounded text and the SHA of the whole file.  Text past the cap is cut and the row says truncated, never complete."""
    row = {'kind': kind, 'path': full, 'sha256': None, 'text': None}
    if base_problem:
        emit(dict(row, status='unchecked', refused='base_unverified'))
        return
    try:
        fields, real = check_file(base, full)
        row.update(fields)
        if real:
            sha, head, total = read_capped(real, cap)
            complete = sha is not None and total <= cap
            row.update(sha256=sha, size=total, text=head.decode('utf-8', 'replace'), complete=complete, cap_bytes=cap,
                       status='ok' if complete else 'truncated')
    except OSError as exc:
        row.update(failure(exc))
    emit(row)


def scan_purelib(purelib, base_problem):
    """Startup files one level down in purelib, as evidence of what site could have run.  Returns why purelib's metadata
    cannot be taken as a statement of absence (None: it can)."""
    row = {'kind': 'purelib_scan', 'path': purelib, 'startup_files': None}
    if base_problem:
        emit(dict(row, status='unchecked', refused='base_unverified'))
        return 'base_unverified'
    names = []
    count = 0
    truncated = False
    try:
        with os.scandir(purelib) as it:
            for entry in it:
                if count >= ENTRY_CAP:
                    truncated = True
                    break
                count += 1
                if entry.name.endswith('.pth') or entry.name in STARTUP_NAMES:
                    names.append(entry.name)
    except OSError as exc:
        emit(dict(row, **failure(exc)))
        return 'purelib_unreadable'
    if truncated or len(names) > PTH_FILE_CAP:
        # past a cap nothing is hashed or matched further: the names seen so far are all this row can say
        emit(dict(row, startup_files=sorted(names)[:PTH_FILE_CAP], status='truncated', complete=False, entry_cap=ENTRY_CAP))
        return 'purelib_listing_truncated' if truncated else None
    emit(dict(row, startup_files=sorted(names), status='ok', complete=True))
    for name in sorted(names):
        read_text_file('startup_file', purelib, None, os.path.join(purelib, name), PTH_TEXT_CAP)
    return None


def read_packages(names, purelib, gate):
    """Searches the verified purelib only, so absent means not in purelib; a package reachable another way shows in sys_path."""
    for name in names:
        row = {'kind': 'package', 'name': name, 'version': None, 'searched': purelib}
        if gate:
            emit(dict(row, status='unchecked', refused=gate))
            continue
        try:
            versions = [dist.version for dist in itertools.islice(importlib.metadata.distributions(name=name, path=[purelib]), 8)]
            if not versions:
                row.update(status='absent')
            elif None in versions:  # an unreadable METADATA arrives here as version None: found, not absent
                row.update(status='denied', error='metadata has no Version')
            else:
                row.update(status='ok', version=versions[0], all_versions=versions)
        except Exception as exc:  # undecodable METADATA, for one; it is not absence
            row.update(status='denied', error=repr(exc))
        emit(row)


def list_root(root):
    """Names and sizes one level down.  No file under a root is opened, and a linked root is never entered."""
    row = {'kind': 'root_listing', 'root': root, 'entries': None}
    problem = verify_components(root)
    if problem:
        emit(dict(row, **problem))
        return
    entries = []
    truncated = False
    failed = False
    try:
        descriptor = os.open(root, os.O_RDONLY | os.O_DIRECTORY | os.O_NOFOLLOW)
        try:
            with os.scandir(descriptor) as it:
                for entry in it:
                    if len(entries) >= ENTRY_CAP:
                        truncated = True
                        break
                    item = {'name': entry.name, 'size': None, 'is_dir': None, 'is_symlink': None}
                    try:
                        item.update(size=entry.stat(follow_symlinks=False).st_size, is_dir=entry.is_dir(follow_symlinks=False),
                                    is_symlink=entry.is_symlink())
                    except OSError as exc:
                        item.update(error=failure(exc)['error'])
                        failed = True
                    entries.append(item)
        finally:
            os.close(descriptor)
    except OSError as exc:
        emit(dict(row, **failure(exc)))
        return
    incomplete = truncated or failed
    emit(dict(row, entries=sorted(entries, key=lambda e: e['name']), status='truncated' if incomplete else 'ok',
              complete=not incomplete, entry_cap=ENTRY_CAP))


def run_command(kind, argv):
    """A fixed command; failure is recorded and never fatal."""
    row = {'kind': kind, 'argv': argv, 'stdout': None}
    try:
        done = subprocess.run(argv, stdin=subprocess.DEVNULL, stdout=subprocess.PIPE, stderr=subprocess.PIPE,
                              timeout=COMMAND_TIMEOUT, check=False)
    except subprocess.TimeoutExpired:
        emit(dict(row, status='denied', error='timeout after %d s' % COMMAND_TIMEOUT))
        return
    except OSError as exc:
        emit(dict(row, **failure(exc)))
        return
    cap_hit = len(done.stdout) > COMMAND_CAP or len(done.stderr) > COMMAND_CAP
    status = 'denied' if done.returncode != 0 else ('truncated' if cap_hit else 'ok')
    emit(dict(row, returncode=done.returncode, stdout=done.stdout[:COMMAND_CAP].decode('utf-8', 'replace'),
              stderr=done.stderr[:COMMAND_CAP].decode('utf-8', 'replace'), cap_hit=cap_hit, status=status))


def read_boot_id():
    row = {'kind': 'boot_id', 'path': BOOT_ID, 'value': None}
    try:
        with open(BOOT_ID, 'rb') as handle:
            emit(dict(row, value=handle.read(256).decode('ascii', 'replace').strip(), status='ok'))
    except OSError as exc:
        emit(dict(row, **failure(exc)))


def emit_env(plan, purelib, allow_import_torch, base_problem):
    uname = os.uname()
    flags = {name: getattr(sys.flags, name) for name in ('isolated', 'ignore_environment', 'no_site', 'no_user_site', 'dont_write_bytecode')}
    emit({'kind': 'env', 'status': 'ok', 'interpreter': sys.executable, 'python_version': sys.version,
          'uname': {'sysname': uname.sysname, 'release': uname.release, 'version': uname.version, 'machine': uname.machine},
          'purelib': purelib, 'purelib_expected': plan['purelib_expected'], 'purelib_problem': base_problem,
          'allow_import_torch': allow_import_torch, 'flags': flags, 'sys_path': sys.path, 'prefix': sys.prefix,
          'base_prefix': sys.base_prefix, 'exec_prefix': sys.exec_prefix, 'heavy_modules_at_script_start': STARTUP_HEAVY})


def purelib_problem(plan, purelib):
    """purelib is authorized by the plan's literal value; the interpreter reporting it does not make it so."""
    if purelib != plan['purelib_expected']:
        return {'status': 'unchecked', 'refused': 'purelib_differs_from_plan', 'observed': purelib}
    return verify_components(purelib)


def section(name, function, *args):
    """One section failing unexpectedly is recorded and the next still runs, so the done row is always reached."""
    try:
        function(*args)
    except Exception as exc:
        emit({'kind': 'section_error', 'section': name, 'status': 'denied', 'error': repr(exc)})


def checked(name, function, *args):
    """The same for a check whose result gates later reads: a check that fails is a problem, never a pass."""
    try:
        return function(*args)
    except Exception as exc:
        emit({'kind': 'section_error', 'section': name, 'status': 'denied', 'error': repr(exc)})
        return {'status': 'denied', 'refused': 'check_failed', 'error': repr(exc)}


def main(plan, allow_import_torch):
    problems = check_plan(plan)
    if problems:
        emit({'kind': 'refused', 'status': 'denied', 'problems': problems})
        return 3
    section('nvidia_smi', run_command, 'nvidia_smi', NVIDIA_SMI)
    section('date', run_command, 'date', DATE)
    section('uname_r', run_command, 'uname_r', UNAME)
    section('boot_id', read_boot_id)
    purelib = sysconfig.get_paths()['purelib']
    expected = plan['purelib_expected']
    base_problem = checked('purelib_problem', purelib_problem, plan, purelib)
    section('env', emit_env, plan, purelib, allow_import_torch, base_problem)
    gate = checked('purelib_scan', scan_purelib, expected, base_problem)
    section('packages', read_packages, plan['packages'], expected, gate)
    section('site_files', hash_listed, 'site_file', expected, base_problem, [os.path.join(expected, rel) for rel in plan['site_files']])
    for rel in plan['site_text_files']:
        section('site_text_file', read_text_file, 'site_text_file', expected, base_problem, os.path.join(expected, rel), TEXT_CAP)
    source_problem = checked('source_root', verify_components, plan['source_root'])
    if source_problem:
        emit(dict(source_problem, kind='source_root', path=plan['source_root']))
    section('source_files', hash_listed, 'source_file', plan['source_root'], source_problem, plan['source_files'])
    emit({'kind': 'listing_note', 'status': 'ok', 'note': plan['listing_note']})
    for root in plan['roots']:
        section('root_listing', list_root, root)
    if allow_import_torch:
        os.environ['CUDA_VISIBLE_DEVICES'] = ''
        try:
            import torch
            emit({'kind': 'torch_import', 'status': 'ok', 'version': torch.__version__, 'compiled_cuda': torch.version.cuda,
                  'compiled_cudnn': torch.backends.cudnn.version()})
        except Exception as exc:
            emit({'kind': 'torch_import', 'status': 'denied', 'error': repr(exc)})
    heavy = heavy_modules()
    refused = not allow_import_torch and bool(heavy)
    emit({'kind': 'done', 'status': 'denied' if refused else 'ok', 'heavy_modules_imported': heavy})
    return 4 if refused else 0


STARTUP_HEAVY = heavy_modules()
sys.exit(main(PLAN, ALLOW_IMPORT_TORCH))  # noqa: F821  (both names are prepended by run_env_read.py)
