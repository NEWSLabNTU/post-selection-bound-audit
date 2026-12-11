"""Read-only follow-up: VPN endpoint route, ICMP and recent VPN events."""
from pathlib import Path
import subprocess,json,datetime,hashlib,concurrent.futures
C=Path(__file__).resolve().parent; R=C/'records/network_diagnosis_06';R.mkdir()
def save(n,v):
 with (R/n).open('x',encoding='utf-8') as f:json.dump(v,f,ensure_ascii=False,indent=2)
def run(item):
 name,args=item
 save(name+'.before.json',dict(argv=args,at=datetime.datetime.now().astimezone().isoformat(),expected='diagnostic observations; ICMP silence alone does not prove outage'))
 try:
  p=subprocess.run(args,capture_output=True,timeout=40,creationflags=subprocess.CREATE_NO_WINDOW);v=dict(rc=p.returncode,stdout=p.stdout.decode('utf-8','replace'),stderr=p.stderr.decode('utf-8','replace'))
 except subprocess.TimeoutExpired as e:v=dict(timeout=40,stdout=(e.stdout or b'').decode('utf-8','replace'),stderr=(e.stderr or b'').decode('utf-8','replace'))
 save(name+'.result.json',v);return name,v
save('identity.before.json',dict(sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest()))
ps=['powershell.exe','-NoProfile','-NonInteractive','-Command']
calls=[('ping_target',['ping.exe','-n','2','-w','2000','10.4.42.241']),('ping_vpn_endpoint',['ping.exe','-n','2','-w','2000','140.112.28.133']),('trace_target',['tracert.exe','-d','-h','6','-w','1000','10.4.42.241']),('vpn_details',ps+["Find-NetRoute -RemoteIPAddress '140.112.28.133' | Select-Object InterfaceAlias,DestinationPrefix,NextHop,IPAddress | ConvertTo-Json; Get-NetIPInterface -InterfaceAlias 'NEWSLAB442' | Select-Object InterfaceAlias,ConnectionState,NlMtu,InterfaceMetric | ConvertTo-Json; Get-WinEvent -FilterHashtable @{LogName='Application';ProviderName='RasClient';StartTime=(Get-Date).AddHours(-2)} -MaxEvents 8 | Select-Object TimeCreated,Id,Message | ConvertTo-Json -Depth 3"])]
with concurrent.futures.ThreadPoolExecutor(max_workers=4) as pool:
 for name,v in pool.map(run,calls):print(name+' '+json.dumps(v,ensure_ascii=False),flush=True)
save('identity.after.json',dict(sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest()))
