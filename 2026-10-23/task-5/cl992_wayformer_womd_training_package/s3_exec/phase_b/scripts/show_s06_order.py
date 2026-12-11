# CL992-S3 phase B: print the S06_ORDER line of a saved s06_window_order_r4.py stdout, one row per share (executor's
# own tooling; reads the saved PC file only).  usage: python -I -B show_s06_order.py STDOUT_TXT
import json, sys


def main(path):
    res = None
    for line in open(path, encoding='utf-8', errors='replace'):
        if line.startswith('S06_ORDER '):
            res = json.loads(line.split(' ', 1)[1])
    if res is None:
        print('NO_S06_ORDER_LINE')
        return 2
    print('data %s hidden %s observed_at %s shares %d' % (res['data'], res['hidden'], res['observed_at'], len(res['shares'])))
    n_eq = 0
    for n, q in sorted(res['shares'].items()):
        if 'name_order' not in q:
            print('%s windows=%d (fewer than 2)' % (n, q['windows']))
            continue
        no, do = q['name_order'], q['digit_order']
        n_eq += bool(no['equal'] or do['equal'])
        print('%s windows=%d name_equal=%s name_inv=%d name_maxdisp=%d digit_equal=%s digit_inv=%d digit_maxdisp=%d equal_mtimes=%d integral=%s pattern=%s first=%s last=%s'
              % (n, q['windows'], no['equal'], no['adjacent_inversions'], no['max_displacement'], do['equal'], do['adjacent_inversions'],
                 do['max_displacement'], q['equal_mtimes'], q['integral_mtimes'], q['id_pattern'], q['first_ids'], q['last_ids']))
    print('SHARES_IN_A_NAME_OR_DIGIT_ORDER %d of %d' % (n_eq, sum(1 for q in res['shares'].values() if 'name_order' in q)))
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1]))
