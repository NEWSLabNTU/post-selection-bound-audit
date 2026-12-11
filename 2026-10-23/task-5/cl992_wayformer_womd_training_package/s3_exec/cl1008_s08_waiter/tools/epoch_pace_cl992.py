# CL992 line: epoch pace and end estimates from the checkpoint mtimes in a saved read (records/SSH_2609_stdout.txt).
# Steps per epoch 3801 and 150 target epochs come from the lineage (global_step = epoch * 3801) and the registration.
# usage: python -I -B epoch_pace_cl992.py SSH_2609_stdout.txt SSH_2608_stdout.txt
import datetime, re, sys
TZ = datetime.timezone(datetime.timedelta(hours=8))
f = lambda t: datetime.datetime.fromtimestamp(t, TZ).strftime('%m-%d %H:%M')
txt = open(sys.argv[1], encoding='utf-8').read()
st = open(sys.argv[2], encoding='utf-8').read()
for seed in ('06', '07'):
    part = txt.split('== seed ' + seed)[1].split('== seed')[0]
    ck = {}
    for m in re.finditer(r'^(\d{10})(?: \S+ \S+ \S+)? \S*epoch=(\d{3})-', part, re.M):
        ck[int(m.group(2))] = int(m.group(1))
    ep = sorted(ck)
    last = ep[-1]
    tail = [e for e in ep if e >= last - 24]
    d = [ck[e] - ck[e - 1] for e in tail if e - 1 in ck]
    mean_all = (ck[last] - ck[1]) / (last - 1)
    mean10 = (ck[last] - ck[last - 10]) / 10
    mean5 = (ck[last] - ck[last - 5]) / 5
    rem = 150 - last
    print('SEED', seed, 'last_ck_epoch', last, 'at', f(ck[last]), 'remaining_epochs', rem)
    print('  per-epoch s: mean(2..%d) %.0f, last10 %.0f, last5 %.0f, min %d, max %d over last %d' % (last, mean_all, mean10, mean5, min(d), max(d), len(d)))
    for name, p in (('last5', mean5), ('last10', mean10), ('all', mean_all), ('max', max(d))):
        print('  end at %s pace: %s' % (name, f(ck[last] + rem * p)))
    m = re.search(r'== seed %s.*?LAST_STEP \S+ \{"batch_idx":(\d+),"epoch":(\d+),"global_step":(\d+)' % seed, st, re.S)
    print('  last step read 15:07:48: epoch %s batch %s global %s; steps left to 570150: %d' % (m.group(2), m.group(1), m.group(3), 570150 - int(m.group(3))))
