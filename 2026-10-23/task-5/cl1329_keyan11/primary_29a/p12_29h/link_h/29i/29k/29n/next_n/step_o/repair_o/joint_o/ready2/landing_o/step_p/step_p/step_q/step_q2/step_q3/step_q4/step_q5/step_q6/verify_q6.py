from pathlib import Path
import hashlib
D=Path(__file__).resolve().parent
T=D.parents[20]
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
 "709": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n2/pair_n2.py",
  "5ff22d480f47b4e401c5824cfb3da12a5e246adba3f615f4d7970f76bf1771c0"
 ],
 "710": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n2/load_n2.py",
  "fdd117e91071bbfc735b24e1cab6ecb16c506d70cc242fd9abc74d655bf4edd7"
 ],
 "1211": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/preflight/SOFTWARE.tsv",
  "8fd6955efcbfcf06b48fab843cfd7e573ed0fe2263f9e378ed80937e6eec2790"
 ],
 "1214": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/preflight/software.py",
  "cf3cf1619907ab587661d555ebf78f4cf19caec0dd6967811415e30b8ae7bc82"
 ],
 "1555": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/landing_o/first_use.py",
  "f48a49d26ff641c05a88c7fa40639ce6952bb8d57ac0283e82d6ecbaf848df93"
 ],
 "1575": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/kit_o.py",
  "d65a97df04196056bb3844cec3ce5f270d177ed36d3daed07adc717d1ded746b"
 ],
 "1606": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/owner_p.py",
  "09170a423a17b16e11e3c6c8c8cc8c81d3c489299069e99b96e8f6d32564c00a"
 ],
 "5110": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/PARENT_ONLY.tsv",
  "48d9d928ee00a8eb78f76ee7865bc8336fe7b6149a370ad0000cb0a9f5e9bea9"
 ],
 "5114": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/deploy_q2.py",
  "f9a7216a09117e83c674f706e80a7a23afb2ecabbec402051b0e1d27cde3298b"
 ],
 "5153": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/step_q3/records/package_q3.txt",
  "348c8afa523d3a303eb6608bd2fd900ecb88ca36ef79ac050415a9c49a22a9b4"
 ],
 "5230": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/runtime/joint_budget.py",
  "7f87b933d6c139f914f0629bb45fc169b5e85a3bb798af59acafbfcb563838a6"
 ],
 "6281": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/foreground_29n.py",
  "ac586a02ae007b992277673645a4faa110a360d4b79fffe7f7b2c09ac5fd3164"
 ],
 "6282": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/run_approved.py",
  "4a561096b09eb1c331e96dd81d6f9fb022101423d68febe9a510787064fa8b66"
 ],
 "6283": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/owner_bridge.py",
  "737f3125ec8f109309ae7c8f16d1983f993b027c8af0d056ddaa6d50bfd93c9a"
 ],
 "6284": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/start_n.py",
  "f7dcd0694141700249d70029053f55b3f36d33ebdd396b84c6a71da4b7c325a0"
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
 "7307": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/step_q/keeper_n.py",
  "8bd766168178f5148efdc76f057d22480bb7311378e8b0251b480cf5c6f62e5a"
 ],
 "7308": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/step_q/assemble.py",
  "2e4282cff7add8cebe8dde02bbe8e0ffe4bd31c099d0c928a985e942773ad5f1"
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
 "7619": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/step_q3/service_q3.py",
  "01bedb289774f01412c04cf359d55c6e33e0ca0f85320ceb17acef7bf594405d"
 ],
 "7620": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/step_q3/worker_q3.py",
  "dfcfdeefa75a2b8857c946cc8e95b09bfb4b12cfe7c4d18b20251034eeba0562"
 ],
 "7715": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/step_q/step_q2/r2/step_q3/step_q4/side_expected.json",
  "5040b42390b47d08f9a3c2918ca1d9a41c7f92acc9fa48be38a3077092b2cb7c"
 ],
 "7716": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/step_q/step_q2/r2/step_q3/step_q4/CALL4.txt",
  "55e9a374ff07549a43e6fa533566e462166bc8d072d433767ad3221297fef04e"
 ],
 "7717": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/step_q/step_q2/r2/step_q3/step_q4/owner4.py",
  "40b612bbbf2a9db0f8173d40d8b01abd9c72288f7780a64703d148f86cc3aaf7"
 ],
 "7752": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/step_q3/step_q4/step_q5/issue_q5.py",
  "36c249d946c1d5710e572c4040bfadf715681f2fd7836f434b11337853906c67"
 ],
 "7786": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/step_q/step_q2/r2/step_q3/step_q4/step_q5/port5.py",
  "66f57fd63db29b51bb6a69ab07a2469a66cced54eba1a1f4f712488f7a029252"
 ],
 "7787": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/step_q/step_q2/r2/step_q3/step_q4/step_q5/PORT5.txt",
  "d86252cbd7c43123447b287eed9fd2fe4bf850a2d3b7a367fbc8f712f1412629"
 ],
 "7788": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/step_q/step_q2/r2/step_q3/step_q4/step_q5/RECEIPT_ND_SIDE3_Q5.md",
  "f765720a5b572ff3997443d91a6871c174ce73f6d829624949291476c9608170"
 ],
 "7789": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/step_q/step_q2/r2/step_q3/step_q4/step_q5/CLAIMS_RECEIPT_ND_SIDE3_Q5.txt",
  "30dcd05dc0f5bc0e01d44b5056bf013f64b48cdadbccaf63c5fee548de44a7a2"
 ],
 "8005": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/step_q/step_q2/r2/step_q3/step_q4/side4.py",
  "dc8a082a9c0922644c4edc8015a4a992529720dff50248c3eb20aa4435e923c0"
 ]
}
def raw(i):
    p,h=ref[str(i)]
    return read(T/p,h)
