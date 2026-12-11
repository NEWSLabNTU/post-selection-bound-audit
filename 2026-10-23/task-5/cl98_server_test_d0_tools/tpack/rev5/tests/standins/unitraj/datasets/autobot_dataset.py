"""STAND-IN of the real autobot_dataset.py, same class and signature, recording its calls for the tests.  test_autobot_route.py runs the real file."""
from .base_dataset import BaseDataset

BUILD_CALLS = []
LAST_CONFIG = []


class AutoBotDataset(BaseDataset):

    def __init__(self, config=None, is_validation=False):
        BUILD_CALLS.append({'val': is_validation})
        LAST_CONFIG.append(config)
        super().__init__(config, is_validation)
