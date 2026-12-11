"""STAND-IN: base_dataset.py line 1037 imports hydra at module level for its __main__-style helper; the entry never uses it."""


def main(*args, **kwargs):
    def decorate(function):
        return function
    return decorate
