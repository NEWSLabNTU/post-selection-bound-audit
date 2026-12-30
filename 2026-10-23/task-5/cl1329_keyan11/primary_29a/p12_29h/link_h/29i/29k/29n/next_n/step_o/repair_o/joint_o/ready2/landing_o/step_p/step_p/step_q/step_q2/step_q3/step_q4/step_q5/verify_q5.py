from pathlib import Path
import hashlib
D=Path(__file__).resolve().parent
T=D.parents[19]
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
 "5199": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/step_q3/step_q4/step_q5/issue_q5.py",
  "36c249d946c1d5710e572c4040bfadf715681f2fd7836f434b11337853906c67"
 ],
 "5205": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/step_q3/step_q4/step_q5/CALL_Q5.txt",
  "f6761839481eb9f4d87e71c12351f95b33791f9a15c6db47b7c2226eaf033b06"
 ],
 "6714": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/join2.py",
  "4ae07b274eb1a494d1c9c63a1f58a02af0ccbad4f95d980d9fb23e3ebeae4a6b"
 ],
 "7406": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/step_q/step_q2/control_joint.py",
  "c184e9dcff045a6000564af3f680a1ff106ac155ab1f28de978d308b0b01811e"
 ],
 "7595": [
  "cl_mainline_coord_resume_20261226/takeover/records/nd_book_29q.py",
  "c5cce54414cd62178b81a87428b3c03da1c52b07aa1a47d572a5ef1449b8b51f"
 ],
 "7619": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/step_q3/service_q3.py",
  "01bedb289774f01412c04cf359d55c6e33e0ca0f85320ceb17acef7bf594405d"
 ],
 "7628": [
  "cl_mainline_coord_resume_20261226/takeover/records/nd_book_29q_test.py",
  "91e7e44fff26dcfe6c3dfff6580e93cb6f92d7ec084459e02d7becf95a655ecf"
 ],
 "7672": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/step_q3/step_q4/CALL_Q4.txt",
  "16545d1d1fba43d4a5818198f614fcd3534029bf300f60a47bcb35275e490d5b"
 ]
}
def raw(i):
    p,h=ref[str(i)]
    return read(T/p,h)
import sys,dataclasses
from types import ModuleType
ck('interpreter',sys.version_info[:2],(3,12))
ck('isolated',sys.flags.isolated,1)
ck('no cache',sys.dont_write_bytecode,True)
def software(i):
    p,h=ref[str(i)]
    p=T/p
    body=p.read_bytes()
    ck(p.name,hashlib.sha256(body).hexdigest(),h)
    m=ModuleType('synthetic_'+p.stem)
    m.__file__=str(p)
    exec(compile(body,str(p),'exec'),m.__dict__)
    return m
seen=[]
def files(event,args):
    if event=='open' and type(args[0]) is str:
        p=Path(args[0])
        if p.is_absolute() and p.is_relative_to(T):
            name=str(p.relative_to(T))
            if name not in seen:
                seen.append(name)
sys.addaudithook(files)
B=software(7595)
N=B.desk.U.b.Need
import copy,inspect
from types import SimpleNamespace

Q,M,K,J,S=map(software,(5199,7406,1575,6714,7619))
raw(7628)  # verify source of the PC case; do not run its test suite
q4=raw(7672)
notes=raw(5205)
ck('call pin',notes[1],'Q = issue_q5.py '+ref['5199'][1])
calls=[l for l in notes if l.startswith('    ')]
ck('original statements unchanged',calls,[l for l in q4 if l.startswith(('    terms,','    run_args =','    result ='))])
ck('three statements',len(calls),3)
print('Q51 actual nd_book_29q functions in original isolated administrative fixture')
origin=B.frame12860()
now=origin.sampled_ns+100000000000
B.time=SimpleNamespace(time_ns=lambda:now)
Q.time=B.time
MIB=1<<20
rows=dict(other_control=(32*MIB,0,64,0),other_private=(16*MIB,0,18,0))
costs=dict(rows=rows,directory_and_metadata_bytes=MIB,max_decimal_digits=4300,
           owner_costs_checked=True,deployment_bound=True,observer_bound=True)
plan,quote=Q.open_plan(B,origin,attempt='SYNTHETIC-ONLY',admitted_ns=now,
    evidence=B.pin(b'fictional controller ledger for unit tests only'),additional=())
