PLAN = {"listing_note": "Listed is not accepted. The batch-0001 root is a CLOSED_RESIDUAL residue (C-2R run report 307af6c5...); the old train-s02-batch-0003-autobot-full is a CLOSED_RESIDUAL residue (CL87). Which 0003 root enters the training set is decided by the frozen record, not by this read.", "note": "Copied from CL v0.89 and amended by CL v0.92 P1; prepared only. Root names come from cl88_1_c2r_tools/config/SERIAL_CONFIG_C2R_v4_1_B.json; both batch-0003 names are listed because which one is the training root is not for this read to decide. dev-v1 is deliberately absent and the pattern cannot match it.", "packages": ["torch", "pytorch-lightning", "lightning", "lightning-fabric", "torchmetrics", "numpy", "h5py", "hydra-core", "omegaconf", "scipy", "wandb", "natten", "torch-scatter", "torch-cluster", "waymo-open-dataset-tf-2-12-0", "metadrive-simulator", "scenarionet", "tqdm", "PyYAML", "nvidia-cudnn-cu12", "nvidia-cublas-cu12", "nvidia-cuda-runtime-cu12", "nvidia-cuda-nvrtc-cu12"], "purelib_expected": "/mnt/disk1/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/lib/python3.10/site-packages", "root_pattern": "/mnt/disk1/thsxw/unitraj_av2_v1/data/h5/train-s02-batch-[0-9]{4}-autobot-full(-r[0-9]+)?", "roots": ["/mnt/disk1/thsxw/unitraj_av2_v1/data/h5/train-s02-batch-0001-autobot-full", "/mnt/disk1/thsxw/unitraj_av2_v1/data/h5/train-s02-batch-0002-autobot-full", "/mnt/disk1/thsxw/unitraj_av2_v1/data/h5/train-s02-batch-0003-autobot-full", "/mnt/disk1/thsxw/unitraj_av2_v1/data/h5/train-s02-batch-0003-autobot-full-r2", "/mnt/disk1/thsxw/unitraj_av2_v1/data/h5/train-s02-batch-0004-autobot-full", "/mnt/disk1/thsxw/unitraj_av2_v1/data/h5/train-s02-batch-0005-autobot-full", "/mnt/disk1/thsxw/unitraj_av2_v1/data/h5/train-s02-batch-0006-autobot-full-r2", "/mnt/disk1/thsxw/unitraj_av2_v1/data/h5/train-s02-batch-0007-autobot-full", "/mnt/disk1/thsxw/unitraj_av2_v1/data/h5/train-s02-batch-0008-autobot-full", "/mnt/disk1/thsxw/unitraj_av2_v1/data/h5/train-s02-batch-0009-autobot-full", "/mnt/disk1/thsxw/unitraj_av2_v1/data/h5/train-s02-batch-0010-autobot-full", "/mnt/disk1/thsxw/unitraj_av2_v1/data/h5/train-s02-batch-0011-autobot-full", "/mnt/disk1/thsxw/unitraj_av2_v1/data/h5/train-s02-batch-0012-autobot-full", "/mnt/disk1/thsxw/unitraj_av2_v1/data/h5/train-s02-batch-0013-autobot-full", "/mnt/disk1/thsxw/unitraj_av2_v1/data/h5/train-s02-batch-0014-autobot-full", "/mnt/disk1/thsxw/unitraj_av2_v1/data/h5/train-s02-batch-0015-autobot-full", "/mnt/disk1/thsxw/unitraj_av2_v1/data/h5/train-s02-batch-0016-autobot-full", "/mnt/disk1/thsxw/unitraj_av2_v1/data/h5/train-s02-batch-0017-autobot-full", "/mnt/disk1/thsxw/unitraj_av2_v1/data/h5/train-s02-batch-0018-autobot-full", "/mnt/disk1/thsxw/unitraj_av2_v1/data/h5/train-s02-batch-0019-autobot-full", "/mnt/disk1/thsxw/unitraj_av2_v1/data/h5/train-s02-batch-0020-autobot-full"], "schema": "cl92-server-env-read-plan-v1", "site_files": ["pytorch_lightning/trainer/trainer.py", "pytorch_lightning/callbacks/checkpoint.py", "pytorch_lightning/callbacks/model_checkpoint.py", "pytorch_lightning/loops/fit_loop.py", "pytorch_lightning/loops/training_epoch_loop.py", "pytorch_lightning/trainer/connectors/callback_connector.py", "pytorch_lightning/trainer/connectors/checkpoint_connector.py", "pytorch_lightning/trainer/connectors/data_connector.py", "pytorch_lightning/plugins/io/checkpoint_plugin.py", "pytorch_lightning/plugins/io/torch_plugin.py", "pytorch_lightning/utilities/data.py", "lightning_fabric/utilities/seed.py", "lightning_fabric/utilities/data.py", "lightning_fabric/plugins/io/torch_io.py", "lightning/pytorch/trainer/trainer.py", "lightning/pytorch/callbacks/checkpoint.py", "lightning/pytorch/callbacks/model_checkpoint.py", "lightning/pytorch/loops/fit_loop.py", "lightning/pytorch/loops/training_epoch_loop.py", "lightning/pytorch/trainer/connectors/data_connector.py", "torch/utils/data/dataloader.py", "torch/utils/data/sampler.py", "torch/utils/data/distributed.py", "torch/optim/lr_scheduler.py", "torch/optim/adam.py", "torch/serialization.py"], "site_text_files": ["torch/version.py"], "source_files": ["/mnt/disk1/thsxw/unitraj_av2_v1/isolation/task_E_read_acceptance_v0_10/source/UniTraj_dea7c744_worker_patch/unitraj/train.py", "/mnt/disk1/thsxw/unitraj_av2_v1/isolation/task_E_read_acceptance_v0_10/source/UniTraj_dea7c744_worker_patch/unitraj/datasets/__init__.py", "/mnt/disk1/thsxw/unitraj_av2_v1/isolation/task_E_read_acceptance_v0_10/source/UniTraj_dea7c744_worker_patch/unitraj/datasets/base_dataset.py", "/mnt/disk1/thsxw/unitraj_av2_v1/isolation/task_E_read_acceptance_v0_10/source/UniTraj_dea7c744_worker_patch/unitraj/datasets/autobot_dataset.py", "/mnt/disk1/thsxw/unitraj_av2_v1/isolation/task_E_read_acceptance_v0_10/source/UniTraj_dea7c744_worker_patch/unitraj/datasets/common_utils.py", "/mnt/disk1/thsxw/unitraj_av2_v1/isolation/task_E_read_acceptance_v0_10/source/UniTraj_dea7c744_worker_patch/unitraj/models/__init__.py", "/mnt/disk1/thsxw/unitraj_av2_v1/isolation/task_E_read_acceptance_v0_10/source/UniTraj_dea7c744_worker_patch/unitraj/models/autobot/autobot.py", "/mnt/disk1/thsxw/unitraj_av2_v1/isolation/task_E_read_acceptance_v0_10/source/UniTraj_dea7c744_worker_patch/unitraj/models/base_model/base_model.py", "/mnt/disk1/thsxw/unitraj_av2_v1/isolation/task_E_read_acceptance_v0_10/source/UniTraj_dea7c744_worker_patch/unitraj/utils/utils.py", "/mnt/disk1/thsxw/unitraj_av2_v1/isolation/task_E_read_acceptance_v0_10/source/UniTraj_dea7c744_worker_patch/unitraj/configs/config.yaml", "/mnt/disk1/thsxw/unitraj_av2_v1/isolation/task_E_read_acceptance_v0_10/source/UniTraj_dea7c744_worker_patch/unitraj/configs/method/autobot.yaml"], "source_root": "/mnt/disk1/thsxw/unitraj_av2_v1/isolation/task_E_read_acceptance_v0_10/source/UniTraj_dea7c744_worker_patch"}
ALLOW_IMPORT_TORCH = False
# CL v0.92 read-only server environment read: the body of the stdin script.  NOT RUN against the server in P1.
#
# run_env_read.py prepends PLAN and ALLOW_IMPORT_TORCH and feeds the result to `<interpreter> -B -I -` over stdin.
# It runs nvidia-smi, date and uname -r, reads the Name and Version of listed packages directly from their metadata files in
# the verified purelib, hashes listed files under roots the plan names, reads torch/version.py as bounded text, and lists
# each listed training root one level (names and sizes, never file contents).  It writes no file of its own, calls no CUDA
# function of torch, asks no metadata finder and runs nothing a metadata file says.
#
# With ALLOW_IMPORT_TORCH false this script does not itself import torch, Lightning or h5py.  It still starts Python with
# site on, so .pth import lines in site-packages run before the first line here: the env and startup rows are clues to the
# startup configuration and do not prove every startup hook was covered.  The heavy module check sees sys.modules only, not
# a library loaded without a module entry.  nvidia-smi talks to the driver through NVML, so it is not a plain file read.
# Whether the import variant may be used is the user's call.
import errno
import hashlib
import json
import os
import re
import stat
import subprocess
import sys
import sysconfig

