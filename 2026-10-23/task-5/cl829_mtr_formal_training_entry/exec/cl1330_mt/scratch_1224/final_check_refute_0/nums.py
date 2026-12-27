import json, re
from datetime import datetime
from pathlib import Path
F = Path('D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/cl1330_mt/first_read_final')
O = F/'dress/receipts_4'
J = lambda n: json.loads((O/n).read_text('utf-8'))
S = (20261006, 20261007, 20261008)
for s in S:
    x = J('PRELABEL_%d.json'%s)
    m = x['apart_mm']
    print(s, {k: '%.2e'%v for k, v in m.items()}, 'N6 in mm summed %.2e, per frame %.2e' % (m['threshold_N6']*1e3, m['threshold_N6']*1e3/30), 'below', x['below_a_hundredth'],
          'largest raw', max(m, key=m.get), 'peak', x['peak_mb'], 'GB %.2f GiB %.2f' % (x['peak_mb']*2**20/1e9, x['peak_mb']/1024),
          'MB/s in call %.1f whole %.2f' % (x['bytes']/1e6/x['read_seconds'], x['bytes']/1e6/x['seconds']), 'bytes %.2f files %d' % (x['bytes']/1e9, x['files']))
p = sum(J('PRELABEL_%d.json'%s)['peak_mb'] for s in S); print('peak sum', p, 'GB %.2f GiB %.2f' % (p*2**20/1e9, p/1024))
tot = sum(J('PRELABEL_%d.json'%s)['bytes'] for s in S); print('all MB/s over whole', tot/1e6/33395)
a = {(s,k): J('ACCEPTED_%s_%s.json'%(s,k)) for s in ('07','08') for k in ('F','C','O','O_CERT')}
for s in ('07','08'):
    b = {k: a[s,k]['bytes']/1e9 for k in ('F','C','O','O_CERT')}
    one = sum(b.values()); stage = J('PRELABEL_202610%s.json'%s)['bytes']/1e9-one
    print(s, b, 'one %.2f stage %.2f; 2F+C+O+OC %.2f; F+C %.2f; rest %.2f' % (one, stage, one+b['F'], b['F']+b['C'], stage-one-b['F']))
print('one pass: files total', J('PRELABEL_20261007.json')['files'], '/5858 = %.3f' % (J('PRELABEL_20261007.json')['files']/5858))
names = {}
for k,v in a.items():
    for n in v['without_a_digest_on_record']:
        names[Path(n).name] = names.get(Path(n).name,0)+1
print(sum(names.values()), names)
R = re.compile(r'^(\d{4}-\d\d-\d\d \d\d:\d\d:\d\d) S5 .*-> ([\d.]+) MB/s in all \| S5 since the last line: ran or ready (\d+), ran (\d+)')
rows = [(datetime.strptime(m[1],'%Y-%m-%d %H:%M:%S'), float(m[2]), int(m[3])) for m in map(R.match,(O/'govern.log').read_text('utf-8').splitlines()) if m]
cut = datetime(2026,12,24,10,37,48)
def share(rows):
    at = {}
    for (x,v,_),(y,_,r) in zip(rows,rows[1:]):
        k = 3 if v==3 else 110 if v==110 else 0
        h,w = at.get(k,(0,0)); d=(y-x).total_seconds(); at[k]=(h+d,w+d*r)
    T=sum(h for h,_ in at.values())
    print(rows[0][0],rows[-1][0],'%.2f h whole %.1f'%(T/3600,sum(w for _,w in at.values())/T), {k:('%.2f h'%(h/3600),'%.1f %%'%(w/h)) for k,(h,w) in at.items()})
share(rows); share([r for r in rows if r[0]<=cut]); share([r for r in rows if r[0]>=cut])
z = re.compile(r'S5 ran or ready % (\d+) (\d+) (\d+) ->')
zero = [l for l in (O/'govern.log').read_text('utf-8').splitlines() if (m:=z.search(l)) and '0' in m.groups()]
print('lines with a process at 0:', len(zero)); print('\n'.join(l[:75] for l in zero))
d = json.loads((F/'RELEASE_DRAFT_MTR_WOMD_20261224.json').read_text('utf-8'))
print(d['root'], d['spare_root'], d['code_root'], d['science'], d['valid_from_ns'], d['expires_ns'])
print(json.dumps(d['tables'],indent=0)[:1500]); print({s:{k:d['ledgers'][s][k]['root'] for k in ('F','C','O','O_CERT')} for s in d['ledgers']}); print(d['inputs'])
