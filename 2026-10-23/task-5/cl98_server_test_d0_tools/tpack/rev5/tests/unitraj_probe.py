"""Read what the stand-in AutoBotDataset saw.  The stand-in lives on a path train_entry adds at run time."""
import sys


def build_calls():
    return sys.modules['unitraj.datasets.autobot_dataset'].BUILD_CALLS


def last_config():
    calls = sys.modules['pytorch_lightning'].LAST['kwargs']['callbacks']
    assert calls
    return sys.modules['unitraj.datasets.autobot_dataset'].LAST_CONFIG[-1]
