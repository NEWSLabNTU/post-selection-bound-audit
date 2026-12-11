"""Resolve zero-eligible final-batch protection after native rejection audit.

No change to frozen queue/policy/scientific stopping rule, no failed-window replacement.
"""
import sys,time
from pathlib import Path
r=Path('/root/autodl-tmp/wf_risk_cd_gpu_v3');sys.path.insert(0,str(r))
from common import read,write,sha,register
from run import execute,summarize
register();q=read(r/'D_preparation/queue.json');assert len(q)==453 and read(r/'results/progress.json')['attempted_scenes']==450;rows=[]
for item in q[450:]:
 wf=read(r/'native/WF'/item['scene_id']/'complete.json');sf=read(r/'native/SF'/item['scene_id']/'complete.json');assert wf['status']=='technical_failure'
 if wf['error']=='AssertionError: Exact token missing or ambiguous':assert sf['error']=='ValueError: Exact token filtered by original SF builder'
 else:assert wf['error'].startswith('ValueError: WF native candidate N below K19:')
 rows.append(dict(queue_index=item['queue_index'],scene_id=item['scene_id'],WF_error=wf['error'],SF_status=sf['status'],native_manifest_sha256=sha(r/'native/WF'/item['scene_id']/'complete.json')))
write(r/'LAST_BATCH_TECHNICAL_REVIEW.json',dict(passed=True,rows=rows,reason='Zero-eligible guard inspected; final three windows are frozen native technical rejections, not environment/import failures',frozen_queue_or_stopping_rule_changed=False,no_replacements=True,no_methods_or_hyperparameters_changed=True,new_gain_labels_for_failed_windows=False))
execute('frontend.py',450,453,log=r/'logs/features_450.log');execute('screen.py',450,453,log=r/'logs/gpu_450.log');summarize(q,453);result=read(r/'results/progress.json');result.update(complete=True,stopping_reason='frozen_development_queue_exhausted',stopped_UTC=time.strftime('%Y-%m-%dT%H:%M:%SZ',time.gmtime()),unused_remaining_windows=0,new_risk_training_performed=False,confirmation_opened=False);write(r/'results/complete.json',result);print('D_COMPLETE_ALL453',flush=True)
