from pathlib import Path
import ast,io,json,sys,hashlib,stat,re
from types import SimpleNamespace as NS
from copy import deepcopy
from dataclasses import replace
D=Path(__file__).resolve().parent
sys.path.insert(0,str(D))
def ck(name,x,y):
    print(name,'observed',x,'expected',y,flush=True)
    if x!=y:raise AssertionError(name)
def reject(why,action):
    msg='accepted'
    try: action()
    except (ValueError,RuntimeError) as e:msg=str(e)
    ck(why,msg,why)

shell=(D/'REQUEST_241_NDP_ADMIN.sh').read_text('utf8')
ck('device first',shell.splitlines()[0],'nvidia-smi --help >/dev/null 2>&1 || exit 71')
ck('no embedded digest',re.search(r'[a-fA-F0-9]{64}',shell) is None,True)
ck('no opaque code',all(x not in shell for x in ('base64','eval(','exec(','pickle','importlib')),True)
# Extract only embedded definitions. No shell, network or host actions.
tree=ast.parse(shell.split("<<'PY'\n",1)[1].rsplit('\nPY',1)[0])
space=dict(json=json,re=re,stat=stat)
exec(compile(ast.Module(body=[x for x in tree.body if isinstance(x,(ast.Assign,ast.FunctionDef))],
                        type_ignores=[]),'<admin>','exec'),space)
host=space['host']
client='10.0.0.1 22 10.4.42.241 22'
ck('host',host(client,12,12,'thsxw'),None)
reject('host',lambda:host(client.replace('241','242'),12,12,'thsxw'))
reject('account',lambda:host(client,12,12,'other'))
class Tree:
    O_DIRECTORY,O_NOFOLLOW,O_RDONLY,O_NONBLOCK=1,2,4,8
    def __init__(self,link):
        self.link=link
        self.seen=[]
    def open(self,path,flags,dir_fd=None):
        if flags!=7 or ((path=='/')!=(dir_fd is None)):raise AssertionError('unsafe component')
        if path==self.link:raise RuntimeError('link')
        self.seen.append(path)
        return len(self.seen)
    def close(self,fd):pass
    def stat(self,name,dir_fd,follow_symlinks):
        if follow_symlinks:raise AssertionError('follow')
        return NS(st_mode=stat.S_IFREG,st_dev=1,st_ino=2,st_size=3,st_mtime_ns=4)
space['os']=Tree(None)
ck('components',space['observe']('/test/base/member',False),(1,2,3,4))
ck('no leaf open',space['os'].seen,['/','test','base'])
space['os']=Tree('base')
reject('link',lambda:space['observe']('/test/base/member',False))
reject('scope',lambda:space['observe']('/test/base/member',True))
def check_admin(case):
    refs={}
    entries=[]
    for i,k in enumerate(space['KEYS']):
        stem='ndpnet_'+k
        refs[k]=dict(manifest=stem+'.manifest.json',manifest_sha='a'*64,payload='b'*64,
                     checkpoint=str(i)*64,S0_F0_sha='c'*64)
        entries.append(dict(seed=int(k),manifest=stem+'.manifest.json',file=stem+'.bin',
                   manifest_sha256='a'*64,sha256='b'*64,bytes=9676711982,manifest_bytes=10))
    if case=='digest':entries[1]['sha256']='d'*64
    if case=='path':entries[0]['file']='../other'
    calls=[]
    def read(path,body):
        calls.append((path,body))
        if body:
            if path==space['REF']:return refs
            if path==space['MARK']:return dict(model='ndpnet',verified=True,files=entries)
            raise AssertionError('extra content')
        return (1,1 if case=='alias' else len(calls),9676711982 if path.endswith('.bin') else 10,1)
    result=space['inspect_pair'](read)
    return result,len(calls),sum(c[1] for c in calls)
ck('two admin only',check_admin(''),('NDP_ADMIN_ONLY pair=2 seeds=3 metadata=9',11,2))
for case,why in [('digest','binding'),('path','names'),('alias','alias')]:
    reject(why,lambda:check_admin(case))

import single_n as n
o,link,ctx,teacher=n.load()
ck('bound fit',teacher is sys.modules['fit_n_final'].teacher,True)
ck('supervisor stages',len(ctx.job.control.LABELS),19)
ck('single worker',ctx.name,'NDPNet')
reject('fresh-owner',n.load)
b=n.Budget('NDPNet',7,1024)
ck('budget structure only',n.resources(b),None)
for change in (dict(workers=2),dict(tree_rss_bytes=0),dict(deadline_seconds=0)):
    reject('resource-budget',lambda:n.resources(replace(b,**change)))
import reader_n as q
import preflight_n as pf
import ndp_m as m
import numpy as np
path=D.parent/'29n/verify_n.py'
raw=path.read_bytes()
ck('old builder only',hashlib.sha256(raw).hexdigest(),'79b88ba489b4f70a037f10d79282b37b29cd083e8fd6d07a656f7e1ac9af3e6b')
names={'sha','enc','pin','body','Handle','fixture'}
nodes=[x for x in ast.parse(raw).body if isinstance(x,(ast.ClassDef,ast.FunctionDef)) and x.name in names]
exec(compile(ast.Module(body=nodes,type_ignores=[]),str(path),'exec'),globals())
seen=[]
f,entries,e,view,fetch,ref=fixture('',seen,[],[])
cap=NS(open_member=fetch,counts=lambda:dict(members={k:seen.count(k) for k in seen},
       unlisted=0,label_calls=0,reservations=0,usage_delta=0))
audit=o.Opens({k:v['sha256'] for k,v in e['members'].items()},cap)
expected=replace(view)
read=n.ReadOnce(lambda:o.project(e['refs'],entries,expected,audit,e['support_sha'],ref))
proj,out=link.adapt(ctx,*read())
ck('external view identity',out is expected and proj.view==out and proj.view is not out,True)
reject('one-read',read)
reject('view',lambda:link.adapt(ctx,proj,replace(expected,pins=expected.pins[::-1])))
ck('only one set',(len(seen),len(set(seen))),(9,9))
ck('train packet binding',tuple(ctx.job.f.w.ORDER)[0][0],'AB')
print('RESULT: PASS')
