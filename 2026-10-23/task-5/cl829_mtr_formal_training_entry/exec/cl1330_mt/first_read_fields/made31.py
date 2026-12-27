"""made30.py (unchanged) and one fault: a once-only stream that breaks after a given number of records."""
from made30 import *


def broken(stream, after=10):
    for i, x in enumerate(stream):
        if i == after:
            raise ValueError('made-up stream fault')
        yield x
