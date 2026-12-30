from pathlib import Path
import hashlib,json,re,ast
p=Path(__file__).resolve().parent
def check(k,a,b):
    print(k,'observed',a,'expected',b,flush=True)
    if a!=b:raise ValueError(k)
def sha(b):return hashlib.sha256(b).hexdigest()
def wire(x):return (json.dumps(x,sort_keys=True,separators=(',',':'))+'\n').encode()
def raw(k):return (log/k).read_bytes()
log=Path('cl131_post_seed2_tools/phase_b/ssh_log/12895_10.4.42.241')
check('pre',sha((p/'before.py').read_bytes()),'5d9829a9a5785036344e673c8da5f12623c8b18f2d4339917f1d0a7275b5aace')
check('rc',[(p/'records'/k).read_bytes() for k in ('before.rc','before.err')],[b'0',b''])
req=(p.parent/'sw30i.sh').read_bytes()
pin='9714ae30459a008038faee57c3cdd1272a25afbe9683004b175153df2a851b02'
check('frozen request',sha(req),pin)
check('request windows exact',raw('request.txt')==req.replace(b'\n',b'\r\n'),True)
stdout=raw('stdout.txt')
check('stderr',raw('stderr.txt'),b'')
meta=json.loads(raw('meta.json'))
check('meta',meta,dict(n=12895,host='10.4.42.241',start='2026-12-30T13:22:36+08:00',
    end='2026-12-30T13:22:38+08:00',request_sha256=pin,rc=0,stdout_sha256=sha(stdout),stderr_sha256=sha(b'')))
outside=json.loads((p/'records/outer.json').read_bytes())
check('exit',outside['exit_code'],0)
check('terminal',outside['output'].replace('\r\n','\n').encode()==stdout+b'\n[ssh_log] #12895 host=10.4.42.241 rc=0\n',True)
row=json.loads(stdout)
leaves=['parent30h_l.py','host30h_l.py','cl812_limits30h.py']
pins={}
for k in leaves:
    data=(p.parent.parent/k).read_bytes()
    pins[k]=[len(data),sha(data)]
    check(k,row['pins'][k],pins[k])
check('total',sum(v[0] for v in pins.values()),37502)
keys=[row['identity']]+[row['files'][k] for k in leaves]
for key in keys:
    check(('fresh',key),type(key) is list and len(key)==2 and key[0]==2065 and
        all(type(i) is int and i>0 for i in key) and key[1] not in (36447877,36447878,36447904),True)
check('distinct',len(set(map(tuple,keys))),4)
expected=dict(kind='CL812_LIMITS_ONLY',uid=1000090,root=[2065,36447877],code=[2065,36447878],
              oversight=[2065,36447904],path='/home/thsxw/wf_cg_dev_29o_a01/limits06_30i',
              loader='490ce7e6ba9679542de7213f4dc95694b3f414c7a2ff0d5c5a2e5ad8a14801e7',
              pins=pins,identity=keys[0],files=dict(zip(leaves,keys[1:])))
check('line',stdout,wire(expected))
check('stdout',sha(stdout),'63b86dad7f53469e8809493a1a415cf14f644b01af01a673cd2b29a57e313d3c')
for f in ('before.py','after.py'):
    tree=ast.parse((p/f).read_bytes())
    calls=sorted({ast.unparse(x.func) for x in ast.walk(tree) if isinstance(x,ast.Call)})
    print(f,calls)
    check('destructive',[c for c in calls if c.split('.')[-1] in ('unlink','remove','replace_file','rename','rmtree','kill','chmod','truncate')],[])
for line in (p/'records/commands').read_text(encoding='utf8').splitlines():
    check(line,re.findall(r'\b(rm|mv|del|rmdir|Remove-Item|Move-Item|Stop-Process)\b',line,re.I),[])