# Independent local receipt. No paths are derived from an incoming grant or bill.
import ast, inspect, json, re, sys
from types import ModuleType
from pathlib import PurePosixPath
ck('Python',sys.version_info[:2],(3,12))
ck('isolation and no cache',(sys.flags.isolated,sys.dont_write_bytecode),(1,True))
def sha(b):
    return hashlib.sha256(b).hexdigest()
def original(i):
    path,pin=ref[str(i)]
    p=T/path
    ck('file '+str(i),p.is_file(),True)
    b=p.read_bytes()
    ck('release '+str(i)+' '+p.name,sha(b),pin)
    return b
data={int(k):original(int(k)) for k in ref}
def mod(i):
    p=T/ref[str(i)][0]
    m=ModuleType('release_'+p.stem)
    m.__file__=str(p)
    exec(compile(data[i],str(p),'exec',dont_inherit=True),vars(m))
    return m
def literal(i,name):
    n,=[t.value for t in ast.parse(data[i]).body if isinstance(t,ast.Assign) and
        any(getattr(x,'id','')==name for x in t.targets)]
    return ast.literal_eval(n)
def bad(name,reason,fn):
    try: fn()
    except ValueError as e: ck('refused '+name,str(e),reason)
    else: ck('refused '+name,'accepted',reason)
def name(i):
    return Path(ref[str(i)][0]).name
def by_name(indices):
    return {name(i):data[i] for i in indices}
def mapped(indices):
    return {ref[str(i)][0]:sha(data[i]) for i in indices}
def methods(i,f):
    n,=[t for t in ast.parse(data[i]).body if isinstance(t,ast.FunctionDef) and t.name==f]
    return [ast.unparse(x.func) for x in ast.walk(n) if isinstance(x,ast.Call)]
def get_call(i,f,target):
    n,=[t for t in ast.parse(data[i]).body if isinstance(t,ast.FunctionDef) and t.name==f]
    node,=[t for t in ast.walk(n) if isinstance(t,ast.Call) and ast.unparse(t.func)==target]
    return node
def sig(fn,call):
    return inspect.signature(fn).bind(*call.args,**{k.arg:k.value for k in call.keywords})
def check_source(i,f,target,fn):
    call=get_call(i,f,target)
    ck('actual source '+target,tuple(sig(fn,call).arguments),tuple(inspect.signature(fn).parameters))
def unique(pairs):
    if len(dict(pairs))!=len(pairs):raise ValueError('repeated key')
    return dict(pairs)
def pin(i):
    return ref[str(i)][1]
def add(label,i):
    rows.append((label,name(i),str(len(data[i])),sha(data[i])))
