from pathlib import Path
from datetime import datetime,timezone
import json,shlex,subprocess,sys
C=Path(__file__).resolve().parent;T=C.parent
identity=json.loads((C/'REHEARSAL_IDENTITY.json').read_bytes())
label=sys.argv[1]
mode=sys.argv[2] if len(sys.argv)>2 else 'PREFLIGHT'
text=(T/'RELEASE_PROCEDURE_AMENDMENT_04.md').read_text(encoding='utf-8')
words=shlex.split(text.split('# CL286_MODE_'+mode+'\n',1)[1].splitlines()[0]);assert words.pop(0)=='&'
replacements={str(T/'amendment04/cl286_controller.py'):identity['controller'],
              'FREEZE_SHA_FROM_DISPATCH':identity['freeze_sha256'],
              'BINDINGS_V3_SHA_FROM_DISPATCH':identity['bindings_sha256'],
              '/home/thsxw/cl131/cl286_noise_controls_execution/BINDINGS_CL286_TRUTH_v3.json':identity['remote_work']+'/BINDINGS_CL286_TRUTH_v3.json'}
if mode in ('ATTACH','CONTINUE'):
    replacements['RUN_ID_FROM_DISPATCH']=sys.argv[3]
argv=[replacements.get(word,word) for word in words]
job=C/'controller_jobs'/label;job.mkdir(parents=True,exist_ok=False)
with (job/'stdout.txt').open('wb') as out,(job/'stderr.txt').open('wb') as err:
    process=subprocess.Popen(argv,stdin=subprocess.DEVNULL,stdout=out,stderr=err,creationflags=subprocess.CREATE_NO_WINDOW)
record=dict(label=label,pid=process.pid,argv=argv,started_utc=datetime.now(timezone.utc).isoformat(),mode=mode,
            local_task_root=identity['task_root'],priority='real OpenSSH remote commands inherit nice19/idle via transparent adapter')
(job/'process.json').write_text(json.dumps(record,indent=2)+'\n',encoding='utf-8')
print(json.dumps(record),flush=True)

rc=process.wait()
(job/'exit.json').write_text(json.dumps(dict(rc=rc,ended_utc=datetime.now(timezone.utc).isoformat()))+'\n',encoding='utf-8')
print(json.dumps(dict(label=label,rc=rc)),flush=True)
