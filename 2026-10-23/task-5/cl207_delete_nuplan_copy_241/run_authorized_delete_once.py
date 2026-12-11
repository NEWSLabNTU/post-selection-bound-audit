"""CL207-specific one-shot SSH executor; accepts no arbitrary host or command."""
import datetime,hashlib,json,pathlib,subprocess,sys
P=pathlib.Path(__file__).resolve().parent
SCRIPT_SHA='f2313445bd316ee8157b89ad2a7c0b7dcae38dd906c643d563c829a12cc7fa90'
def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def now(): return datetime.datetime.now().astimezone().isoformat()
def main():
    assert sha(P/'PROMPT_CL207_delete_nuplan_copy_241.md')=='07ce20053582760efbab45c16aef737263384dd89fb600106204e66f544be2a3'
    assert sha(P/'PROMPT_CL207_SUPPLEMENT_01.md')=='938d89be6188520607aa3decd84cf7a877eaabd6da27134443b4b5d3503cef7c'
    assert sha(P/'REPORT_CL207_STOP_before_supp01.md')=='f776eafbbc32a8d054d567270b02c88125e8b76e6e386d1b1b3ac2762bb191db'
    bindings=json.loads((P/'local_bindings.json').read_text(encoding='utf-8'))
    for row in bindings['bindings']: assert sha(P.parent/row['path'])==row['expected']
    source=P/'delete_exact_once_241.sh'
    assert sha(source)==SCRIPT_SHA
    pre=json.loads((P/'supp01_preflight_v2_result.json').read_text(encoding='utf-8'))
    assert pre['status']=='PASS' and not pre['problems']
    log=P/'delete_execution'
    log.mkdir(exist_ok=False)  # A second invocation cannot repeat the deletion.
    (log/'request.sh').write_bytes(source.read_bytes())
    record=dict(started_at=now(),host='10.4.42.241',user='thsxw',script_sha256=SCRIPT_SHA,authorized_files=40,authorized_empty_directories=20)
    (log/'attempt.json').write_text(json.dumps(record,indent=2),encoding='utf-8')
    argv=['ssh','-o','BatchMode=yes','-o','StrictHostKeyChecking=yes','-o','ConnectTimeout=15','-o','ServerAliveInterval=15','-o','ServerAliveCountMax=4','thsxw@10.4.42.241','bash --noprofile --norc -s']
    try:
        proc=subprocess.run(argv,input=source.read_bytes(),capture_output=True,timeout=600)
        rc,out,err=proc.returncode,proc.stdout,proc.stderr
    except subprocess.TimeoutExpired as exc:
        rc,out,err=124,exc.stdout or b'',exc.stderr or b''
    (log/'stdout.txt').write_bytes(out);(log/'stderr.txt').write_bytes(err)
    record.update(ended_at=now(),returncode=rc,stdout_sha256=hashlib.sha256(out).hexdigest(),stderr_sha256=hashlib.sha256(err).hexdigest())
    (log/'receipt.json').write_text(json.dumps(record,indent=2),encoding='utf-8')
    events=[]
    for line in out.decode('utf-8','replace').splitlines():
        if line.startswith('DELETE_LOG '): events.append(json.loads(line[len('DELETE_LOG '):]))
        if line.startswith('DELETE_RESULT '):
            result=json.loads(line[len('DELETE_RESULT '):])
            (P/'deletion_result.json').write_text(json.dumps(result,indent=2),encoding='utf-8')
            print(json.dumps({k:result[k] for k in ['status','deleted_files','deleted_directories','deleted_file_bytes']},indent=2))
            print('BEFORE_DF',result['before']['df']['stdout'])
            print('AFTER_DF',result['after']['df']['stdout'])
    with (P/'deletion_log.jsonl').open('w',encoding='utf-8',newline='\n') as f:
        for event in events: f.write(json.dumps(event,ensure_ascii=True)+'\n')
    print('RECORDED_DELETE_EVENTS',len(events))
    print(json.dumps(record,indent=2))
    if err: print(err.decode('utf-8','replace')[-4000:])
    return rc
if __name__=='__main__': raise SystemExit(main())
