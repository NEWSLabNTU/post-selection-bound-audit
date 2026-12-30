"""30K. Local ordinary clients and inert vectors. No dispatch, data, network or issuances."""
import ast
import hashlib
import json
import sys
from types import ModuleType
from pathlib import Path

base = Path(__file__).parent
inputs = ['check.py','policy.py','events.py','evidence.json','extra.json','records/plan.txt']
def digest(b):
    return hashlib.sha256(b).hexdigest()

def check(k, value, expected):
    print(k,'observed',value,'expected',expected)
    if value != expected:
        raise AssertionError(k)

def reject(k, action):
    try:
        action()
    except ValueError:
        check(k,'ValueError','ValueError')
        return
    check(k,'returned','ValueError')

def local(name, data):
    m = ModuleType(name)
    exec(compile(data,name+'.py','exec',dont_inherit=True),vars(m))
    return m

def emit(name,data):
    with (base/name).open('xb') as f:
        check('length '+name,f.write(data),len(data))
    check('saved '+name,digest((base/name).read_bytes()),digest(data))

def worker_check(files, data, pins):
    link = local('link',data[9030])
    peer = local('parent30k',data[9503])
    args = dict(edge=data[9029],attachment=data[9006],
                policy=(files['policy.py'],pins['policy.py']),
                events=(files['events.py'],pins['events.py']))
    w = link.prepare(**args)
    replica = peer.prepare(link=data[9030],**args)
    check('A CL812 offline prepare',digest(w),digest(replica))
    node, = ast.parse(w).body
    check('A child entry',node.name,'child_surface')
    assigns = {n.targets[0].id:n.value for n in node.body if isinstance(n,ast.Assign)}
    for field, label in [('boot','policy'),('client','events')]:
        check('A '+label,ast.literal_eval(assigns[field])==args[label],True)
    check('A host',digest(ast.literal_eval(assigns['raw'])),digest(data[9029]))
    check('A attachment',digest(ast.literal_eval(node.body[-1].value.args[-1])),digest(data[9006]))
    bad = dict(args,policy=(b'#'+args['policy'][0][1:],args['policy'][1]))
    reject('A single-byte change',lambda:link.prepare(**bad))
    main = link.render(data[8967],worker=w,worker_sha=digest(w))
    fields = {stmt.targets[0].id:ast.literal_eval(stmt.value) for stmt in ast.parse(main).body[:4]}
    check('A fields',list(fields),['BLOCK','ROUTE','RECEIPT','WORKER'])
    for field, expected in [('BLOCK',data[9304]),('ROUTE',data[8755]),('WORKER',w)]:
        check('A '+field,digest(fields[field]),digest(expected))
    h, = [ast.literal_eval(n.value) for n in ast.parse(data[9305]).body
          if isinstance(n,ast.Assign) and getattr(n.targets[0],'id',None)=='RECEIPT_SHA']
    check('A receipt',digest(fields['RECEIPT']),h)
    check('A entire body',main.endswith(data[9305]),True)
    for name,source in [('worker',w),('main',main)]:
        compile(source,name+'.py','exec',dont_inherit=True)
    return w,main

def protocol(files):
    p = local('policy',files['policy.py'])
    e = local('events',files['events.py'])
    roots = tuple(('synthetic'+str(i),1,i) for i in range(1,5))
    shape = dict(software_owner=({},{}),independent=(b'',{}),limits={},
                 runtime='inert',protected=roots,reads=(),spools=())
    check('B inert seven-field shape',p.software_only(shape) is shape,True)
    reject('B extra field',lambda:p.software_only(dict(shape,plan=b'')))
    reject('B nested callable',lambda:p.software_only(dict(shape,limits={'x':lambda:0})))
    reject('B missing root',lambda:p.software_only(dict(shape,protected=roots[:3])))
    check('B inert identities',p.assert_identity(42,41,p.SEED,(42,41)),None)
    reject('B wrong parent',lambda:p.assert_identity(42,40,p.SEED,(42,41)))
    check('B guard module initially absent','cl812_limits30h' in sys.modules,False)
    opening, = (n for n in ast.parse(files['events.py']).body if isinstance(n,ast.FunctionDef) and n.name=='open_events')
    check('B guard, latch, then channel',[ast.unparse(n.value.func) for n in opening.body[:3]],
          ['bound','claim','Channel'])
    reject('B absent role guard',lambda:e.open_events(42,41,p.SEED))
    check('B guard before one-shot',e._ONCE.locked(),False)
    check('B acquire inert latch only',e.claim(),None)
    reject('B repeated latch',e.claim)
    check('B no preguard event client',hasattr(p,'open_events'),False)
    check('C address',p.address(41),b'\0cl812-30k-06-41')
    r = p.wire([p.SEED,42,41,0,'packet',[]])
    check('C local request',e.parse_request(r,42,41,0),('packet',[]))
    reject('C changed serial',lambda:e.parse_request(r,42,41,1))
    reject('C changed pid',lambda:e.parse_request(r,43,41,0))
    check('C packet bytes and tuples',e.response(p.reply(r,shape),r)==shape,True)
    reject('C reply for other request',lambda:p.response(e.reply(r,b'inert'),r+b' '))
    reject('C noncanonical frame',lambda:e.decode(r+b'\n'))
    reject('C extra tag',lambda:p.decode(b'{"@t":[],"x":1}\n'))
    reject('C untyped object',lambda:e.pack(object()))
    for name in ('send_frame','recv_frame','address','check_peer','reply','parse_request'):
        def function(source):
            fn, = (n for n in ast.parse(source).body if isinstance(n,ast.FunctionDef) and n.name==name)
            return ast.dump(fn)
        check('C common '+name,function(files['policy.py'])==function(files['events.py']),True)
    reject('D malformed witness event',lambda:e.Attestor(None,b'a').received(b'a',b''))
    reject('D wrong transfer destination',lambda:e.Attestor(None,b'a').consume(b'b',None))

