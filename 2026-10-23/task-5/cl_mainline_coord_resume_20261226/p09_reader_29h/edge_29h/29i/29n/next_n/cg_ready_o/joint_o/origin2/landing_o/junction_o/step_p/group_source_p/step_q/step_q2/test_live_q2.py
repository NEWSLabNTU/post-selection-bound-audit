"""Pure synthetic messages. Do not invoke a process, install, socket, holder or launcher."""
from pathlib import Path
import ast, inspect, json, sys
here=Path(__file__).resolve().parent
sys.path[:0]=[str(here),str(here.parent),str(here.parents[2]),str(here.parents[7])]
import live_q2 as live
import software_q2 as sw
s=live.s
w=s.wire
h=lambda i:s.digest(w(i))


def check(label,got,want):
    print(label,'observed',got,'expected',want,flush=True)
    if got!=want: raise AssertionError(label)


def reject(label,fn,why):
    try:fn()
    except (s.Hold, ValueError) as exc:actual=str(exc)
    else:actual='accepted'
    check(label,actual,why)


def main():
    seed=s.SEEDS[0]
    target=w(dict(batch='example',seed=seed,issue='sample',pid=123,
                  plan_sha256=h(1),binding_sha256=h(2)))
    proof=dict(generation=h(3),basis=h(4),keys=h(5),receipt=h(6),
               pins=dict(roster=h(7),columns=h(8),projection=h(9)))
    summary=w(dict(source=h(4),seed=seed,generation=h(3),pins=proof['pins'],
                   keys_sha256=h(5),windows=2915,manifest=h(10)))
    ready=live.message(target,h(11),summary,proof,321)
    pins=dict(address=target,entry=h(11),summary=summary,source_pid=321,
              token=None,key=None,root=None,source_ids=None,attestor=None)
    check('ready projection',ready==w(dict(address=json.loads(target),entry=h(11),source_pid=321,
          summary_sha256=s.digest(summary),proof_sha256=h(proof))),True)
    def receive(p=pins,pr=proof):
        return live.receive_pins(target,h(11),pr,ready,p)
    check('original fields',receive() is pins,True)
    reject('different peer',lambda:receive(dict(pins,source_pid=322)),'ready mismatch')
    reject('changed entry',lambda:receive(dict(pins,entry=h(12))),'private handoff')
    reject('different keys',lambda:receive(pr=dict(proof,keys=h(13))),'ready commitment')
    scope={'fixture':1}
    sealed=dict(pid=123,scope=scope)
    complete=dict(sealed,exit=0)
    for op,pid,r in [('withdraw_first',123,sealed),('archive_once',234,complete)]:
        body=dict(receipt=r)
        msg=w(dict(version='CG_DEV_ONLY_2',role='vault',op=op,nonce=h(14),pid=pid,
                   scope=scope,body=body))
        def decode(peer):
            return live.vault_body(msg,scope=scope,peer_pid=peer,operation=op)
        check(op+' routing',decode(pid)==body,True)
        reject(op+' wrong peer',lambda:decode(pid+1),'vault envelope')
    args=dict(scope=scope,sealed=sealed,closed=dict(complete,accepted=True),
              observed=dict(entry=h(11),pid=123,exit=0),
              reservation=dict(entry=h(11),projection=h(12)),
              first=dict(entry=h(11),object=h(13),lock=h(14),receipt=h(sealed)),
              matched=dict(events=dict(control=h(15),observer=h(16)),confirmation=h(17),
                           receipt=h(complete)),
              archived=dict(archive=h(18),confirmation=h(19),sha256=h(complete)),
              archive=dict(scope=scope,receipt=h(complete)),commit=h(20))
    check('postcondition',live._after(**args),None)
    for field,value,why in [('observed',dict(args['observed'],pid=124),'observed exit'),
                            ('closed',dict(complete,accepted=False),'closure'),
                            ('archive',dict(scope=scope,receipt=h(sealed)),'archive closure')]:
        reject(field,lambda:live._after(**dict(args,**{field:value})),why)
    check('software only',len(sw.PINS),20)
    check('manifest text',sw.LIST.splitlines(),(here/'MODULES_Q2.sha256').read_text('ascii').splitlines())
    raw=(here/'live_q2.py').read_bytes()
    check('pinned module',sw.verified('live_q2.py',raw)==raw,True)
    reject('changed byte',lambda:sw.verified('live_q2.py',raw[:-1]+bytes([raw[-1]^1])),'module pin')
    fields=set(inspect.signature(live.parent).parameters)
    check('parent inputs',sorted(fields),sorted('plan seed loader watch lifetime grace prepared prior accepted original_code review_bytes channels'.split()))
    parent=ast.parse(inspect.getsource(live.parent)).body[0]
    check('finish after supervisor',isinstance(parent.body[-4],ast.Assign) and
          ast.unparse(parent.body[-4].value.func)=='run.supervise' and
          ast.unparse(parent.body[-2].value.func)=='finish',True)
    print('OFFLINE MESSAGE AND SOFTWARE CHECK ONLY',flush=True)


if __name__=='__main__':
    main()
