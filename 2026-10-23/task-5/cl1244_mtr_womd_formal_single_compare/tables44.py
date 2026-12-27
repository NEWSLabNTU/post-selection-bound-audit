"""CL1244 PC, raw TSV concatenation plus presentation of existing aggregates.
All numbers in the two combined tables preserve the original decimal strings.
No study files are opened.
"""
from pathlib import Path
import csv, hashlib, json, math
D=Path(__file__).resolve().parent
def read(n):
    return (D/n).read_bytes()
def sha(x):
    return hashlib.sha256(x).hexdigest()
def combined(blobs):
    header=blobs[0].splitlines(True)[0]
    assert all(t.startswith(header) and t.endswith(b'\n') for t in blobs)
    return header+b''.join(t[len(header):] for t in blobs)
def records(b):
    return list(csv.DictReader(b.decode('ascii').splitlines(),delimiter='\t'))
def store(n,x):
    with (D/n).open('xb') as f:f.write(x)
    assert read(n)==x
sources=[]
tops=[]
for h in ('241','139'):
    receipt=read('RECEIPT_CL1244_'+h+'.txt')
    lines=receipt.decode('ascii').splitlines()
    for seed in (['06'] if h=='241' else ['07','08']):
        file=read('TABLE_CL1244_'+seed+'.tsv')
        assert sha(file)==lines[1+lines.index('/home/thsxw/cl1244_mtr_pair_v1/summary'+seed+'.tsv')]
        assert 'seed '+seed+' aggregate roll-ups PASS | unmatched file empty' in lines
        sources.append(file)
    cell=read('TABLE_CL1244_TOP_'+h+'.tsv')
    rec=json.loads(read('topread_'+h+'.json'))
    assert rec['rc']==0 and rec['stdout']==sha(cell) and rec['receipt']==sha(receipt)
    assert rec['code']==sha(read('top44.py')) and rec['host']==h
    tops.append(cell)
alltab=combined(sources)
top=combined(tops)
main=records(alltab)
split=records(top)
assert len(main)==192 and len(split)==10
rows=[]
for r in sorted((a for a in main if a['class']==a['L']=='all' and a['single_host']!='all'),
                key=lambda a:(a['seed'],a['formal_host']!=a['single_host'])):
    def find(k):
        v,=[b for b in split if (b['seed'],b['formal_host'],b['single_host'],b['top'])==
             (r['seed'],r['formal_host'],r['single_host'],k)]
        return v
    a,b=find('same'),find('changed')
    assert int(a['actions'])+int(b['actions'])==int(r['actions']) and b['actions']==r['top_change']
    peak=float(a['max30_max_mm'])
    rows.append([r['seed'],r['formal_host'],r['single_host'],r['windows'],r['actions'],r['top_change'],
                 r['kept_change'],r['kept_set_change'],a['max30_max_mm'],b['max30_max_mm'],
                 format(math.floor(peak/math.sqrt(2)*1000)/1000,'.3f')])
header=['seed','formal_host','single_host','windows','actions','top_change','kept_change','kept_set_change',
        'same_top_peak_mm','changed_top_peak_mm','same_index_component_lower_bound_floor_mm']
for k in [3,4,5,6,7]:
    assert sum(int(r[k]) for r in rows)==sum(int(r[header[k]]) for r in main if r['single_host']==r['class']==r['L']=='all')
info=('\n'.join('\t'.join(r) for r in [header]+rows)+'\n').encode('ascii')
for suffix,blob in [('ALL',alltab),('TOP',top),('SOURCES',info)]:
    name='TABLE_CL1244_'+suffix+'.tsv'
    store(name,blob)
    print(name,sha(blob))
print(info.decode('ascii'))
for title,part in [('same_host',[r for r in rows if r[1]==r[2]]),('cross_host',[r for r in rows if r[1]!=r[2]]),('all',rows)]:
    print(title,{header[k]:sum(int(r[k]) for r in part) for k in (3,4,5,6,7)})
