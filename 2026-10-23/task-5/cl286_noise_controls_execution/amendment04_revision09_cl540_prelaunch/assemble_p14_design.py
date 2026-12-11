"""Write a design only; derive estimates and line anchors from saved evidence/source."""
from pathlib import Path
import datetime,hashlib,json
C=Path(__file__).resolve().parent;R=C/'records';B=C.parent;CODE=B/'amendment04_revision09_candidate_r1/amendment04'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
e=json.loads((R/'P14_DESIGN_EVIDENCE.json').read_bytes());anchors=[]
for file,needles in {
 'cl286_runtime.py':["if hasattr(self.underlying, 'synthetic_identity'):","fd = self.underlying.f.id.get_vfd_handle()"],
 'cl286_truth.py':["if create_roles is Roles:","def detached_argv(","run_truth_stage(auth, session.directory, journal, continuing="],
 'cl286_controller.py':["argv = [self.py, '-B', self.package + '/cl286_truth.py']"],
 'cl286_preflight.py':["def synthetic_pair(","def rehearsal_roles(","seed = AN.SEEDS[0]"]
}.items():
    p=CODE/file;lines=p.read_text(encoding='utf-8').splitlines()
    for needle in needles:anchors.append(dict(file=str(p),sha256=sha(p),needle=needle,lines=[i for i,line in enumerate(lines,1) if needle in line]))
stamp=datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=8))).isoformat()
with (R/'P14_SOURCE_ANCHORS.json').open('x',encoding='utf-8') as f:json.dump(dict(at=stamp,anchors=anchors),f,indent=2)
table='| Observed role | Seconds | Peak RSS bytes | Written bytes |\n|---|---|---|---|\n'
for name,row in e['observations'].items():table+='| '+name+' | '+str(row['seconds'])+' | '+str(row['peak_rss_bytes'])+' | '+str(row['written_bytes'])+' |\n'
table+='\nDerived estimates (not measurements):\n\n```json\n'+json.dumps(e['estimates'],indent=2)+'\n```\n'
target=B/'DESIGN_CL286_REVISION_09_FULL_SEQUENCE_CL540.md'
body=(C/'P14_DESIGN_BODY.txt').read_text(encoding='utf-8').replace('{STAMP}',stamp).replace('{ESTIMATES}',table)
with target.open('x',encoding='utf-8',newline='\n') as f:f.write(body)
with (R/'P14_DESIGN_BUILD.json').open('x',encoding='utf-8') as f:json.dump(dict(at=stamp,script_sha256=sha(Path(__file__)),template_sha256=sha(C/'P14_DESIGN_BODY.txt'),evidence_sha256=sha(R/'P14_DESIGN_EVIDENCE.json'),output=str(target),output_sha256=sha(target),design_only=True,launched=False),f,indent=2)
print(json.dumps(dict(path=str(target),sha256=sha(target),design_only=True)))
