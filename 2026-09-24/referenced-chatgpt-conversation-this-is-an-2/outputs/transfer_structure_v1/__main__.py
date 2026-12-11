"""Run in the existing WSL project; requires NumPy only."""
import argparse
from .analysis import run


def main():
    p = argparse.ArgumentParser(description='Existing-matrix post-P2 structure transfer; CPU only, no inference.')
    p.add_argument('--panel', required=True, help='Unchanged signed 50-scene panel.json')
    p.add_argument('--pools', required=True, help='Persisted full eligible pools')
    p.add_argument('--p1-results', required=True, help='P1 result root, containing v3 and v2 model folders')
    p.add_argument('--p2-results', required=True, help='P2 result root, containing v3 and direct model folders')
    p.add_argument('--output', required=True, help='New empty output directory')
    args = p.parse_args()
    try:
        run(args)
    except (ValueError, FileNotFoundError, KeyError, OSError) as exc:
        p.exit(2, 'Stopped: %s\nNo model inference was performed. Audit the inputs; do not bypass checks.\n' % exc)


if __name__ == '__main__':
    main()
