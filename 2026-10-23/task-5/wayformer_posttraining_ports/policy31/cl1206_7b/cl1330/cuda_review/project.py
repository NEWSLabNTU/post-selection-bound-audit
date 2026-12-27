"""CL1330 B CUDA review. Produce inert source archive and proposed hashes only.
No authority bytes are persisted. No candidate imports or remote operations.
"""
import ast, csv, hashlib, io, json, re, zipfile
from pathlib import Path
H=Path(__file__).resolve().parent
T=H.parents[4]  # cl1330, cl1206_7b, policy31, wayformer_posttraining_ports, T5
BASE='/home/thsxw/cl788/wf1302b'
SEEDS=(20261006,20261007,20261008)
RB='cl449/realbind.py'
def sha(x):return hashlib.sha256(x).hexdigest()
def enc(x):return (json.dumps(x,sort_keys=True,separators=(',',':'),allow_nan=False)+'\n').encode('ascii')
def write(p,b):
    with (H/p).open('xb') as f:f.write(b)
    if (H/p).read_bytes()!=b:raise ValueError(p)
    print(p,sha(b),len(b))
def kv(raw,key):
    return ast.literal_eval(next(a.value for a in ast.parse(raw).body if isinstance(a,ast.Assign) and getattr(a.targets[0],'id',None)==key))
def manifest(code):return ''.join('%s  %s\n'%(v,k) for k,v in code.items()).encode('ascii')

