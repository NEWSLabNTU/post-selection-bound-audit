from pathlib import Path
import hashlib
D=Path(__file__).resolve().parent
T=D.parents[18]
R=D/'records'
def ck(k,x,y):
    print(k,'observed',x,'expected',y,flush=True)
    if x!=y: raise SystemExit(1)
def read(p,h):
    ck('present '+str(p.name),p.is_file(),True)
    b=p.read_bytes()
    ck(p.name,hashlib.sha256(b).hexdigest(),h)
    return b.decode('utf-8-sig').splitlines()
def pair(p,h,c):
    r=read(p.with_name('CLAIMS_'+p.stem+'.txt'),c)
    ck('tail',r[-1],'RESULT: PASS')
    ck('binding',r[1],'draft sha256 after fill: '+h)
    return read(p,h)
ref={
 "1211": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/preflight/SOFTWARE.tsv",
  "8fd6955efcbfcf06b48fab843cfd7e573ed0fe2263f9e378ed80937e6eec2790"
 ],
 "1575": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/kit_o.py",
  "d65a97df04196056bb3844cec3ce5f270d177ed36d3daed07adc717d1ded746b"
 ],
 "1606": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/owner_p.py",
  "09170a423a17b16e11e3c6c8c8cc8c81d3c489299069e99b96e8f6d32564c00a"
 ],
 "4708": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/events_p.py",
  "bed6d2311e55574d3f479ee60d3db606ed2e9c782f031791e8dbbed1701b4a46"
 ],
 "5113": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/live_q2.py",
  "17b5657b388918d3d9d094a124554562bd2e9b19ce89de11b9fd227d2b9a5d71"
 ],
 "5114": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/deploy_q2.py",
  "f9a7216a09117e83c674f706e80a7a23afb2ecabbec402051b0e1d27cde3298b"
 ],
 "5172": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/step_q3/step_q4/issue_q4.py",
  "6b23774ce231c5e56b7938df918b4a5075b3dc145a120a1d7b80401d4a2b77d7"
 ],
 "5173": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/step_q3/step_q4/CALL_Q4.txt",
  "16545d1d1fba43d4a5818198f614fcd3534029bf300f60a47bcb35275e490d5b"
 ],
 "6676": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/parent_inproc.py",
  "f40ee86a8363daf6f8d7d79afeba238dc5effb6869d71f5d520026fe7b41381d"
 ],
 "6714": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/join2.py",
  "4ae07b274eb1a494d1c9c63a1f58a02af0ccbad4f95d980d9fb23e3ebeae4a6b"
 ],
 "7268": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/client_q.py",
  "288dac210246e2b732e786e56125450aefe7d8423339b9d03e9585b0c11e6319"
 ],
 "7269": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/parent_q.py",
  "09cd6f4d1bc0804125740bf679606768929c5b8cd10cabf54c45eed061d85a30"
 ],
 "7308": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/step_q/assemble.py",
  "2e4282cff7add8cebe8dde02bbe8e0ffe4bd31c099d0c928a985e942773ad5f1"
 ],
 "7309": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/step_q/control_q2.py",
  "2a2cc2c465fe7665f6ec92e96f8c069835bd7990944785043f30eea0029160ef"
 ],
 "7310": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/step_q/owner_q2.py",
  "ea9f60f072babc3b45e5dd961d42da99254e52adae4dcf90bed950833fab83b3"
 ],
 "7405": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/step_q/step_q2/issuer_joint.py",
  "8069264860287563a34355ce77b5b9c7afd091ea74d4e4522416705e27ee5be6"
 ],
 "7406": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/step_q/step_q2/control_joint.py",
  "c184e9dcff045a6000564af3f680a1ff106ac155ab1f28de978d308b0b01811e"
 ],
 "7411": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/step_q/step_q2/outer.py",
  "1728793e5e766df2b39c1456cfca0354e596de6cfac8ac884e2735696f932f69"
 ],
 "7595": [
  "cl_mainline_coord_resume_20261226/takeover/records/nd_book_29q.py",
  "c5cce54414cd62178b81a87428b3c03da1c52b07aa1a47d572a5ef1449b8b51f"
 ],
 "7619": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/step_q3/service_q3.py",
  "01bedb289774f01412c04cf359d55c6e33e0ca0f85320ceb17acef7bf594405d"
 ],
 "7620": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/step_q3/worker_q3.py",
  "dfcfdeefa75a2b8857c946cc8e95b09bfb4b12cfe7c4d18b20251034eeba0562"
 ]
}
def raw(i):
    p,h=ref[str(i)]
    return read(T/p,h)
