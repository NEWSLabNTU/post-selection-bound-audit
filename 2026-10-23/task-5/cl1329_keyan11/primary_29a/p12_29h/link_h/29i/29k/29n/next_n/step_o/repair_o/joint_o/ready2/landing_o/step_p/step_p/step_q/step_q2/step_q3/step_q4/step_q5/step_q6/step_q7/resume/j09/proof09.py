from pathlib import Path
import hashlib
D=Path(__file__).resolve().parent
T=D.parents[23]
R=D/'records'
def ck(k,x,y):
    print(k,'observed',x,'expected',y,flush=True)
    if x!=y: raise SystemExit(1)
def read(p,h):
    ck('present '+str(p.name),p.is_file(),True)
    b=p.read_bytes()
    ck(p.name+' bound',hashlib.sha256(b).hexdigest()==h,True)
    return b.decode('utf-8-sig').splitlines()
def pair(p,h,c):
    r=read(p.with_name('CLAIMS_'+p.stem+'.txt'),c)
    ck('tail',r[-1],'RESULT: PASS')
    ck('binding',r[1],'draft sha256 after fill: '+h)
    return read(p,h)
ref={
 "5265": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/step_q3/step_q4/step_q5/step_q6/step_q7/review7.py",
  "fde0a8997ae9929d591ce6bc34cec0d740f55698850b3a0c866d84d47f476649"
 ],
 "5314": [
  "cl_mainline_coord_resume_20261226/takeover/NDP_REVIEW_AND_WITNESS_30A.md",
  "1c65704de559654f7e69106a2f6e2964c2a520ba0b543e247181cbf311e3c399"
 ],
 "5315": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_NDP_REVIEW_AND_WITNESS_30A.txt",
  "68975f3ad32abcea238ec35000b6b9fde6d34f4b8da058bfec7f18d6481f4b69"
 ],
 "5377": [
  "cl_mainline_coord_resume_20261226/takeover/ND_AUTHORITY_30C.md",
  "380caf1345ecd04c93001aaacb7e079170003037f8ad429cb2a0bbf44f8f1a8d"
 ],
 "5378": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_ND_AUTHORITY_30C.txt",
  "6f5ee70c13fc098841a3a96853b7975e86b82d2cc008f6f0a7e7cbab6d114dfa"
 ],
 "8279": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/step_q3/step_q4/step_q5/step_q6/step_q7/resume/REVIEW_C.md",
  "54d1700ee07a5f0edbd2704fc9e354f0056fd2b614a0895ab1bda006e09fe666"
 ],
 "8280": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/step_q3/step_q4/step_q5/step_q6/step_q7/resume/CLAIMS_REVIEW_C.txt",
  "ba3f63c2a9aedeae773cb8cd0f570f96caa02975373b2c6b6825cb0505da2a30"
 ],
 "8412": [
  "cl_mainline_coord_resume_20261226/takeover/records/nd_book_30a.py",
  "ccb10f5ca53fec7345b070935053a89600dcab5fdcaa7b345bd4789e5b65eb0e"
 ],
 "8413": [
  "cl_mainline_coord_resume_20261226/takeover/records/nd_frame_30a.py",
  "6fa97e6e44591fa37b17b44c7eb2dcc46f3b0e88683bdd298de0e421960f7e63"
 ],
 "9302": [
  "cl_mainline_coord_resume_20261226/takeover/records/P12_ND_29Q08_30I_register.json",
  "eb476cceaef3e07bef3e3fa29eda1f454899d83b0859f3800db949c15d036db7"
 ],
 "9353": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/step_q/step_q2/r2/step_q3/step_q4/step_q5/step_q6/step_q7/step_q8/bind8/c30/r2/issue/fix_f/q08/fixed/nd_issue_30i.py",
  "223f2123a5596ace830610ccf940777128703b76dbff296252603d7a86e1582e"
 ],
 "9360": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/step_q/step_q2/r2/step_q3/step_q4/step_q5/step_q6/step_q7/step_q8/bind8/c30/r2/issue/fix_f/q08/join08i.py",
  "14fce1e8ce55bbf9e51a1e8b168b498b69822987b9ac26b1894d3501a9cfddc1"
 ],
 "9421": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/step_q3/step_q4/step_q5/step_q6/step_q7/resume/i08/CONFIRM_I.md",
  "6576a1d16f581cf5c8f5e0528f178ec89dedd6727a9c57a5e17b1e523930001d"
 ],
 "9422": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/step_q3/step_q4/step_q5/step_q6/step_q7/resume/i08/CLAIMS_CONFIRM_I.txt",
  "9fa786c3663f4f045c1b7f5b0cd60ebff1695abc99374657af96df71760e4757"
 ],
 "9500": [
  "cl_mainline_coord_resume_20261226/takeover/ND_AUTHORITY_30J.md",
  "07303e4b77534dfd5a95673fdd59a47b0b8987d0f991552262552934bfb8f317"
 ],
 "9501": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_ND_AUTHORITY_30J.txt",
  "640e2aa7cfbe64263f2df8edc6849897c61ac2e5b33e5bfe4b3b614fd49fb41b"
 ],
 "9502": [
  "cl_mainline_coord_resume_20261226/takeover/records/P12_ND_29Q09_30J_register.json",
  "dad093104bd8de833fb6ca8fcb8019697b17320be3f9ac7516551f28ae4e7c4d"
 ],
 "9504": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/step_q3/step_q4/step_q5/step_q6/step_q7/resume/j09/records/zero09.txt",
  "bfebe6214453cc8e887ed30c007d2b89f91e08f046560dd0fbde4ad6aa40ae5e"
 ]
}
def raw(i):
    p,h=ref[str(i)]
    return read(T/p,h)
