"""Final local static identities, exact source scope and compile; no imports of N."""
from pathlib import Path
import ast,base64,difflib,hashlib,json
C=Path(__file__).resolve().parent;B=C.parent;O=B/'amendment04_revision09_cl564_n_package';R=C/'records';P=C/'n_payload'
sha=lambda p:hashlib.sha256(Path(p).read_bytes()).hexdigest()
def save(p,v):
    with p.open('x',encoding='utf-8') as f:json.dump(v,f,indent=2)
def check(name,observed,expected):
    row=dict(name=name,observed=observed,expected=expected);print(json.dumps(row),flush=True);assert observed==expected,name;checks.append(row)
checks=[];before={str(p):sha(p) for p in C.rglob('*.py')};save(R/'audit.before.json',before)
check('CL568 ruling',sha(B.parent/'cl568_cl286_n_package_r1_required/RULING_CL286_N_PACKAGE_R1_REQUIRED.md'),'b55945a662bbfeb360fdab9444dc90d3da77a8cb0eb8a3ea940a4cdc4c831fe9')
check('CL564 report',sha(B/'REPORT_CL286_CL564_N_PACKAGE_FOR_REVIEW.md'),'e94fbe933f876fa6973c1b1f544b7038eb32fd10157f41bf6bda017c0bdca3fc')
check('CL564 manifest',sha(B/'SHA256SUMS_CL286_CL564_N_PACKAGE.txt'),'2ccd1327aecf26e47fc82a5533af485dc8299e80c7188078a27807cb93dc432a')
old_inventory=json.loads((R/'build.before.json').read_bytes())
for p,h in old_inventory.items():check('old file unchanged: '+p,sha(p),h)
reference=B/'amendment04_revision09_candidate_r1';candidate=[]
for line in (B/'SHA256SUMS_CL286_REVISION_09_CL540_STAGE1.txt').read_text().splitlines():
    h,n=line.split('  ',1);p=Path(n)
    if p.is_relative_to(reference):check('candidate original: '+str(p),sha(p),h);candidate.append(dict(path=str(p),sha256=h))
check('candidate identity count',len(candidate),18)
copies=[]
for p in sorted((P/'candidate').rglob('*')):
    if p.is_file():
        q=reference/'amendment04'/p.relative_to(P/'candidate');check('candidate payload: '+str(p),sha(p),sha(q));copies.append(str(p))
check('candidate payload copy count',len(copies),16)
review=json.loads((C/'REVIEW_IDENTITIES.json').read_bytes())
for n,h in review.items():check('review identity: '+n,sha(C/n),h)
manifest=json.loads((P/'PAYLOAD_MANIFEST.json').read_bytes())
check('payload members',sorted(manifest),sorted(p.relative_to(P).as_posix() for p in P.rglob('*') if p.is_file() and p.name!='PAYLOAD_MANIFEST.json'))
for n,h in manifest.items():check('payload hash: '+n,sha(P/n),h)
assignments={node.targets[0].id:node.value for node in ast.parse((C/'p14_upload_n.py').read_bytes()).body if isinstance(node,ast.Assign) and isinstance(node.targets[0],ast.Name)}
members=ast.literal_eval(assignments['MEMBERS'])
check('uploader members',sorted(members),sorted(p.relative_to(P).as_posix() for p in P.rglob('*') if p.is_file()))
for n,v in members.items():check('uploader bytes: '+n,hashlib.sha256(base64.b64decode(v)).hexdigest(),sha(P/n))
scope=[]
for p in sorted((C/'n_sources').glob('*.py')):
    q=O/'n_sources'/p.name;old=sha(q) if q.exists() else None;equal=q.exists() and p.read_bytes()==q.read_bytes()
    if p.name not in ('p14_compare.py','p14_prepare_control.py','p14_detached_worker.py'):check('unchanged n_source: '+p.name,equal,True)
    check('source/payload: '+p.name,sha(P/p.name),sha(p))
    diff=R/'diffs'/(p.name+'.diff')
    expected=''.join(difflib.unified_diff(q.read_text().splitlines(True) if q.exists() else [],p.read_text().splitlines(True),fromfile=str(q) if q.exists() else '/dev/null',tofile=str(p)))
    if diff.exists():check('exact diff: '+p.name,diff.read_text(),expected)
    else:
        with diff.open('x',encoding='utf-8',newline='\n') as f:f.write(expected)
    scope.append(dict(name=p.name,old_sha256=old,new_sha256=sha(p),equal=bool(equal),diff=str(diff)))
added=[]
for n in ('approve_n_r1.py','p14_retry.py','p14_prepare_client.py'):
    p=C/n;diff=R/'diffs'/(n+'.diff')
    with diff.open('x',encoding='utf-8',newline='\n') as f:f.write(''.join(difflib.unified_diff([],p.read_text().splitlines(True),fromfile='/dev/null',tofile=str(p))))
    added.append(dict(name=n,sha256=sha(p),diff=str(diff)))
for n in ('PLAN.json','n_payload/PAYLOAD_MANIFEST.json','p14_lock_holder.py'):
    p=C/n;q=O/n;diff=R/'diffs'/(n.replace('/','__')+'.diff')
    with diff.open('x',encoding='utf-8',newline='\n') as f:f.write(''.join(difflib.unified_diff(q.read_text().splitlines(True),p.read_text().splitlines(True),fromfile=str(q),tofile=str(p))))
    added.append(dict(name=n,old_sha256=sha(q),sha256=sha(p),diff=str(diff)))
driver=(C/'p14_native_driver.py').read_text();comparison=(C/'n_sources/p14_compare.py').read_text()
check('publication unique continuation session',"assert load(sessions[0]/'publication.json')['appended'] is True" in driver,True)
check('task report marker assertion unchanged',"assert (task/'REPORT_CL286.md').read_bytes().count(b'<!-- CL286 amendment04 report ')==1" in driver,True)
check('evidence before byte assertion',comparison.index('all_slices_passed=True,evidence=evidence')<comparison.index("assert all(r['observed']==r['expected']"),True)
cfg=json.loads((P/'production_config.json').read_bytes());plan=json.loads((P/'PLAN.json').read_bytes())
check('retry interval',cfg['transport']['reconnect_seconds'],60)
check('poll interval',cfg['transport']['poll_seconds'],30)
check('training binding',plan['training_watch'],cfg['training_watch'])
check('local N root unused',Path(plan['local_roots']['N']).exists(),False)
check('no approval generated',[str(p) for p in C.rglob('APPROVAL*.json')],[])
check('no N driver records',(C/'n_future_records').exists(),False)
for group in ('retry_tests','server_probe'):check(group+' passed',json.loads((R/group/'RESULT.json').read_bytes())['passed'],True)
compiled=[]
for p in sorted(C.rglob('*.py')):compile(p.read_bytes(),str(p),'exec');compiled.append(dict(path=str(p),sha256=sha(p)))
save(R/'STATIC_COMPILE.json',dict(imported_or_executed=False,files=compiled))
after={str(p):sha(p) for p in C.rglob('*.py')};check('scripts unchanged',after,before)
save(R/'audit.after.json',dict(scripts=after,unchanged=True))
save(R/'FINAL_AUDIT.json',dict(passed=True,checks=checks,candidate=candidate,candidate_copies=copies,source_scope=scope,additional_changes=added,compiled_count=len(compiled),remote_N_root_not_probed=True))
print('AUDIT_OK '+str(len(compiled)),flush=True)
