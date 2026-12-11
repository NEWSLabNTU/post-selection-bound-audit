"""Capture the one terminal diagnostic and the separately named readback correction."""

import argparse
import sys

from capture_readback import ROUTES, remote


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('attempt', choices=('diagnostic', 'r2'))
    parser.add_argument('digest')
    args = parser.parse_args()
    key = f'243_{args.attempt}'
    script = 'terminal_diagnostic_243.sh' if args.attempt == 'diagnostic' else 'build_readback_r2.sh'
    ROUTES[key] = (*ROUTES['243'][:3], script)
    return remote(key, args.digest)


if __name__ == '__main__':
    sys.exit(main())
