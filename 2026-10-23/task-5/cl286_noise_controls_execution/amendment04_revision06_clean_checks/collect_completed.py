"""Read-only final evidence collector. Run only after the selected rehearsals finish."""
import hashlib,json,sys
from pathlib import Path
ROOT=Path('/home/thsxw/cl131/cl286_rehearsal241_03')
sys.path.insert(0,str(ROOT/'amendment04'))
import cl286_truth as truth

def body(path):
    path=Path(path)
    if not path.resolve().is_relative_to(ROOT):raise ValueError('evidence path outside rehearsal root')
    return path.read_bytes()

def load(path):return json.loads(body(path))
def sha(path):return hashlib.sha256(body(path)).hexdigest()

def collect(run_id):
    directory=ROOT/'preflight_runs'/run_id
    launch=load(directory/'launch.json')
    if launch['mode']!='preflight' or launch['run_id']!=run_id:raise ValueError('not selected preflight')
    report=load(directory/'PREFLIGHT.json')
    terminal=load(directory/'terminal.json')
    if not report['passed'] or terminal['status']!='completed' or terminal['rc']!=0:
        raise ValueError('selected preflight did not complete successfully')
    if any(report.get(key)!=0 for key in ('truth_sentinel_calls','development_h5_opens','development_gets')):
        raise ValueError('truth-free completion counters are not all zero')
    steps={}
    for key in 'abcdefghij':
        p=directory/(key+'.json')
        value=load(p)
        if value['status']!='通过':raise ValueError('step did not pass: '+key)
        steps[key]=dict(status=value['status'],seconds=value.get('seconds'),sha256=sha(p),identity=value.get('identity'))
    receipts=sorted((directory/'journal').glob('*.receipt.json'))
    acks=sorted((directory/'journal').glob('*.ack.json'))
    if [p.name for p in receipts]!=['001_PREFLIGHT.receipt.json'] or [p.name for p in acks]!=['001_PREFLIGHT.ack.json']:
        raise ValueError('expected exactly one durable preflight receipt and acknowledgement')
    envelope,ack=load(receipts[0]),load(acks[0])
    truth.validate_ack(envelope,ack)
    if envelope['run_id']!=run_id or envelope['payload']['id']!=run_id:raise ValueError('journal run identity mismatch')
    h=load(directory/'h.json')['evidence']
    rehearsal=Path(h['rehearsal_directory'])
    if not rehearsal.resolve().is_relative_to(directory/'h_attempts') or rehearsal.resolve()!=rehearsal:
        raise ValueError('final h directory is outside its selected run')
    roles={}
    for role in ('A1','B1','C1'):
        actual=load(rehearsal/(role+'.actual.json'))
        if any(actual.get(key)!=0 for key in ('development_h5_opens','development_gets')):
            raise ValueError('synthetic role reports development access')
        if role=='A1' and actual.get('product_disposition')!='A: synthetic scalar continuation payload and reference in the current preflight attempt':
            raise ValueError('synthetic A receipt destination does not match final candidate')
        reference=load(rehearsal/(role+'.result.json'))
        payload=Path(reference['path'])
        if payload.resolve()!=payload or not payload.is_relative_to(rehearsal):
            raise ValueError('synthetic continuation payload escaped its current attempt')
        payload_sha=sha(payload)
        if payload_sha!=reference['sha256'] or payload_sha!=actual['resume_result_sha256']:
            raise ValueError('saved payload/reference/receipt digest mismatch')
        resource=load(rehearsal/(role+'.resources.json'))
        roles[role]=dict(receipt_sha256=sha(rehearsal/(role+'.actual.json')),
                        status=actual['status'],opens=actual.get('opens'),closes=actual.get('closes'),
                        error=actual.get('error'),product_disposition=actual.get('product_disposition'),
                        gets=actual.get('gets'),unique_windows=actual.get('unique_windows'),
                        development_h5_opens=actual.get('development_h5_opens'),development_gets=actual.get('development_gets'),
                        payload_path=str(payload),payload_sha256=payload_sha,payload_bytes=payload.stat().st_size,
                        seconds=resource.get('seconds'),peak_rss_bytes=resource.get('peak_rss_bytes'),written_bytes=resource.get('written_bytes'))
    return dict(run_id=run_id,passed=report['passed'],started=report.get('started'),ended=report.get('ended'),
                terminal=terminal,steps=steps,report_sha256=sha(directory/'PREFLIGHT_REPORT_CL286.md'),
                report_json_sha256=sha(directory/'PREFLIGHT.json'),
                truth_sentinel_calls=report.get('truth_sentinel_calls'),development_h5_opens=report.get('development_h5_opens'),
                development_gets=report.get('development_gets'),
                launch_history=[load(p) for p in sorted((directory/'launches').glob('*.json'))],
                receipts=[dict(path=str(p),sha256=sha(p)) for p in receipts],
                acknowledgements=[dict(path=str(p),sha256=sha(p)) for p in acks],
                receipt_envelope=envelope,acknowledgement=ack,
                h_attempts=[str(p) for p in sorted((directory/'h_attempts').iterdir()) if p.is_dir()],
                completed_h_directory=str(rehearsal),synthetic_roles=roles,
                h_metrics={key:value for key,value in h.items() if key!='roles'},
                h_role_statuses={key:dict(status=value['status'],seconds=value['seconds'],
                    peak_rss_bytes=value['peak_rss_bytes'],written_bytes=value['written_bytes'],
                    allowed_synthetic_prewrite_stop=value.get('allowed_synthetic_prewrite_stop',False),
                    error=value.get('error',value.get('receipt',{}).get('error')))
                    for key,value in h['roles'].items()},
                live=dict(same_process=truth.same_process(launch),group_present=truth.group_present(launch),
                          starter_present=truth.starter_present(directory,launch)))

if 'RUN_IDS' not in globals() or not RUN_IDS:raise ValueError('supply explicit completed RUN_IDS')
print(json.dumps(dict(root=str(ROOT),runs=[collect(run_id) for run_id in RUN_IDS],
                     candidate_hashes={p.name:sha(p) for p in (ROOT/'amendment04').glob('*.py')},
                     rehearsal_config_sha256=sha(ROOT/'amendment04/config.json')),sort_keys=True))
