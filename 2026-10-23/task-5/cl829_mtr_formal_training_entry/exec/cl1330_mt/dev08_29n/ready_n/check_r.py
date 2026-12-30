"""Single run of the new offline join and the fixed empty receipt list."""
from intake_r import here,root,pins,eq,verified,receipt,read
from pathlib import Path
import hashlib,json,sys,subprocess
me,plan,ticket=sys.argv[1:]
script=here/'ready08.py'
guard={Path(__file__):me,here/'intake_r.py':'cf69543c134f77456a7852d30a406284664e905c6d56e85a7de8de363cb7b66e',script:'127b0dc2a276547db8234788700e03a36289d4bcbce7c1a943f025f9886de01e',
       here/'PLAN_READY_08.md':plan,here/'CLAIMS_PLAN_READY_08.txt':ticket}
for p,h in guard.items():verified(p,h)
receipt((here/'CLAIMS_PLAN_READY_08.txt').read_bytes(),plan)
for i in (75,81,82,88,89,90,91):
    read(i)
from ready08 import load_fixed,ORIGINAL,APPROVED,ROWS,_batch
eq('only administrative inputs',list(ORIGINAL),[(Path(pins[i][0]).name,pins[i][1]) for i in (82,81,75)])
eq('order',ROWS,('C1','C2','C5'))
eq('no named supplemental receipt pins',APPROVED,(None,None,None))
dispatch=read(90).decode('utf-8-sig')
rows=[l for l in dispatch.splitlines() if l.startswith('3. ')]
eq('assigned clause count',len(rows),1)
eq('listed request and old sources',all('['+x+']' in rows[0] for x in
   ('C5520','C5525','C5911','C5927','C5949','C5950','C5978','C6011')),True)
eq('requested TSV pin',('C6011 | sha | T5\\'+pins[82][0]+' | '+pins[82][1]) in dispatch.replace('/','\\'),True)
eq('rows from prior request',[s.split('\t',1)[0] for s in read(82).decode().splitlines()[1:]],list(ROWS))
real,judge=load_fixed()
eq('old result unchanged',[real['comparison'][k]['status'] for k in ROWS],['unverified']*3)

# Artificial counts and version bytes only. No identity, signature, or live input.
def t(i): return hashlib.sha256(('fake-version-'+str(i)).encode()).hexdigest()
def wire(x):return json.dumps(x,sort_keys=True,separators=(',',':')).encode()
base=dict(seed=801,split='dev',purpose='minimum_usability_gate',formal_index=t(1),checkpoint=t(2))
fake={'expected':dict(base,formal_count=5,cache_index=t(3)),
      'C2':{'static_versions':{'cl807_forward.py':t(4),'storage.py':t(5),'ledger.py':t(6),'index_mtr_ledger.py':t(7)}}}
v1=dict(base,registration=t(8),package=t(9))
v2=dict(base,formal_count=5,cache_index=t(3),ordinal_code=t(4),canonical_code=t(5),formal_reader=t(6),index_builder=t(7))
v5=dict(base,formal_count=5,registered_count=3,f3_inputs=t(10),a1=t(11),groups=t(12),scorer=t(13),eligibility=t(14),
        windows=t(15),matched=t(16),scene_manifest=t(17))
sources=(v1,v2,v5)
checks=(dict(v1,SEED=801,FORMAL=t(1),CHECKPOINT=t(2),PLAN_SHA=t(8)),
        dict(v2,ordinal_count=5,duplicate_windows=0,missing_cache_windows=0,normalized_digest_mismatches=0),
        dict(v5,assembled_count=3,unique_matched=3,rehearsal=0,a1_mismatches=0,identity_mismatches=0,
             group_keys=5,distinct_groups=5,missing_group_keys=0,extra_group_keys=0))
original=[dict(key=k,source=s,check=c) for k,s,c in zip(ROWS,sources,checks)]
names=('fixture-a','fixture-b','fixture-c')
def submit(docs):
    return {names[i]:wire(x) for i,x in enumerate(docs)}
def review(b):
    return tuple((n,hashlib.sha256(b[n]).hexdigest()) for n in names)
pack=submit(original)
cert=review(pack)
yes='administrative-match-only'
no='unverified'
def wanted(a,b,c):
    return dict(versions=dict(C1=a,C2=b,C5=c),matched=[a,b,c].count(yes),unverified=[a,b,c].count(no),total=3)
def run(allowed,hand):
    return _batch(fake,judge,allowed,hand)
def refused(label,allowed,hand,want):
    try: run(allowed,hand)
    except ValueError as exc: got=str(exc)
    else: got='accepted'
    eq(label,got,want)
eq('three attached in reverse arrival order',run(cert,dict(reversed(list(pack.items())))),wanted(yes,yes,yes))
for i,want in enumerate([wanted(no,yes,yes),wanted(yes,no,yes),wanted(yes,yes,no)]):
    reduced=pack.copy()
    reduced.pop(names[i])
    eq('one missing '+ROWS[i],run(cert,reduced),want)
refused('unbound offer',APPROVED,pack,'outside-fixed-set')
refused('extra lane',cert,{**pack,'fixture-d':b'{}'},'outside-fixed-set')
refused('one pin name reused',(cert[0],cert[0],cert[2]),pack,'outside-fixed-set')
refused('one byte appended',cert,{**pack,names[1]:pack[names[1]]+b' '},'receipt-version')
def malformed(label,i,body,why):
    # New in-memory fixture versions exercise structure after the byte check.
    altered={**pack,names[i]:body}
    refused(label,review(altered),altered,why)
malformed('swapped role',1,wire(dict(original[1],key='C1')),'receipt-role')
malformed('extra outer key',0,wire(dict(original[0],extra=0)),'receipt-role')
malformed('repeated field',0,b'{"key":"C1",'+pack[names[0]][1:],'duplicate-field')
malformed('field outside aggregate schema',2,wire(dict(original[2],check=dict(checks[2],extra=0))),'comparison-mismatch')
malformed('version drift transmitted',0,wire(dict(original[0],check=dict(checks[0],package=t(99)))),'comparison-mismatch')
malformed('norm error transmitted',1,wire(dict(original[1],check=dict(checks[1],normalized_digest_mismatches=1))),'comparison-mismatch')
malformed('coverage error transmitted',2,wire(dict(original[2],check=dict(checks[2],distinct_groups=4))),'comparison-mismatch')
eq('fixed bindings retained',APPROVED,(None,None,None))
# Sole use of the actual PC candidate, zero supplemental originals supplied.
outfile=here/'records'/'status_r.json'
eq('unused output',outfile.exists(),False)
child=subprocess.run([sys.executable,'-IB','-X','utf8',str(script)],cwd=here,stdin=subprocess.DEVNULL,
                     stdout=subprocess.PIPE,stderr=subprocess.PIPE)
with outfile.open('xb') as f:f.write(child.stdout)
print('stderr bytes',repr(child.stderr),flush=True)
eq('PC command exit',child.returncode,0)
eq('PC stderr length',len(child.stderr),0)
eq('stdout native byte readback',outfile.read_bytes()==child.stdout,True)
eq('one line',len(child.stdout.splitlines()),1)
eq('fixed command status + exact projection',json.loads(child.stdout),wanted(no,no,no))
for i in (75,81,82,88,89,90,91):read(i)
for p,h in guard.items():verified(p,h)
print('READY PC PASS 1 joined hand batch, 3 missing, 11 refused, 1 local status only')
