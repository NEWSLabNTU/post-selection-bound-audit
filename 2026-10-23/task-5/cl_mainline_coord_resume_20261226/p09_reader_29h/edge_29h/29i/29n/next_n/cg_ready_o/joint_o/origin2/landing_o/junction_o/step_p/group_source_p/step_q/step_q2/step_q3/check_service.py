"""No socket, service start, authority, data or archive. Check only new local semantics."""
import json,sys
from pathlib import Path
here=Path(__file__).resolve().parent
sys.path[:0]=[str(here),str(here.parent),str(here.parents[1]),str(here.parents[3]),str(here.parents[8])]
import vault_q3 as v
s=v.s
w=s.wire
h=lambda n:s.digest(w(n))
scope={'example':True}


def check(label,got,want):
    print(label,'observed',got,'expected',want,flush=True)
    if got!=want:raise AssertionError(label)


def reject(label,fn,want):
    try:fn()
    except s.Hold as exc:got=str(exc)
    else:got='accepted'
    check(label,got,want)


def main():
    receipt=dict(scope=scope,pid=11,output_sha256=h(3))
    body=dict(entry=h(1),identity=[1,2,3,4,5],receipt=receipt)
    for n,(role,op,pid,args) in enumerate([
        ('vault',v.LEASE,11,dict(entry=h(1),permit=h(2))),
        ('vault',v.MOVE,11,body),
        ('observer',v.REVOKED,12,dict(first={},pid=11)),
        ('vault',v.STORE,12,dict(receipt=dict(receipt,exit=0),match={})),
        ('observer',v.STORED,12,dict(archive=h(7)))]):
        req=dict(version='CG_DEV_ONLY_2',role=role,op=op,nonce=h(n),pid=pid,scope=scope,body=args)
        raw=w(req)
        check(op+' shape',v.packet(raw,scope,pid,op)==(h(n),args),True)
        reject(op+' other role',lambda:v.packet(w(dict(req,role='control')),scope,pid,op),'envelope')
    fictional=dict(lease=h(6),identity=body['identity'],receipt=receipt,writes=1,readbacks=1,
                    handles_closed=True,writer_blocked=True,readback_sha256=h(3))
    check('one readback',v._unique(fictional,h(6),body),None)
    for k,value in [('writes',2),('readbacks',2),('handles_closed',False),('writer_blocked',False),
                    ('readback_sha256',h(4)),('identity',[1,2,3,4,0])]:
        reject(k,lambda:v._unique(dict(fictional,**{k:value}),h(6),body),'unique readback')
    stub=dict(request=h('offline'),result={'fixture':True})
    check('response link',json.loads(v.response(w('offline'),stub))==
          dict(request=h('offline'),accepted=True,result=dict(fixture=True,event=h(stub))),True)
    reject('different bytes',lambda:v.response(w('other'),stub),'response binding')
    work=here/'records'/'synthetic'
    work.mkdir()
    st=work.stat()
    root=s.Root(str(work),st.st_dev,st.st_ino)
    name='fixture'
    row=dict(op='sample',actor=11,scope=scope,entry=h(1))
    check('journal',v._journal(root,name+'.done',row),h(row))
    check('predecessor',v._previous(root,name,scope,h(1),'sample',11)==(row,h(row)),True)
    v._journal(root,name+'.failed',{'fiction':True})
    reject('prior failure',lambda:v._previous(root,name,scope,h(1),'sample',11),'prior failure')
    print('LOCAL SERVICE SHAPES ONLY',flush=True)


if __name__=='__main__':
    main()
