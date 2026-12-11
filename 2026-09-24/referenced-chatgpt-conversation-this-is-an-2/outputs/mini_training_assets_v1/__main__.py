import argparse
import sys
from .audit import audit


def main():
    p = argparse.ArgumentParser(description='Audit and stage actual mini training samples; does not start training.')
    sub = p.add_subparsers(dest='command', required=True)
    a = sub.add_parser('audit')
    a.add_argument('--project', default='.')
    a.add_argument('--data-root', required=True)
    a.add_argument('--cache', action='append', default=[])
    a.add_argument('--output', required=True)
    s = sub.add_parser('stage')
    s.add_argument('--audit', required=True)
    s.add_argument('--cache', required=True, help='One exact audited cache; no auto-merge or auto-selection')
    s.add_argument('--output', required=True)
    v = sub.add_parser('verify')
    v.add_argument('--archive', required=True)
    v.add_argument('--sha256', required=True)
    v.add_argument('--panel', required=True)
    v.add_argument('--output', required=True)
    args = p.parse_args()
    try:
        if args.command == 'audit':
            audit(args)
        else:
            from .package import stage, verify
            (stage if args.command == 'stage' else verify)(args)
    except Exception as e:
        print('Stopped: %s: %s' % (type(e).__name__, e), file=sys.stderr, flush=True)
        sys.exit(2)


if __name__ == '__main__':
    main()
