from pathlib import Path
import hashlib,json,re
D=Path(__file__).resolve().parent;T=D.parents[2]
S=T/'cl862_cl286_s5_gate/SUPPLEMENT_CL849_S6_SYNTHETIC_F4_r3.md'
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
rows=[]
for cid,kind,path,want in re.findall(r'^(C\d+) \| (sha|exec) \| ([^\n|]+) \| ([0-9a-f]{64})$',S.read_text(encoding='utf-8'),re.M):
 p=T/path.strip().replace('T5\\','').replace('\\','/')
 got=sha(p) if p.is_file() else None
 rows.append(dict(id=cid,path=str(p),expected=want,observed=got,match=got==want))
receipt=S.with_name('CLAIMS_'+S.stem+'.txt').read_text(encoding='utf-8')
dispatch_ok=sha(S)=='a72395239ae99e005828791d0f9f717094c6ba92473735be183a70862d1e8111' and receipt.rstrip().endswith('RESULT: PASS') and sha(S) in receipt
old=D.parent/'s5_regression_01'
members=[]
for r in json.loads((old/'CANDIDATE_MEMBERS.json').read_bytes()):
 for name,key in [('amendment04_revision12_candidate','sha256'),('amendment04_revision11_candidate','old_sha256')]:
  if r[key] is None:continue
  p=T/'cl286_noise_controls_execution'/name/r['path'];got=sha(p)
  members.append(dict(path=str(p),expected=r[key],observed=got,match=got==r[key]))
roots={n:(T/'cl286_noise_controls_execution'/n).exists() for n in ['c849F4a','c849F4b','c849F4c','c849F4d','c849F4e','c849F4old','c849F4main']}
out=dict(dispatch_ok=dispatch_ok,bindings=rows,candidate_members=members,occupied_case_roots=roots,passed=dispatch_ok and all(r['match'] for r in rows+members) and not any(roots.values()))
(D/'records').mkdir()
(D/'records/STEP0.json').write_text(json.dumps(out,indent=2),encoding='utf-8')
print(json.dumps(out,indent=2));raise SystemExit(not out['passed'])
