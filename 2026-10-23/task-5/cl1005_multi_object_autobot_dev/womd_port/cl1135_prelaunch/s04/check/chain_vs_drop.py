"""Does what the Wayformer 07 chain can have written explain the drop of /mnt/evo?  Saved records only."""
import datetime as D
P = '../../cl1121_gpu_read/'
w = {}
for l in open(P + 'OWN_LOGS_03.txt', encoding='utf-8'):
    if l.startswith('seed '):
        p = l.split()
        w[(p[1], p[4], p[5], p[6])] = l.split('wall_seconds ')[1].strip()
left = [k for k, v in w.items() if k[0] == '07' and v == 'None']
size = {'N1': 4620, 'N1b': 4620, 'N2': 22622}
t = D.datetime(2026, 12, 13, 23, 8)
print('%s 07 segment %s ends at the earliest, %d MiB' % (t, left[0][2:], size[left[0][2]]))
ends = [(t, size[left[0][2]])]
for k in left[1:]:
    t += D.timedelta(seconds=float(w[('06',) + k[1:]]) + 15)
    ends.append((t, size[k[2]]))
    print('%s end of %s at seed 06 speed, %d MiB' % (t.strftime('%m-%d %H:%M'), k[2:], size[k[2]]))
for now, b in ((D.datetime(2026, 12, 14, 0, 40), 161352867840), (D.datetime(2026, 12, 14, 1, 28), 151343255552), (D.datetime(2026, 12, 14, 1, 49), 149311406080)):
    i = [k for k, (e, _) in enumerate(ends) if e > now][0]
    print(now, 'free %.1f GiB, fallen %.1f GiB since 23:07 (196 GiB) | chain at most %.1f GiB (all finished segments and the whole running one)' % (b / 2**30, 196 - b / 2**30, sum(s for _, s in ends[:i + 1]) / 1024))
