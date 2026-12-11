import socket,json,time,subprocess,shutil
from pathlib import Path
N=Path('/root/autodl-tmp/autobot_data_check_v1');result=dict(time=time.time(),source='48329',host='connect.bjb2.seetacloud.com',port=52950)
if shutil.which('nc'):
 r=subprocess.run(['nc','-z','-w','5',result['host'],str(result['port'])],capture_output=True,text=True);result.update(method='nc -z -w5',returncode=r.returncode,reachable=r.returncode==0,stderr=r.stderr)
else:
 try:
  s=socket.create_connection((result['host'],result['port']),5);s.close();result.update(method='TCP socket (nc not installed)',reachable=True)
 except OSError as e:result.update(method='TCP socket (nc not installed)',reachable=False,error=str(e))
(N/'item8/port_probe.json').write_text(json.dumps(result,indent=1));print(json.dumps(result))
