"""241-only original supervisor. No retry or recovery entry."""
import json,os,sys,subprocess as sp
from pathlib import Path
from types import SimpleNamespace as NS
from .operator9 import (RUN,REQUEST,CLAIMS,STAGE,EXCLUDED,WLIST,need,sha,wire,fixed,
                       put,private,now,PY,ROOT,identity,check_cpu)
from .worker import worker,reconcile
from .native_exception import matches
HOME=Path('/home/thsxw')
CONTROL=HOME/(RUN+'.control')
ENTRY=HOME/(RUN+'.entry')
OUT=HOME/RUN
OWNER='615cf94d39f93b05851593352552a2f884dae5e74f0aaffd715b7ee1b591813c'
REL=HOME/'cl436_womd_reader/formal_dev35_evo20/bindings/RELEASE.json'
RH='6477f2e2a488012f1b903c19820f81a4f8c277b2538e10da66bfc8ec9e607588'
def read(p):return json.loads(p.read_bytes())
def load(p,d):return json.loads(fixed(p,d))
def scope(grant):
    root=ROOT/'formal_v1'
    stage=fixed(root/'stage0/windows.jsonl',STAGE)
    original=[]
    for i,line in enumerate(stage.splitlines()):
        row=json.loads(line)
        need(row['superset_index']==i)
        original.append(dict(superset_index=i,sid=row['scenario_id'],source_sdc=str(row['sdc_id'])))
    ex=[json.loads(x) for x in fixed(root/'EXCLUDED_INPUT_WINDOWS.jsonl',EXCLUDED).splitlines()]
    # Select only registered locator metadata. No scene, annotation or forecast file.
    text=fixed(REL,RH).decode()
    import re
    token,=re.finditer(r'"locators"\s*:\s*\{',text)
    loc,_=json.JSONDecoder().raw_decode(text,token.end()-1)
    need(len(original)==len(loc)==5867 and len(ex)==9)
    need(all(x['sid']==loc[x['sid']]['scenario_id'] and x['source_sdc']==str(loc[x['sid']]['sdc_id']) for x in original))
    chosen={r['superset_index']:loc[r['scenario_id']] for r in ex}
    return NS(original=original,excluded=ex,locations=chosen,source_sha={i:r['sha256'] for i,r in chosen.items()},
              private_parent=HOME,owner_sha=OWNER,review_sha=grant['review'])

class Parent:
    def __init__(self,g):
        self.g=g
    def original_scope(self,*args):
        need(args==(RUN,REQUEST,CLAIMS,STAGE,EXCLUDED,WLIST))
        self.s=scope(self.g)
        return self.s
    def authenticated_originals(self,s,pid):
        return s is self.s and pid==os.getpid() and read(CONTROL/'outer.json')['pid']==os.getppid()
    def verify_locked_origin(self,s,build,stamps):
        rows=[]
        for i,v in sorted(s.locations.items()):
            p=Path(v['path'])
            dev,ino,size,mt,ct=identity(p)
            need(stamps[i]==(dev,ino,size,mt,ct) and p.resolve(strict=True)==p)
            rows.append([i,v['scenario_id'],str(p),[dev,ino,size,ct,mt],v['sha256']])
        need(len(rows)==9 and sha(wire(rows))==self.g['source_commit'])
        self.build=build
        return True
    def recheck_locked_origin(self,s,stamps):
        return self.verify_locked_origin(s,self.build,stamps)
    def claim_original_once(self,s,run,build,pid):
        need(s is self.s and run==RUN and pid==os.getpid() and build==self.build)
        put(CONTROL/'claim.json',dict(run=RUN,pid=pid,time=now(),build=build,grant=sha(wire(self.g))))
        return True
    def failed(self,count,n,reason,end):
        put(CONTROL/'hold.json',dict(count=count,verified=n,reason=reason,end=end))
    def keep_admin_only(self,row):
        put(CONTROL/'admin.json',row)
        return True
    def original_child(self,run,p):
        return run==RUN and p is self.child
    def keep_raw_once(self,run,pid,rc,time):
        put(CONTROL/'raw.json',dict(run=run,pid=pid,rc=rc,time=time))
        return True
    def authenticated_admin(self,run,pid):
        return read(CONTROL/'admin.json')
    def match_private_receipts_once(self,r):
        c=read(CONTROL/'claim.json')
        need(c['pid']==r['pid'] and c['grant']==sha(wire(self.g)) and c['build']==r['build'])
        a=load(OUT/'start.json',r['start'])
        end=load(OUT/'end.json',r['end'])
        index=load(OUT/'exceptions.json',r['evidence'])
        need(a['pid']==end['pid']==r['pid'] and a['build']==r['build'] and a['run']==end['run']==RUN)
        need(end['inner_complete'] is True and end['reason'] is None and not end['unresolved'])
        need(end['attempted']==end['returned']==end['completed_in_checker']==9 and end['scoring_reads']==0)
        need(end['start']==index['start']==r['start'] and end['evidence']==r['evidence'])
        need(end['verified']==index['rows'] and len(index['rows'])==len(a['files'])==9)
        seen={}
        for j,h in enumerate(end['verified']):
            x=load(OUT/('verified_%02d.json'%j),h)
            i=x['superset_index'];sid=x['sid'];v=x['event'];f=a['files'][j]
            need(x['start']==r['start'] and i==f['index'] and Path(f['path']).name.endswith('_'+sid+'.pkl'))
            seen[i,sid]=v
            need(matches(dict(sid=sid,native_exception=v),i,expected_build=r['build'],original_rows=seen))
        return len(seen)==9

def run(role,gh):
    check_cpu()
    for d in (HOME,CONTROL,ENTRY):private(d)
    g=load(CONTROL/'grant.json',gh)
    need(g['run']==RUN and g['owner']==OWNER and g['request']==REQUEST and g['claims']==CLAIMS)
    for name,h in load(ENTRY/'FILES.json',g['files']).items():fixed(ENTRY/name,h)
    need(Path.cwd()==CONTROL and os.getuid()==1000090)
    a=Parent(g)
    if role=='worker':
        worker(a)
        return
    need(role=='outer')
    put(CONTROL/'outer.json',dict(pid=os.getpid(),time=now(),grant=gh))
    a.child=sp.Popen([PY,'-B','-s',str(ENTRY/'main.py'),'worker',gh],close_fds=True)
    r=reconcile(a,a.child)
    put(CONTROL/'complete.json',r)
