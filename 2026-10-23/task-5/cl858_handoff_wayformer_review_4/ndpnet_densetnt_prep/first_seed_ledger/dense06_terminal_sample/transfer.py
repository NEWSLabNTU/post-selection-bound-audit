import subprocess,sys,json,hashlib,io,tarfile
from pathlib import Path
root=Path(__file__).resolve().parent
sys.path.insert(0,str(root.parents[3]/'cl820_labdrive_loader/exec'))
from transport import ssh
base='/home/thsxw/ndpnet_densetnt_dense_linux_20261202/serial_20261006_20261007'
files={'last.pt':base+'/formal_20261006/last.pt','formal_20261006.complete.json':base+'/formal_20261006.complete.json'}
records=[]
for name,path in files.items():
 digest=subprocess.check_output(ssh('118',['sha256sum',path]),text=True).split()[0]
 data=subprocess.check_output(ssh('118',['cat',path])); assert hashlib.sha256(data).hexdigest()==digest
 dest=root/name
 if dest.exists():assert dest.read_bytes()==data
 else:dest.write_bytes(data)
 records.append(dict(name=name,source=path,bytes=len(data),sha256=digest))
r=json.loads((root/'formal_20261006.complete.json').read_bytes())
assert r['exit_code']==0 and r['epoch']==30 and r['adam_max_step']==727320
assert r['run']==dict(seed=20261006,order_sha256='0ac5dd553f093291dc618f186bba06f6e3b7b1b9e0f6a9992a285342bead653d',members=387903,batch_size=16,updates_per_epoch=24244)
assert records[0]['sha256']==r['checkpoint_sha256']=='3483cbf8639bfbacfd0acde5fe226f5d241a386bb371cdb0ea5c3004bc0a97ce' and records[0]['bytes']==5907303
(root/'source_transfer.json').write_text(json.dumps(records,indent=2))
cmd=['ssh','-F','none','-o','BatchMode=yes','-o','StrictHostKeyChecking=yes','-o','UpdateHostKeys=no','-i',str(Path.home()/'.ssh/id_ed25519'),'thsxw@10.4.42.133']
for rec in records:
 dest='/mnt/p5plus/thsxw/ndpnet_densetnt_evalprep_20261203/checkpoints/densetnt/20261006/'+rec['name']
 code="import pathlib,sys,hashlib; p=pathlib.Path("+repr(dest)+"); d=sys.stdin.buffer.read(); assert hashlib.sha256(d).hexdigest()=="+repr(rec['sha256'])+"; p.parent.mkdir(parents=True,exist_ok=True); assert not p.exists() or p.read_bytes()==d; p.write_bytes(d) if not p.exists() else None; print(p.stat().st_size,hashlib.sha256(p.read_bytes()).hexdigest(),str(p))"
 import shlex
 result=subprocess.check_output(cmd+[shlex.join(['python3','-B','-c',code])],input=(root/rec['name']).read_bytes())
 print(result.decode(),end='')
print('TRANSFER_PASS',json.dumps(records))

