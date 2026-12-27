"""PC evidence for the CL1126 M-2 stop. Never connects or opens an H5."""
import sys,io,base64,tarfile,hashlib,json,re,collections
from pathlib import Path
H=Path(__file__).resolve().parent
T=H.parents[3]
O=H.parent/'cl1120_rosters'
C=T/'cl447_wayformer_train_h5_build'
D=T/'cl1126_gate_cl1120_rosters_and_e1_mapping_dispatch'
sha=lambda b:hashlib.sha256(b).hexdigest()
def check(k,got,want):
    print(k,'expected',want,'observed',got)
    if got!=want:raise ValueError(k)
def typed(raw,d):
    return 'absent' if not raw else ('equal' if raw==d else 'different')
def bound(file,d):
    data=file.read_bytes()
    check(file.relative_to(T),sha(data),d)
    return data
def archive(file,d):
    raw=bound(file,d)
    return tarfile.open(fileobj=io.BytesIO(base64.b64decode(max(raw.splitlines(),key=len),validate=True)))
def members(got,want):
    return not (set(want)-set(got) or set(got)-set(want)) and len(got)==len(set(got))==len(want)
def fields(line):
    parts=line.split('\t')
    if len(parts)!=2:return False
    key=json.loads(parts[0])
    return isinstance(key,list) and len(key)==2 and all(isinstance(s,str) and s for s in key) and bool(re.fullmatch(r'[A-Za-z0-9_.-]+',parts[1]))
def main():
    doc=next(D.glob('DISPATCH*r2.md'))
    receipt=(D/('CLAIMS_'+doc.stem+'.txt')).read_text(encoding='utf8').splitlines()
    d='1d65eea3d34cafa2a5a8f9dc713d19ac3d6777e165694f6b16269b2adc841b74'
    bound(doc,d)
    check('receipt',(receipt[1].split()[-1],receipt[-1]),(d,'RESULT: PASS'))
    for line in doc.read_text(encoding='utf8').splitlines():
        if re.match(r'^C\d+ \| sha \| ',line):
            _,_,p,d=line.split(' | ')
            bound(T/p[3:],d)
    bound(O/'inputs.py','4dd4380f15ad23ceb16ca1529d38edcd1805198769d04cffbead9117d4a9b61d')
    sys.path.insert(0,str(O))
    from inputs import read
    keys=[('root','group1'),('root','group2')]
    check('M1 complete',members(keys,keys),True)
    check('M1 drop',members(keys[:1],keys),False)
    check('M2 valid',typed('a'*64,'a'*64),'equal')
    check('M2 changed',typed('a'*63+'b','a'*64),'different')
    row='["root","key"]\trec'
    check('M3 two columns',fields(row),True)
    check('M3 extra',fields(row+'\textra'),False)
    _,buf=read(142)  # decodes the existing PC log 2829 only
    check('f20 frozen roots',sha(buf[9]),json.loads(buf[7])['files']['roots_record']['sha256'])
    roots={r['root_id']:r for r in json.loads(buf[9])['roots']}
    check('roots',len(roots),20)
    inv=bound(C/'records/cl556/receipt_inventory_v2_final.txt','3f5ef75ea149438e61587b3ae5af869a92aa325869042fafde667bc52de30b11').decode().replace('\r\n','\n')
    table={}
    with archive(C/'raw/watch_v3g_v7/state_20261123T085751.b64','222a9bd2b92f3f2ce780292de1578f9f8efd5b4b0b4bf75c49e534e9407ae6e7') as poll,archive(C/'records/watch_v8/fetch_0020_20261123T085751.txt','6334928cda55d1cba70afceff7d9079cfbdbb682245bf5b0f9b7f6b63dfe4351') as fetched:
        for n,a,source,d in re.findall(r'^(\d{4}) a(\d+) bound=OK\s+items17=YES\s+.*?from=(\S+).*?expected=\d+:\d+:([a-f0-9]{64})$',inv,re.M):
            rel=f'train-s02-batch-{n}/attempt-{a}/BATCH_RECEIPT.json'
            if source=='code/versions/runtime':raw=(C/source/rel).read_bytes()
            else:raw={'poll':poll,'fetched':fetched}[source].extractfile('runtime/'+rel).read()
            check(source+'/'+rel,sha(raw),d)
            rec=json.loads(raw)
            rid=rec['output_root'].split('/')[-1]
            check(n,(rec['status'],rec['batch_id'],rec['attempt'],rid in roots,rid in table),('PASS','train-s02-batch-'+n,int(a),True,False))
            fr=roots[rid]
            h5=(rec['writer'].get('h5') or {}).get('sha256') or rec.get('h5_sha256_rehashed')
            pv=rec['file_sha256'].get('provenance.jsonl')
            fl=rec['file_sha256'].get('file_list.pkl')
            table[rid]=dict(root=rid,receipt_source=source,relative_path=rel,receipt_sha=d,cl447_h5=h5,f20_lzf=fr['artifact_sha256'],direct=typed(h5,fr['artifact_sha256']),cl447_list=fl,f20_list=fr['file_list_sha256'],list_check=typed(fl,fr['file_list_sha256']),provenance=pv,manifest=rec['manifest_sha256'],basis_path=fr['acceptance']['basis']['path'],basis_sha=fr['acceptance']['basis']['sha256'])
    check('all roots covered',set(roots)==set(table),True)
    with (H/'records/root_evidence.tsv').open('x',encoding='utf8',newline='\n') as fp:
        print(*next(iter(table.values())).keys(),sep='\t',file=fp)
        for r in table.values():print(*(v or '-' for v in r.values()),sep='\t',file=fp)
    for verdict in ('equal','different','absent'):
        print('M2 direct',verdict,[k[16:20] for k,v in table.items() if v['direct']==verdict],sum(v['direct']==verdict for v in table.values()))
    print('file_list equal',sum(v['list_check']=='equal' for v in table.values()))
    print('provenance receipt digests',sum(bool(re.fullmatch('[0-9a-f]{64}',v['provenance'] or '')) for v in table.values()))
    print('direct comparison required 20 equal observed',sum(v['direct']=='equal' for v in table.values()))
    print('END PC ONLY')
if __name__=='__main__':main()
