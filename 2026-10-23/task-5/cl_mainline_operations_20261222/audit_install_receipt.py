from pathlib import Path
import ast,base64,hashlib,json,shlex,sys
D=Path(__file__).resolve().parent
T=D.parent
P=T/'cl1330_keyan10/wf/approval22/preflight13'
I=P/'install01'
B=I/'issue_WF7B241_INSTALL_A01'
def H(b):return hashlib.sha256(b).hexdigest()
def exact(k,x,y):
 print(k,'observed',x,'expected',y,'PASS' if x==y else 'ERROR')
 if x!=y:raise ValueError(k)
def locked(p,h):
 b=p.read_bytes()
 exact(p.name,H(b),h)
 return b
def u(pairs):
 if len(pairs)!=len(dict(pairs)):raise ValueError('duplicate')
 return dict(pairs)
def read(b):return json.loads(b,object_pairs_hook=u)
def canon(d):return json.dumps(d,sort_keys=True,separators=(',',':'),allow_nan=False).encode()
n=int(sys.argv[1])
accept=read(locked(B/'accepted.json',sys.argv[2]))
exact('number',accept['n'],n)
l=T/'cl131_post_seed2_tools/phase_b/ssh_log'/(str(n)+'_10.4.42.241')
m=read(locked(l/'meta.json',accept['ssh_meta']))
r=(B/'request.sh').read_bytes()
exact('request from disk',(l/'request.txt').read_text('utf-8').encode()==r,True)
exact('request hashes',(H(r),m['request_sha256']),(accept['request_sha256'],)*2)
exact('err',locked(l/'stderr.txt',m['stderr_sha256']),b'')
raw=locked(l/'stdout.txt',m['stdout_sha256'])
exact('response',H(raw),accept['stdout_sha256'])
exact('process',(m['host'],m['n'],m['rc'],accept['exit_code'],accept['end']),( '10.4.42.241',n,0,0,m['end']))
print('actual time',m['start'],m['end'])
out=read(raw)
exact('same receipt',out==accept['result'] and raw==canon(out)+b'\n',True)
done=out.pop('done')
exact('completion',H(canon(out)),done)
p=out['ticket']
exact('ticket',canon(p)==(B/'ticket.json').read_bytes(),True)
exact('phase scope',(p['issue'],p['truth_join'],p['phase_permit']),('WF7B241_INSTALL_A01',False,False))
exact('approval',p['grant'],'47acb96c516a5335e11548a9966cbc5a95ac6e1f8c0ed7e84b7917d6a72745d3')
for k,f in [('grant',D/'WF7B241_INSTALL_A01_r2.md'),('item13',D/'WF7B_ITEM13_20261222_r2.md'),('seal',D/'WF7B_PREINPUT_SEAL_20261222.json'),('accepted',P/'issue_WF7B241_OWN33_A01/accepted.json'),('archive',I/'INSTALL71.zip'),('manifest',I/'INSTALL71.json'),('program',I/'put241.py')]:
 locked(f,p[k])
args=shlex.split(r.decode('ascii').split('\n',4)[-1])
exact('archive under command',H(base64.b64decode(args[3],validate=True)),p['archive'])
code=ast.parse(args[-1])
stv={x.targets[0].id:ast.literal_eval(x.value) for x in ast.walk(code) if isinstance(x,ast.Assign) and isinstance(x.targets[0],ast.Name) and x.targets[0].id in ('raw','bits','t')}
exact('program',H(stv['raw']),p['program'])
exact('anchor passed',H(stv['bits']),p['accepted'])
exact('instruction',stv['t']==p,True)
z=out['check']
exact('environment',(z['status'],z['code'],z['assets'],z['packages'],z['runtime_files'],z['e_files']),('SOFTWARE_MATCHED',54,64,166,796,7))
exact('write totals',(out['status'],out['files'],out['logical_bytes'],out['directories']),('SOFTWARE_ONLY',71,744109,7))
exact('order',(z['measured_ns']<=out['completed_ns'] and z['measured_ns']>1797913055584047000 and z['accepted']==p['accepted']),True)
print('software-only install reservation',out['reservation'],'allocated',out['allocated_bytes'])
print('present bindings now, no historical assertion',out['extra'])
print('PASS administrative only')
