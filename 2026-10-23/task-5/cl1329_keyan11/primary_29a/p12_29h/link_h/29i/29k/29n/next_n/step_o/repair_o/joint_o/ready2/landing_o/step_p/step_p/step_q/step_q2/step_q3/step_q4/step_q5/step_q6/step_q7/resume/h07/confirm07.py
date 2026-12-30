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
 "5359": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/step_q/step_q2/r2/step_q3/step_q4/step_q5/step_q6/step_q7/step_q8/bind8/join_live.py",
  "0d7983f5d63eef6ce9d90f4fd172fbe48f593d9ae239ea60bdcff66213ec8b6c"
 ],
 "5361": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/step_q/step_q2/r2/step_q3/step_q4/step_q5/step_q6/step_q7/step_q8/bind8/ordinary30a.json",
  "33ae51c3342e463395cd58f09188e155e08026135a3f29a9c1c7f3fe0a163672"
 ],
 "8320": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/step_q/step_q2/r2/step_q3/step_q4/step_q5/step_q6/step_q7/step_q8/local8.json",
  "c468de6fa291bf8add492360de8878f6bc8b43fcb5cd522eae02994c5f6cabb8"
 ],
 "8412": [
  "cl_mainline_coord_resume_20261226/takeover/records/nd_book_30a.py",
  "ccb10f5ca53fec7345b070935053a89600dcab5fdcaa7b345bd4789e5b65eb0e"
 ],
 "8413": [
  "cl_mainline_coord_resume_20261226/takeover/records/nd_frame_30a.py",
  "6fa97e6e44591fa37b17b44c7eb2dcc46f3b0e88683bdd298de0e421960f7e63"
 ],
 "8414": [
  "cl_mainline_coord_resume_20261226/takeover/records/nd_issue_30a.py",
  "4a78ec0124c73617a598a951d1c4fcca99b006bfdfcea9f14fbb12616d95a6c7"
 ],
 "9110": [
  "cl_mainline_coord_resume_20261226/takeover/ND_AUTHORITY_30H.md",
  "9fa35504f01a4b782d90d84544bc7284000e9434d69e4f5d8f9805eee32af7ce"
 ],
 "9111": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_ND_AUTHORITY_30H.txt",
  "2a0c756dc45e1a51f8bc91f61abff90757f79d902a3cf5ae6dc57e9fd02cfcc3"
 ],
 "9125": [
  "cl_mainline_coord_resume_20261226/takeover/records/P12_ND_29Q07_30H_register.json",
  "3b453a63b62bbda9f775022e67d6987249c17e01dea7246b9ae9b71196ab3344"
 ],
 "9126": [
  "cl_mainline_coord_resume_20261226/takeover/records/nd_register_30h.txt",
  "4cc338014419dc1db32c6c876925c62c365591f6f6b5f4c946f4a939a080725a"
 ],
 "9133": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/step_q/step_q2/r2/step_q3/step_q4/step_q5/step_q6/step_q7/step_q8/bind8/join07h.py",
  "1d9235a25cd5eafbe03de8a7eb0509073981c3613321c4c13b481c7e500d8ed8"
 ],
 "9134": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/step_q/step_q2/r2/step_q3/step_q4/step_q5/step_q6/step_q7/step_q8/bind8/c30/r2/issue/fix_f/public07.txt",
  "05d81d92245fee4f43c6e8de0985544badf0e766a6fbd55372c0c49d589d3bb4"
 ],
 "9135": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/step_q/step_q2/r2/step_q3/step_q4/step_q5/step_q6/step_q7/step_q8/bind8/join07.py",
  "0c93e5102c6ec126f06ac7d7ad40df421c95507f37980874878dd1463b790eaf"
 ],
 "9136": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/step_q/step_q2/r2/step_q3/step_q4/step_q5/step_q6/step_q7/step_q8/bind8/dispatch07.ps1",
  "cb31d2190f415005a72f6f6615455401634aef7f51a3ac99dd0c3d294eb5dc7b"
 ],
 "9137": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/step_q/step_q2/r2/step_q3/step_q4/step_q5/step_q6/step_q7/step_q8/bind8/pack07.py",
  "08b70caa77fc50601d82e8a50f257fe9732dc0a55bf82f95ee5c26a8d333f2da"
 ],
 "9138": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/step_q/step_q2/r2/step_q3/step_q4/step_q5/step_q6/step_q7/step_q8/bind8/foreground07.py",
  "48b550a0d598f6cf0e2e23961c0cf6b475e2241c4e893b996926868fe610db99"
 ]
}
def raw(i):
    p,h=ref[str(i)]
    return read(T/p,h)
