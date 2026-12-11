"""Verify the selected deployed imports on 142 without CUDA or dataset access."""
import importlib
import os
from pathlib import Path

from trial_guard import TASK, file_sha
from trial_import_route_r4 import install_route_packages


SOURCE = TASK / 'src'


def main():
    if os.environ.get('CUDA_VISIBLE_DEVICES') != '' or Path.cwd() != TASK:
        raise ValueError('the import validation needs CUDA hidden and the canonical task directory')
    install_route_packages(SOURCE)
    import pytorch_lightning
    import torch

    manifest = {}
    with (TASK / 'source_copied_after.sha256').open(encoding='utf-8') as stream:
        for line in stream:
            digest, name = line.rstrip('\n').split(maxsplit=1)
            manifest[name.lstrip('*')] = digest
    sources = {
        'unitraj.datasets.MTR_dataset': 'unitraj/datasets/MTR_dataset.py',
        'unitraj.datasets.base_dataset': 'unitraj/datasets/base_dataset.py',
        'unitraj.models.mtr.MTR': 'unitraj/models/mtr/MTR.py',
        'unitraj.models.wayformer.wayformer': 'unitraj/models/wayformer/wayformer.py',
        'unitraj.models.base_model.base_model': 'unitraj/models/base_model/base_model.py',
    }
    for name, relative in sources.items():
        module = importlib.import_module(name)
        path = Path(module.__file__).resolve(strict=True)
        measured = file_sha(path)
        print(f'CPU_NATIVE_IMPORT {name} expected={manifest[relative]} observed={measured} path={path}')
        if path != SOURCE / relative or measured != manifest[relative]:
            raise ValueError(f'native import differs from the prepared source manifest: {name}')
    operators = {
        'unitraj.models.mtr.ops.knn.knn_cuda': '1c9cf5015266db6f810619f1eb71d80f0cad85468f24f1f880bc98056c1f73f5',
        'unitraj.models.mtr.ops.attention.attention_cuda': 'be7183f53779fb2578eac7a2029baad602aadf7d6ea0b9822e7d52bd97d28f21',
    }
    for name, expected in operators.items():
        module = importlib.import_module(name)
        path = Path(module.__file__).resolve(strict=True)
        measured = file_sha(path)
        print(f'CPU_NATIVE_OPERATOR {name} expected={expected} observed={measured} path={path}')
        if SOURCE not in path.parents or measured != expected:
            raise ValueError(f'native operator differs from receipt 0049: {name}')
    from trial_data import ExistingTrainingCache
    assert ExistingTrainingCache.__mro__[1].__module__ == 'unitraj.datasets.MTR_dataset'
    if torch.cuda.is_initialized():
        raise ValueError('CUDA initialized during the import-only validation')
    print('CL722_R4_CPU_IMPORT_PASS cuda_initialized=false dataset_opened=false model_constructed=false')


if __name__ == '__main__':
    main()
