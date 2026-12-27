import subprocess,sys,datetime,hashlib,pathlib
p=pathlib.Path(__file__).resolve().parent
s=(p/'read_R07_139.sh').read_bytes()
src=s.replace(b'\r\n',b'\n')
name='R07_139_'+sys.argv[1]+'.txt'
with (p/name).open('xb') as f:
    def put(t): f.write((t+'\n').encode())
    put('PC '+datetime.datetime.now().astimezone().isoformat()+' input SHA256 '+hashlib.sha256(src).hexdigest())
    r=subprocess.run(['ssh','-o','BatchMode=yes','-o','StrictHostKeyChecking=yes','-o','ConnectTimeout=12','-o','UpdateHostKeys=no','thsxw@10.4.42.139','bash --noprofile --norc -s'],input=src,capture_output=True,timeout=90)
    f.write(r.stdout)
    put('PC '+datetime.datetime.now().astimezone().isoformat()+' rc '+str(r.returncode)+' stdout SHA256 '+hashlib.sha256(r.stdout).hexdigest())
    if r.stderr: f.write(r.stderr)
print(r.returncode,len(r.stdout),r.stderr[:150])
sys.exit(r.returncode)