def signatures(data,events):
    classes={n.name:n for n in ast.parse(events).body if isinstance(n,ast.ClassDef)}
    method_count=0
    for role,ref,ids in [('Attestor','self._attestor',[8731]),('Witness','self.witness',[9020]),
                         ('Journal','self.proof',[8726]),('Authority','self.auth',[8726,9502])]:
        expected=set()
        for n in ids:
            for c in ast.walk(ast.parse(data[n])):
                if isinstance(c,ast.Call) and isinstance(c.func,ast.Attribute) and ast.unparse(c.func.value)==ref:
                    expected.add((c.func.attr,len(c.args)))
        found={(f.name,len(f.args.args)-1) for f in classes[role].body
               if isinstance(f,ast.FunctionDef) and not f.name.startswith('_')}
        check('D '+role+' arity',sorted(found),sorted(expected))
        method_count+=len(found)
    check('D events with in-process callbacks',method_count,21)
    for n,methods in [(9006,('child_events','holder_once','launch')),(9503,('prepare',))]:
        names={fn.name for fn in ast.parse(data[n]).body if isinstance(fn,ast.FunctionDef)}
        check('D original exports C'+str(n),sorted(names.intersection(methods)),sorted(methods))
    for n in (9006,9503):
        owner = 'child_events' if n==9006 else 'child_layout'
        fn, = (f for f in ast.walk(ast.parse(data[n])) if isinstance(f,ast.FunctionDef) and f.name==owner)
        check('D holder branch C'+str(n),any(isinstance(s,ast.Constant) and
              isinstance(s.value,str) and s.value.strip()=='holder transfer' for s in ast.walk(fn)),True)
    check('D pinned consumer',b'holder transfer' in data[9029],True)
    names = [ast.unparse(c.func).split('.')[-1] for c in ast.walk(ast.parse(events)) if isinstance(c,ast.Call)]
    check('D no issuer, listener, launcher or data reads',sorted(set(names).intersection(
          'launch dispatch supervise06 issue accept bind listen acquire_dev read readinto read_direct open File commit'.split())),[])
    for name in ('attest_loaded','attest_origins','inputs','transfer'):
        check('D requested '+name,any(isinstance(c,ast.Call) and isinstance(c.func,ast.Attribute)
              and c.func.attr in ('ask','yes') and c.args and isinstance(c.args[0],ast.Constant)
              and c.args[0].value==name for c in ast.walk(ast.parse(events))),True)

def main():
    check('argument count',len(sys.argv)-1,len(inputs))
    pins=dict(zip(inputs,sys.argv[1:]))
    files={k:(base/k).read_bytes() for k in inputs}
    for name in inputs:
        check('start '+name,digest(files[name]),pins[name])
    rows=json.loads(files['evidence.json'])['rows']+json.loads(files['extra.json'])
    data={}
    assembly={9030,9029,9006,8967,9304,9305,8755,9503,8726,9020,9502,8731,8811,8724,8733}
    for n,path,h in rows:
        if n in assembly:
            data[n]=Path(path).read_bytes()
            check('ordinary C'+str(n),digest(data[n]),h)
    check('assembly references',sorted(data),sorted(assembly))
    worker,app=worker_check(files,data,pins)
    protocol(files)
    signatures(data,files['events.py'])
    for name in inputs:
        check('end '+name,digest((base/name).read_bytes()),pins[name])
    manifest=dict(stage='ordinary-candidate-only',entry='attach30j.launch',
                  policy=pins['policy.py'],events=pins['events.py'],
                  originals={str(k):digest(data[k]) for k in (9030,9029,9006,8967,9304,9305,8755)},
                  worker_sha=digest(worker),main_sha=digest(app))
    emit('worker.py',worker)
    emit('cg06_main.py',app)
    emit('BUILD.json',(json.dumps(manifest,sort_keys=True,indent=2)+'\n').encode())
    print('PASS local clients and unissued source bytes only')
if __name__=='__main__':
    main()