# Supplier PC fixture ONLY. Independent synthetic echo, no debit or permission.
echo=B.reservation(plan)
decision=Q.choose(B,plan,quote,**costs)
ck('independently built test projection',echo is not decision.choice[2]['NDPNet'] and echo is not quote,True)
terms,budget=Q.handover(B,plan,decision,echo)
snap=copy.deepcopy(terms)
ck('write budget type',isinstance(budget,B.finite.WriteBudget),True)
ck('terms envelope',sorted(terms),['chosen','confirmed_row','sample','scope'])
ck('original row',Q.same(terms['confirmed_row'],quote['row']),True)
ck('tuple of one',type(terms['chosen']) is tuple and len(terms['chosen'])==1,True)
task=terms['chosen'][0]
fields=tuple(f.name for f in dataclasses.fields(N))
ck('scheduler task fields',tuple(task),fields)
ck('no property keys',sorted({'work','rss_limit'}.intersection(task)),[])
obj=N(**task)
ck('asdict round trip',Q.same(dataclasses.asdict(obj),task),True)
ck('rss_limit is a property',type(N.rss_limit) is property,True)
keys=('source','other_inputs','fit_draw_retained','processes_allocator','rss_margin')
for k in keys: ck('positive integer '+k,type(task[k]) is int and task[k]>0,True)
ck('independent five-term bytes',sum(task[k] for k in keys),32<<30)
ck('original Need property bytes',obj.rss_limit,32<<30)
ck('original four-term work plus margin',obj.work+task['rss_margin'],32<<30)
ck('unchanged limits',tuple(task[k] for k in ('cell','tasks','wall_limit_s','scratch','inodes')),
   ('NDPNet',8,86400,192<<20,384))
ck('consume actual terms',Q.check_terms(quote,terms),None)

print('Q52 projected parent arguments, administrative stand-ins only')
def h(s):
    return hashlib.sha256(s.encode('ascii')).hexdigest()
g=dict(epoch='ARTIFICIAL',admitted_ns=quote['admitted_ns'],confirmed_row=list(quote['row']),
    valid_from_ns=origin.sampled_ns,valid_until_ns=quote['expires_ns'],
    purpose='P12-NDPNet-F0-29',request_sha=J.REQUEST,reference='/fiction/r',
    reference_sha=h('r'),landing='/fiction/l',landing_sha=h('l'),observer='/fiction/o',files={},proofs={})
for n,k in enumerate(J.ROLES,1):
    g['files'][k]=dict(id=[1,n,1,1],path='/fiction/item'+str(n),sha256=h(k))
    embedded={v:dict(sha256=h(k+v),isolated_no_label=True)
              for v in ('source','receipt','readback')} if k.startswith('manifest/') else {}
    g['proofs'][k]=dict(epoch=g['epoch'],sha256=h(k),isolated_no_label=True,embedded=embedded)
view=M.projection(g)
trust=('/fiction/v',K.digest(view),g['epoch'])
ctx=dict(g=g,witness=copy.deepcopy(g),trust=trust,grant_bytes=view,grant_cap=len(view),quote=quote)
bill=(T/ref['1211'][0]).read_bytes()
ck('software table',hashlib.sha256(bill).hexdigest(),ref['1211'][1])
slots=K.slots(bill)
approved={k:(h(n),64,64) for n,k in slots.items()}
index=dict(cell='NDPNet',purpose='fixture',attempt='fixture',domain='fixture',sequence=7)
entry=('/fiction/root/'+slots['entry_n.py'],h('entry_n.py'))
params=dict(ctx,terms=terms,entry_pair=entry,parent_home='/fiction/p',independent_pin=h('live'),
            root='/fiction/root',attempt='/fiction/attempt',bill=bill,table=b'fixture',
            parent_map={},index=index,approved_fields=approved)
run_args=Q.execution(M,K,J,**params)
ck('parent binding',len(inspect.signature(S.start).bind(**run_args).arguments),16)
ck('same unmodified terms object',run_args['terms'] is terms and Q.same(terms,snap),True)
ck('no budget forwarded',any(v is budget for v in run_args.values()),False)
print('Q53 each case changes exactly one field of the original chosen task')
count=0
def reject(k,kind,mutated):
    t=copy.deepcopy(terms)
    row=t['chosen'][0]
    if kind=='missing':
        del row[k]
    else:
        row[k]=mutated
    diff=[name for name in task if name not in row or not Q.same(task[name],row[name])]
    ck('only change '+kind,diff,[k])
    try:
        Q.execution(M,K,J,**dict(params,terms=t))
    except ValueError as exc:
        ck('refuse '+k+' '+kind,str(exc),'q4-binding')
    else:
        ck('refuse '+k+' '+kind,'accepted','q4-binding')
for k in keys:
    for kind,v in (('missing',None),('plus-one-byte',task[k]+1),('same-float',float(task[k])),
                   ('bool',True),('zero',0),('negative',-1)):
        reject(k,kind,v)
        count+=1
ck('planned refusals',count,30)
ck('terms preserved',Q.same(terms,snap) and tuple(task)==fields,True)
for path in seen: print('bound dependency',path)
print('RESULT: PASS')
