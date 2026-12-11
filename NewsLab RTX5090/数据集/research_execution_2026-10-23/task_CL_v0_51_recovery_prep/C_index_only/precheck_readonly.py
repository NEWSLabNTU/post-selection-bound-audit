"""CL v0.51 step C pre-check (read-only): would each first-recording revalidation request satisfy C's exact field rules?
Compares index scene rows (minus path) with recording manifest published, manifest field set, list/context bindings."""
import json,sys
from pathlib import Path
HERE=Path(__file__).resolve().parent;sys.path.insert(0,str(HERE.parent))
from common import run_remote
BODY=r'''
R=P/'runtime/task_D_train_s02_continuation_v0_27';out=[]
FIELDS={"schema","list_inputs","identity_key","identity_count","target_filtering","frames","anchor_frame_index","velocity",
        "scenario_description_update_summaries","logical_output_files","published","dispatch_context"}
for n in range(2,7):
    w=R/('train-s02-batch-%04d'%n);spec=json.loads((w/'c_dispatch_spec.json').read_text());item=spec['recordings'][0]
    root=Path(spec['output_root'])/'recordings'/'000000';man=json.loads((root/'production_manifest.json').read_text())
    idx=json.loads((Path(spec['output_root'])/'index/scene_manifest.json').read_text())
    rows=[{k:v for k,v in s.items() if k!='path'} for s in idx['scenes'] if s['recording_id']==item['recording_id']]
    sub=json.loads(Path(item['list']['path']).read_text());subrows=sub['rows'] if isinstance(sub,dict) else sub
    out.append({'batch':n,'index_rows_equal_published':rows==man['published'],'published_fields':sorted(man['published'][0]),
      'manifest_fields_exact':set(man)==FIELDS,'identity_count_ok':man['identity_count']==len(subrows),
      'logical_output_files_ok':man['logical_output_files']==len(subrows)+2,
      'list_inputs_ok':man['list_inputs']==[{'path':str(Path(item['list']['path']).resolve()),'sha256':item['list']['sha256'],'rows':len(subrows)}],
      'context_ok':all(man['dispatch_context'].get(k)==v for k,v in {'batch_id':w.name,'recording_id':item['recording_id'],
          'plan_sha256':spec['plan_sha256'],'dispatch_spec_sha256':sha(w/'c_dispatch_spec.json')}.items()),
      'fixed':{k:man.get(k) for k in ('schema','identity_key','target_filtering','frames','anchor_frame_index','velocity','scenario_description_update_summaries')},
      'spec_output_root':spec['output_root'],'dispatch_stderr_exists':(w/'dispatch.stderr').is_file() if n==6 else None,
      'c_runtime_batch_exists':(w/'c_runtime_batch.json').is_file()})
RESULT=out
'''
def main():
    d=run_remote(BODY,HERE/'precheck',timeout=300)
    for r in d['result']:print(json.dumps(r))
if __name__=='__main__':main()
