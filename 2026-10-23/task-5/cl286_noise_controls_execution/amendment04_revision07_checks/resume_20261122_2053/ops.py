from pathlib import Path
import hashlib,json,subprocess,time
C=Path(__file__).resolve().parent;P=C.parent;T=P.parent;R=C/'records'
I=json.loads((P/'REHEARSAL_IDENTITY.json').read_bytes())
root=Path(I['task_root']);cfg=json.loads((root/'amendment04/config.json').read_bytes())
SSH=r'C:\Windows\System32\OpenSSH\ssh.exe';SCP=r'C:\Windows\System32\OpenSSH\scp.exe'
COMMON=['-o','BatchMode=yes','-o','StrictHostKeyChecking=yes','-o','ConnectTimeout=20']
REMOTE=I['remote_work']+'/engineering_rev07/'+C.name
def sha(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def save(path,value):
    with Path(path).open('x',encoding='utf-8') as f:json.dump(value,f,ensure_ascii=True,indent=2)
def command(label,argv,timeout=60):
    save(R/(label+'.argv.json'),argv)
    with (R/(label+'.stdout.txt')).open('xb') as out,(R/(label+'.stderr.txt')).open('xb') as err:
        rc=subprocess.run(argv,stdout=out,stderr=err,timeout=timeout).returncode
    save(R/(label+'.exit.json'),dict(at=time.time(),rc=rc))
    if rc:raise RuntimeError(label+' rc='+str(rc))
    return (R/(label+'.stdout.txt')).read_text(encoding='utf-8-sig')
def ssh(label,cmd,timeout=60):
    return command(label,[SSH,'-n','-T']+COMMON+[cfg['desktop']['target'],'ionice -c2 -n7 nice -n19 '+cmd],timeout)
def stage(label,source,name=None):
    source=Path(source);name=name or source.name
    return command(label,[SCP]+COMMON+[str(source),cfg['desktop']['target']+':'+REMOTE+'/'+name])
def remote_python(label,name,args='',timeout=60):
    return ssh(label,cfg['launch']['python']+' -B '+REMOTE+'/'+name+(' '+args if args else ''),timeout)