def verified(i,j):
    return pair(T/ref[str(i)][0],ref[str(i)][1],ref[str(j)][1])

# Ordinary issue identity comparison only. Never import, execute or call the incident package.
import ast,json,re
order=verified(9110,9111)
job='P12_ND_29Q07'
audit='P12_ND_29Q_AUDIT07'
epoch=job+'_E30H'
ck('new mandate',all(name in order[5] for name in (job,audit,epoch)),True)
src={i:'\n'.join(raw(i)) for i in (5265,5314,5359,9125,9126,9133,9134,9135,9136,9137,9138)}
def tree(i):return ast.parse(src[i])
def val(i,k):
    t=next(t.value for t in tree(i).body if isinstance(t,ast.Assign) and getattr(t.targets[0],'id',None)==k)
    return ast.literal_eval(t)
def fn(i,k):
    t=next(t for t in tree(i).body if isinstance(t,ast.FunctionDef) and t.name==k)
    return ast.get_source_segment(src[i],t)
def pin(i):return ref[str(i)][1]
j=9133
ck('only change in join07h',src[j]==src[9135].replace('frame_number>=12882','frame_number==12873'),True)
ck('public tuple',tuple(re.findall('[0-9a-f]{64}',src[9134]))==tuple(map(pin,(9136,9137,9138,5361,j))),True)
ck('joined registry',all(pin(i) in src[j] for i in (5361,8320,8412,8413,8414,5314)),True)
ck('release join',any(r.startswith('C7979 | sha | ') and r.endswith(' | '+pin(5265)) for r in src[5314].splitlines()),True)
ck('auth attempt for original evidence',val(5265,'ATTEMPT'),'P12_ND_29Q06')
ck('auth release order',val(5265,'ORDER'),'ND_TWO_BYTES_29Q7')
ck('new business',(val(j,'ATTEMPT'),val(j,'EPOCH')),(job,epoch))
ck('VIEW suffix',val(j,'VIEW').endswith('/'+job+'/view.json'),True)
ck('front header',val(9138,'INDEX'),('NDPNet','control-supervise',job,audit,1))
ck('new epoch front',repr(epoch) in src[9138],True)
ck('package prefix',val(9137,'PREFIX')[:4],['NDP_CONTROL_ONCE',job,audit,'1'])
ck('dispatch exact tag',('NDPNet|control-supervise|'+job+'|'+audit+'|1') in src[9136],True)
ck('pinned package',tuple(val(9137,k) for k in ('JOIN','MAIN','MAP'))==tuple(map(pin,(j,9138,5361))),True)
for k in ('inventory','source30','reviewed30','control30','assemble30'):
    ck('same upstream '+k,fn(j,k)==fn(5359,k),True)
guard='    need(trust[2]==EPOCH)\n'
body=fn(j,'reviewer30')
ck('new authority guard count',body.count(guard),1)
ck('same independent builder except epoch',body.replace(guard,'')==fn(5359,'reviewer30'),True)
ck('resource relative',ref['9125'][0].replace(chr(92),'/'),'cl_mainline_coord_resume_20261226/takeover/records/P12_ND_29Q07_30H_register.json')
ck('resource pin',pin(9125),'3b453a63b62bbda9f775022e67d6987249c17e01dea7246b9ae9b71196ab3344')
ck('origin',job in src[9126] and '12873' in src[9126],True)
q=json.loads(src[9125])
ck('time pair and CPU',(q['admitted_ns'],q['expires_ns'],q['cpu']),(1798603935413724500,1798705800000000000,23))
ck('static row',q['row'][:3],['NDPNet',86400,32<<30])
ck('strict end',q['row'][4],1798619400000000000)
ck('registration guard',"frame_number==12873" in fn(j,'bind07') and 'frame.number==_approved[2]' in fn(j,'desk30'),True)
print('Confirmed program references, not run results, authentication or live balances.')
print('RESULT: PASS')
