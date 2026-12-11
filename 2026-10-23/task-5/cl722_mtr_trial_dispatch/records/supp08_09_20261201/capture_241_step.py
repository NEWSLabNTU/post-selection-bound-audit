"""Run one bound 241 task request and preserve its unmodified wrapper receipt."""

import argparse
import re
import sys
from pathlib import Path


HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / 'supp07_20261201'))
import capture_readback as capture


def main():
    cli = argparse.ArgumentParser()
    cli.add_argument('request')
    cli.add_argument('receipt_key')
    cli.add_argument('digest')
    args = cli.parse_args()
    assert re.fullmatch(r'[a-z0-9_]+\.sh', args.request)
    assert re.fullmatch(r'241_[a-z0-9_]+', args.receipt_key)
    capture.HERE = HERE
    capture.ROUTES[args.receipt_key] = (*capture.ROUTES['241'][:3], args.request)
    rc = capture.remote(args.receipt_key, args.digest)
    if rc == 0:
        print((HERE / f'{args.receipt_key}_stdout.txt').read_text(encoding='utf-8'))
    return rc


if __name__ == '__main__':
    sys.exit(main())
