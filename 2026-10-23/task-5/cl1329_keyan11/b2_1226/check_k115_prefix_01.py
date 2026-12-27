"""Check (research 11, 2026-12-26) for the batch 2 delivery sentence on the three printed windows of run #12628:
for each K115_SHOW line of the saved readback, the number of leading roster positions where the NDPNet and the
Wayformer rosters hold the same object id in the same order, and whether the two rosters hold the same set.
Object ids only (no values).  usage: python -I -B check_k115_prefix_01.py <look_k115_01_call08.txt>"""
import sys


def field(line, key):
    for tok in line.split(' '):
        if tok.startswith(key + '='):
            return tok.split('=', 1)[1]
    raise SystemExit('STOP no %s' % key)


def main(argv):
    n = 0
    with open(argv[1], encoding='utf-8') as f:
        for i, line in enumerate(f, 1):
            if not line.startswith('K115_SHOW '):
                continue
            n += 1
            wid = line.split(' ')[1]
            a = field(line.rstrip('\n'), 'nd_roster').split(',')
            b = field(line.rstrip('\n'), 'wf_roster').split(',')
            k = 0
            while k < min(len(a), len(b)) and a[k] == b[k]:
                k += 1
            print('PREFIX line=%d window=%s same_order_prefix=%d nd_len=%d wf_len=%d same_set=%s' % (
                i, wid, k, len(a), len(b), set(a) == set(b)))
    print('SHOW_LINES', n)
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv))
