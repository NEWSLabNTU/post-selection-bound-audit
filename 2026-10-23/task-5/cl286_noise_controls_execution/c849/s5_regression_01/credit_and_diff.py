from pathlib import Path
import json, hashlib, difflib
D=Path(__file__).resolve().parent
B=D.parents[1]
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
R=D.parent/'regression'
before=json.loads((R/'before.json').read_bytes())['files']
selected=['run_journal.py','../../amendment04_revision12_candidate/amendment04/tests/test_child_exit_revision10.py','../../amendment04_revision12_candidate/amendment04/cl286_truth.py','../../amendment04_revision12_candidate/amendment04/cl286_runtime.py']
identities=[dict(path=str((R/k).resolve()),expected=before[k],observed=sha(R/k)) for k in selected]
receipts=[]
for label in ['child_exit_24','journal_two_generations']:
 p=R/'records'/f'{label}.result.json'
 obj=json.loads(p.read_bytes())
 receipts.append(dict(label=label,receipt_sha256=sha(p),rc=obj['rc'],expected=obj['expected_returncode'],stdout_sha256=sha(p.with_name(label+'.out')),stderr_sha256=sha(p.with_name(label+'.err'))))
v=json.loads((D.parent/'s4_local_01/VERIFICATION.json').read_bytes())
for row in v['identities']:
 identities.append(dict(path=row['path'],expected=row['expected'],observed=sha(Path(row['path']))))
result=dict(identities=identities,receipts=receipts,s4_comparisons=v['comparisons'],s4_mismatches=v['mismatches'],s4_returncode=v['returncode'],s4_real_link_successes=v['real_link_successes'],passed=all(r['expected']==r['observed'] for r in identities) and all(r['rc']==r['expected']==0 for r in receipts) and not v['mismatches'] and v['returncode']==0)
(D/'CREDIT_CHECK.json').write_text(json.dumps(result,indent=2),encoding='utf-8')
old=B/'amendment04_revision11_candidate'
new=B/'amendment04_revision12_candidate'
manifest=[]; diff=[]
for subtree in ['amendment04','amendment04_authority']:
 for p in sorted((new/subtree).rglob('*')):
  if not p.is_file():continue
  rel=p.relative_to(new);q=old/rel
  manifest.append(dict(path=rel.as_posix(),bytes=p.stat().st_size,sha256=sha(p),old_sha256=sha(q) if q.exists() else None))
  if not q.exists() or q.read_bytes()!=p.read_bytes():
   diff.extend(difflib.unified_diff(q.read_text(encoding='utf-8').splitlines(True) if q.exists() else [],p.read_text(encoding='utf-8').splitlines(True),fromfile='rev11/'+rel.as_posix(),tofile='rev12/'+rel.as_posix()))
(D/'CANDIDATE_COMPLETE.diff').write_text(''.join(diff),encoding='utf-8')
(D/'CANDIDATE_MEMBERS.json').write_text(json.dumps(manifest,indent=2),encoding='utf-8')
print(json.dumps(dict(credit_passed=result['passed'],identity_count=len(identities),candidate_members=len(manifest),changed_members=[r['path'] for r in manifest if r['sha256']!=r['old_sha256']])))
raise SystemExit(not result['passed'])
