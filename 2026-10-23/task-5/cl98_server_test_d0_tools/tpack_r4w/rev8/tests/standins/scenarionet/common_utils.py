"""STAND-IN: the preprocessing branch must never run in these tests."""


def read_scenario(*args):
    raise AssertionError('preprocessing branch reached')


def read_dataset_summary(*args):
    raise AssertionError('preprocessing branch reached')