rows=[('scope','ordinary_file','bytes','sha256')]
print('R61 sidecar release and receipt linkage')
Y,K,J,P,W,Port,O,M,U,H=map(mod,(8005,1575,6714,1606,1214,7786,7717,7406,7310,1555))
sideids=(7619,7620,5114)
parentids=(6282,6281,5230)
side=by_name(sideids)
expected=json.loads(data[7715],object_pairs_hook=unique)
release=literal(7752,'PINS')
ck('Q5 release for side',dict(zip(map(name,sideids),(release['S'],release['worker'],release['Z']))),expected)
ck('owner expected exact set',Y.PINS,expected)
ck('actual source bytes accepted by original Y.exact',Y.exact(side),None)
ck('worker lock',literal(7619,'GUARD'),pin(7620))
ck('installer lock',literal(7619,'DEPLOY'),pin(5114))
report=data[7788].decode('utf-8-sig').splitlines()
ck('side readback and scope per receipt',all(s in report[13] for s in ('SIDE_READ_BACK','三件逐一与原表相符','未安装私人五件')),True)
ck('receipt binds expected table',any(l.startswith('C7715 | sha | ') and l.endswith(pin(7715)) for l in report),True)
ck('receipt binds holder code',all(any(l.startswith('C'+str(c)+' | sha | ') and l.endswith(pin(i)) for l in report)
    for c,i in [(8114,7786),(8117,7787),(7717,7717),(7716,7716)]),True)
total=int(re.search(r'安装 (\d+) 字节',report[13]).group(1))
for i in sideids:
    n=name(i)
    old,=[int(m.group(1)) for l in data[5153].decode('utf-8-sig').splitlines()
          if (m:=re.fullmatch('length '+re.escape(n)+r' observed (\d+) expected \1',l))]
    ck('public length '+n,len(side[n]),old)
    ck('map '+n,sha(side[n]),expected[n])
    add('side',i)
    altered={**side,n:side[n]+b' '}
    bad('one altered '+n,'pin',lambda:Y.exact(altered))
ck('side overall bytes',sum(map(len,side.values())),total)

print('R62 original parent table, bill and independent position set')
bill=data[1211]
table=data[5110]
positions,parents=J.shape(bill,table)
ck('independent signed parent programs',parents==mapped(parentids),True)
for i in parentids:
    ck('parent '+name(i),sha(data[i]),parents[ref[str(i)][0]])
    add('parent-only',i)
ck('no side duplication',set(side).isdisjoint(map(name,parentids)),True)
bad('parent table byte','lists',lambda:J.shape(bill,table+b' '))
soft,private=W.split(bill)
slots=K.slots(bill)
ck('independent set across J K W',positions==set(slots.values())==set(private),True)
ck('independent five',len(positions),5)
ck('private positions separate from software',set(soft).isdisjoint(positions),True)
ck('no payload locks on bill',set(private.values()),{'-'})
ck('two plus three',set(slots)==set(P.PAIR+P.BUILT) and set(P.PAIR)==K.PAIR and set(P.BUILT)==K.THREE,True)
fixed={48:'reference_n.py',50:'landing_pin.py',58:'issuer_n.py',59:'keeper_n.py',60:'entry_n.py'}
lines=bill.decode('ascii').splitlines()
for n,leaf in fixed.items():
    lane,stage,slot,placeholder=lines[n-1].split('\t')
    ck('bill position '+str(n),(lane,PurePosixPath(slot).name,slot==slots[leaf]),('private',leaf,True))
sub=bill.replace(b'entry_n.py',b'entry_z.py',1)
ck('changed one name',sub!=bill,True)
bad('changed slot','bill',lambda:K.slots(sub))
for i in (710,6283,6284):
    match,=[v for k,v in soft.items() if PurePosixPath(k).name==name(i)]
    ck('software in bill '+name(i),sha(data[i]),match)
ck('bill in service',literal(7619,'BILL'),pin(1211))

print('R63 two release locks via original K syntax reader, no payload or fingerprint output')
loader=data[710]
locks=K.originals(loader)
nodes,=[n.value for n in ast.parse(loader).body if isinstance(n,ast.Assign) and
        any(isinstance(a,ast.Name) and a.id=='SOURCES' for a in n.targets)]
