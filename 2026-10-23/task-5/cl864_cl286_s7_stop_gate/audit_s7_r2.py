"""Read-only audit of saved S7 evidence. No imports of executor entry points or SSH."""
from pathlib import Path
import ast,base64,hashlib,io,json,re,tarfile

T=Path(__file__).resolve().parent.parent
R=T/'cl286_noise_controls_execution/c849/s7_f4_01'
O=Path(__file__).resolve().parent
def sha(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def h(b):return hashlib.sha256(b).hexdigest()
def read(p):return json.loads(Path(p).read_bytes())
out={}
report=R/'REPORT_CL849_S7_LOCAL_PASS_REMOTE_GUARD_STOP.md'
out['report_sha256']=sha(report)
out['report_receipt_bound']=out['report_sha256'] in (R/('CLAIMS_'+report.stem+'.txt')).read_text(encoding='utf-8') and (R/('CLAIMS_'+report.stem+'.txt')).read_text(encoding='utf-8').rstrip().endswith('RESULT: PASS')
out['report_sha_claims']=[]
for line in report.read_text(encoding='utf-8').splitlines():
    cols=[v.strip() for v in line.split('|')]
    if len(cols)==4 and cols[1]=='sha':
        p=T/cols[2].removeprefix('T5\\')
        out['report_sha_claims'].append(dict(id=cols[0],path=str(p),expected=cols[3],actual=sha(p),match=sha(p)==cols[3]))
close=read(R/'records/CLOSEOUT.json');retry=read(R/'records/RETRY_CLOSEOUT.json')
for label,rows,base,field in [('candidate',retry['candidate_members'],T,'before'),('s6_preserved',close['s6_preserved'],T,'expected'),('execution_pins',retry['pins'],R,'before')]:
    out[label]=[dict(path=x['path'],expected=x[field],actual=sha(base/x['path']),match=sha(base/x['path'])==x[field]) for x in rows]
local=T/'cl286_noise_controls_execution/c849F4a'
out['local_preserved']=[dict(path=x['path'],match=sha(local/x['path'])==x['sha256'] and (local/x['path']).stat().st_size==x['bytes']) for x in retry['local_execution_files']]
rows=read(R/'records/DESKTOP_CONTROLS.json')['rows']
out['desktop_checks']=[dict(name=x['check'],match=x['observed']==x['expected']) for x in rows if 'check' in x]
out['desktop_paths']=[dict(path=x['path'],match=x['observed_length']<=x['maximum']) for x in rows if 'path' in x]
out['python_returns']={p.stem:p.read_text(encoding='utf-8').strip() for p in (R/'records').glob('*.exit.txt')}
manifest=read(R/'payload/PAYLOAD_MANIFEST.json')
out['manifest']=[dict(path=p,match=sha(R/'payload'/p)==s) for p,s in manifest.items()]
out['payload_file_set']=set(manifest)|{'PAYLOAD_MANIFEST.json'}=={p.relative_to(R/'payload').as_posix() for p in (R/'payload').rglob('*') if p.is_file()}
out['compiled_python']=0
for p in (R/'payload').rglob('*.py'):
    compile(p.read_bytes(),str(p),'exec');out['compiled_python']+=1
out['prepared']=[]
prepared=[json.loads(s[len('P14_PREPARED '):]) for s in (R/'ssh_records_retry_01/03_prepare_once.stdout.txt').read_text(encoding='utf-8').splitlines() if s.startswith('P14_PREPARED ')]
for x in prepared:
    raw=base64.b64decode(x['archive_base64'],validate=True)
    with tarfile.open(fileobj=io.BytesIO(raw),mode='r:') as tar:
        members=tar.getmembers()
        vals={m.name:h(tar.extractfile(m).read()) for m in members if m.isfile()}
    expected_version='revision11' if x['case']=='F4old' else 'revision12'
    out['prepared'].append(dict(case=x['case'],archive_match=h(raw)==x['archive_sha256'],member_count=len(vals),members_match=vals==x['members'] and len(vals)==len(members),candidate_match=vals['amendment04/cl286_truth.py']==manifest[expected_version+'/cl286_truth.py'] and vals['amendment04/cl286_runtime.py']==manifest[expected_version+'/cl286_runtime.py'],saved_summary_match={k:v for k,v in x.items() if k!='archive_base64'}==retry['prepared'][len(out['prepared'])]))
out['commands']=[]
for x in retry['commands']:
    stem=x['stem'];base=R/'ssh_records_retry_01'
    out['commands'].append(dict(stem=stem,rc=read(base/(stem+'.after.json'))['rc'],before_match=read(base/(stem+'.before.json'))==x['before'],after_match=read(base/(stem+'.after.json'))==x['after'],stdout_match=sha(base/(stem+'.stdout.txt'))==x['stdout_sha256'],stderr_match=sha(base/(stem+'.stderr.txt'))==x['stderr_sha256']))
out['native_calls']=read(local/'records/native_calls.json')
out['native_after']=read(local/'records/native.after.json')
out['primary_files']=[p.name for p in (local/'task/truth_run_01').iterdir()]
out['unused_local_roots']={x: not (T/('cl286_noise_controls_execution/c849'+x)).exists() for x in ['F4b','F4c','F4d','F4e','F4old','F4main']}
out['scope']=[];commands=[];retry_messages=[]
for who in ['hq','remote','matrix','tables']:
    record=read(R/('scope_audit/final_02/'+who+'.json'))
    allrows={}
    with Path(record['source']).open(encoding='utf-8') as f:
        for i,line in enumerate(f,1):
            if i>record['tail_line']:break
            e=json.loads(line);allrows[i]=e
            if who=='hq' and e.get('timestamp','')>=record['s7_utc'] and e.get('payload',{}).get('role')=='user':
                retry_messages.append(dict(line=i,payload=e['payload']))
    checks=[]
    for ident,x in record['tool_calls'].items():
        p=allrows[x['line']]['payload'];args=p.get('arguments',p.get('input',''))
        if not isinstance(args,str):args=json.dumps(args,ensure_ascii=False)
        row=dict(line=x['line'],input_match=args==x['args'] and p['call_id']==ident)
        if 'output_line' in x:
            output=allrows[x['output_line']]['payload'].get('output','')
            if not isinstance(output,str):output=json.dumps(output,ensure_ascii=False)
            row['output_match']=h(output.encode())==x['output_sha']
        checks.append(row)
        if x['commands']:commands.append(dict(who=who,line=x['line'],phase=x['phase'],commands=x['commands']))
    out['scope'].append(dict(who=who,source=record['source'],tail_line=record['tail_line'],calls=len(checks),checks=checks))
(O/'SAVED_COMMAND_PROJECTION.json').write_text(json.dumps(commands,ensure_ascii=False,indent=2),encoding='utf-8')
(O/'RETRY_USER_MESSAGES.json').write_text(json.dumps(retry_messages,ensure_ascii=False,indent=2),encoding='utf-8')
# Check generated probe functions against their owning sources without running the probe.
probe=ast.parse((R/'remote_readonly_probe.py').read_text(encoding='utf-8'))
owners={**{n:'cl286_preflight.py' for n in ['TrainingEpochPause','training_process_present','training_epoch_check']},'process_identity':'cl286_truth.py'}
out['probe_source_identity']={}
for name,file in owners.items():
    original=ast.parse((T/'cl286_noise_controls_execution/amendment04_revision12_candidate/amendment04'/file).read_text(encoding='utf-8'))
    node=lambda tree:next(n for n in tree.body if getattr(n,'name',None)==name)
    out['probe_source_identity'][name]=ast.dump(node(probe),include_attributes=False)==ast.dump(node(original),include_attributes=False)
out['contract_rows']=read(R/'records/main_contract_01/RESULT.json') if (R/'records/main_contract_01/RESULT.json').exists() else None
(O/'AUDIT_S7.json').write_text(json.dumps(out,ensure_ascii=False,indent=2),encoding='utf-8')
def matches(rows):return sum(bool(x.get('match')) for x in rows),len(rows)
print(json.dumps(dict(report=out['report_sha256'],receipt=out['report_receipt_bound'],candidate=matches(out['candidate']),preserved_s6=matches(out['s6_preserved']),pins=matches(out['execution_pins']),local_preserved=matches(out['local_preserved']),desktop=matches(out['desktop_checks']),paths=matches(out['desktop_paths']),payload=matches(out['manifest']),payload_file_set=out['payload_file_set'],compiled_python=out['compiled_python'],prepared=out['prepared'],commands=out['commands'],scope=[dict(who=x['who'],calls=x['calls'],all_match=all(all(v for k,v in r.items() if k.endswith('_match')) for r in x['checks'])) for x in out['scope']],probe_source_identity=out['probe_source_identity'],unused_local_roots=out['unused_local_roots']),indent=2))
