# Wayformer response table, structural counts on 241 and the summary for the PC copy (research 11, 2026-12-25).
# Read-only: opens only the three
# per-window tables this session wrote at /home/thsxw/cl1329_resp_r02/wayformer (digests pinned from the run's FILE
# lines, ssh_log #11546 read of the run log, state_all_02_call02) and its summary.json (printed base64 between markers); counts only: L distribution, n among replaceable windows, the windows behind
# "effective <= slots" split by L, and the overlap of windows with Top-1 = same-slot deletion and windows with
# duplicate groups.  Writes nothing.  No label, no ledger, no restricted file.
set -u
PY=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
D=/home/thsxw/cl1329_resp_r02/wayformer
echo "STEP host $(date '+%F %T %z')"
env -i PATH=/usr/bin:/bin HOME=/home/thsxw LANG=C.UTF-8 OMP_NUM_THREADS=1 nice -n 19 taskset -c 8,11,15,16,17,18,21,22 "$PY" -I -B - "$D" <<'PYEOF'
import collections, hashlib, sys
D = sys.argv[1]
PIN = {'20261006': 'd3da6bd1d2d9ab5789ad1352eb9ef03ea5313acf87443f92749466978a3980ba',
       '20261007': '916e5aa243dccb6f4bf935726a1ec3394bb31a1b53f2273d9de40782451f0306',
       '20261008': '55e898d8e703767f90b33a05113312730b2caca40b0e9b1f455d15caecb69206'}
dupw = {}
eqdw = {}
for s, want in PIN.items():
    raw = open('%s/windows_%s.tsv' % (D, s), 'rb').read()
    got = hashlib.sha256(raw).hexdigest()
    if got != want:
        print('STOP digest', s, got); sys.exit(5)
    lines = raw.decode('utf-8').rstrip('\n').split('\n')
    head = lines[0].split('\t')
    rows = [dict(zip(head, ln.split('\t'))) for ln in lines[1:]]
    if len(rows) != 5858 or len({r['window_id'] for r in rows}) != 5858:
        print('STOP rows', s, len(rows)); sys.exit(5)
    Ls = collections.Counter()
    nrep = collections.Counter()
    le = collections.Counter()
    eqs0L = collections.Counter()
    for r in rows:
        L = int(r['L']); n = int(r['n'])
        Ls['L=0' if L == 0 else 'L=1' if L == 1 else 'L>=2'] += 1
        if L:
            nrep[n] += 1
            if int(r['effective']) <= n:
                le['L=1' if L == 1 else 'L>=2'] += 1
            if int(r['eq_s0']):
                eqs0L['L=1' if L == 1 else 'L>=2'] += 1
    dw = {r['window_id'] for r in rows if int(r['dup_groups'])}
    ew = {r['window_id'] for r in rows if int(r['L']) and int(r['eq_d'])}
    dupw[s], eqdw[s] = dw, ew
    print('COUNT', s, 'L', dict(sorted(Ls.items())), 'n_in_replaceable', dict(sorted(nrep.items())),
          'eff_le_slots_by_L', dict(sorted(le.items())), 'eq_s0_windows_by_L', dict(sorted(eqs0L.items())))
    print('COUNT', s, 'windows dup', len(dw), 'eq_d', len(ew), 'both', len(dw & ew), 'dup_only', len(dw - ew),
          'eq_d_only', len(ew - dw))
u = set().union(*dupw.values())
e = set().union(*eqdw.values())
print('UNION dup', len(u), 'eq_d', len(e), 'both', len(u & e), 'dup in all three', len(set.intersection(*dupw.values())),
      'eq_d in all three', len(set.intersection(*eqdw.values())))
PYEOF
echo "rc $?"
F=$D/summary.json
W=cd632d6c1106529994014998aede5b0b7016a6252de39f9ddf915cc94305036a
G=$(sha256sum "$F" | awk '{print $1}')
echo "SUMMARY_SHA $G bytes $(wc -c < "$F")"
if [ "$G" != "$W" ]; then echo "STOP digest"; exit 5; fi
echo "BEGIN_SUMMARY_B64"
base64 -w 0 "$F"
echo
echo "END_SUMMARY_B64"
date '+DATE %F %T %z'