def verified(i,j):
    return pair(T/ref[str(i)][0],ref[str(i)][1],ref[str(j)][1])

import re
def clean(s):
    return re.sub(r'(?i)\b[a-f0-9]{24,}\b|(?:[A-Za-z]:[\\/]|/(?:home|mnt|root|opt|srv|var|tmp|scratch|data)/)\S+|(?:[a-z0-9_.\-]+[\\/]){3,}[\w./\\\-]+','<held>',s)
def cites(doc):
    return {int(v[0][1:]):[v[2].replace(chr(92),'/').removeprefix('T5/'),v[3]] for l in doc if ' | sha | ' in l and l.startswith('C') for v in [l.split(' | ')]}
def install(i,pair):
    ref[str(i)]=pair
    print('bind',i,pair[0],pair[1])
def desc(i,doc,show=lambda s:True):
    for n,l in enumerate(doc,1):
        if l.startswith(chr(96)*3+'claims'):break
        if l and show(l):print('note',i,n,clean(l))
    print('pointers',i,[(k,Path(p).name) for k,(p,h) in cites(doc).items() if p.endswith(('.md','.py','.tsv','.sh','.ps1'))])

def local(i,p):
    ck('named '+p.name,p.is_file(),True)
    install(i,[p.relative_to(T).as_posix(),hashlib.sha256(p.read_bytes()).hexdigest()])
def line(i,n,l):print('line',i,n,clean(l)[:390])
def view(i,pattern='',start=1,stop=5000):
    for n,l in enumerate(raw(i),1):
        if n>=start and n<=stop and l.strip() and re.search(pattern,l):line(i,n,l)

import ast,json
def eq(k,x,y):ck(k,x==y,True)
def source(i):return '\n'.join(raw(i))
doc=verified(9500,9501)
ck('step zero evidence',raw(9504)[-1],'exit observed 0 expected 0')
for i,j in ((5314,5315),(5377,5378),(8279,8280),(9421,9422)):
    txt=verified(i,j)
    if i==5314:eq('two-source witness',cites(txt)[7979],ref['5265'])
    if i==9421:
        for pos in (9353,9360):eq('approved ordinary baseline '+str(pos),cites(txt)[pos],ref[str(pos)])
    if i==5377:desc(i,txt,lambda l:'独核' in l or '观察主体' in l)
book=source(8412)
prev=json.loads(source(9302))
row=json.loads(source(9502))
ck('new public keys only',sorted(k for k in row if row[k]!=prev[k]),['admitted_ns','generation','ref'])
ck('allocator encoding',"return pin(json.dumps(args, allow_nan=False, separators=(',', ':')).encode())" in book,True)
ck('allocator reference law','_tag((CELL, CPU, gen))' in book,True)
jtag=hashlib.sha256(json.dumps((row['row'][0],row['cpu'],row['generation']),allow_nan=False,separators=(',',':')).encode()).hexdigest()
eq('allocation reference bound to independent public generation',jtag,row['ref'])
ck('registered row and assignment',(row['row'][0],row['row'][1],row['row'][2],row['cpu'],row['resources']['tasks']),('NDPNet',86400,32*(1<<30),23,8))
ck('time record matches order',row['row'][4],1798619400000000000)
ck('frame only for static projection','if f.number != 12873:' in book,True)
a=source(9360);q=source(9353);w=source(5265)
def body(t,fn):
    f=next(z for z in ast.parse(t).body if isinstance(z,ast.FunctionDef) and z.name==fn)
    print('binding',fn,'observed',f.lineno,f.end_lineno,'expected original approved software only')
    return ast.get_source_segment(t,f)
def const(t,k):return ast.literal_eval(next(z.value for z in ast.parse(t).body if isinstance(z,ast.Assign) and getattr(z.targets[0],'id',None)==k))
ck('provenance unchanged',(const(w,'ORDER'),const(w,'ATTEMPT'),const(w,'NAMES')),('ND_TWO_BYTES_29Q7','P12_ND_29Q06',('reference_n.py','landing_pin.py')))
ck('source receipt sizes',"{'reference_n.py':1078,'landing_pin.py':74}" in body(a,'source30'),True)
r=body(a,'reviewer30')
ck('only independent kwargs',[arg.arg for arg in ast.parse(r).body[0].args.kwonlyargs],['trust','attestation','side_receipt','support_receipt'])
keys=['need(trust[2]==EPOCH)','source30(epoch=trust[2],**attestation)','prior_receipts(side_receipt,support_receipt)','proposed08(inv)','Q.check(','S.augment(','U.independent(']
loc=[r.find(k) for k in keys]
ck('original trust and software sequence',all(x>=0 for x in loc) and loc==sorted(set(loc)),True)
ck('issuer independent tuple','expected,issuer_pin,caps=reviewed' in body(q,'compare'),True)
ck('same epoch and triple','epoch==authenticated_epoch' in body(a,'reviewed30') and 'reviewed30(authenticated_review,' in body(a,'assemble30'),True)
ck('counterpart issue pin',const(a,'ISSUE30')==ref['9353'][1],True)
ck('old fixed register checked not run',ref['9302'][1] in body(a,'bind08') and 'frame_number==12873' in body(a,'bind08'),True)
print('Independent scope version for P12_ND_29Q09 / P12_ND_29Q_AUDIT09 first / P12_ND_29Q09_E30J.')
print('No authentication of an undisclosed installation, actual controls, counter, station or debit.')
print('RESULT: PASS')
