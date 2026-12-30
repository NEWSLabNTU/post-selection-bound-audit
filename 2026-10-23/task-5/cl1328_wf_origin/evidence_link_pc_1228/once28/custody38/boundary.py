"""New boundary only. No wrapper import, channel, number query, actual custody or real supplier."""
from pathlib import Path
from hashlib import sha256
from types import SimpleNamespace
import contextlib,io,ast,json,subprocess,sys
d=Path(__file__).resolve().parent
root=d.parent
def check(label,want,got):
    print(label,'expected',want,'observed',got,file=f,flush=True)
    if type(want)!=type(got) or want!=got:raise SystemExit(2)
def pinned(p,h):
    b=p.read_bytes()
    check(p.name,h,sha256(b).hexdigest())
    return b
def definitions():
    flow={}
    b=pinned(d/'flow38.py','26003a729b45261aca6fe35d0ff8bdf56d1fae5dfe14635c61fb8f9dd3e0f607')
    exec(compile(b,'<flow-only>','exec'),flow)
    v=SimpleNamespace(**flow)
    src=pinned(root/'summary_once.sh',v.REQ)
    tree=ast.parse(src.split(b"<<'WF28_ONLY'\n")[1].split(b'\nWF28_ONLY\n')[0])
    check('no launch',True,isinstance(tree.body[-1],ast.If) and isinstance(tree.body[-1].test,ast.Compare)
          and tree.body[-1].test.comparators[0].value=='__main__')
    tree.body.pop()
    ns={'__name__':'synthetic_only'}
    exec(compile(tree,'<fixed definitions>','exec'),ns)
    pc={}
    b=pinned(root/'pc_receipt.py','0cf4a85196fafa0435d27a66555fb334903d9c78400192fc679fab6b017c8728')
    exec(compile(b,'<inspector>','exec'),pc)
    check('definition identity',(v.OP,v.JOB,'SUMMARY',906),(ns['THREAD'],ns['RUN'],ns['MODE'],len(ns['SLOTS'])))
    snap=pinned(root/'records/readiness37.txt','6d353c222c84d2133e5635d4fdc5dd778c78400d726f07758797a6e8698e1fe9')
    return v,src,ns['validate'],pc['inspect_once'],json.loads(snap.splitlines()[29])

class Memory:
    def __init__(self,case):
        self.case=case
        self.t=dict.fromkeys(v.FLAGS,True)
        self.t.update(scope=v.SCOPE,n=4,principal='fake-user',lease='example-only')
        self.calls=self.created=self.final=self.checker=0
        self.outputs={};self.pub=None;self.outer=None;self.spent=False
        self.arena=[];self.writes=[];self.seen=set();self.name='0004_'+v.HOST
    def current(self):
        x=dict(self.t)
        if self.case=='slot' and self.created:x['lease']='different'
        return x
    def safe_parent(self):
        return self.case!='public_sink'
    def numbers(self):
        # Not real numbers. A nonconsecutive but unused count+1 is acceptable.
        return [1,3,4 if self.case=='same_number' else 7]
    def prior_numbers_excluding_own_id(self,i):
        assert i=='node:'
        return [1,3,4] if self.case=='foreign_after' else self.numbers()
    def reserve_new(self,lease,n,sid,names):
        assert self.created==0 and n==4 and lease=='example-only' and names==v.NAMES and sid=='fake-user'
        self.created+=1
        return self
    def names(self):
        return v.NAMES
    def info(self,k):
        item=dict(kind='file' if k else 'dir',owner='fake-user',id='node:'+k,links=1,
            aces=(('ALLOW','fake-user','FULL','NONE' if k else 'OI|CI'),),protected=True,
            bound_parent=True,not_reparse=True,canonical=True,handle_pinned=True,non_inheritable=True)
        if not k and self.case=='old_grant':
            item['aces']+=tuple(('ALLOW',a['who'],'READ','OI|CI') for a in old['rule_summary']
                                if a['effect']=='Allow' and a['to_file'] and a['read_data'] and a['who'] in ('users','authenticated_users'))
        if k=='stdout.txt':
            if self.case=='extra_read':item['aces']+=(('ALLOW','not-owner','READ','NONE'),)
            if self.case=='inherited':item['protected']=False
            if self.case=='owner':item['owner']='not-owner'
            if self.case=='link':item['links']=2
            if self.case=='redirect':item['not_reparse']=False
            if self.case=='replaced' and self.calls:item['id']='another-node'
        return item
    def empty(self,k):return not self.outputs.get(k)
    def write_flush_once(self,k,b):
        assert k in v.NAMES and k not in self.writes
        self.writes.append(k)
        if k=='stderr.txt' and self.case=='write_error':raise OSError('synthetic')
        self.outputs[k]=b
    def read_same_handle(self,k):return self.outputs[k]
    def consume_once(self,lease,n,ids):
        assert not self.spent and not self.calls
        self.ids=ids;self.spent=True
        return True
    def holds(self,lease,ids):return self.spent and lease=='example-only' and ids==self.ids
    def append_admin_once(self,b):
        assert self.pub is None
        if self.case=='public_break':return False
        self.pub=b
        return True
    def record_outer_once(self,lease,n,rc):
        assert self.outer is None
        self.outer=rc
        return True
    def committed_once(self,lease,n):
        v.must(self.pub is not None)
        if self.case=='wrong_box':self.name='0003_'+v.HOST
        return self,self.ids
    def admin_matches(self,lease,b):
        return self.pub==b and self.case!='wrong_admin'
    def finalize_once(self,lease,n,ids):
        self.final+=1
        assert ids==self.ids and self.final==1
        return True
    def inspector(self,*args):
        self.checker+=1
        return inspect(*args)

    def fake_runner(self,argv,*,stdin,stdout,stderr,check):
        assert argv==('memory-only',) and check is False
        assert stdin==stdout==stderr==subprocess.DEVNULL
        rc=0
        try:
            box,ids=v.prepare(self,self.t,source)
            assert self.spent and not self.calls
            self.calls+=1
            # A memory sentinel traverses both wrapper output paths without reaching console or disk.
            so,se=packet,(b'error-canary' if self.case in ('write_error','two_streams') else b'')
            child={'inner_fail':41,'late':'timeout','two_streams':255}.get(self.case,0)
            meta=dict(n=4,host=v.HOST,start='2000-01-01T00:00:01+08:00',end='2000-01-01T00:00:02+08:00',
                      request_sha256=v.REQ,rc=child,stdout_sha256=v.digest(so),stderr_sha256=v.digest(se))
            v.deposit(self,self.t,box,ids,meta,so,se)
            if self.case=='outer_fail':rc=7
        except v.Hold:
            rc=1
        return SimpleNamespace(stdout=None,stderr=None,returncode=rc)

