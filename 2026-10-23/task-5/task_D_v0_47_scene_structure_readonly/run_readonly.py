import hashlib,json,subprocess,datetime,time
from pathlib import Path
R=Path(__file__).resolve().parent
def sha(b):return hashlib.sha256(b).hexdigest()
request_bytes=(R/'READ_REQUEST.json').read_bytes();request=json.loads(request_bytes)
checker=(R/'structure_compare.py').read_text(encoding='utf-8');assert sha(checker.encode())==request['checker_sha256']
driver=(R/'remote_readonly_driver.py').read_text(encoding='utf-8')
source='REQUEST='+repr(request)+'\nREQUEST_SHA='+repr(sha(request_bytes))+'\nCHECKER_SOURCE='+repr(checker)+'\n'+driver
ssh=['ssh','-i',r'C:\Users\12254\.ssh\id_ed25519','-o','BatchMode=yes','-o','StrictHostKeyChecking=yes','-o',r'UserKnownHostsFile=C:\Users\12254\.ssh\known_hosts','-o','HostKeyAlgorithms=ssh-ed25519','-o','ConnectTimeout=15','thsxw@10.4.42.243',request['python']+' -B -']
started=datetime.datetime.now(datetime.timezone.utc).isoformat()
with (R/'SERVER_RECORDS.jsonl').open('xb') as out,(R/'SSH.stderr').open('xb') as err:
 p=subprocess.Popen(ssh,stdin=subprocess.PIPE,stdout=subprocess.PIPE,stderr=err)
 with (R/'READONLY_LAUNCH.json').open('x') as f:json.dump({'local_ssh_pid':p.pid,'started_utc':started,'request_sha256':sha(request_bytes),'checker_sha256':request['checker_sha256'],'driver_sha256':sha(driver.encode()),'source_sha256':sha(source.encode()),'server_script_written':False,'retries':0},f,indent=2)
 p.stdin.write(source.encode());p.stdin.close()
 for line in p.stdout:
  out.write(line);out.flush()
  value=json.loads(line)
  kind=value['kind']
  if kind!='pair' or value['ordinal']%25==0:
   print(json.dumps({'kind':kind,'ordinal':value.get('ordinal'),'status':value.get('status'),'counts':value.get('counts'),'error':value.get('error')},ensure_ascii=False),flush=True)
 code=p.wait()
with (R/'READONLY_EXIT.json').open('x') as f:json.dump({'exit_code':code,'finished_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'retries':0,'records_sha256':sha((R/'SERVER_RECORDS.jsonl').read_bytes()),'stderr_sha256':sha((R/'SSH.stderr').read_bytes())},f,indent=2)
print(json.dumps({'exit_code':code,'bytes':(R/'SERVER_RECORDS.jsonl').stat().st_size}),flush=True)
raise SystemExit(code)
