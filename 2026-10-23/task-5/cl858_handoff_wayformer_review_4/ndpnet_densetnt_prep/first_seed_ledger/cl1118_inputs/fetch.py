from pathlib import Path
import subprocess,sys,hashlib,json,re,os
o=Path(__file__).resolve().parent
t=o.parents[3]
wrapper=t/'cl131_post_seed2_tools/phase_b/ssh_log.py'
s,tag=sys.argv[1:]
assert s in ('06','07','08') and re.fullmatch('[a-z0-9]+',tag)
script=o/('export'+s+'.sh')
def sha(b):return hashlib.sha256(b).hexdigest()
print('request',script,sha(script.read_bytes()),flush=True)
p=subprocess.run([sys.executable,'-B',str(wrapper),'10.4.42.243','--script',str(script),'--timeout','7200'],capture_output=True,env=dict(os.environ,PYTHONUTF8='1'))
print(p.stderr.decode('utf8','replace')[-3000:],flush=True)
match=re.search(rb'\[ssh_log\] #([0-9]+) host=10\.4\.42\.243 rc=(\S+)',p.stdout)
if not match:
 print(p.stdout[-300:])
 raise SystemExit('No log receipt')
d=wrapper.parent/'ssh_log'/(match[1].decode()+'_10.4.42.243')
meta=json.loads((d/'meta.json').read_bytes())
print('SSH',d,meta,flush=True)
data=(d/'stdout.txt').read_bytes()
for line in data.splitlines():
 print(line[:360].decode('utf8','replace') if not line.startswith((b'MANIFEST ',b'GZIP ')) else str(len(line))+' encoded bytes')
assert sha(data)==meta['stdout_sha256'] and sha(script.read_bytes())==meta['request_sha256']
assert meta['rc']==0 and data.rstrip().endswith(('END 202610'+s).encode())
with (o/'records'/('source'+s+'_'+tag+'.json')).open('x') as f: json.dump(meta,f,indent=2)

