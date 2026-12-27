from pathlib import Path
import base64,zlib,json
data={p.name:base64.b64encode(p.read_bytes()).decode() for p in sorted(Path('records').glob('*.txt')) if b'[ssh_log]' in p.read_bytes() and p.name!='SSH_COPY_CHECK.txt'}
body="""set -e
R=/home/thsxw/cl131/cl1005_multiobj/heldout
cd "$R/v2"
. ./env.sh
nice -n 19 python -I -B - "$R/v2" "$R/cfg/prelabel_a1.json" <<'PY'
import os,sys,zlib,json,base64,hashlib
data=json.loads(zlib.decompress(base64.b64decode('PAYLOAD')))
files={}
for name,s in data.items():
    b=base64.b64decode(s)
    fd=os.memfd_create('sshcopy')
    assert os.write(fd,b)==len(b)
    files['/proc/self/fd/'+str(fd)]=name
    print(name,hashlib.sha256(b).hexdigest())
for version in ['check_run.py','check_run_2.py']:
    g={}
    exec(open('../reh_code/'+version).read().split('res, info = {}, {}')[0],g)
    tok=g['tokens']()
    c=g['count'](list(files),tok)
    print(version,c)
    valid=True
    if c['date']:
        for p,name in files.items():
            b=open(p,'rb').read()
            for t in tok['date']:
                for x in [t,t.replace(b'-',b'.'),t.replace(b'-',b'')]:
                    i=b.find(x)
                    while i>=0:
                        l=i>0 and b[i-1:i].isdigit()
                        r=b[i+len(x):i+len(x)+1].isdigit()
                        print('HIT',name,i,'digit' if l else 'non-digit','digit' if r else 'non-digit')
                        valid=valid and l and r and len(x)==8
                        i=b.find(x,i+1)
    assert valid and not any(v for k,v in c.items() if k!='date' or version=='check_run_2.py')
PY
"""
with open('remote/ssh_copy_check.sh','x',newline='\n',encoding='utf8') as f:
    f.write(body.replace('PAYLOAD',base64.b64encode(zlib.compress(json.dumps(data).encode())).decode()))
