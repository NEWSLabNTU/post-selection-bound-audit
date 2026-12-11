"""Collect recorded measurements and lineage from the three completed native timing arms."""
from pathlib import Path
from statistics import mean,median
from target import r
import hashlib,json
root=r.parents[1]
def read(p): return json.loads(p.read_bytes())
def rows(p): return [json.loads(line) for line in p.read_bytes().splitlines()]
def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def one(arm,filename):
    p,=(r/arm/'observed').rglob(filename)
    return p
def source(p): return {'path':str(p.relative_to(root)),'sha256':sha(p)}
out={'arms':{},'replicas':[],'launches':{},'comparisons':{},'load':{}}
for arm in ('native_a','native_b','timing_non_strict'):
    timings=rows(one(arm,'timing_rank0.jsonl'))
    batch=[1000*x['batch_s'] for x in timings]
    combined=[1000*(x['batch_s']+x['before_batch_s']) for x in timings]
    exposures=rows(one(arm,'exposure_rank0.jsonl'))
    starts=rows(one(arm,'RUN_LINEAGE.jsonl'))
    peak,=[x for x in rows(one(arm,'run_events.jsonl')) if x['kind']=='gpu_memory_peak']
    out['arms'][arm]=dict(microbatches=len(batch),samples_per_epoch=[sum(row['samples'] for row in timings if row['epoch']==e) for e in (1,2)],mean_ms=mean(batch),median_ms=median(batch),mean_including_before_ms=mean(combined),ordered_0_to_511_each_epoch=all([i for row in exposures if row['epoch']==e for i in row['indices']]==list(range(512)) for e in (1,2)),manifest_sha256=starts[0]['manifest_sha256'],exposures=source(one(arm,'exposure_rank0.jsonl')),timing=source(one(arm,'timing_rank0.jsonl')),events=source(one(arm,'run_events.jsonl')),peak=peak,loss=source(one(arm,'step_log_rank0.jsonl')))
for p in sorted((root/'checkpoint_archive'/'nuplan_142_short_20261202_a').glob('*/*.tensor_digests.json')):
    row=read(p)
    receipt=root/'records'/('pc_archive_one_'+row['request_sha256'])/'archive_acknowledgement.json'
    a=read(receipt)
    out['replicas'].append(dict(archive=a['archive_checkpoint'],bytes=Path(a['archive_checkpoint']).stat().st_size,file_sha256=a['checkpoint_sha256'],component_sha256=a['components_sha256'],per_tensor_equal=a['per_tensor_equal'],receipt=source(receipt),sidecar=source(p)))
for d in sorted((r/'ssh_log').glob('????_10.2.15.142')):
    req=(d/'request.txt')
    if req.stat().st_size>30000: continue
    command=req.read_text(encoding='utf8')
    meta=read(d/'meta.json')
    if 'timeout -k 20s 1200s env' in command:
        arm=command.splitlines()[1].split('/')[-1]
        out['launches'][arm]=dict(meta=meta,script=source(req),config=source(r/arm/'s2_bound.json'))
    for arm in ('native_a','timing_non_strict'):
        if 'ps -u thsxw' in command and '/'+arm+' ' in command: out['load'].setdefault(arm,[]).append(str((d/'stdout.txt').relative_to(r)))
    if 'from mtr_runtime import component_digests' in command and (d/'stdout.txt').is_file():
        evidence=[json.loads(row) for row in (d/'stdout.txt').read_text().splitlines() if row.startswith('{')]
        if evidence: out['comparisons'][evidence[0]['mode']]=dict(results=evidence,raw=source(d/'stdout.txt'))
with (r/'short_results.json').open('x',encoding='utf8') as f: json.dump(out,f,sort_keys=True,indent=2)
print(json.dumps({k:{v:x[v] for v in ('mean_ms','median_ms','mean_including_before_ms','peak','microbatches','ordered_0_to_511_each_epoch')} for k,x in out['arms'].items()},indent=2))
print('REPLICAS',len(out['replicas']),sum(x['bytes'] for x in out['replicas']))
print('COMPARISONS',json.dumps(out['comparisons']))
