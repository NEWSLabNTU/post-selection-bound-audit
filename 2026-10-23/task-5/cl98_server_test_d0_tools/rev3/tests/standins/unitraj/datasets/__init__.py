"""STAND-IN package that loads the REAL production-bound base_dataset.py (read-only) under its usual module name."""
import importlib.util
import os
import sys

REAL_BASE_DATASET = os.environ.get('CL89_REAL_BASE_DATASET') or (
    r'D:\Codex\NewsLab RTX5090\数据集\research_execution_2026-10-23\task_D_v0_48_streaming_feasibility'
    r'\sources\unitraj\datasets\base_dataset.py')

_spec = importlib.util.spec_from_file_location('unitraj.datasets.base_dataset', REAL_BASE_DATASET)
base_dataset = importlib.util.module_from_spec(_spec)
sys.modules['unitraj.datasets.base_dataset'] = base_dataset
_spec.loader.exec_module(base_dataset)

BUILD_CALLS = []
LAST_CONFIG = []


class AutoBotDataset(base_dataset.BaseDataset):
    pass


def build_dataset(config, val=False):
    BUILD_CALLS.append({'val': val})
    LAST_CONFIG.append(config)
    return AutoBotDataset(config=config, is_validation=val)
