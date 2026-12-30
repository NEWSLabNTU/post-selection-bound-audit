"""Only this PC fixture. No application request, release ticket, SSH executable or historical log.
The only two process images are local Python with fixed, pinned paper-only code."""
import ast,json,sys,traceback
from hashlib import sha256
from contextlib import ExitStack
from pathlib import Path
from types import SimpleNamespace
D=Path(__file__).resolve().parent
T=Path('D:/Codex/2026-10-23/task-5')
S=D.parent/'evidence_link_pc_1228/once28'
def check(key,w,g):
    print(key,'expected',w,'observed',g,file=f,flush=True)
    if type(w)!=type(g) or w!=g:raise ValueError(key)
def pin(p,h):
    b=p.read_bytes()
    check(p.name+' PC code or synthetic source',True,p.resolve(strict=True)==p and sha256(b).hexdigest()==h)
    return b
def module(name,b):
    ns={'__name__':'pc41_text_only','__file__':str(D/name)}
    exec(compile(b,name,'exec'),ns)
    return SimpleNamespace(**ns)
def load():
    global api,One,nt,req,script,img,read,validate
    check('workspace',True,D==T/'cl1328_wf_origin/custody_pc41')
    check('local Windows Python',True,sys.platform=='win32' and bool(sys.flags.isolated and sys.dont_write_bytecode))
    api=module('supervisor41_final.py',pin(D/'supervisor41_final.py','990f687a81f9fbbb6d2c494005bf95a753b112c7f27f5d5e67e4b39e40249703'))
    One=module('parent41_final.py',pin(D/'parent41_final.py','57a26a0a966338d0f80cdfefe77e057d58d69f7bd0925c6936cde723490e1070')).One
    nt=api.native(pin(D.parent/'custody_probe39/handles39.py',api.NT))
    req=pin(D/'paper_note.txt','6541403cd94dca0c7bdd6cffb4fee1ea9a81ea7348f7405b7db72ae6f80fd70e')
    script=str(D/'paper_note.txt')
    writer=pin(D/'writer41.py',api.WRITER)
    demo=pin(D/'paper41.py','afe623ae906717b0e139420ad1c44f701744179c6c858ed64dc404c4a125be03')
    img=writer+b'\n'+demo
    ast.parse(img)
    check('only local stand-in',True,b'ssh' not in writer and b"'ssh'" not in demo and api.sha(req)!=api.REQ)
    read=module('pc_receipt.py',pin(S/'pc_receipt.py',api.READER)).inspect_once
    # Only the old Python definitions for the immutable column contract. Never run main.
    src=pin(S/'summary_once.sh',api.REQ)
    tr=ast.parse(src.split(b"<<'WF28_ONLY'\n")[1].split(b'\nWF28_ONLY\n')[0])
    check('entry excluded',True,isinstance(tr.body[-1],ast.If) and tr.body[-1].test.comparators[0].value=='__main__')
    tr.body.pop()
    ns={'__name__':'fixture_format_only'}
    exec(compile(tr,'<same-slot-definitions>','exec'),ns)
    check('same validator mode and width',('SUMMARY',906),(ns['MODE'],len(ns['SLOTS'])))
    validate=ns['validate']
    check('original validator local paper only',True,validate([['MISSING'] for _ in ns['SLOTS']]))
def rejection(name,code,fn):
    try:fn()
    except api.Hold as e:got=e.args[0]
    except PermissionError as e:
        if e.args!=('other invocation',):raise
        got='DIFFERENT_CALL'
    else:got='NOT_REJECTED'
    check(name,code,got)
class PaperIssuer:
    def __init__(self,t,subject):
        self.serial=api.wire(t)
        self.key=subject
        self.started=self.done=0
    def consume_once(self,k,serial,ids,pid,digest):
        if k is not self.key or self.started or self.serial!=serial or pid<=0 or len(ids)!=11:return False
        check('in-flight re-entry denied',False,self.one.begin(k,serial))
        self.proof=(serial,ids,pid,digest)
        self.started+=1
        return True
    def record_once(self,k,p,result):
        if k is not self.key or self.done or p!=self.proof or result!='RESTRICTED_WIRE_ONLY':return False
        self.done+=1
        return True
def make(name,root,sid,n=1):
    mode='PAPER41_'+name
    t=dict(host=api.HOST,account='paper',n=n,request=api.sha(req),image=api.sha(img),script=script,
           base=api.ORIGINAL,reader=api.READER,job='paper-only',operator='paper-owner',
           kind='SUMMARY',purpose='paper-only',instance=mode,once='synthetic_'+name,root=api.ident(nt,root))
    k=object()
    issuer=PaperIssuer(t,k)
    one=One(k,issuer.serial,sid,issuer)
    issuer.one=one
    return issuer,one,k,t
