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
 "1249": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ISSUER_INTERFACE.json",
  "00f638888cf9d24f8876aa2fb6dcd7acf8b4a4170276ba65651eeaf82e3f5121"
 ],
 "1555": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/landing_o/first_use.py",
  "f48a49d26ff641c05a88c7fa40639ce6952bb8d57ac0283e82d6ecbaf848df93"
 ],
 "5110": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/PARENT_ONLY.tsv",
  "48d9d928ee00a8eb78f76ee7865bc8336fe7b6149a370ad0000cb0a9f5e9bea9"
 ],
 "6283": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/owner_bridge.py",
  "737f3125ec8f109309ae7c8f16d1983f993b027c8af0d056ddaa6d50bfd93c9a"
 ],
 "6284": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/start_n.py",
  "f7dcd0694141700249d70029053f55b3f36d33ebdd396b84c6a71da4b7c325a0"
 ],
 "7411": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/step_q/step_q2/outer.py",
  "1728793e5e766df2b39c1456cfca0354e596de6cfac8ac884e2735696f932f69"
 ],
 "7544": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/step_q/step_q2/r2/CALL_R2.txt",
  "2617a6fc4c0225db5944cca096322700cbd79941bde5c6d11bbd325869a92a11"
 ],
 "7752": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/step_q3/step_q4/step_q5/issue_q5.py",
  "36c249d946c1d5710e572c4040bfadf715681f2fd7836f434b11337853906c67"
 ]
}
def raw(i):
    p,h=ref[str(i)]
    return read(T/p,h)
import json,ast,re
def kind(v):
    if re.fullmatch('[0-9a-f]{64}',v):return 'hash'
    if v.isdecimal():return 'integer'
    if v in ('-','_','.','private','skip','PRIVATE','DEFERRED',''):return repr(v)
    if v.endswith('.py'):return 'software name'
    return 'other text'
for i in (1211,5110):
    for n,line in enumerate(raw(i),1):
        fields=line.split('\t')
        if i==5110 or fields[0]=='private' or fields[2].endswith(('load_n2.py','owner_bridge.py','start_n.py')):
            print(i,n,'shape',list(map(kind,fields)))
li=raw(710)
for v in ast.parse('\n'.join(li)).body:
    if isinstance(v,ast.Assign) and getattr(v.targets[0],'id','')=='SOURCES':
        for name,pair in zip(v.value.keys,v.value.values):
            if name.value in ('reference_n','landing_pin'):print('loader',name.value,pair.lineno,[type(e).__name__ for e in pair.elts])
for i in (1214,6283,1555,709,7411,7544):
    for n,l in enumerate(raw(i),1):
        if i==1214 and 15<=n<=24 or i==6283 and 42<=n<=64 or i in (1555,709) and n>=12 or i==7411 and ('def ' in l or 'install_once' in l or 'pin' in l) or i==7544 and 'length' in l:
            print(i,n,re.sub('[a-f0-9]{64}','<pin>',l))
p=json.loads('\n'.join(raw(1249)))
print('administrative_bytes type',type(p['administrative_bytes']).__name__)
if type(p['administrative_bytes']) is dict:print('fields',tuple(p['administrative_bytes']))
elif isinstance(p['administrative_bytes'],list):print('elements',list(map(type,p['administrative_bytes'])))
print('RESULT: PASS')
