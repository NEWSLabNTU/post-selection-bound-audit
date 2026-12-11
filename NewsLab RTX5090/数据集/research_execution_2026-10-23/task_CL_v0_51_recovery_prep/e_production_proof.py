"""CL v0.51 step E: collect every production read-only summary taken in this task into one proof file."""
import json,glob,datetime
from pathlib import Path
HERE=Path(__file__).resolve().parent
tz=datetime.timezone(datetime.timedelta(hours=8));rows=[]
for f in sorted(HERE.glob('*/**/RESULT.json')):
    rel=f.relative_to(HERE).as_posix()
    if rel.startswith('evidence/'):continue
    try:d=json.loads(f.read_text(encoding='utf-8'))
    except Exception:continue
    if 'prod_before' not in d:continue
    for k in ('prod_before','prod_after'):
        p=d[k];rows.append({'script_result':rel,'when':k,'server_time':datetime.datetime.fromtimestamp(p['server_ns']/1e9,tz).isoformat(),
          'business_sha256':p['business_sha256'],'counts':p['counts'],'unsettled':p['unsettled'],'scheduler_893054_start_ticks':p['scheduler_893054_ticks'],
          'openers':{a:b['pids'] for a,b in p['openers'].items()}})
for n in ('before','after'):
    f=HERE/'C_index_only/readback_20261025_130707/files/reports'/('production_%s.json'%n);p=json.loads(f.read_text())
    rows.append({'script_result':f.relative_to(HERE).as_posix(),'when':'cl51 harness '+n,'server_time':p['server_date'],'business_sha256':p['sha256'],'counts':p['counts'],
       'unsettled':p['unsettled'],'scheduler_893054_start_ticks':p['scheduler']['start_ticks'],'openers':{a:b['stdout'].split() for a,b in p['openers'].items()}})
shas={r['business_sha256'] for r in rows}
out={'schema':'cl51-production-unchanged-proof-v1','summaries':len(rows),'distinct_business_sha256':sorted(shas),
 'all_equal_v0_46_value':shas=={'53ea93eac51f2bce94bf5f18703c3793e30809489f00034707a09cbc29ecb771'},
 'all_openers_only_893054':all(v==['893054'] for r in rows for v in r['openers'].values()),
 'scheduler_start_ticks_constant':{r['scheduler_893054_start_ticks'] for r in rows}=={629264735},
 'gaps':['B collector POSTAMBLE summary was refused by its own read-only audit hook (fuser opens /dev/null O_RDWR); separate closing summary taken instead',
   'first C deploy attempt failed before writing any file; its PREAMBLE summary produced no RESULT line'],
 'rows':rows}
(HERE/'evidence/PRODUCTION_UNCHANGED_PROOF.json').write_text(json.dumps(out,indent=2,ensure_ascii=False),encoding='utf-8')
print(len(rows),out['all_equal_v0_46_value'],out['all_openers_only_893054'],out['scheduler_start_ticks_constant'])
