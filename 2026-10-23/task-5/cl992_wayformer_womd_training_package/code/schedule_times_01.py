"""CL992 schedule: lower-bound clock times for Wayformer WOMD training, read from stored estimate outputs.
usage: python -I -B schedule_times_01.py <records dir>   -> prints lines; caller saves them to records/SCHEDULE_TIMES_01.txt
Inputs (read, never typed here):
  ESTIMATE_SUPPLEMENT_01.txt line 6  seed-08 certificate end (inference at the seed-06 pace)
  ESTIMATE_MTR_142_01.txt   line 2  MTR nuPlan seed-06 end (inference at the epoch-1 pace)
  ESTIMATE_OUTPUT_02.txt    lines 22, 23  WOMD per-seed hours (low, high); line 25 two-concurrent-then-one hours
The start is a lower bound only: it ignores the certificate audit, CL807 07/08 GPU segments, cache delivery, the freeze and S2.
"""
import datetime, os, re, sys

def line(path, n):
    with open(path, encoding='utf-8') as f:
        rows = f.read().replace('\r', '').split('\n')
    return rows[n - 1]

def one(rx, s, what):
    m = re.findall(rx, s)
    if len(m) != 1:
        raise SystemExit('PARSE %s: %d matches in %r' % (what, len(m), s))
    return m[0]

def main():
    d = sys.argv[1]
    fmt = '%Y-%m-%d %H:%M'
    cert = datetime.datetime.strptime(one(r'end about (\d{4}-\d{2}-\d{2} \d{2}:\d{2})$', line(os.path.join(d, 'ESTIMATE_SUPPLEMENT_01.txt'), 6), 'cert'), fmt)
    mtr = datetime.datetime.strptime(one(r'pace (\d{4}-\d{2}-\d{2} \d{2}:\d{2})$', line(os.path.join(d, 'ESTIMATE_MTR_142_01.txt'), 2), 'mtr06'), fmt)
    lo = float(one(r'epochs 150 (\d+\.\d+)$', line(os.path.join(d, 'ESTIMATE_OUTPUT_02.txt'), 22), 'lo'))
    hi = float(one(r'epochs 150 (\d+\.\d+)$', line(os.path.join(d, 'ESTIMATE_OUTPUT_02.txt'), 23), 'hi'))
    b = float(one(r'hours (\d+\.\d+) days', line(os.path.join(d, 'ESTIMATE_OUTPUT_02.txt'), 25), 'planB'))
    print('INPUT cert_end %s mtr06_end %s per_seed_hours %.1f %.1f planB_hours %.1f' % (cert.strftime(fmt), mtr.strftime(fmt), lo, hi, b))
    print('PLAN_A start_lb %s (MIG, certificate end only)' % cert.strftime(fmt))
    for k, seed in enumerate(('20261006', '20261007', '20261008'), 1):
        s0 = cert + datetime.timedelta(hours=lo * (k - 1))
        e0 = cert + datetime.timedelta(hours=lo * k)
        e1 = cert + datetime.timedelta(hours=hi * k)
        print('PLAN_A seed %s start_lb %s end_lb %s to %s' % (seed, s0.strftime(fmt), e0.strftime(fmt), e1.strftime(fmt)))
    sb = max(cert, mtr)
    print('PLAN_B start_lb %s end_lb %s (both devices free; hours %.1f)' % (sb.strftime(fmt), (sb + datetime.timedelta(hours=b)).strftime(fmt), b))

if __name__ == '__main__':
    main()
