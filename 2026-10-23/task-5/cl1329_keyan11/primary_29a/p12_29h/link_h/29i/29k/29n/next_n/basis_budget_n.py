from pathlib import Path
import hashlib
D=Path(__file__).resolve().parent
T=D.parents[7]
A=T/'cl_mainline_coord_resume_20261226/takeover'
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
 "4450": [
  "cl_mainline_coord_resume_20261226/takeover/P12_BUDGET_29N.md",
  "60fe30ee6207a78dcde4f9739dd0730eac6e6c977b9efdb9444f9cb15e381945"
 ],
 "4451": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_P12_BUDGET_29N.txt",
  "f0edb78049d8f814f3232a89759ac1cbbef25aff7ce50bf19d85ddb6622bd3c7"
 ],
 "5012": [
  "cl_mainline_coord_resume_20261226/takeover/P12_ACTIVE_29K_r2.md",
  "3e837531e82324b859b26488758fee0a42ba4e9cdfd7afb26a66ebf9637887af"
 ],
 "5800": [
  "cl_mainline_coord_resume_20261226/takeover/records/owner_primary_29n.json",
  "4f496a7374339ebf846b6328c8145c40942b75941931b766bb2ad58bb193732b"
 ],
 "6137": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/runtime/HANDOFF_RUNTIME.md",
  "783912e2d5ac3926ae669cbcd544d015a16981f6af331976b061c116280513d9"
 ],
 "6138": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/runtime/CLAIMS_HANDOFF_RUNTIME.txt",
  "e662fb0130adfec5c2f4cabf70797c0c17b96bd88db8fb1c8abb5963806ca3d6"
 ],
 "6139": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/runtime/capacity_29n.sh",
  "1b524cce5f8703ef36f9a1a318ebb16c85717a8501a210a6cf2529172c40f4ad"
 ],
 "6140": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/runtime_n/HANDOFF_RUNTIME_N.md",
  "8bbf1826c9aa55429926132c484f8b7c7bb589d960f5d92810cdb2d3f36fb18a"
 ],
 "6148": [
  "cl_mainline_coord_resume_20261226/takeover/PRIMARY_SIGN_AND_ENGINE_29N.md",
  "201f4cc74507c08905872c051412234177a1a09ed2c779379ae419ac5fc71d52"
 ],
 "6149": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_PRIMARY_SIGN_AND_ENGINE_29N.txt",
  "84b9e8ad8241c6cc71c7659f7a8e21b98cb55f9983bf3117d950b93b878a50a9"
 ],
 "6172": [
  "cl993_ndpnet_densetnt_seed08_ledger_criticalpath/contract_r3_frozen/WOMD_ANALYSIS_CONTRACT_R3_FROZEN.md",
  "e5b17e97242db6b9184eb07a8018fd7eaac306f9a5d82a79c7b6e90ad01f2cbd"
 ],
 "6174": [
  "cl993_ndpnet_densetnt_seed08_ledger_criticalpath/p12_29m/29n/ready_n/REQUEST_DENSE_BATCH_29N.json",
  "3a54cabb2e8a8c0616353948cffd577854caede98294778f03fbe5039b871d4d"
 ],
 "6195": [
  "cl_mainline_coord_resume_20261226/takeover/records/resource_and_schedule_29n.txt",
  "e96545e48b8e71af56864087b8fb9b2918d55db2108bf510900a6d3b052f0379"
 ]
}
def raw(i):
    p,h=ref[str(i)]
    return read(T/p,h)
v=pair(T/ref['4450'][0],ref['4450'][1],ref['4451'][1])
for k,(p,h) in ref.items():
    if k in ('4450','4451'):continue
    row,=[s for s in v if s.startswith('C'+k+' | ')]
    _,kind,path,z=row.split(' | ')
    ck('binding '+k,[kind,path[3:].replace(chr(92),'/'),z],['sha',p,h])
    lines=pair(T/p,h,ref[str(int(k)+1)][1]) if int(k) in (6148,6137) else raw(k)
    if k in ('6174','6195'):
        for i,s in enumerate(lines,1):
            if k=='6174' or any(a in s.lower() for a in ('bytes','sample_only','headroom','cores','stage','end_ns','task','deadline','cpu','growth','gib','98547527680')):print('request',k,i,s)
h=98547527680
for n in (1,2):
    remaining=h-((8+n*32)<<30)
    ck('growth headroom bytes '+str(n),remaining,55597854720 if n==1 else 21238116352)
print('RESULT: PASS')
