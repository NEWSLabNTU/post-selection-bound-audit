"""PC acceptance, attach item 1 only. No dispatch, no launch or real service material."""
from pathlib import Path
from hashlib import sha256
from types import ModuleType
import ast
import json
import os
import sys

here = Path(__file__).parent
def sha(raw):
    return sha256(raw).hexdigest()

def check(key, observed, expected):
    print(key, 'observed', observed, 'expected', expected)
    if observed != expected:
        raise AssertionError(key)

def reject(key, fn, kind, reason):
    try:
        fn()
    except kind as ex:
        check(key, str(ex), reason)
    else:
        raise AssertionError(key)

def unit(name, raw):
    mod = ModuleType(name)
    exec(compile(raw, name+'.py', 'exec', dont_inherit=True), vars(mod))
    return mod

def function(raw, name):
    node, = [n for n in ast.walk(ast.parse(raw)) if isinstance(n,ast.FunctionDef) and n.name==name]
    return node

def order(raw, name, *terms):
    node = function(raw, name)
    lines = raw.decode().splitlines()
    body = '\n'.join(lines[node.lineno-1:node.end_lineno])
    positions = [body.index(k) for k in terms]
    check(name+' '+' then '.join(terms), positions, sorted(set(positions)))

def main():
    names = ['check.py','edge.py','link.py','evidence.json','extra.json','peer.json','records/plan.txt']
    check('input count', len(sys.argv)-1, len(names))
    sources = {}
    for name,h in zip(names,sys.argv[1:]):
        sources[name]=(here/name).read_bytes()
        check('local '+name,sha(sources[name]),h)
    rows=json.loads(sources['evidence.json'])['rows']+json.loads(sources['extra.json'])+json.loads(sources['peer.json'])
    originals = {n:(path,h) for n,path,h in rows}
    def read(n):
        path,h = originals[n]
        raw = Path(path).read_bytes()
        check('C'+str(n),sha(raw),h)
        return raw
    for n in (8723,9307):
        read(n)
    a30,receipt=read(9308),read(9309).decode('utf-8-sig').splitlines()
    check('A30 filled',receipt[1],'draft sha256 after fill: '+sha(a30))
    check('A30 last',receipt[-1],'RESULT: PASS')
    core, glue = sources['edge.py'],sources['link.py']
    e, l = unit('edge',core), unit('link',glue)
    peer,manager = read(9303),read(8967)
    check('opposite input',sha(peer),e.ATTACH)
    check('peer in report',sha(peer) in a30.decode('utf-8-sig'),True)
    check('F0 child signature', [a.arg for a in function(peer,'child_events').args.kwonlyargs],
          ['loaded','origins','collect'])
    three = {Path(originals[n][0]).name:read(n) for n in (8821,8822,8823)}
    nine = {Path(originals[n][0]).name:read(n) for n in (8312,8132,8131,8092,7972,7932,8097,8060,8061)}
    check('3+9 measured', (len(e.image(three,e.LIMITS)),len(e.image(nine,e.NINE))), (3,9))
    bad = nine.copy()
    bad['mount06.py'] += b' '
    hold = 'P09 host handoff unavailable'
    reject('one altered image',lambda:e.image(bad,e.NINE),RuntimeError,hold)
    reject('business member in packet',lambda:e.material(dict.fromkeys(
        'software_owner independent limits runtime protected reads spools plan'.split())),RuntimeError,hold)
    base = json.loads(read(8313))['base']
    ordinary={}
    for side,num,index,receiptpin in [('SW01',7931,e.INDEX,e.SW01),('SW02',8734,e.PEER,e.SW02)]:
        data=read(num)
        check(side+' index and receipt',[sha(data),base[side]['receipt_sha256']],[index,receiptpin])
        ordinary[side]={'index':index,'receipt_sha256':receiptpin}
        if side=='SW01':
            host = {k:h for k,b,h in json.loads(data)['modules']}
        else:
            extra = {k:h for h,k in (s.split() for s in data.decode().splitlines())}
    check('independent extras',sorted(set(e.EXTRA)&set(extra)),sorted(e.EXTRA))
    check('two live owners',[host['live_q2.py'],extra['live_q2.py']],[originals[n][1] for n in (8725,8730)])
    check('specific origin',host['holder_o.py'],originals[8726][1])
    order(core,'enter','in_child(', 'ordinary = module(', 'context = material(', 'opener = delayed(', 'return context, opener')
    order(core,'open_events','once.acquire(', 'guard()', "module('attach30j'", 'attach.require_state(', "module('p09_child_events'", 'original.open_events(', 'return attach.child_events(')
    order(peer,'_events', 'result = loaded(raw)', "state.append('loaded')", 'result = origins(raw)', "state.append('origins')", "state == ['loaded','origins']", 'return collect(seed)')
    order(read(9305),'loaded','state == (pid, role', 'open_events(pid, parent, SEED)', "return events['attest_loaded'](raw)")
    order(read(8821),'_enter','_confine(libc,rules)','_denied(row)','_STATE=')
    # No PID impersonation, no kernel policy installation and no service stub.
    pid, ppid = os.getpid(), os.getppid()
    check('local foreground process',ppid>1,True)
    check('guard absent','cl812_limits30h' in sys.modules,False)
    opener = e.delayed(pid,ppid,e.SEED,(),'',(),None,None)
    reject('before guard',lambda:opener(pid,ppid,e.SEED),RuntimeError,hold)
    reject('spent opener',lambda:opener(pid,ppid,e.SEED),RuntimeError,hold)
    reject('wrong member',lambda:e.in_child(pid,ppid,e.SEED+1),RuntimeError,hold)
    direct='plan parent_ids lifetime binding_bytes proof witness journal authority receive_seconds provider take'
    reject('mixed transport',lambda:e.child_fields(dict.fromkeys((direct+' holder').split()),'',(),None),RuntimeError,hold)
    noop=lambda:None
    one=('isolated',1,1)
    def only_root(root):
        return e.bind_spool(lambda a,b:(None,dict(root=root)),(one,),noop)
    take=only_root(one)
    check('same spool',take(None,None)[1]['root'],one)
    reject('spent transfer',lambda:take(None,None),RuntimeError,hold)
    reject('another spool',lambda:only_root(('isolated',1,2))(None,None),RuntimeError,hold)
    # Inert parser fixtures only. No grant, policy, positive answer or target execution.
    policy=b'def packet(pid,ppid,seed): raise LookupError\n'
    callbacks=b'def attest_loaded(raw): raise LookupError\ndef attest_origins(raw): raise LookupError\ndef child_inputs(seed): raise LookupError\n'
    direct_open=b'def open_events(pid,ppid,seed): raise LookupError\n'
    kw=dict(edge=core,attachment=peer,policy=(policy,sha(policy)))
    reject('wrong client pin',lambda:l.prepare(**kw,events=(callbacks,sha(policy))),ValueError,'unbound 30J source')
    for mode,events in [('native',callbacks),('opener',direct_open)]:
        worker=l.prepare(**kw,events=(events,sha(events)))
        node,=ast.parse(worker).body
        check(mode+' shape',(node.name,[a.arg for a in node.args.args]),('child_surface',['pid','ppid','seed']))
        check(mode+' exact peer and host constants',
              [n in [c.value for c in ast.walk(node) if isinstance(c,ast.Constant)] for n in (peer,core)], [True,True])
        full=l.render(manager,worker=worker,worker_sha=sha(worker))
        literals=ast.parse(full).body[:4]
        got={a.targets[0].id:sha(ast.literal_eval(a.value)) for a in literals}
        check(mode+' originals',got,dict(BLOCK=originals[9304][1],ROUTE=originals[8755][1],
              RECEIPT='63b86dad7f53469e8809493a1a415cf14f644b01af01a673cd2b29a57e313d3c',WORKER=sha(worker)))
        check(mode+' same body',full.endswith(read(9305)),True)
        reject(mode+' changed worker',lambda:l.render(manager,worker=worker+b' ',worker_sha=sha(worker)),
               ValueError,'CL812 admission')
    table = dict(kind='ordinary-only',manager=l.MANAGER,edge=l.EDGE,link=sha(glue),attachment=l.ATTACH,
                 limits=e.LIMITS,image=e.NINE,software=ordinary,program=host,
                 oversight={k:extra[k] for k in e.EXTRA},route=originals[8755][1],
                 block=originals[9304][1],body=originals[9305][1],receipt=got['RECEIPT'],
                 missing=['original policy reader','original child event client','independent approval of worker and main'])
    with (here/'PINS.json').open('x',encoding='ascii') as out:
        json.dump(table,out,sort_keys=True,indent=2)
    check('stable checker',sha(Path(__file__).read_bytes()),sys.argv[1])
    print('PASS PC assembly only. No worker, full file, credential or approval emitted.')

if __name__ == '__main__':
    main()
