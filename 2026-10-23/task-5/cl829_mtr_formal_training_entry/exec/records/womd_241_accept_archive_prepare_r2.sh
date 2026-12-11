set -euo pipefail
umask 077
cd -- /home/thsxw/mtr_formal_241/womd_accept_20261202_01
echo '3946287ee15aac1285b588451a976a7f04aa04d57096a8695dd4a0b5c3c2f12f  archive_entry.zip' | sha256sum -c -
/usr/bin/python3 -I -S -B - <<'CL829_ATTACH_ARCHIVE'
import copy, hashlib, json
from pathlib import Path
p=Path.cwd()
def digest(raw): return hashlib.sha256(raw).hexdigest()
def encode(obj): return (json.dumps(obj,indent=2,sort_keys=True)+chr(10)).encode()
def write(name,obj):
 path=p/name
 raw=encode(obj)
 with path.open('xb') as f: f.write(raw)
 return {'path':str(path),'sha256':digest(raw)}
def sha(path): return digest(path.read_bytes())
archive=json.loads((p/'archive_identity.json').read_bytes())
hashes={path.name:sha(path) for path in (p/'archive_entry').glob('*.py')}
assert hashes['replica_protocol.py']==archive['protocol_code_sha256']
assert sha(p/'segment_a.json')=='e8c7c4e971068269e1a71283753f70f45e1b89b6fa56ca7601298e673ba34685'
base=json.loads((p/'segment_a.json').read_bytes())
identity='cl829-womd-241-reference'
attempts=['cl829-womd-241-reference-'+label for label in 'abc']
ready={'schema':'cl829-attached-replica-v1','identity':identity,'source_transport':'241',
       'archive_host':archive['host'],'archive_root':archive['path'],'per_tensor_readback':True,
       'receiver_code_sha256':archive['receiver_code_sha256'],'protocol_code_sha256':archive['protocol_code_sha256']}
ready_path=write('receiver_ready.json',ready)
reg=write('reference_registration.json',{'identity':identity,'dataset':'womd','purpose':'acceptance',
    'seed':20261006,'attempt_ids':attempts,'approved_restart_bases':['planned_smoke_boundary']})
records={}
for index,label in enumerate('ab'):
 conf=copy.deepcopy(base)
 f=conf['fields']
 f['entry_code_sha256']['value']=hashes
 f['output_dir']['value']=str(p/('reference_'+label))
 f['run_identity']['value']=attempts[index]
 conf['mtr'].update(registered_identity=identity,registration=reg,replica={
  'mode':'attached_pc_archive','source_transport':'241','archive_host':archive['host'],'archive_root':archive['path'],
  'receiver_code_sha256':archive['receiver_code_sha256'],'receiver_ready':ready_path,'timeout_seconds':1200,
  'poll_seconds':5,'request_dir':str(p/'archive_requests'),'ack_dir':str(p/'archive_acks')})
 records[label]=write('reference_'+label+'.json',conf)
print('CL829_REFERENCE_241',json.dumps(records,sort_keys=True),flush=True)
CL829_ATTACH_ARCHIVE
