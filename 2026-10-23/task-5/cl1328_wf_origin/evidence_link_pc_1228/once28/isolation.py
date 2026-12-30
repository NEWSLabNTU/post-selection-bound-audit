"""PC proof of exclusion for the exact dormant original-domain candidate. Never enter main or use a real fd."""
import ast,hashlib,os
from pathlib import Path
d=Path(__file__).resolve().parent
def check(k,w,g):
    print(k,'expected',w,'observed',g,file=o,flush=True)
    if not(type(w)==type(g) and w==g):raise SystemExit(2)
def module(name,h):
    text=(d/name).read_bytes()
    check(name,h,hashlib.sha256(text).hexdigest())
    b=text.split(b"<<'WF28_ONLY'\n")[1].split(b'\nWF28_ONLY\n')[0]
    t=ast.parse(b)
    check('main binds constant no external mode',True,b'packet=emit(FixedReader(MODE))' in b and b'self.scope=allowed(mode)' in b and b'need(path in self.scope and path not in self.seen)' in b)
    check('main guarded',True,isinstance(t.body[-1],ast.If))
    t.body.pop()
    ns={'__name__':'isolated_pc'}
    exec(compile(t,'<functions only>','exec'),ns)
    return ns
class NoFilesystem:
    def __init__(self):self.events=0
    def __getattr__(self,k):
        self.events+=1
        raise AssertionError('filesystem attempted')
with (d/'records/isolation.txt').open('x',encoding='utf8',newline='\n') as o:
    a=module('admin_once.sh','600d584fde48b2378b70ff16a5f892e81bebf3a963129b0ad21a7376866f3622')
    b=module('summary_once.sh','914e950288653fcffca53d339e81da14183b7797ece54088eb64e53c4ca08cee')
    check('fixed roles',('IDENTITY','SUMMARY'),(a['MODE'],b['MODE']))
    def private_paths(ns):return {ns['R']+'pool/private/'+k+'_PRIVATE.json' for k in ('CORE','SUPPLEMENT')}
    admin=a['allowed'](a['MODE'])
    summary=b['allowed'](b['MODE'])
    check('exact two additional paths',True,set(summary)-set(admin)==private_paths(b))
    check('no private component',False,any('private' in s.lower() for s in admin))
    check('only admin entries',29,len(admin))
    check('no aggregate decoders in admin',False,any(x in a for x in ('project','SLOTS','visit','mapping')))
    # Invoke actual read precondition. Any lookup of OS operations would fail the check.
    fakeos=NoFilesystem()
    a['os']=fakeos
    x=object.__new__(a['FixedReader'])
    x.scope=admin
    x.seen=set()
    for i,path in enumerate(sorted(private_paths(b))):
        status='not held'
        try:x.read(path)
        except a['Hold']:status='HOLD'
        check('summary only path '+str(i), 'HOLD', status)
    check('reached OS',0,fakeos.events)
    check('entered readers',0,len(x.seen))
    print('PASS functions only. Substitution not evidence of a live run.',file=o)
