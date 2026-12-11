"""Capture the two scoped read-only preflights using the existing pinned wrappers."""

import argparse
import sys
from pathlib import Path


HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / 'supp07_20261201'))
import capture_readback as capture


def main():
    cli = argparse.ArgumentParser()
    cli.add_argument('site', choices=('241', '142'))
    cli.add_argument('digest')
    args = cli.parse_args()
    site = args.site
    names = {'241': 'preflight_womd_241.sh', '142': 'preflight_relay_142.sh'}
    capture.HERE = HERE
    capture.ROUTES[site] = (*capture.ROUTES[site][:3], names[site])
    rc = capture.remote(site, args.digest)
    if rc == 0:
        print((HERE / f'{site}_stdout.txt').read_text(encoding='utf-8'))
    return rc


if __name__ == '__main__':
    sys.exit(main())