STATUSES = ('ok', 'absent', 'denied', 'unchecked', 'truncated')
HASH_CAP = 16 * 1024 * 1024
METADATA_CAP = 1024 * 1024
TEXT_CAP = 64 * 1024
PTH_TEXT_CAP = 4 * 1024
PTH_FILE_CAP = 64
ENTRY_CAP = 5000
CANDIDATE_CAP = 8
HEADER_VALUE_CAP = 256
COMMAND_CAP = 64 * 1024
COMMAND_TIMEOUT = 30
HEAVY = ('torch', 'pytorch_lightning', 'lightning', 'h5py', 'lightning_fabric', 'hydra', 'omegaconf', 'numpy')
STARTUP_NAMES = ('sitecustomize.py', 'usercustomize.py')
READABLE_LAYOUTS = ('.dist-info', '.egg-info')
UNSUPPORTED_LAYOUTS = ('.egg', '.egg-link')
STARTUP_NOTE = 'startup configuration clue only; does not prove every startup hook was covered'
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


def check_file(base, full, cap=HASH_CAP):
    """Row fields and the path to open (None: do not open).  First text only, no file system call: no .. component, and inside
    the verified base by whole components.  Then one lstat per level going down from base, so nothing below a link is ever
    asked about.  Any link at any level, wherever it points, is refused: only its own target text is read, never resolved."""
    fields = {'is_symlink': False}
    if '..' in full.split('/'):
        return dict(fields, status='unchecked', refused='dotdot_in_path'), None
    base_parts = base.split('/')
    parts = os.path.normpath(full).split('/')
    if len(parts) <= len(base_parts) or parts[:len(base_parts)] != base_parts:
        return dict(fields, status='unchecked', refused='outside_verified_base'), None
    below = parts[len(base_parts):]
    current = base
    for depth, part in enumerate(below, 1):
        current = current + '/' + part
        try:
            info = os.lstat(current)
        except OSError as exc:
            return dict(fields, failed_component=current, **failure(exc)), None
        if stat.S_ISLNK(info.st_mode):
            fields.update(is_symlink=True, link_path=current)
            try:
                fields['link_target'] = os.readlink(current)
            except OSError as exc:
                fields['link_target_error'] = failure(exc)['error']
            return dict(fields, status='unchecked', refused='symlink_refused'), None
        if depth < len(below) and not stat.S_ISDIR(info.st_mode):
            return dict(fields, status='unchecked', refused='component_not_directory', failed_component=current), None
    if not stat.S_ISREG(info.st_mode):
        return dict(fields, status='unchecked', refused='not_a_regular_file'), None
    fields['size'] = info.st_size
    if info.st_size > cap:
        return dict(fields, status='truncated', complete=False, refused='over_read_cap', read_cap=cap), None
    return fields, current


