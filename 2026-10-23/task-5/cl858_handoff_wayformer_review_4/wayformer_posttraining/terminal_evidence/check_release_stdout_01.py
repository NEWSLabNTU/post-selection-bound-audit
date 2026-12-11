from pathlib import Path
from hashlib import sha256
import re,json
H=Path(__file__).resolve().parent; R=H.parents[2]; T=R/'cl471_wayformer_training'
def digest(p): return sha256(p.read_bytes()).hexdigest()
release=R/'cl591_cl471_release_go/RELEASE_CL471_GO_2026-11-23.md'
release_text=release.read_text(encoding='utf-8')
package=T/'FINAL_PACKAGE_CL471_20261123T143521.md'
manifest=T/'SHA256SUMS_CL471_FINAL_PACKAGE_20261123T143521.txt'
assert digest(package) in release_text and digest(manifest) in release_text
package_text=package.read_text(encoding='utf-8')
script=T/'remote/release_hold_r5.sh'; script_sha=digest(script)
assert script_sha in package_text
pins=dict((name,h) for h,name in re.findall(r'^([a-f0-9]{64})  /home/thsxw/wf_train/entry/(\S+)$',script.read_text(),re.M))
assert len(pins)==13
rows=[]
for line in (H/'STDOUT_TERMINAL_01_RAW.txt').read_text(encoding='utf-8-sig').splitlines():
 if not line.startswith('STDOUT_TERMINAL '):continue
 raw=json.loads(line.split(' ',1)[1]); terminal=raw['last_json']; seed=int(re.search(r'formal-s(\d+)-v1',raw['path'])[1]); name=f'formal-s{seed}-v1'
 assert terminal['status']=='finished' and terminal['exit_code']==0 and terminal['completed_epochs']==150
 config=json.loads((H/'originals/configs'/f'{name}.json').read_bytes()); fields={k:v['value'] for k,v in config['fields'].items()}
 assert fields['entry_code_sha256']==pins
 candidates=list((H/'originals').glob('*/run_record.json'))
 run=next(json.loads(p.read_bytes()) for p in candidates if json.loads(p.read_bytes())['seed']==seed)
 bound=fields['bound_source_sha256']; actual=run['source_sha256']
 differences={k:dict(expected=v,observed=actual.get(k)) for k,v in bound.items() if actual.get(k)!=v}
 assert not differences,differences
 rows.append(dict(seed=seed,stdout_path=raw['path'],terminal=terminal,approved_entry_pins=len(pins),bound_source_count=len(bound),bound_source_differences=differences))
assert len(rows)==3
print(json.dumps(dict(status='PASS',release=dict(path=str(release),sha256=digest(release)),package=dict(path=str(package),sha256=digest(package)),manifest=dict(path=str(manifest),sha256=digest(manifest)),pinned_release_script=dict(path=str(script),sha256=script_sha),runs=rows),indent=2))
