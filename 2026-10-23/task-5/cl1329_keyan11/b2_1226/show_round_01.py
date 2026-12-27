"""Display aid (research 11, 2026-12-26): print lines FIRST..LAST of a saved text file with every float shortened to
4 significant digits, for reading only.  Writes nothing.  usage: python -I -B show_round_01.py FILE FIRST LAST"""
import re
import sys

NUM = re.compile(r'-?\d+\.\d+(?:e[-+]?\d+)?')


def short(m):
    return '%.4g' % float(m.group(0))


def main(argv):
    path, first, last = argv[1], int(argv[2]), int(argv[3])
    with open(path, encoding='utf-8') as f:
        for i, line in enumerate(f, 1):
            if first <= i <= last:
                sys.stdout.write('%d: %s' % (i, NUM.sub(short, line)))
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv))
