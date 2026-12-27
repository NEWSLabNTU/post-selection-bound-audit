"""Local r/o mechanical comparison. No imports from operators or issued production modules."""
from pathlib import Path as P
from hashlib import sha256
import ast,datetime as dt,csv,io,json,zipfile
root=P(__file__).resolve().parents[1]
w=root/'wayformer_posttraining_ports/policy31/cl1206_7b/cl1330/cuda_review'
k=root/'cl1330_keyan10/wf'
s=root/'cl1330_wf241_cuda_issuer'
h=lambda x:sha256(x).hexdigest()
def match(x,v):
    if x!=v: raise ValueError('Mismatch')
def ref(path,dig):
    a=path.read_bytes()
    match(h(a),dig)
    return a
def enc(d):return (json.dumps(d,sort_keys=True,separators=(',',':'),allow_nan=False)+'\n').encode('ascii')
def tab(raw):return list(csv.DictReader(io.StringIO(raw.decode('utf8')),delimiter='\t'))
def literal(x,n):return ast.literal_eval(next(y.value for y in ast.parse(x).body if isinstance(y,ast.Assign) and y.targets[0].id==n))
def main():
    v=ref(k/'REQUEST_WF241_CUDA.md','d600edf6d2dd982cb63eb822cce3d0d5c0c6ceb0a1ecc98f081076390ccc8d93')
    order=ref(k/'OWNER_WF241.md','a618fb05ebbfd3ddcc91190e61e715b435510eb06c00ce48e2e3dc0e6f8c5d22')
    info=json.loads(ref(s/'SOURCE_CL1330.json','440f9b23a23c37f7f737ad01f1278a85007729f408a127794ba2c7ee2d3b697a'))
    mid='01a2934d-09d0-7b02-ae65-104218023036'
    match((info['message_id'],info['source_thread'],info['source_type']),(mid,'01a279ce-2ada-7b43-a86a-dfd5b1985e6f','userMessage'))
    stamp=dt.datetime.fromtimestamp(int(mid.replace('-','')[:12],16)/1000,dt.timezone(dt.timedelta(hours=8))).isoformat(timespec='milliseconds')
    match(stamp,info['signed_at'])
    match((info['decision_sha256'],info['request_sha256']),(h(order),h(v)))
    entries=tab(ref(s/'ISSUED_CL1330.tsv','302d7cc582baf6870077938dc077ec60a84c2f2579f52478cc16ae1bd1e1b436'))
    files={}
    for r in entries:
        p=r['file']
        match((s/p).resolve().is_relative_to(s),True)
        files[p]=ref(s/p,r['sha256'])
        match(len(files[p]),int(r['bytes']))
    match(len(files),17)
    match(files['review/decision.txt'],order)
    z=zipfile.ZipFile(io.BytesIO(ref(w/'WF241_B_REVIEW.zip','c601fb9c5dcf85c6235d70315e2e77e0591afdefa5a7a67711d08792311d361a')))
    get=lambda name:z.read('draft/'+name+'.review')
    ns=z.namelist()
    match((len(ns),len(set(ns))),(63,63))
    match(z.read('INDEX.sha256'),b''.join((h(z.read(n))+'  '+n+'\n').encode() for n in sorted(set(ns)-{'INDEX.sha256'})))
    sheet=ref(w/'REVIEW.tsv','3b06d5441f3112e182a81d92be3f8f06d164e9a53e352e8845a29f0e94f693b0')
    match(z.read('review/REVIEW.tsv'),sheet)
    rows=tab(sheet)
    seeds=['20261006','20261007','20261008']
    match([r['seed'] for r in rows],seeds)
    sign=json.loads(z.read('review/PROJECTION.review.json'))['projected_table']
    match(enc(sign),files['sign.json'])
    match(len(sign['packages']),166)
    match(sign['launcher'],h(get('launch241.py')))
    match(sign['shell'],h(get('code/launch/blindfit_launch.sh')))
    base='/home/thsxw/cl788/wf1302b'
    rb=get('code/cl449/realbind.py')
    manifest=z.read('review/CODE43.projected.sha256')
    print('Bound original decision, time',stamp,'and issuer 17/17; B index 63/63')
    args=b'seed\tsign_sha256\towner_sha256\n'
    for i,row in enumerate(rows):
        t=row['seed']
        a='wf'+t+'_a01'
        match(row['prior'],','.join(seeds[:i]) or 'none')
        match(a,row['attempt'])
        d=sign['systems'][t]
        for y in ('binding','release','unlock','manifest'):match(row[y+'_sha256'],d[y])
        match(d['manifest'],h(manifest))
        match(row['sign_sha256'],h(enc(sign)))
        for part,n in [('unlock','authority/'+t+'.unlock.json'),('release','authority/'+t+'.release.json'),('binding',t+'.json')]:
            match(h(files[n]),d[part])
        match(d['plan'],h(get('plan.md')))
        obj=json.loads(files[t+'.json'])
        draft=json.loads(get(t+'.binding'))
        draft['code']['cl449/realbind.py']=h(files['code/cl449/realbind.py'])
        draft['labels']['unlock_sha256']=d['unlock']
        match(enc(draft),files[t+'.json'])
        match(obj['runtime'],literal(get('caller241.py'),'RUNTIME'))
        match((obj['inputs']['split'],obj['runtime']['device'],obj['system'],obj['run_root']),('dev','cuda:0',int(t),base+'/runs/'+t))
        match((len(obj['expected_fold_counts']),sum(u[2] for u in obj['expected_fold_counts'])),(5,2915))
        match((obj['publish_delay_s'],obj['publish_period_s'],obj['max_runtime_s']),(900,900,28800))
        match(h(get(t+'.unlock.DRAFT')),d['draft'])
        owner=dict(owner='\u9646\u4e00\u94ed',signed_at=stamp,scope='CL1206_DEV_BLIND_FIT_ONLY',decision_path=base+'/review/decision.txt',decision_sha256=h(order),sign_sha256=h(enc(sign)),seed=int(t),attempt=a,binding=d['binding'],release=d['release'])
        match(enc(owner),files['authority/'+t+'.owner.json'])
        args+=(t+'\t'+h(enc(sign))+'\t'+h(enc(owner))+'\n').encode('ascii')
        rb=rb.replace(b"'UNBOUND'",repr(d['unlock']).encode(),1)
        print(a,'owner, release, binding, unlock, predecessor, dev 5/2915, CUDA, slots MATCH',h(enc(owner)))
    match(rb,files['code/cl449/realbind.py'])
    code={p:(rb if p=='cl449/realbind.py' else get('code/'+p)) for p in literal(get('code/cl449/codefiles.py'),'CODE_FILES')}
    match(len(code),43)
    match(b''.join((h(b)+'  '+p+'\n').encode() for p,b in code.items()),manifest)
    match(args,files['arguments.tsv'])
    template=get('outer.py')
    marker=b'UNBOUND_REQUIRES_NEW_SIGNED_ARGUMENTS'
    match(template.count(marker),1)
    match(template.replace(marker,h(args).encode()),files['outer.py'])
    print('43/43 manifest',h(manifest),'sign',h(enc(sign)))
    print('arguments',h(args),'outer',h(files['outer.py']))
    entry=ref(w/'entry_r2.py','05ca658abaf111871e068fe0c15ed366bebc6269fdd7da8e06bf54ebb2397377')
    room=ref(w/'room.sh','202a126dd605ae0e9151bb95626878d26197b3b756b7e7e4435fb5b5a20e5bdc')
    for n,pin in literal(entry,'PINS').items(): match(h(get(n+'.py')),pin)
    for n,val in [('SIGN',h(enc(sign))),('MAN',h(manifest)),('TEMPLATE',h(template))]:match(literal(entry,n),val)
    for n,key in [('RECHECK.tsv','TABLE'),('code/cl449/realbind.py','REAL')]:match(h(get(n)),literal(get('caller241.py'),key))
    match(entry[entry.index(b'UID='):entry.index(b'class Site:')].strip(),room[room.index(b'UID='):room.index(b'r=resource30()')].strip())
    print('Site pins, K6 rule vs room script MATCH. Local static check only.')
if __name__=='__main__':main()
