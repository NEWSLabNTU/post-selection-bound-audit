import os,subprocess,sys
from pathlib import Path
root=Path(__file__).parent
cmd=['ssh','-F','none','-o','BatchMode=yes','-o','StrictHostKeyChecking=yes','-o','UpdateHostKeys=no','-o','ConnectTimeout=8','-i',str(Path.home()/'.ssh/id_ed25519'),'thsxw@10.4.42.133','bash --noprofile --norc -s']
with (root/sys.argv[2]).open('xb') as f:
 r=subprocess.run(cmd,input=(root/sys.argv[1]).read_bytes().replace(b'\r\n',b'\n'),stdout=f,stderr=subprocess.STDOUT)
print('exit',r.returncode)
raise SystemExit(r.returncode)
