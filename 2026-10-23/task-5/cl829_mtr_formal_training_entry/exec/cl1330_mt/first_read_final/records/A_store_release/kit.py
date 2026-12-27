"""Shared by the two tests: checks with observed and expected values, and a new folder in the scratch area for each run."""
import os
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
Q = HERE.parents[1]
sys.path[:0] = [str(Q / 'code'), str(Q / 'rehearsal')]
LOG = []


def check(name, observed, expected):
    ok = observed == expected
    LOG.append(ok)
    print('%s %s\n     observed %r\n     expected %r' % ('ok  ' if ok else 'FAIL', name, observed, expected), flush=True)


def word(f, *a, **k):
    """What a call ends with: the category of a refusal, the class of another exception, or 'accepted'."""
    from store41 import Refused
    try:
        f(*a, **k)
    except Refused as e:
        return str(e)
    except Exception as e:
        return type(e).__name__
    return 'accepted'


def folder(name):
    return Path(tempfile.mkdtemp(prefix=name + '_', dir=sys.argv[1])).resolve()


def end():
    print('checks=%d failed=%d' % (len(LOG), LOG.count(False)))
    sys.stdout.flush()
    sys.exit(1 if LOG.count(False) else 0)
