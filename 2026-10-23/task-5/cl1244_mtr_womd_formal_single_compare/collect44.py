"""CL1244 PC readback, using only recorded receipts, aggregate rows and file digests."""
from pathlib import Path
import csv,hashlib,json,math,sys
D=Path(__file__).resolve().parent
def sha(b):return hashlib.sha256(b).hexdigest()
def get(fn):return (D/fn).read_bytes()
def checked(prefix,h):
    f=prefix+'_'+h
    m=json.loads(get(f+'.json'))
    b=get(f+'.out')
    assert m['host']==h and m['rc']==0 and m['stdout']==sha(b) and m['stderr']==sha(b'') and get(f+'.err')==b''
    if prefix in ['start1','done1','deps1']:
        assert sha(get({'start1':'stage','done1':'read','deps1':'check'}[prefix]+'_'+h+'.sh'))==m['request']
    return b,m
def write(n,b):
    with (D/n).open('xb') as f:f.write(b)
    print(n,sha(b))
def count(g,x):return sum(int(z[x]) for z in g)
def validate(rows,s,missing):
    nums=('actions','top_change','kept_change','kept_set_change','nonzero')
    index={(r['single_host'],r['L'],r['class']):r for r in rows}
    hosts=sorted({r['single_host'] for r in rows if r['single_host']!='all'})
    assert hosts=={'06':['133','241'],'07':['139'],'08':['133','139']}[s]
    assert len(index)==len(rows)==(len(hosts)+1)*4*6
    for (h,l,k),r in index.items():
        assert s==r['seed'] and r['formal_host']==('241' if s=='06' else '139')
        assert 0<=int(r['kept_set_change'])<=int(r['kept_change'])<=int(r['actions'])
        assert 0<=int(r['top_change'])<=int(r['actions'])
        for col in nums:
            v=int(r[col])
            if h=='all':assert v==count([index[a,l,k] for a in hosts],col)
            if l=='all':assert v==count([index[h,a,k] for a in ['0','1-3','4+']],col)
            if k=='all':assert v==count([index[h,l,a] for a in ['S0','D','R']],col)
            if k=='R':assert v==count([index[h,l,a] for a in ['R_first','R_later']],col)
        if int(r['actions']):
            for col in ['max30','mean30']:
                vals=[float(r[col+'_'+m+'_mm']) for m in ['p50','p90','p95','p99','max']]
                assert all(math.isfinite(v) and v>=0 for v in vals) and vals==sorted(vals)
            for q in ['p50','p90','p95','p99','max']:
                assert float(r['mean30_'+q+'_mm'])<=float(r['max30_'+q+'_mm'])+1e-9
    if not missing:
        assert int(index['all','all','all']['actions'])==3150786
        assert int(index['all','all','S0']['actions'])==5858
        assert int(index['all','all','R']['actions'])==2996460
        assert int(index['all','4+','R_first']['actions'])==2940*96
        assert int(index['all','1-3','R_later']['actions'])==0
        if s=='06':assert int(index['241','all','all']['actions'])==432760
        if s=='08':assert int(index['139','all','S0']['actions'])==3645
    return index,hosts
def main(h):
    header=['CL1244 | CPU | '+h+' | digests are of unconverted files','/home/thsxw/cl1244_mtr_pair_v1']
    for k in ['site1','deps1','start1','done1']:
        b,m=checked(k,h)
        header+=['PC '+k+' '+m['start']+' to '+m['end']+' exit '+str(m['rc'])+' input '+m['request']+' output '+m['stdout']]
        if k=='start1':
            assert (str(len(get('deployment_'+h+'.txt').splitlines()))+' placement.txt').encode() in b and b'STARTED' in b
    raw=b.decode('ascii')
    assert raw.splitlines()[1].endswith(' 0')
    header+=['host clock '+raw.splitlines()[1]]
    for s in (['06'] if h=='241' else ['07','08']):
        t=raw.split('OPEN'+s+'\n')[1].split('CLOSE'+s+'\n')[0]
        hashes={}
        for ln in raw.splitlines():
            a=ln.split('  ')
            if len(a)==2 and len(a[0])==64:hashes[a[1]]=a[0]
        assert sha(t.encode())==hashes['summary'+s+'.tsv']
        mismatch=hashes['unmatched'+s+'.jsonl']!=sha(b'')
        for n in ['action'+s+'.bin','checked'+s+'.tsv','schema'+s+'.json','summary'+s+'.tsv','unmatched'+s+'.jsonl']:
            header+=['/home/thsxw/cl1244_mtr_pair_v1/'+n,hashes[n]]
        a=list(csv.DictReader(t.splitlines(),delimiter='\t'))
        ix,hosts=validate(a,s,mismatch)
        header+=['seed '+s+' aggregate roll-ups PASS | unmatched file '+('nonempty' if mismatch else 'empty')]
        if mismatch:print('INSPECT_UNMATCHED',s)
        for k in hosts+['all']:
            print(*ix[k,'all','all'].values())
        write('TABLE_CL1244_'+s+'.tsv',t.encode())
    write('RECEIPT_CL1244_'+h+'.txt',('\n'.join(header)+'\n').encode())
if __name__=='__main__':main(sys.argv[1])