for line,leaf in ((14,'reference_n.py'),(18,'landing_pin.py')):
    token,=[v for k,v in zip(nodes.keys,nodes.values) if k.lineno==line and k.value+'.py'==leaf]
    ck('version from loader line '+str(line),len(token.elts)==2 and
       isinstance(token.elts[0],ast.Name) and token.elts[1].value==locks[leaf] and K.pin(locks[leaf]),True)
ck('two sources match position names',set(locks)==set(P.PAIR),True)
bad('loader byte','loader',lambda:K.originals(loader+b' '))

print('R64 derivative dependencies and original reviewer/holder calls')
for key,i in [('M',7406),('A',7308),('U',7310),('P',1606),('K',1575),('J',6714),('outer',7411)]:
    ck('release pin '+key,sha(data[i]),release[key])
for m,key,i in [(7406,'CLIENT',7268),(7406,'PARENT',7269),(7406,'BASE',7405),
                (7406,'ASM',7308),(7406,'SOFT',1214),(7308,'BASE',7307),(7308,'BRIDGE',6283)]:
    ck('review source '+name(i),sha(data[i]),literal(m,key))
ck('unmodified client and parent',isinstance(M.Bound(data[7268],M.CLIENT,data[7269]),M.Bound),True)
bad('changed client','client-pin',lambda:M.Bound(data[7268]+b' ',M.CLIENT,data[7269]))
for i in (7786,7717,8005,1555,709,6714,1575,1606,7310,7406,7308,7268,7269,7405,7307,6283,6284,710,1214,7411,1211,5110):
    add('software-reference',i)
check_source(7786,'presign','Q.connect',O.connect)
check_source(7786,'presign','U.independent',U.independent)
check_source(7310,'independent','P.reviewer',P.reviewer)
check_source(7786,'current','H.compare',H.compare)
check_source(7786,'current','M.scope',M.scope)
check_source(7786,'current','K.terms_ok',K.terms_ok)
check_source(7786,'match','Q.project',O.project)
check_source(7717,'project','K.pack',K.pack)
ck('joint augment once',methods(7717,'connect').count('S.augment'),1)
ck('source sizes independent','source_sizes' in inspect.signature(P.reviewer).parameters,True)
ck('review recomputes',all(k in methods(1606,'reviewer') for k in ('K.originals','C.render','assembler.build')),True)
ck('review avoids candidate',set(inspect.signature(Port.presign).parameters).isdisjoint(
    ('pair','derived','proposed','approved_fields','issuer_pin')),True)
# Parse only the documented calls. Do not enter an authority or service function.
script='\n'.join(l[4:] for l in data[7787].decode('utf-8-sig').splitlines() if l.startswith('    '))
notes=ast.parse(script)
for fn in (Port.evidence,Port.current,Port.presign,Port.match):
    call,=[v for v in ast.walk(notes) if isinstance(v,ast.Call) and ast.unparse(v.func)=='R.'+fn.__name__]
    bound=sig(fn,call)
    ck('PORT5 '+fn.__name__,tuple(bound.arguments),tuple(inspect.signature(fn).parameters))
    if fn is Port.presign:
        ck('PORT5 owner alias',ast.unparse(call.args[0]),'Q')
        ck('CALL4 Q is owner4','Q=owner4, Y=side4' in data[7716].decode('utf-8-sig'),True)
        opts={k.arg:k.value for k in call.keywords if k.arg!='original_sizes'}
        try:inspect.signature(fn).bind(*call.args,**opts)
        except TypeError as e:ck('refused missing sizes','original_sizes' in str(e),True)
        else:ck('refused missing sizes',False,True)
ck('no duplicate rows',len({r[1] for r in rows[1:]}),len(rows)-1)
path=R/'ordinary_q6.tsv'
with path.open('x',encoding='utf8',newline='\n') as fp:
    for row in rows:fp.write('\t'.join(row)+'\n')
ck('ordinary table readback',path.read_bytes()==('\n'.join('\t'.join(r) for r in rows)+'\n').encode(),True)
print('ordinary references',len(rows)-1,sha(path.read_bytes()))
print('Scope: local software only. No receipt object supplied, no assembly, no signature and no site action.')
print('RESULT: PASS')