def read_capped(real, keep, cap=HASH_CAP):
    """Reads at most cap bytes, never one more; unbuffered, so the system call asks for no more either.  sha256 stays None
    unless the whole file was read and its size did not move: a SHA of part of a file is not the SHA of the file.  Sizes
    come from fstat, so telling exactly-at-cap from over-cap needs no read past the cap."""
    digest = hashlib.sha256()
    total = 0
    head = b''
    with os.fdopen(os.open(real, os.O_RDONLY | os.O_NOFOLLOW), 'rb', buffering=0) as handle:
        size_at_open = os.fstat(handle.fileno()).st_size
        while total < cap:
            block = handle.read(min(1 << 20, cap - total))
            if not block:
                break
            if len(head) < keep:
                head += block[:keep - len(head)]
            total += len(block)
            digest.update(block)
        size_after = os.fstat(handle.fileno()).st_size
    complete = total == size_at_open == size_after
    return {'sha256': digest.hexdigest() if complete else None, 'head': head, 'bytes_read': total, 'complete': complete,
            'size_at_open': size_at_open, 'size_after': size_after}


def read_fields(got):
    return {'sha256': got['sha256'], 'size': got['size_at_open'], 'size_after': got['size_after'], 'bytes_read': got['bytes_read']}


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
                got = read_capped(real, 0)
                row.update(read_fields(got), complete=got['complete'], status='ok' if got['complete'] else 'truncated')
        except OSError as exc:
            row.update(failure(exc))
        emit(row)


