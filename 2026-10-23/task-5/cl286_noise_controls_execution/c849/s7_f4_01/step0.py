from pathlib import Path
import hashlib,json,re
R=Path(__file__).resolve().parent;T5=R.parents[2]
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
S=T5/'cl863_cl286_s6_stop_gate/SUPPLEMENT_CL849_S7_FIXTURE_AND_F4_RESUME_r2.md'
receipt=S.with_name('CLAIMS_'+S.stem+'.txt').read_text(encoding='utf-8')
rows=[]
for ident,kind,path,want in re.findall(r'^(C\d+) \| (sha|exec) \| ([^\n|]+) \| ([0-9a-f]{64})$',S.read_text(encoding='utf-8'),re.M):
 p=T5/path.strip().replace('T5\\','').replace('\\','/');got=sha(p)
 rows.append(dict(id=ident,path=str(p),expected=want,observed=got,match=got==want))
for ident,path,number,want in re.findall(r'^(C\d+) \| line \| ([^\n|]+) \| (\d+) \| contains "([^"\n]+)"$',S.read_text(encoding='utf-8'),re.M):
 p=T5/path.strip().replace('T5\\','').replace('\\','/');got=p.read_text(encoding='utf-8').splitlines()[int(number)-1]
 rows.append(dict(id=ident,path=str(p),line=int(number),expected=want,observed=got,match=want in got))
members=[]
for row in json.loads((R.parent/'s6_f4_01/records/STEP0.json').read_bytes())['candidate_members']:
 got=sha(Path(row['path']));members.append(dict(path=row['path'],expected=row['expected'],observed=got,match=got==row['expected']))
roots={n:(T5/'cl286_noise_controls_execution'/('c849'+n)).exists() for n in ('F4a','F4b','F4c','F4d','F4e','F4old','F4main')}
ok=sha(S)=='5bd475a3c35c20d20ad22df480ff0eb3e00b95c6740ae6a8bdeb0f3bd1add79e' and receipt.rstrip().endswith('RESULT: PASS') and sha(S) in receipt
result=dict(dispatch_ok=ok,bindings=rows,candidate_members=members,occupied_case_roots=roots,passed=ok and all(r['match'] for r in rows+members) and not any(roots.values()))
with (R/'records/STEP0.json').open('x',encoding='utf-8') as f:json.dump(result,f,indent=2)
print(json.dumps(dict(passed=result['passed'],bindings=len(rows),candidate_members=len(members),occupied_case_roots=roots)))
raise SystemExit(not result['passed'])
