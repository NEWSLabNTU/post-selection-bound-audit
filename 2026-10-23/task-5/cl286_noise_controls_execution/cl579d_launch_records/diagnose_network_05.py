"""User-requested read-only VPN/SSH diagnosis; no connection or task mutations."""
from pathlib import Path
import subprocess, json, datetime, hashlib, socket, os
C=Path(__file__).resolve().parent
R=C/'records/network_diagnosis_05'
R.mkdir()
def save(name,value):
    with (R/name).open('x',encoding='utf-8') as f: json.dump(value,f,ensure_ascii=False,indent=2)
def run(name,args,timeout=45):
    save(name+'.before.json',dict(at=datetime.datetime.now().astimezone().isoformat(),argv=args,expected='diagnostic observation; failure identifies failing layer'))
    try:
        p=subprocess.run(args,capture_output=True,timeout=timeout,creationflags=subprocess.CREATE_NO_WINDOW)
        result=dict(rc=p.returncode,stdout=p.stdout.decode('utf-8','replace'),stderr=p.stderr.decode('utf-8','replace'))
    except subprocess.TimeoutExpired as e:
        result=dict(timeout=timeout,stdout=(e.stdout or b'').decode('utf-8','replace'),stderr=(e.stderr or b'').decode('utf-8','replace'))
    save(name+'.result.json',dict(at=datetime.datetime.now().astimezone().isoformat(),**result))
    print(name+' '+json.dumps(result,ensure_ascii=False),flush=True)
    return result
save('identity.before.json',dict(sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),userprofile=os.environ.get('USERPROFILE'),home=os.environ.get('HOME')))
ps=['powershell.exe','-NoProfile','-NonInteractive','-Command']
run('vpn_route',ps+["Get-VpnConnection | Select-Object Name,ServerAddress,ConnectionStatus,TunnelType | ConvertTo-Json; Find-NetRoute -RemoteIPAddress '10.4.42.241' | Select-Object InterfaceAlias,InterfaceIndex,DestinationPrefix,NextHop,IPAddress | ConvertTo-Json"],30)
ssh=r'C:\Windows\System32\OpenSSH\ssh.exe'
run('ssh_effective',[ssh,'-G','thsxw@10.4.42.241'],15)
for host in ['10.4.42.241']:
    result=dict(host=host,port=22,expected='TCP connection then SSH banner')
    try:
        with socket.create_connection((host,22),timeout=10) as s:
            result['local']=s.getsockname();result['peer']=s.getpeername();s.settimeout(8)
            result['banner']=s.recv(1024).decode('ascii','replace')
    except OSError as e: result['error']=str(e)
    save('direct_tcp.json',result);print('direct_tcp '+json.dumps(result),flush=True)
run('ssh_verbose',[ssh,'-vvv','-T','-o','BatchMode=yes','-o','StrictHostKeyChecking=yes','-o','ConnectTimeout=15','thsxw@10.4.42.241','nvidia-smi'],40)
run('desktop',ps+["Get-CimInstance Win32_Process | Where-Object { $_.Name -match '^(python|pythonw|ssh)\\.exe$' -and ($_.CommandLine -like '*cl579*' -or $_.CommandLine -like '*p14_native_driver*' -or $_.CommandLine -like '*10.4.42.241*') } | Select-Object ProcessId,ParentProcessId,Name,CreationDate,CommandLine | ConvertTo-Json -Depth 4"],30)
save('identity.after.json',dict(sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest()))