def positive_and_origin(root,alternate,sid):
    p,a,k,t=make('FULL',root,sid)
    def pre(packet=p.serial,who=k,origin=root,data=req,mode=t['instance']):
        return api.source(a,who,packet,origin,nt,data,img,script,mode)
    rejection('different source on same account','DIFFERENT_CALL',lambda:pre(who=object()))
    rejection('one wrong order member','SOURCE',lambda:pre(packet=api.wire(dict(t,purpose='other'))))
    rejection('other instance rejected','INSTANCE',lambda:pre(mode='PAPER41_ELSE'))
    rejection('changed request bytes','BYTES',lambda:pre(data=req+b'!'))
    rejection('different held ancestor','ANCESTOR',lambda:pre(origin=alternate))
    p2,a2,k2,t2=make('BADNUMBER',root,sid,2)
    rejection('invalid native number','NUMBER',lambda:api.source(a2,k2,p2.serial,root,nt,req,img,script,t2['instance']))
    check('no precheck live or fixture issuance',(0,0,'idle','idle'),(p.started,p2.started,a.state,a2.state))
    observed=[]
    def inspector(n,h,outer,mode,data,meta,out,err,valid):
        # Only from the supervisor after wait, before its originals are closed.
        check('bound number input and authentic outer',(1,True,0,'SUMMARY'),(n,h==api.sha(req) and data==req,outer,mode))
        check('positive exact original inner, empty error stream',(0,True),(json.loads(meta)['rc'],err==b''))
        check('every item is an invented placeholder',True,json.loads(out)['rows']==[['MISSING']]*906)
        observed.append(True)
        return read(n,h,outer,mode,data,meta,out,err,valid)
    got=api.supervise(nt,root,a,k,p.serial,req,img,script,t['instance'],inspector,validate)
    check('retained full index request streams, no echo, same 11 objects, one receipt',
        ('RESTRICTED_WIRE_ONLY','closed',1,1,1),(got,a.state,p.started,p.done,len(observed)))
    check('same instance same n cannot be used again',False,a.begin(k,p.serial))
    check('signed proof cannot close twice',False,a.close_once(k,p.proof[1],got))
    check('no second close or issue',(1,1),(p.done,p.started))
def negative(name,root,sid,label,outer,inner,code):
    p,a,k,t=make(name,root,sid)
    t=api.source(a,k,p.serial,root,nt,req,img,script,t['instance'])
    check(name+' owner and reservation',(True,True),(a.is_owner(k,sid,nt),a.begin(k,p.serial)))
    with ExitStack() as stack:
        v=api.Vault(nt,stack,root,sid,label,t)
        ids=tuple(v.ids)
        wait=api.send_once(nt,v,a,k,t,req,img)
        check(name+' actual wrapper exit and echo',(outer,0,0),wait[:3])
        rc,raw,out,err=api.inner_audit(v,req,t)
        check(name+' inner raw rc and unchanged originals',(inner,True),(rc,tuple(v.ids)==ids))
        if name=='INNER':
            check(name+' exact nonempty binary streams',True,out==b'leaf\x00\n' and err==b'blue\x00\r\n')
        if name=='SWITCH':
            # Replace one reference by another real owned file handle (both empty before write).
            # The previous object stays in the owning stack. No on-disk change or re-open.
            v.files['stdout.txt']=v.files['stderr.txt']
        rejection(name+' rejects',code,lambda:api.conclude(v,a,k,t,req,wait,read,validate))
        a.hold(k)
        check(name+' no second use after refusal',(1,0,'held',False),(p.started,p.done,a.state,a.begin(k,p.serial)))
def main():
    load()
    with ExitStack() as stack:
        token,sid,label=nt.my_user(stack)
        h=nt.open_root(str(D),0x001200A4,3,None,3,0x02200000,None)
        check('only the new PC fixture workspace',True,h not in (None,nt.H(-1).value))
        stack.callback(nt.close,h)
        vol=nt.info(h).volume
        check('fixture workspace directory no redirect',16,nt.info(h).attributes&0x410)
        root=nt.own(stack,h,'paper_holder',True,label,'trusted test anchor')
        other=nt.own(stack,h,'paper_other',True,label,'unrelated empty test anchor')
        before=[nt.verify(x,sid,True,'fixture anchor',vol,0) for x in (root,other)]
        check('two distinct retained origins',True,before[0]!=before[1])
        positive_and_origin(root,other,sid)
        negative('INNER',root,sid,label,0,41,'INNER')
        negative('OUTER',root,sid,label,17,0,'OUTER')
        negative('SWITCH',root,sid,label,0,0,'OBJECT')
        after=[nt.verify(x,sid,True,'fixture anchor',vol,0) for x in (root,other)]
        check('two anchor identities and protections through last receipt',True,before==after)
    print('PASS PC41 synthetic only. No shared root, shared number, user data, real wrapper or network.',file=f)
if __name__=='__main__':
    with (D/'records/paper.txt').open('x',encoding='utf8',newline='\n') as f:
        try:main()
        except BaseException as e:
            print('first exception',type(e).__name__,str(e) if type(e).__name__ in ('ValueError','Hold') else '',file=f)
            traceback.print_exc(file=f)
            sys.exit(2)