import ast,inspect,types,copy
def data(i):
    p,h=ref[str(i)]
    b=(T/p).read_bytes()
    ck(Path(p).name,hashlib.sha256(b).hexdigest(),h)
    return b
def module(i):
    m=types.ModuleType('public_'+str(i))
    m.__file__=str(T/ref[str(i)][0])
    exec(compile(data(i),m.__file__,'exec'),vars(m))
    return m
def reject(word,fn,exc=ValueError):
    try:
        fn()
    except exc:
        ck(word,exc.__name__,exc.__name__)
    else:
        ck(word,'allowed',exc.__name__)
Q,S,M,A,J,K,U,P,Z=map(module,(5172,7619,7406,7308,6714,1575,7310,1606,5114))
book=data(7595)
outer=data(7411)
bill=data(1211)
note=data(5173).decode('utf8')
Q.code(book,'B')
Q.code(outer,'outer')
ck('software lock',Q.PINS['M'],ref['7406'][1])
ck('issuer template',M.BASE,ref['7405'][1])
ck('notes pin',ref['5172'][1] in note,True)
rowsource=ast.parse(data(5172))
def decl(tree,name):
    return next(n for n in tree.body if isinstance(n,ast.FunctionDef) and n.name==name)
def call(tree,f):
    c,=[i for i in ast.walk(tree) if isinstance(i,ast.Call) and ast.unparse(i.func)==f]
    return c
def fields(node):
    return tuple(k.arg for k in node.keywords)
def names(fn):
    return tuple(inspect.signature(fn).parameters)
def shape(fn,c):
    return (len(fn.args.args),set(a.arg for a in fn.args.kwonlyargs))==(len(c.args),set(fields(c)))
def documented(target):
    return call(ast.parse('\n'.join(l.strip() for l in note.splitlines() if l.startswith('    '))),target)

print('Q41 desk bridge')
for name,site in [('proposal','open_plan'),('reservation','open_plan'),('reservation','choose'),
                  ('choose','choose'),('for_holder','handover')]:
    source=decl(ast.parse(book),name)
    route=call(decl(rowsource,site),'B.'+name)
    ck('binding '+site+' '+name,shape(source,route),True)
ck('three forwarding names',[n.id for n in route.args],['plan','decision','echo'])
ck('three owner evidence',list(fields(call(decl(rowsource,'choose'),'B.choose'))[-3:]),
    ['owner_costs_checked','deployment_bound','observer_bound'])
ck('complete evidence',Q.evidence(True,True,True),None)
for i in range(3):
    flags=[True,True,True]
    flags[i]=False
    reject('evidence '+str(i),lambda:Q.evidence(*flags))
ck('coordinator handover',len(documented('Q.handover').args),4)
ck('no station or issuing call',any(isinstance(x,ast.Call) and ast.unparse(x.func) in
   ('outer.install','S.start','Z.start','K.install_once','subprocess.Popen') for x in ast.walk(rowsource)),False)

print('Q42 augmented binding only, no build')
def h(s):
    return hashlib.sha256(s.encode('ascii')).hexdigest()
quote=dict(cpu=23,admitted_ns=2,row=('NDPNet',86400,32<<30,1,1<<62))
g=dict(epoch='ARTIFICIAL',admitted_ns=2,confirmed_row=list(quote['row']),
    valid_from_ns=1,valid_until_ns=1<<62,purpose='P12-NDPNet-F0-29',request_sha=J.REQUEST,
    reference='/fiction/r',reference_sha=h('r'),landing='/fiction/l',landing_sha=h('l'),
    observer='/fiction/o',files={},proofs={})
for n,k in enumerate(J.ROLES,1):
    g['files'][k]=dict(id=[1,n,1,1],path='/fiction/item'+str(n),sha256=h(k))
    embedded={v:dict(sha256=h(k+v),isolated_no_label=True)
              for v in ('source','receipt','readback')} if k.startswith('manifest/') else {}
    g['proofs'][k]=dict(epoch=g['epoch'],sha256=h(k),isolated_no_label=True,embedded=embedded)
view=M.projection(g)
trust=('/fiction/v',K.digest(view),g['epoch'])
ctx=dict(g=g,witness=copy.deepcopy(g),trust=trust,grant_bytes=view,grant_cap=len(view),quote=quote)
args=dict(ctx,client_bytes=data(7268),parent_bytes=data(7269))
a,c=Q.bind(S,M,A,J,K,**args)
ck('two actual adapters',[a.__class__.__name__,c.__class__.__name__],['Assembly','Custodian'])
ck('projection only',Q.row_scope(quote,trust,g),{'confirmed_row':quote['row']})
reject('wrong parent',lambda:Q.bind(S,M,A,J,K,**dict(args,parent_bytes=args['parent_bytes']+b' ')))
reject('changed row type',lambda:Q.row_scope(quote,trust,dict(g,confirmed_row=list(quote['row'][:-1])+[float(1<<62)])))
ck('blind reviewer',set(fields(call(decl(rowsource,'review'),'U.independent'))),
    {'bill','loader','original_sizes','trust'})
