"""30G new glue. No old executable entry. Fictitious objects in one process."""
from contextlib import redirect_stdout,redirect_stderr
from pathlib import Path
from types import SimpleNamespace as Box
from dataclasses import dataclass
from collections import namedtuple
from typing import NamedTuple
from hashlib import sha256
from unittest.mock import patch
import ast,sys,traceback

D=Path(__file__).absolute().parent
T=D.parents[6]
def eq(tag,got,want):
    print(tag,'expected',want,'observed',got,flush=True)
    if type(got)!=type(want) or got!=want:raise ValueError(tag)
def rejected(tag,func,want):
    try:func()
    except ValueError as err:got=str(err)
    else:got='accepted'
    eq(tag,got,want)

def main():
    codes={}
    for line in (D/'PORTS_G.tsv').read_text('utf8').splitlines()[1:]:
        which,n,rel,h=line.split('\t')
        b=(T/rel).read_bytes()
        eq('C'+n+' original source',sha256(b).hexdigest(),h)
        if rel.endswith('.py'):codes[int(n)]=ast.parse(b)
    eq('correct directory',T==Path.cwd(),True)
    def types_of(n,names,**extra):
        # Import only the records' declarations. None has a method or a data reader.
        names=names.split()
        got=[]
        for node in codes[n].body:
            if isinstance(node,ast.ClassDef) and node.name in names:
                if any(isinstance(k,ast.FunctionDef) for k in node.body):raise ValueError('body')
                got.append(node)
            if isinstance(node,ast.Assign) and ast.unparse(node.targets[0]) in names:
                if ast.unparse(node.value.func)!='namedtuple':raise ValueError('factory')
                got.append(node)
        eq('C%d layouts'%n,len(got),len(names))
        env=dict(__name__='__main__',namedtuple=namedtuple,NamedTuple=NamedTuple,dataclass=dataclass,**extra)
        exec(compile(ast.Module(got,[]),'<record types>','exec'),env)
        return Box(**{k:env[k] for k in names})
    def new(n):
        g=dict(__name__='new_join')
        exec(compile(codes[n],'<new glue>','exec'),g)
        return Box(**g)
    def signature(n,name):
        node=next(k for k in ast.walk(codes[n]) if isinstance(k,ast.FunctionDef) and k.name==name)
        return tuple(k.arg for k in node.args.args+node.args.kwonlyargs)
    eq('Q7 reader contract',signature(8602,'read_inputs'),('target','source','proof','original','index','borrow','actions'))
    eq('common receiver',signature(9148,'returned'),('self','original','packet','base','increment'))
    eq('Q5 contract',signature(8501,'wayformer'),('expected','inventory','lookup'))
    a=new(9201)
    z=new(9202)
    w=types_of(8121,'Key Options Replacement')
    h=types_of(7917,'Contract')
    p=types_of(8602,'Block Past',np=Box(ndarray=object))
    p.wf,p.h,p.route=w,h,object()
    sc=Box(domain='WOMD',model='Wayformer')
    key=w.Key('fake',2,'ego','sample')
    ref=h.Contract(sc.domain,sc.model,.1,21,())
    sm,cm=object(),object()
    def sa(row):raise ValueError('not permitted')
    def ca(row):raise ValueError('not permitted')
    frame=dict(scope=sc,cache_sha256='cache',ordinal=4,window_id='sample',shard_sha256='member',
               history_sha256='history',track_index_to_predict=0,s0_obj_trajs_mask=sm,
               s0_obj_trajs=sa,cand_obj_trajs_mask=cm,cand_obj_trajs=ca)
    r=dict(kind='R',slot=7,candidate=2,object_id='old',candidate_id='incoming')
    obs=dict(scope=sc,ordinal=4,key=key,complete=True,replacements=(r,))
    calls=[]
    def hist(i,wid):
        calls.append(('history',i,wid))
        return frame
    def legal(i,wid):
        calls.append(('R',i,wid))
        return obs
    def read(target,source,proof,original,index,borrow,actions):
        past=borrow(4,'sample')
        eq('mask and scalar route',past==p.Past(sc,'cache',4,'sample','member','history',0,p.Block(sm,sa),p.Block(cm,ca)),True)
        if actions:
            eq('R observation',actions(4,'sample')==w.Options(key,True,(w.Replacement('R',7,2,'old','incoming'),)),True)
        eq('use R only with evidence',actions is not None,proof.legal_basis)
        return ref,('history',),('menu',)
    p.read_inputs=read
    base={}
    def out(original,packet,**kw):
        calls.append('receiver')
        return packet[0] is original is ref and kw['base'] is base and kw['increment'] is None
    endpoint=Box(kind='tuple',target=sc,source=sc,implementation=Box(history=h),route=p.route,
                 proof=Box(legal_basis=True),returned=out)
    with patch.dict(sys.modules,{'wf_past_q7':p}):
        eq('history join',a.historical(endpoint,ref,object(),hist,legal,base=base),True)
        eq('single call',calls,[('history',4,'sample'),('R',4,'sample'),'receiver'])
        rejected('wrong ordinal',lambda:a._past(p,sc,4,'sample',dict(frame,ordinal=3)),'history-link')
        rejected('extra member',lambda:a._past(p,sc,4,'sample',dict(frame,other=None)),'projection')
        rejected('unbound key',lambda:a._options(p,sc,4,'other',obs),'action-link')
        rejected('non-R',lambda:a._options(p,sc,4,'sample',dict(obs,replacements=(dict(r,kind='D'),))),'replacement-only')
        eq('observed empty',a._options(p,sc,4,'sample',dict(obs,replacements=())).replacements,())
        eq('unknown',a._options(p,sc,4,'sample',dict(obs,complete=None,replacements=None)).replacements,None)
        endpoint.proof.legal_basis=False
        calls.clear()
        rejected('unapproved R callback',lambda:a.historical(endpoint,ref,object(),hist,legal),'loan')
        eq('no R evidence',a.historical(endpoint,ref,object(),hist,base=base),True)
        eq('no R read',calls,[('history',4,'sample'),'receiver'])
    c=types_of(8501,'Cells')
    q=types_of(7509,'Held')
    e=types_of(5251,'Header')
    q.need,q.same,q.SEEDS,q.m=a.need,lambda a,b:a==b,('s',),Box(entry29l=e)
    c.q=q
    head=e.Header('example','Wayformer','v','o','draw',(),(),(),None,())
    inventory=q.Held('example','f','cache',{},None,0,(),None,None)
    calls.clear()
    frow=c.Cells('s','F',('windows',8,'actions'),'same','menu',45,'wid',sa)
    jrow=c.Cells('s','J',(9,3,2),'same','menu',45,None,ca)
    def f_at(seed,j):
        calls.append(('F',seed,j))
        return frow
    def j_at(seed,i):
        calls.append(('J',seed,i))
        return jrow
    held=[]
    def recv(expected,inv,lookup):
        held.append(lookup)
        eq('original objects',expected is head and inv is inventory,True)
        left=lookup('s',('windows',8,'actions'))
        right=lookup('s',(9,3,2))
        return left is frow and right is jrow
    def reg():
        return z.Registered(head,inventory,f_at=f_at,j_at=j_at)
    with patch.dict(sys.modules,{'wf_cells_q5':c}):
        c.wayformer=recv
        a24=reg()
        eq('two registered views',a24.receive(),True)
        rejected('consumed',a24.receive,'spent')
        rejected('closed',lambda:held[0]('s',('windows',8,'actions')),'address')
        eq('different ordinals',calls,[('F','s',8),('J','s',3)])
        jrow=c.Cells('s','J',(9,3,2),'wrong','menu',45,None,ca)
        broken=reg()
        rejected('different J key',broken.receive,'J-registration')
        rejected('first failure terminal',broken.receive,'spent')
        c.wayformer=lambda a,b,lookup:lookup('s',(9,3,2))
        rejected('J first',reg().receive,'single-J')
        c.wayformer=lambda a,b,lookup:(lookup('s',('windows',8,'actions')),lookup('s',(9,3,3)))
        rejected('other column',reg().receive,'single-J')
        eq('no unexpected J',calls.count(('J','s',3)),2)
    print('PASS NEW ARGUMENT ROUTING ONLY / NO STORED VALUES OR OLD PROCEDURE')
if __name__=='__main__':
    with (D/'records/check_g.txt').open('x',encoding='utf8',newline='\n') as stream:
        with redirect_stdout(stream),redirect_stderr(stream):
            try:main()
            except BaseException:
                traceback.print_exc()
                sys.exit(1)
