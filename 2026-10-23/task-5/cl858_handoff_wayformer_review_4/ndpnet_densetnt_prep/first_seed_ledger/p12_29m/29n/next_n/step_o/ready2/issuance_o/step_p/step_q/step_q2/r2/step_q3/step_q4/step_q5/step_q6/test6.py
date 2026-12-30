from pathlib import Path
from hashlib import sha256
import ast,types,sys,copy,json
D=Path(__file__).resolve().parent
def eq(k,a,b):
    print(k,'observed',a,'expected',b,flush=True)
    if a!=b:raise AssertionError(k)
def h(b):return sha256(b).hexdigest()
def take(name,pin):
    p=D/name
    b=p.read_bytes()
    eq(name,h(b),pin)
    return b
def code(name,b):
    m=types.ModuleType('test_'+name)
    m.__file__=str(D/name)
    exec(compile(b,m.__file__,'exec'),vars(m))
    return m
def reject(k,f,kind=ValueError):
    try:f()
    except kind as e:eq(k,type(e).__name__,kind.__name__)
    else:raise AssertionError(k)
p=code('pack6_r3.py',take('pack6_r3.py','4174e6d202a3505e5224968de2bbc9eea354c1a5a7ea86f6e28e289e03b2b1c7'))
ps=take('dispatch6_r2.ps1','3cb1c50d6367ca59fd0365edf1e6d3823e518b07c9f9f36b9836363e57b488d8')
eq('dispatch-count',ps.count(b'--script '),1)
eq('hold',h((D.parents[9]/'preflight/hold.ps1').read_bytes()),'86af900254369e16782c251ab5a24c9e625129f81040656ff477fe22d5a717ce')
src,raw,pins=p.original()
eq('fixed',len(raw),14)
for k,v in raw.items():
    eq(k,h(v),pins[k])
    if k not in ('table','bill'):compile(v,k,'exec')
w=code('ssh_log.py',p.get(p.T/'cl131_post_seed2_tools/phase_b/ssh_log.py',p.WRAP))
shell=p.compose({})
eq('wrapper-deny',bool(w.DENY.search(shell.decode())),False)
eq('wrapper-rm',w.RM.findall(shell.decode()),[])
eq('env',shell.count(b'/usr/bin/taskset -c 23 '),1)
eq('cli',shell.count(b' -IB -X utf8 - '),1)
eq('here',shell.endswith(b'\nND_FOREGROUND_06\n'),True)
print('non-release fixed command bytes',len(shell),h(shell))
tree=ast.parse(src)
names=['scope','check_five','need','h','require_index','unbox','data']
part=ast.Module(body=[node for node in tree.body if (isinstance(node,ast.FunctionDef) and node.name in names)
      or (isinstance(node,ast.Assign) and node.targets[0].id=='INDEX')],type_ignores=[])
f=types.ModuleType('pure')
f.sha256=sha256
f.json=json
exec(compile(part,'synthetic','exec'),vars(f))
J=code('join2.py',p.get(D.parents[8]/'join2.py','4ae07b274eb1a494d1c9c63a1f58a02af0ccbad4f95d980d9fb23e3ebeae4a6b'))
K=code('kit_o.py',p.get(D.parents[7]/'kit_o.py','d65a97df04196056bb3844cec3ce5f270d177ed36d3daed07adc717d1ded746b'))
i=dict(zip(J.KEYS,f.INDEX))
eq('scope-key',J.key(i),f.INDEX)
f.require_index(i)
reject('wrong-attempt',lambda:f.require_index(dict(i,attempt='stale')))
reject('bool-sequence',lambda:f.require_index(dict(i,sequence=True)))
files={r:dict(sha256='fixture') for r in J.ROLES}
proofs={r:dict(epoch='test',isolated_no_label=True,sha256='fixture',
       embedded={k:dict(isolated_no_label=True) for k in (('source','readback','receipt') if r.startswith('manifest/') else ())}) for r in J.ROLES}
a=dict(index=i,epoch='test',trust=(None,None,'test'),reference={'REF_SHA':'fixture'},locks={'landing':'test'},landing_pin='test',
       listed=dict(epoch='test',request_sha=J.REQUEST,reference_sha='fixture',landing_sha='test',files=files,proofs=proofs))
eq('shape',len(f.scope(a,J)['files']),9)
for name,bad in [('missing',lambda b:b['listed']['files'].pop('native')),
 ('whole',lambda b:b['listed']['proofs']['native'].update(isolated_no_label=False)),
 ('embedded',lambda b:b['listed']['proofs'][J.ROLES[3]]['embedded'].pop('receipt'))]:
    b=copy.deepcopy(a)
    bad(b)
    reject(name,lambda:f.scope(b,J))
names=K.slots(raw['bill'])
b={'pair':{k:k.encode() for k in K.PAIR},'derived':{k:k.encode() for k in K.THREE},
   'approved_fields':{v:(h(k.encode()),len(k),len(k)) for k,v in names.items()}}
eq('slots',len(f.check_five(K,raw['bill'],b)),5)
b['derived']['entry_n.py']+=b'x'
reject('five-drift',lambda:f.check_five(K,raw['bill'],b))
reject('empty',lambda:p.render({}))
reject('duplicate',lambda:p.parse(b'{"x":1,"x":2}'))
test={k:json.dumps({x:None for x in v}).encode() for k,v in p.SECTIONS.items()}
eq('sections',len(p.decode(test)),sum(map(len,p.SECTIONS.values())))
test['holder']=b'{}'
reject('missing-section-field',lambda:p.decode(test))
mock=dict(a=h(ps),b=h(src),c=p.MAIN,d=p.MAP)
line=' | '.join(p.PREFIX+['1','3',*mock.values()])
def trial(row,clock,pins,err=False):
    text=('Action: run\n'+row).encode()
    ack=('commit_gate v6 on synthetic\ndraft sha256 after fill: '+h(text)+'\nRESULT: PASS').encode()
    return p.order(text,ack+b'X' if err else ack,clock,pins)
eq('format',trial(line,1,mock),3)
reject('receipt',lambda:trial(line,2,mock,True))
reject('expiry',lambda:trial(line,3,mock))
reject('pin',lambda:trial(line,2,dict(mock,a=h(b'bad'))))
reject('double',lambda:trial(line+'\n'+line,1,mock))
reject('no-live-issue',lambda:p.verify(b'',{},1))
print('RESULT: PASS')