def read_text_file(kind, base, base_problem, full, cap):
    """Bounded text, and the SHA only when the whole file was read.  Text past the cap is cut and the row says truncated."""
    row = {'kind': kind, 'path': full, 'sha256': None, 'text': None}
    if base_problem:
        emit(dict(row, status='unchecked', refused='base_unverified'))
        return
    try:
        fields, real = check_file(base, full)
        row.update(fields)
        if real:
            got = read_capped(real, cap)
            complete = got['complete'] and got['bytes_read'] <= cap
            row.update(read_fields(got), text=got['head'].decode('utf-8', 'replace'), complete=complete, cap_bytes=cap,
                       status='ok' if complete else 'truncated')
    except OSError as exc:
        row.update(failure(exc))
    emit(row)


def scan_purelib(purelib, base_problem):
    """One level of purelib, at most ENTRY_CAP entries, keeping only startup file names and metadata entry names.  Returns
    (why purelib cannot be taken as a statement of absence or None, metadata entry names)."""
    row = {'kind': 'purelib_scan', 'path': purelib, 'startup_files': None, 'note': STARTUP_NOTE}
    if base_problem:
        emit(dict(row, status='unchecked', refused='base_unverified'))
        return 'base_unverified', []
    names = []
    metadata_entries = []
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
                if entry.name.endswith(READABLE_LAYOUTS + UNSUPPORTED_LAYOUTS):
                    metadata_entries.append(entry.name)
    except OSError as exc:
        emit(dict(row, **failure(exc)))
        return 'purelib_unreadable', []
    if truncated:
        # past the entry cap nothing is hashed or matched further: the names seen so far are all this row can say
        emit(dict(row, startup_files=sorted(names)[:PTH_FILE_CAP], status='truncated', complete=False, entry_cap=ENTRY_CAP))
        return 'purelib_listing_truncated', []
    chosen = sorted(names)[:PTH_FILE_CAP]
    within_cap = len(names) <= PTH_FILE_CAP
    emit(dict(row, startup_files=chosen, startup_file_count=len(names), status='ok' if within_cap else 'truncated', complete=within_cap))
    for name in chosen:
        read_text_file('startup_file', purelib, None, os.path.join(purelib, name), PTH_TEXT_CAP)
    return None, metadata_entries


