PLAN = {"note": "Prepared only. Root names come from cl88_1_c2r_tools/config/SERIAL_CONFIG_C2R_v4_1_B.json; both batch-0003 names are listed because which one is the training root is not for this read to decide. dev-v1 is deliberately absent and the pattern cannot match it.", "packages": ["torch", "pytorch-lightning", "lightning", "lightning-fabric", "torchmetrics", "numpy", "h5py", "hydra-core", "omegaconf", "scipy", "wandb", "natten", "torch-scatter", "torch-cluster", "waymo-open-dataset-tf-2-12-0", "metadrive-simulator", "scenarionet", "tqdm", "PyYAML"], "root_pattern": "/mnt/disk1/thsxw/unitraj_av2_v1/data/h5/train-s02-batch-[0-9]{4}-autobot-full(-r[0-9]+)?", "roots": ["/mnt/disk1/thsxw/unitraj_av2_v1/data/h5/train-s02-batch-0001-autobot-full", "/mnt/disk1/thsxw/unitraj_av2_v1/data/h5/train-s02-batch-0002-autobot-full", "/mnt/disk1/thsxw/unitraj_av2_v1/data/h5/train-s02-batch-0003-autobot-full", "/mnt/disk1/thsxw/unitraj_av2_v1/data/h5/train-s02-batch-0003-autobot-full-r2", "/mnt/disk1/thsxw/unitraj_av2_v1/data/h5/train-s02-batch-0004-autobot-full", "/mnt/disk1/thsxw/unitraj_av2_v1/data/h5/train-s02-batch-0005-autobot-full", "/mnt/disk1/thsxw/unitraj_av2_v1/data/h5/train-s02-batch-0006-autobot-full-r2", "/mnt/disk1/thsxw/unitraj_av2_v1/data/h5/train-s02-batch-0007-autobot-full", "/mnt/disk1/thsxw/unitraj_av2_v1/data/h5/train-s02-batch-0008-autobot-full", "/mnt/disk1/thsxw/unitraj_av2_v1/data/h5/train-s02-batch-0009-autobot-full", "/mnt/disk1/thsxw/unitraj_av2_v1/data/h5/train-s02-batch-0010-autobot-full", "/mnt/disk1/thsxw/unitraj_av2_v1/data/h5/train-s02-batch-0011-autobot-full", "/mnt/disk1/thsxw/unitraj_av2_v1/data/h5/train-s02-batch-0012-autobot-full", "/mnt/disk1/thsxw/unitraj_av2_v1/data/h5/train-s02-batch-0013-autobot-full", "/mnt/disk1/thsxw/unitraj_av2_v1/data/h5/train-s02-batch-0014-autobot-full", "/mnt/disk1/thsxw/unitraj_av2_v1/data/h5/train-s02-batch-0015-autobot-full", "/mnt/disk1/thsxw/unitraj_av2_v1/data/h5/train-s02-batch-0016-autobot-full", "/mnt/disk1/thsxw/unitraj_av2_v1/data/h5/train-s02-batch-0017-autobot-full", "/mnt/disk1/thsxw/unitraj_av2_v1/data/h5/train-s02-batch-0018-autobot-full", "/mnt/disk1/thsxw/unitraj_av2_v1/data/h5/train-s02-batch-0019-autobot-full", "/mnt/disk1/thsxw/unitraj_av2_v1/data/h5/train-s02-batch-0020-autobot-full"], "schema": "cl89-server-env-read-plan-v1", "site_files": ["pytorch_lightning/trainer/trainer.py", "pytorch_lightning/callbacks/checkpoint.py", "pytorch_lightning/callbacks/model_checkpoint.py", "pytorch_lightning/loops/fit_loop.py", "pytorch_lightning/loops/training_epoch_loop.py", "pytorch_lightning/trainer/connectors/callback_connector.py", "pytorch_lightning/trainer/connectors/checkpoint_connector.py", "pytorch_lightning/trainer/connectors/data_connector.py", "pytorch_lightning/plugins/io/checkpoint_plugin.py", "pytorch_lightning/plugins/io/torch_plugin.py", "pytorch_lightning/utilities/data.py", "lightning_fabric/utilities/seed.py", "lightning_fabric/utilities/data.py", "lightning_fabric/plugins/io/torch_io.py", "lightning/pytorch/trainer/trainer.py", "lightning/pytorch/callbacks/checkpoint.py", "lightning/pytorch/callbacks/model_checkpoint.py", "lightning/pytorch/loops/fit_loop.py", "lightning/pytorch/loops/training_epoch_loop.py", "lightning/pytorch/trainer/connectors/data_connector.py", "torch/utils/data/dataloader.py", "torch/utils/data/sampler.py", "torch/utils/data/distributed.py", "torch/optim/lr_scheduler.py", "torch/optim/adam.py", "torch/serialization.py"], "source_files": ["/mnt/disk1/thsxw/unitraj_av2_v1/isolation/task_E_read_acceptance_v0_10/source/UniTraj_dea7c744_worker_patch/unitraj/train.py", "/mnt/disk1/thsxw/unitraj_av2_v1/isolation/task_E_read_acceptance_v0_10/source/UniTraj_dea7c744_worker_patch/unitraj/datasets/__init__.py", "/mnt/disk1/thsxw/unitraj_av2_v1/isolation/task_E_read_acceptance_v0_10/source/UniTraj_dea7c744_worker_patch/unitraj/datasets/base_dataset.py", "/mnt/disk1/thsxw/unitraj_av2_v1/isolation/task_E_read_acceptance_v0_10/source/UniTraj_dea7c744_worker_patch/unitraj/datasets/autobot_dataset.py", "/mnt/disk1/thsxw/unitraj_av2_v1/isolation/task_E_read_acceptance_v0_10/source/UniTraj_dea7c744_worker_patch/unitraj/datasets/common_utils.py", "/mnt/disk1/thsxw/unitraj_av2_v1/isolation/task_E_read_acceptance_v0_10/source/UniTraj_dea7c744_worker_patch/unitraj/models/__init__.py", "/mnt/disk1/thsxw/unitraj_av2_v1/isolation/task_E_read_acceptance_v0_10/source/UniTraj_dea7c744_worker_patch/unitraj/models/autobot/autobot.py", "/mnt/disk1/thsxw/unitraj_av2_v1/isolation/task_E_read_acceptance_v0_10/source/UniTraj_dea7c744_worker_patch/unitraj/models/base_model/base_model.py", "/mnt/disk1/thsxw/unitraj_av2_v1/isolation/task_E_read_acceptance_v0_10/source/UniTraj_dea7c744_worker_patch/unitraj/utils/utils.py", "/mnt/disk1/thsxw/unitraj_av2_v1/isolation/task_E_read_acceptance_v0_10/source/UniTraj_dea7c744_worker_patch/unitraj/configs/config.yaml", "/mnt/disk1/thsxw/unitraj_av2_v1/isolation/task_E_read_acceptance_v0_10/source/UniTraj_dea7c744_worker_patch/unitraj/configs/method/autobot.yaml"]}
ALLOW_IMPORT_TORCH = False
# CL v0.89 read-only server environment read: the body of the stdin script.  NOT RUN against the server in this task.
#
# run_env_read.py prepends PLAN and ALLOW_IMPORT_TORCH and feeds the result to `<interpreter> -B -I -` over stdin.
# It reads package metadata, hashes the listed source files, and lists each listed training root (names and sizes only,
# never file contents).  It writes nothing, initializes no CUDA and touches no GPU.  With ALLOW_IMPORT_TORCH false it
# imports no torch or lightning at all; whether the import variant may be used is the user's call in that approval.
import hashlib
import importlib.metadata
import json
import os
import platform
import re
import sys
import sysconfig


