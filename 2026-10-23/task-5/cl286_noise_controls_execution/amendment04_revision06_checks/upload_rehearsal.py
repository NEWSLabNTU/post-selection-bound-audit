from pathlib import Path
import base64,json,shlex,subprocess,zlib
C=Path(__file__).resolve().parent;T=C.parent
cfg=json.loads((T/'amendment04/config.json').read_bytes())
identity=json.loads((C/'REHEARSAL_IDENTITY.json').read_bytes())
remote=identity['remote_work'];local=Path(identity['task_root'])
ssh=[cfg['desktop']['ssh'],'-n','-T','-o','BatchMode=yes','-o','StrictHostKeyChecking=yes','-o','ConnectTimeout=20',cfg['desktop']['target']]
def execute(label,script):
    command=shlex.join(['ionice','-c','3','nice','-n','19',cfg['launch']['python'],'-B','-c',script])
    r=subprocess.run(ssh+[command],capture_output=True,timeout=60)
    (C/(label+'.stdout.txt')).write_bytes(r.stdout);(C/(label+'.stderr.txt')).write_bytes(r.stderr)
    (C/(label+'.command.json')).write_text(json.dumps(dict(argv=ssh+[command],exit_code=r.returncode),indent=2)+'\n',encoding='utf-8')
    assert r.returncode==0,r.stderr.decode(errors='replace')
    return r.stdout
execute('241_create_directory',"from pathlib import Path;import json,os; p=Path("+repr(remote)+");p.mkdir(exist_ok=False);(p/'REHEARSAL_OWNER.json').write_text(json.dumps(dict(uid=os.getuid(),task='CL286 revision06 candidate rehearsal',delete_nothing=True)));[(p/n).mkdir() for n in ('audit','tmp','cache')];print(str(p))")
paths=[str(local/'amendment04'),str(local/'amendment04_authority')]+[str(local/n) for n in ('amendment04_deploy.tar','CODE_FREEZE_CL286_AMENDMENT_04.md','BINDINGS_CL286_TRUTH_v3.json')]
argv=[r'C:\Windows\System32\OpenSSH\scp.exe','-B','-r','-o','BatchMode=yes','-o','StrictHostKeyChecking=yes','-o','ConnectTimeout=20']+paths+[cfg['desktop']['target']+':'+remote+'/']
r=subprocess.run(argv,capture_output=True,timeout=120)
(C/'241_upload.stdout.txt').write_bytes(r.stdout);(C/'241_upload.stderr.txt').write_bytes(r.stderr)
(C/'241_upload.command.json').write_text(json.dumps(dict(argv=argv,exit_code=r.returncode),indent=2)+'\n',encoding='utf-8')
assert r.returncode==0,r.stderr.decode(errors='replace')
members=json.loads((C/'UPLOAD_MEMBERS.json').read_bytes())
payload=base64.b64encode(zlib.compress(json.dumps(members).encode())).decode()
script="from pathlib import Path;import json,hashlib,base64,zlib;p=Path("+repr(remote)+");expected=json.loads(zlib.decompress(base64.b64decode("+repr(payload)+")));actual={n:hashlib.sha256((p/n).read_bytes()).hexdigest() for n in expected};assert actual==expected;print(json.dumps(dict(all_uploaded_hashes_match=True,members=actual)))"
print(execute('241_uploaded_hashes',script).decode())
