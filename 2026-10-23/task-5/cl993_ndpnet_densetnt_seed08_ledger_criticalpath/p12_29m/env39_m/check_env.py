"""Local 3.9 fixture environment only. All original tests and assertions execute."""
from itertools import zip_longest
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(HERE))
import verify_m as suite


def equal_length(*inputs):
    empty = object()
    for row in zip_longest(*inputs, fillvalue=empty):
        if any(value is empty for value in row):
            raise ValueError("unequal lengths")
        yield row


def pc_zip(*inputs, strict=False):
    return equal_length(*inputs) if strict else zip(*inputs)


def main():
    suite.check('environment-only', sys.version_info[:2], (3,9))
    suite.check('verifier-origin', Path(suite.__file__).resolve()==HERE/'verify_m.py', True)
    suite.check('adapter-origin', Path(suite.dm.__file__).resolve()==HERE/'dense_m.py', True)
    suite.check('equal', list(pc_zip([1],[2],strict=True)), [(1,2)])
    for a,b in (([1,2],[1]),([1],[1,2])):
        observed = 'truncated'
        try:
            list(pc_zip(a,b,strict=True))
        except ValueError as err:
            observed = str(err)
        suite.check('unequal-'+str(len(a)), observed, 'unequal lengths')
    # Supply exactly one otherwise unsupported Python built-in signature
    # to the two new, synthetic modules, never to shared software.
    suite.zip = suite.dm.zip = pc_zip
    try:
        suite.run()
    finally:
        del suite.zip, suite.dm.zip


if __name__ == '__main__':
    main()