ck('separate builder',set(fields(call(decl(rowsource,'prepare'),'U.prepare'))),
    {'g','witness','terms','last_check_ns','bill','trust','grant_bytes','grant_cap','issuer_pin','pair'})

print('Q43 disjoint approved costs')
parent_ids=(6676,7269,7268,4708,6714,7309,1575,5113)
def software(ids):
    return {Path(ref[str(i)][0]).name:data(i) for i in ids}
parents=software(parent_ids)
side=software((7619,7620,5114))
costargs=dict(unit=4096,parent_files=parents,parent_present=frozenset(parents),
              side_files=side,side_present=frozenset({'deploy_q2.py'}),
              additional_gross=(16384,4),additional_present=(4096,1))
control=Q.controls(Z,**costargs)
ck('fresh control bytes and nodes',tuple(x-y for x,y in zip(*control)),
    ((8<<20)+6*4096+4096+12288,3+2+3))
reject('foreign reflected slot',lambda:Q.controls(Z,**dict(costargs,side_present=frozenset({'x'}))))
slots=K.slots(bill)
expected={k:(h(n),64) for n,k in slots.items()}
caps={k:64 for k in expected}
issuer=expected[slots['issuer_n.py']][0]
ca=dict(bill=bill,reviewed=(expected,issuer,caps),unit=4096,grant_cap=len(view),
        control=control,private_extra=(8192,2),private_reflected=(4096,1))
approved,rows,extra=Q.compare(U,P,K,**ca,proposed=dict(expected))
ck('signed fields compared only',approved=={k:(h(n),64,64) for n,k in slots.items()},True)
ck('five slots plus one net extra',rows['other_private'],(7*4096,4096,7,1))
ck('gross distinct',P.quoted_growth(rows),J.charge(4096,tuple(caps.values()),len(view),extra))
for n,k in sorted(slots.items()):
    bad=dict(expected)
    bad[k]=(h(n),65)
    reject('changed length '+n,lambda:Q.compare(U,P,K,**ca,proposed=bad))
for k,(amount,nodes) in zip(('other_control','other_private'),(Q.ADMIN,Q.PRIVATE)):
    edge=dict(rows)
    edge[k]=(amount,0,nodes,0)
    ck('ceiling '+k,Q.validate(edge,4096),None)
    for j in (0,2):
        vals=list(edge[k]);vals[j]+=1
        bad=dict(edge);bad[k]=tuple(vals)
        reject('above '+k+' '+str(j),lambda:Q.validate(bad,4096))

print('Q44 real outer declarations only, artificial execution map')
outer_fields=fields(decl(rowsource,'installation').body[-1].value)
ck('outer keyword projection',outer_fields,tuple(x.arg for x in decl(ast.parse(outer),'install').args.kwonlyargs))
ck('outer call in notes',documented('outer.install').keywords[0].value.id,'install_args')
reject('changed outer',lambda:Q.code(outer+b' ','outer'))
task=dict(cell='NDPNet',tasks=8,wall_limit_s=86400,rss_limit=32<<30,scratch=192<<20,inodes=384)
terms=dict(confirmed_row=quote['row'],chosen=(task,),sample={},scope={})
index=dict(cell='NDPNet',purpose='fixture',attempt='fixture',domain='fixture',sequence=7)
entry=('/fiction/root/'+slots['entry_n.py'],h('entry_n.py'))
params=dict(ctx,terms=terms,entry_pair=entry,parent_home='/fiction/p',independent_pin=h('live'),
            root='/fiction/root',attempt='/fiction/attempt',bill=bill,table=b'fixture',
            parent_map={},index=index,approved_fields=approved)
run_args=Q.execution(M,K,J,**params)
ck('all sixteen named',tuple(run_args),names(S.start))
ck('scope of parent',len(inspect.signature(S.start).bind(**run_args).arguments),16)
ck('no private payload',set(run_args)&{'pair','derived','loader','sealed','echo','write_budget'},set())
ck('parent call in notes',documented('S.start').keywords[0].value.id,'run_args')
reject('entry drift',lambda:Q.execution(M,K,J,**dict(params,entry_pair=(entry[0],h('other')))))
reject('ninth slot',lambda:Q.execution(M,K,J,**dict(params,terms=dict(terms,chosen=(dict(task,tasks=9),)))))
ck('resource external access', 'frame12860(' in data(5172).decode(),False)
print('RESULT: PASS')
