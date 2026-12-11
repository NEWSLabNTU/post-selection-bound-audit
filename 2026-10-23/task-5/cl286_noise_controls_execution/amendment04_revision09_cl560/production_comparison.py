"""CL560 section 4: saved-source byte diffs and bounded coverage facts, no reruns."""
from pathlib import Path
import ast,datetime,difflib,hashlib,json,subprocess
C=Path(__file__).resolve().parent;B=C.parent;R=C/'records';OLD=B/'amendment04_revision08_candidate/amendment04';NEW=B/'amendment04_revision09_candidate_r1/amendment04'
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
def save(n,v):
    with (R/n).open('x',encoding='utf-8') as f:json.dump(v,f,ensure_ascii=False,indent=2)
before={str(p):sha(p) for p in (Path(__file__),C/'production_sources_query.py')};save('source_compare.before.json',dict(scripts=before));rc=1
ssh=[r'C:\Windows\System32\OpenSSH\ssh.exe','-T','-o','BatchMode=yes','-o','StrictHostKeyChecking=yes','-o','ConnectTimeout=30','thsxw@10.4.42.241'];py='/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python'
try:
    for label,cmd,data in [('source_nvidia','nvidia-smi',None),('source_raw','nice -n 19 ionice -c2 -n7 '+py+' -B -',(C/'production_sources_query.py').read_bytes())]:
        save(label+'.argv.json',dict(argv=ssh+[cmd],input_sha256=None if data is None else hashlib.sha256(data).hexdigest()))
        with (R/(label+'.stdout.txt')).open('xb') as out,(R/(label+'.stderr.txt')).open('xb') as err:done=subprocess.run(ssh+[cmd],input=data,stdout=out,stderr=err)
        save(label+'.exit.json',dict(rc=done.returncode));assert done.returncode==0,(label,done.returncode)
    remote=json.loads((R/'source_raw.stdout.txt').read_bytes());rows=[];files=sorted({name for case in remote.values() for name in case['files']})
    for name in files:
        old=OLD/name;new=NEW/name;a=old.read_bytes();b=new.read_bytes();cases={}
        for case,record in remote.items():
            if name not in record['files']:cases[case]=dict(executed=False,reason='not part of saved case entry/import path');continue
            item=record['files'][name];assert item['sha256']==hashlib.sha256(a).hexdigest(),(case,name,'saved server source differs from revision08')
            used=not (case=='P5' and name=='cl286_controller.py')
            cases[case]=dict(executed=used,evidence='actual control entry plus saved receipts/collection; static call/import path, not line trace',observed_file=item,coverage='module loading only; injected cross raises before wrapper.main' if case=='P5' and name.startswith('vendor/') else 'not called by this case' if not used else 'executed functions inferred from unchanged driver, receipts and successful checks')
        atext=a.decode('utf-8').splitlines(True);btext=b.decode('utf-8').splitlines(True)
        changes=[]
        for tag,i,j,k,l in difflib.SequenceMatcher(None,atext,btext).get_opcodes():
            if tag!='equal':changes.append(dict(kind=tag,old_start=i+1,old_end=j,new_start=k+1,new_end=l,old_lines=atext[i:j],new_lines=btext[k:l],new_revision09_lines_executed_in_revision08_tests=False))
        if changes:
            with (R/('source_'+name.replace('/','_')+'.diff')).open('x',encoding='utf-8') as f:f.write(''.join(difflib.unified_diff(atext,btext,fromfile=str(old),tofile=str(new))))
        rows.append(dict(name=name,revision08_path=str(old),revision08_sha256=sha(old),revision09_path=str(new),revision09_sha256=sha(new),byte_identical=a==b,cases=cases,changes=changes))
    old_records=B/'amendment04_revision09_cl558_retry/records'
    evidence={n:dict(path=str(old_records/n),sha256=sha(old_records/n)) for n in ['P2_R1_RESULT.json','P3_RESULT.json','p2_r1_collect_raw.stdout.txt','p3_collect_raw.stdout.txt','p5_raw.stdout.txt']}
    result=dict(at=datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=8))).isoformat(),files=rows,existing_run_evidence=evidence,query_scope='only current bytes of explicit task-owned package/vendor sources; old completed runs not repeated',coverage_limit='No line tracing was recorded during P2/P3/P5. New revision09-only lines cannot have executed in revision08. Executed old functions inferred from saved entry code and artifacts; current source hashes supplement saved authentication records, not retroactive per-line trace.',external_dependencies={case:r['external_import_paths'] for case,r in remote.items()},external_scope='Bound cl131/scorer/description/stat/forward dependencies and Python/third-party libraries are outside candidate file set; paths listed, not recursively inventoried or asserted byte-identical to nonexistent candidate copies.')
    save('PRODUCTION_COMPARISON.json',result);rc=0
finally:
    after={p:sha(Path(p)) for p in before};save('source_compare.after.json',dict(rc=rc,scripts=after,unchanged=before==after));assert before==after
print(json.dumps(dict(files=len(rows),same=sum(r['byte_identical'] for r in rows),different=[r['name'] for r in rows if not r['byte_identical']],old_runs_repeated=0)))