def normalized(name):
    return re.sub(r'[-_.]+', '-', name).lower()


def entry_matches(entry, package):
    stem = entry[:entry.rindex('.')]
    pattern = '[-_.]+'.join(re.escape(part) for part in re.split(r'[-_.]+', package))
    return re.fullmatch(pattern + r'(-[0-9].*)?', stem, re.I) is not None


def parse_metadata(data):
    """Name and Version from the header block, as plain text; nothing in a metadata file is ever run or interpreted."""
    values = {b'name': [], b'version': []}
    for line in data.split(b'\n'):
        line = line.rstrip(b'\r')
        if not line:
            break
        key, colon, value = line.partition(b':')
        key = key.strip().lower()
        if colon and key in values:
            values[key].append(value.strip().decode('utf-8', 'replace')[:HEADER_VALUE_CAP])
    return values[b'name'], values[b'version']


def read_candidate(purelib, entry, package):
    """One metadata entry in purelib, read under the same link check and a hard cap.  An unsupported layout is unknown, and
    what it points at is never followed."""
    item = {'entry': entry}
    full = os.path.join(purelib, entry)
    if entry.endswith(UNSUPPORTED_LAYOUTS):
        return dict(item, status='unchecked', refused='unsupported_layout')
    if entry.endswith('.dist-info'):
        path = full + '/METADATA'
    else:
        try:
            info = os.lstat(full)
        except OSError as exc:
            return dict(item, **failure(exc))
        path = full + '/PKG-INFO' if stat.S_ISDIR(info.st_mode) else full  # judged without following; check_file refuses a link
    item['path'] = path
    try:
        fields, real = check_file(purelib, path, METADATA_CAP)
        item.update(fields)
        if not real:
            return item
        got = read_capped(real, METADATA_CAP, METADATA_CAP)
    except OSError as exc:
        return dict(item, **failure(exc))
    item.update(read_fields(got), complete=got['complete'])
    if not got['complete']:
        return dict(item, status='truncated')
    names, versions = parse_metadata(got['head'])
    item.update(meta_names=names, meta_versions=versions)
    if len(names) != 1 or len(versions) != 1:
        return dict(item, status='denied', error='headers do not hold exactly one Name and one Version')
    if normalized(names[0]) != normalized(package):
        return dict(item, status='unchecked', refused='name_mismatch')
    return dict(item, status='ok', version=versions[0])


def read_packages(names, purelib, gate, metadata_entries):
    """Searches the entries scanned in the verified purelib only, so absent means no matching entry there; a package reachable
    another way shows in sys_path.  Several candidates are all listed and none is chosen as the version actually run."""
    for name in names:
        row = {'kind': 'package', 'name': name, 'version': None, 'searched': purelib, 'candidates': []}
        if gate:
            emit(dict(row, status='unchecked', refused=gate))
            continue
        found = sorted(entry for entry in metadata_entries if entry_matches(entry, name))
        row['candidate_count'] = len(found)
        row['candidates'] = [read_candidate(purelib, entry, name) for entry in found[:CANDIDATE_CAP]]
        if not found:
            row.update(status='absent')
        elif len(found) > CANDIDATE_CAP:
            row.update(status='truncated', complete=False)
        elif len(found) > 1:
            row.update(status='unchecked', refused='multiple_candidates')
        else:
            only = row['candidates'][0]
            if only['status'] == 'ok':
                row.update(status='ok', version=only['version'])
            elif only['status'] == 'absent':
                row.update(status='unchecked', refused='entry_without_metadata_file')
            else:
                row.update(status=only['status'])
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
    scan = checked('purelib_scan', scan_purelib, expected, base_problem)
    gate, metadata_entries = scan if isinstance(scan, tuple) else (scan, [])
    section('packages', read_packages, plan['packages'], expected, gate, metadata_entries)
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
