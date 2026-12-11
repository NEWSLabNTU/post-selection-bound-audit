# CL992-S3 phase B, after the plan r4 row F5 stop (min_commits NO_VALUE): executor's own tooling, information for the
# reviewer.  Question: does seed 06 commit the windows of each share in a fixed order given by the window names?  If it
# does, a seed-07 share can be compared with seed 06 over the same windows (acceptance S1, first-choice baseline:
# "within a share, the same windows").  Read-only: names and modification times under the seed-06 data_production
# folder; no window file is opened (acceptance S1; owner's folder ruling: case-sensitive lower-case _s rule).
# usage: python -I -B s06_window_order_r4.py DATA_PRODUCTION_DIR
import json, os, re, sys, time
from datetime import datetime

BAD = re.compile(r'(?i)(truth|sealed|confirmation|judgement)|真值|封存')
BADDIR = re.compile(r'(_s$|\ds)')


def pairs(d):
    names = set(os.listdir(d))
    out = {}
    for n in names:
        if n.endswith('.json') and n not in ('HEADER.json', 'INDEX.json') and not BAD.search(n):
            s = n[:-5]
            if s + '.npz' in names:
                out[s] = os.stat(os.path.join(d, n)).st_mtime
    return out


def digits(k):
    return tuple(int(x) for x in re.findall(r'\d+', k))


def order_stats(by_t, key):
    ref = sorted(by_t, key=key)
    rank = {k: i for i, k in enumerate(ref)}
    inv = sum(1 for a, b in zip(by_t, by_t[1:]) if rank[b] < rank[a])
    disp = max(abs(rank[k] - i) for i, k in enumerate(by_t))
    return dict(equal=(ref == by_t), adjacent_inversions=inv, max_displacement=disp)


def main(data):
    shares, hidden = {}, 0
    for e in sorted(os.scandir(data), key=lambda e: e.name):
        isdir = e.is_dir(follow_symlinks=False)
        if BAD.search(e.name) or (isdir and BADDIR.search(e.name)):
            hidden += 1
            continue
        if not isdir:
            continue
        p = pairs(e.path)
        q = dict(windows=len(p))
        if len(p) >= 2:
            by_t = [k for k, _ in sorted(p.items(), key=lambda kv: (kv[1], kv[0]))]
            ts = sorted(p.values())
            q.update(name_order=order_stats(by_t, lambda k: k), digit_order=order_stats(by_t, lambda k: (digits(k), k)),
                     equal_mtimes=len(ts) - len(set(ts)), integral_mtimes=all(float(t).is_integer() for t in ts),
                     first_ids=by_t[:3], last_ids=by_t[-2:], id_pattern=sorted({re.sub(r'\d', '9', k) for k in p})[:3])
        shares[e.name] = q
    res = dict(kind='s06_window_order', observed_at=datetime.fromtimestamp(time.time()).astimezone().isoformat(timespec='seconds'),
               data=data, hidden=hidden, shares=shares)
    print('S06_ORDER', json.dumps(res, sort_keys=True))
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1]))