def emit(row):
    sys.stdout.write(json.dumps(row, ensure_ascii=False, sort_keys=True) + '\n')
    sys.stdout.flush()


def sha256_file(path):
    digest = hashlib.sha256()
    with open(path, 'rb') as handle:
        for block in iter(lambda: handle.read(1 << 20), b''):
            digest.update(block)
    return digest.hexdigest()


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
    return problems


def read_packages(names):
    for name in names:
        try:
            emit({'kind': 'package', 'name': name, 'version': importlib.metadata.version(name)})
        except importlib.metadata.PackageNotFoundError:
            emit({'kind': 'package', 'name': name, 'version': None})


def hash_listed(kind, base, relative_paths):
    for rel in relative_paths:
        full = os.path.join(base, rel) if base else rel
        row = {'kind': kind, 'path': full}
        try:
            row.update(sha256=sha256_file(full), size=os.path.getsize(full))
        except OSError as exc:
            row.update(sha256=None, error='%s: %s' % (type(exc).__name__, exc.strerror))
        emit(row)


def list_root(root):
    """Names and sizes one level down.  No file under a root is opened."""
    row = {'kind': 'root_listing', 'root': root}
    try:
        entries = []
        with os.scandir(root) as it:
            for entry in it:
                info = entry.stat(follow_symlinks=False)
                entries.append({'name': entry.name, 'size': info.st_size, 'is_dir': entry.is_dir(follow_symlinks=False),
                                'is_symlink': entry.is_symlink()})
        row['entries'] = sorted(entries, key=lambda e: e['name'])
    except OSError as exc:
        row.update(entries=None, error='%s: %s' % (type(exc).__name__, exc.strerror))
    emit(row)


def main(plan, allow_import_torch):
    problems = check_plan(plan)
    if problems:
        emit({'kind': 'refused', 'problems': problems})
        return 3
    emit({'kind': 'env', 'interpreter': sys.executable, 'python_version': sys.version, 'platform': platform.platform(),
          'purelib': sysconfig.get_paths()['purelib'], 'allow_import_torch': allow_import_torch,
          'flags': {'dont_write_bytecode': sys.dont_write_bytecode, 'isolated': sys.flags.isolated}})
    read_packages(plan['packages'])
    hash_listed('site_file', sysconfig.get_paths()['purelib'], plan['site_files'])
    hash_listed('source_file', '', plan['source_files'])
    for root in plan['roots']:
        list_root(root)
    if allow_import_torch:
        os.environ['CUDA_VISIBLE_DEVICES'] = ''
        import torch
        emit({'kind': 'torch_import', 'version': torch.__version__, 'compiled_cuda': torch.version.cuda,
              'compiled_cudnn': torch.backends.cudnn.version()})
    heavy = sorted(m for m in ('torch', 'pytorch_lightning', 'lightning', 'h5py') if m in sys.modules)
    emit({'kind': 'done', 'heavy_modules_imported': heavy})
    if not allow_import_torch and heavy:
        return 4
    return 0


sys.exit(main(PLAN, ALLOW_IMPORT_TORCH))  # noqa: F821  (both names are prepended by run_env_read.py)