def trial(case,state,created,calls,outer,public,checked):
    s=Memory(case)
    if case in v.FLAGS:s.t[case]=False
    stdout=io.StringIO();stderr=io.StringIO()
    with contextlib.redirect_stdout(stdout),contextlib.redirect_stderr(stderr):
        try:
            rc=v.outer(('memory-only',),('memory-only',),s.fake_runner,subprocess.DEVNULL)
            decision=v.finish(s,s.t,source,rc,s.inspector,validate)
        except v.Hold:decision=('HOLD',False)
    check(case, (state,created,calls,outer,public,checked,int(state=='RESTRICTED_WIRE_ONLY'),True,True),
        (decision[0],s.created,s.calls,s.outer,s.pub is not None,s.checker,s.final,
         stdout.getvalue()==stderr.getvalue()=='',s.spent==(calls==1)))
    if not calls:
        check(case+' no private outputs',[],sorted(set(s.outputs)-{'request.txt'}))
    if s.pub is not None:
        m=json.loads(s.outputs['meta.json'])
        check(case+' audit split',True,
              s.pub==v.line({k:m[k] for k in ('n','host','start','end','rc')})
              and all(m[k].encode() not in s.pub for k in ('stdout_sha256','stderr_sha256','request_sha256'))
              and s.outputs['index.jsonl']==v.line(m) and s.outputs['stdout.txt']==packet
              and s.outputs['request.txt']==v.win(source.decode()) and b'error-canary' not in s.pub)
    if case=='success':
        check('available in fixture',True,decision[1])
    if case in ('inner_fail','late','two_streams'):
        check(case+' original exit',{'inner_fail':41,'late':'timeout','two_streams':255}[case],json.loads(s.outputs['meta.json'])['rc'])
    if case=='two_streams':check('both retained',True,s.outputs['stderr.txt']==b'error-canary' and s.outputs['stdout.txt']==packet)
    if case=='write_error':
        check('partial retained once',True,set(s.outputs)==set(v.NAMES)-{'stderr.txt'} and s.writes.count('stderr.txt')==1)
    if case=='replaced':check('no writes after replacement',['request.txt'],s.writes)
    return 1

def main():
    global v,source,validate,inspect,old,packet
    v,source,validate,inspect,old=definitions()
    check('file SHA bound',True,v.REQ=='914e950288653fcffca53d339e81da14183b7797ece54088eb64e53c4ca08cee')
    data=dict(mode='SUMMARY',downstream_release=False,rows=[['VALUE',1]]+[['MISSING'] for _ in range(905)])
    packet=(json.dumps(data,sort_keys=True,separators=(',',':'))+'\n').encode('ascii')
    print('Expected/observed tuple = status, fresh memory box, channel calls, wrapper rc recorded, public index, inspector calls, finalized, silent, consumption matches',file=f)
    count=trial('success','RESTRICTED_WIRE_ONLY',1,1,0,True,1)
    for k in v.FLAGS:count+=trial(k,'HOLD',0,0,None,False,0)
    for k in ('same_number','public_sink'):count+=trial(k,'HOLD',0,0,1,False,0)
    for k in ('old_grant','extra_read','inherited','owner','link','redirect','slot','foreign_after'):
        count+=trial(k,'HOLD',1,0,1,False,0)
    for k in ('replaced','write_error','public_break'):count+=trial(k,'HOLD',1,1,1,False,0)
    for k in ('wrong_box','wrong_admin','inner_fail','late','two_streams'):
        count+=trial(k,'HOLD',1,1,0,True,0)
    count+=trial('outer_fail','HOLD',1,1,7,True,0)
    check('memory scenarios',30,count)
    print('PASS memory boundaries only. No OS security operation or remote request.',file=f)
if __name__=='__main__':
    with (d/'records/boundary.txt').open('x',encoding='utf8',newline='\n') as f:
        main()