def project():
    log=(H/'records/audit.txt').open('x',encoding='utf8')
    def eq(name,a,b):
        print(name,'observed',a,'expected',b,file=log,flush=True)
        if a!=b:raise ValueError(name)
    def note(s):print(s,file=log,flush=True)
    note('builder '+sha(Path(__file__).read_bytes()))
    pins={};src={}
    for line in (H/'sources.txt').read_text(encoding='utf8').splitlines():
        cid,kind,rel,h=line.split(' | ')
        i=int(cid[1:])
        path=T/rel[3:]
        raw=path.read_bytes()
        eq(cid,sha(raw),h)
        pins[i]=h
        src[i]=raw
    for i,j in ((1,2),(6,7),(17,18)):
        lines=src[j].decode('utf-8-sig').splitlines()
        eq('receipt '+str(j),lines[-1],'RESULT: PASS')
        eq('receipt target',lines[1].split()[-1],pins[i])
    for i in range(19,26):eq('reviewed B '+str(i),pins[i].encode() in src[17],True)
    eq('historical runtime source',pins[10].encode() in src[11],True)
    eq('caller recheck',kv(src[25],'TABLE'),pins[14])
    eq('caller draft',kv(src[25],'REAL'),pins[23])
    eq('caller shell',kv(src[25],'SHELL'),pins[36])
    eq('verifier launcher',pins[22].encode() in src[24],True)
    eq('verifier template',pins[16].encode() in src[24],True)
    eq('template marker',src[16].count(b'UNBOUND_REQUIRES_NEW_SIGNED_ARGUMENTS'),1)
    # Search only administrative text and names in the designated locations.
    note('Order scope: no unrestricted search or inference from absence outside this list.')
    for i in (1,3,4,6,8,17,29,31,32,33):
        for n,line in enumerate(src[i].decode('utf-8-sig').splitlines(),1):
            if line.startswith(chr(96)*3+'claims'):break
            if re.search(r'真实启动|真实拟合|启动令|不批准|不授权|替身演练批准|pending|unissued|Wayformer nuPlan|CUDA order',line,re.I):
                note('C%02d L%d %s'%(i,n,line[:240]))
    for folder in (H.parents[1],H.parents[1]/'pdiff_cuda_20261219',H.parents[1]/'cl1308_local',
                   T/'cl_mainline_wf_nuplan_pdiff_device_20261219',T/'cl_mainline_wf_nuplan_pdiff_rehearsal_20261219',T/'cl1330_keyan10'):
        note('Order names '+str(folder.relative_to(T))+' '+repr(sorted(p.name for p in folder.iterdir()
             if p.is_file() and re.search('order|owner|approval|grant|launch|decision|启动|签发',p.name,re.I))))
    hist=json.loads(src[10])
    eq('historical package identities',len(hist['packages']),166)
    code={};archive={}
    rows=list(csv.DictReader(io.StringIO(src[14].decode('utf-8-sig')),delimiter='\t'))
    eq('code order',tuple(r['member'] for r in rows)==kv(src[37],'CODE_FILES'),True)
    eq('members',len(rows),43)
    for r in rows:
        name=r['member']
        path=Path(r['origin'])
        if name==RB:raw=src[23];h=pins[23]
        else:
            root=T/'cl1302_keyan10_preparation/site/b' if name in ('cl449/supervisor.py','launch/blindfit_launch.sh') else H.parents[1]/'fit241/code'
            eq('source '+name,str(path),str(root/name))
            raw=path.read_bytes();h=r['candidate_sha']
        eq('member '+name,sha(raw),h)
        archive['draft/code/'+name+'.review']=raw
        code[name]=h
    for i,name in [(9,'plan.md'),(14,'RECHECK.tsv'),(15,'desktop.py'),(16,'outer.py'),(22,'launch241.py'),(24,'verify_binding.py'),(25,'caller241.py')]:
        archive['draft/'+name+'.review']=src[i]
    runtime=kv(src[22],'RUNTIME')
    for i in (24,25):eq('runtime C%d'%i,kv(src[i],'RUNTIME'),runtime)
    eq('device',[runtime[k] for k in ('cuda_visible_devices','device','device_name','threads')],['0','cuda:0','NVIDIA GeForce RTX 5090',4])
    rb=src[23]
    eq('unlock slots',rb.count(b"'UNBOUND'"),3)
    eq('substitution order',tuple(kv(rb,'EXPECTED')),SEEDS)
    systems={}
    for j,s in enumerate(SEEDS):
        k=str(s)
        u=json.loads(src[26+j])
        eq(k+' draft',pins[26+j],hist['systems'][k]['draft'])
        eq(k+' draft identity',[u['draft'],u['seed'],u['purpose'],u['registration_sha256'],u['phrase'],u['registration_path']],
           [True,s,'scoring',pins[9],None,None])
        archive['draft/'+k+'.unlock.DRAFT.review']=src[26+j]
        archive['draft/'+k+'.binding.review']=src[19+j]
        u.update(draft=False,registration_path=BASE+'/plan.md',phrase='DEV-UNBLIND:scoring:'+pins[9])
        uh=sha(enc(u))
        systems[k]=dict(draft=pins[26+j],plan=pins[9],unlock=uh)
        rb=rb.replace(b"'UNBOUND'",repr(uh).encode('ascii'),1)
    code[RB]=sha(rb)
    mh=sha(manifest(code))
    expected=kv(rb,'EXPECTED')
    eq('unbound remaining',rb.count(b"'UNBOUND'"),0)
    for j,s in enumerate(SEEDS):
        k=str(s);d=systems[k];b=json.loads(src[19+j])
        eq(k+' draft code',b['code']==dict(code,**{RB:pins[23]}),True)
        eq(k+' guard',[b['system'],b['mode'],b['fixture'],b['inputs']['split'],b['run_root'],b['labels']['unlock_sha256']],
           [s,'real',None,'dev',BASE+'/runs/'+k,'UNBOUND'])
        for kind in ('unlock','release'):
            eq(k+' '+kind,b['labels'][kind+'_path'],BASE+'/authority/'+k+'.'+kind+'.json')
        eq(k+' runtime',b['runtime'],runtime)
        b['labels']['unlock_sha256']=d['unlock']
        b['code'][RB]=code[RB]
        eq(k+' final realbind',expected[s]=={n:v for n,v in b.items() if n!='code'},True)
        bh=sha(enc(b))
        r=dict(schema='cl449-release-v1',system=s,binding_sha256=bh,code_manifest_sha256=mh,
               phrase='RELEASE-CL449-BLIND-FIT:%d:%s'%(s,bh))
        d.update(binding=bh,manifest=mh,release=sha(enc(r)))
    # A new projection containing just the fields consumed plus draft provenance.
    sign=dict(schema='wf1302b-cuda-review-1',launcher=pins[22],shell=pins[36],
              python=hist['python'],packages=hist['packages'],systems=systems)
    table=sha(enc(sign))
    proposed=dict(disposition='PROPOSED HASHES ONLY. No authority, grant or invocation.',root=BASE,
        sign_sha256=table,projected_table=sign,realbind_sha256=code[RB],manifest_sha256=mh)
    sheet=['seed\tattempt\tprior\tunlock_sha256\tbinding_sha256\trelease_sha256\tmanifest_sha256\tsign_sha256']
    for j,s in enumerate(SEEDS):
        d=systems[str(s)]
        sheet.append('\t'.join([str(s),'wf%d_a01'%s,','.join(map(str,SEEDS[:j])) or 'none',d['unlock'],d['binding'],d['release'],mh,table]))
    write('REVIEW.tsv',('\n'.join(sheet)+'\n').encode())
    write('PROJECTION.review.json',enc(proposed))
    write('CODE43.projected.sha256',manifest(code))
    for file in ('sources.txt','project.py','tail.py','REVIEW.tsv','PROJECTION.review.json','CODE43.projected.sha256'):
        archive['review/'+file]=(H/file).read_bytes()
    archive['INDEX.sha256']=manifest({n:sha(archive[n]) for n in sorted(archive)})
    with zipfile.ZipFile(H/'WF241_B_REVIEW.zip','x') as z:
        for name,data in sorted(archive.items()):
            entry=zipfile.ZipInfo(name)
            entry.create_system=3
            entry.external_attr=0o100444<<16
            z.writestr(entry,data)
    with zipfile.ZipFile(H/'WF241_B_REVIEW.zip','r') as z:
        eq('members',z.namelist()==sorted(archive),True)
        for n in z.namelist():eq('readback '+n,sha(z.read(n)),sha(archive[n]))
    note('RESULT: PASS (offline hashes and review archive only)')
    print('WF241_B_REVIEW.zip',sha((H/'WF241_B_REVIEW.zip').read_bytes()),len(archive))
    log.close()
if __name__=='__main__':project()
