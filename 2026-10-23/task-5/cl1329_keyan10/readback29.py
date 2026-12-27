"""Check the existing custodian receipt, no remote invocation."""
import sys,hashlib,json,base64,ast
from pathlib import Path
def sha(b):return hashlib.sha256(b).hexdigest()
def need(v):
    if not v:raise ValueError('preserve original installation')
D=Path(__file__).resolve().parent
M=(D/'hp29/FILES.tsv').read_bytes()
need(sha(M)=='8df213de9cb2d8476f538312df868bf8b6db9735b1b305616fb46e92d625d7df')
r=Path('cl1329_hp_combo/review29.txt').read_bytes()
need(sha(r)=='540e8e65a2a287135a2bda66dfa01544a07142c79cb3dbc0f4e0546d34633778')
i=Path('cl1329_hp_origin/install29.sh').read_bytes()
need(sha(i)=='db4d883637c8a75883e8f439a000fc6c8b365cd07f901e3502792826e24471db')
g=ast.literal_eval(next(row[2:] for row in i.decode().splitlines() if row.startswith('G=')))
files={}
for group,sub in g.items():
    for name,(h,b) in sub.items():
        path=group+'/'+name
        raw=base64.b64decode(b,validate=True)
        need(sha(raw)==h and (D/'hp29'/name).read_bytes()==raw and path not in files)
        files[path]=(h,len(raw))
need(len(files)==18 and len(g)==4)
need(M==''.join(h+'\t'+path+'\n' for path,(h,_) in sorted(files.items())).encode())
print('verified installation bytes and review',len(files),sha(i))
if len(sys.argv)==1:sys.exit(0)
need(len(sys.argv)==2 and sys.argv[1].isdecimal())
p=Path('cl131_post_seed2_tools/phase_b/ssh_log')/(sys.argv[1]+'_10.4.42.241')
m=json.loads((p/'meta.json').read_bytes())
need(m['host']=='10.4.42.241' and m['n']==int(sys.argv[1]) and m['rc']==0)
need(m['request_sha256']==sha(i) and (p/'request.txt').read_bytes().replace(b'\r\n',b'\n')==i)
need((p/'stderr.txt').read_bytes()==b'' and m['stderr_sha256']==sha(b''))
out=(p/'stdout.txt').read_bytes()
need(out==('COLD_CODE_ONLY 18 '+str(sum(size for _,size in files.values()))+' '+sha(M)+'\n').encode()+M)
need(sha(out)==m['stdout_sha256'])
print('verified passive installation',m['n'],m['end'],sha(out),sha((p/'meta.json').read_bytes()))
print('no registry, admission or lease inferred')
