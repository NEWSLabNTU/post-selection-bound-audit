"""PC41 proposal. One authenticated original parent, no CLI, no search, no real issuer.
The caller owns the already-open trusted root, primary token and independent issue.
No actual transport, account discovery, public index, production path or release here."""
from contextlib import ExitStack
from hashlib import sha256
from pathlib import PureWindowsPath
import ctypes as C, json, sys, subprocess, re
from types import SimpleNamespace

NAMES=('request.txt','stdout.txt','stderr.txt','meta.json','index.jsonl','binding.json','exit.json','verdict.json')
ORIGINAL='a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2'
WRITER='110596605aed98af645e90671f31422aae8b930ebf6654277a2cbd25a2e1b363'
READER='0cf4a85196fafa0435d27a66555fb334903d9c78400192fc679fab6b017c8728'
NT='83de860919f605cba382efde34023ad2701f870db68de5f3d6f1c6f621f2db8a'
REQ='914e950288653fcffca53d339e81da14183b7797ece54088eb64e53c4ca08cee'
PURPOSE='765f2a1ecf5b89f8205ea831f60e6abdd94a7730c1b02e1bf9a25dbf27287292'
NS='WF241_EXISTING_AM28_C'
CHAIN='WF-MAIN-CL1313-a01'
OP='01a27483-73bf-7a93-9cc9-e91ebdeb2a23'
HOST='10.4.42.241'
class Hold(Exception): pass
def need(cond,label):
    if not cond: raise Hold(label)
def sha(b):return sha256(b).hexdigest()
def wire(v):return json.dumps(v,sort_keys=True,ensure_ascii=True,separators=(',',':'),allow_nan=False).encode()
def win(t):return t.replace('\n','\r\n').encode('utf8')
def native(code):
    """Reuse only the original handle primitives and exact protected creation. No old main."""
    need(sha(code)==NT,'NT_REVIEW')
    data=code.decode('utf8').split('def writer(',1)[0]
    ns={'__file__':__file__}
    exec(compile(data,'<verified-handle-primitives>','exec'),ns)
    ns['check']=lambda label,w,g:need(type(w)==type(g) and w==g,'NATIVE_'+label)
    ns['ok']=lambda yes,label:need(yes,'OS_'+label)
    nt=SimpleNamespace(**ns)
    nt.write=nt.api(nt.K,'WriteFile',nt.L,nt.H,nt.H,nt.U,nt.P(nt.U),nt.H)
    return nt

def ident(nt,h):
    i=nt.info(h)
    return (i.volume,i.id_hi,i.id_lo)
def put(nt,h,b):
    need(type(b) is bytes and 0<len(b)<=1048576 and nt.info(h).lo==nt.info(h).hi==0,'FIRST_WRITE')
    n=nt.U()
    need(nt.write(h,C.create_string_buffer(b),len(b),nt.ref(n),None) and n.value==len(b),'WRITE')
    need(nt.flush(h),'FLUSH')
    need(get(nt,h,len(b))==b,'WRITE_CONFIRM')
def get(nt,h,limit):
    i=nt.info(h)
    need(i.hi==0 and i.lo<=limit,'LIMIT')
    need(nt.seek(h,0,None,0),'SEEK')
    buf=C.create_string_buffer(i.lo+1)
    n=nt.U()
    need(nt.read(h,buf,i.lo+1,nt.ref(n),None) and n.value==i.lo,'READ')
    return buf.raw[:n.value]
def pass_writer(nt,h,stack):
    # Synchronize + write data + read attributes, no read-data or delete rights.
    w=nt.H()
    need(nt.duplicate(nt.proc(),h,nt.proc(),nt.ref(w),0x00100082,1,0),'DUP')
    stack.callback(nt.close,w)
    need(ident(nt,h)==ident(nt,w.value),'DUP_ID')
    return w.value
class Vault:
    def __init__(self,nt,stack,parent,sid,label,t):
        self.nt=nt
        self.sid=sid
        self.vol=t['root'][0]
        self.root=parent
        self.files={}
        self.dirs=[parent]
        self.ids=[tuple(t['root'])]
        self.stable()
        # An instance can only be created once, with no reopening after a fault.
        for name in (t['instance'],'%04d_%s'%(t['n'],t['host'])):
            d=nt.own(stack,self.dirs[-1],name,True,label,'subdir')
            self.dirs.append(d)
            self.ids.append(nt.verify(d,sid,True,'subdir',self.vol,0))
        for name in NAMES:
            par=self.dirs[1] if name=='index.jsonl' else self.dirs[2]
            h=nt.own(stack,par,name,False,label,'record')
            self.files[name]=h
            self.ids.append(nt.verify(h,sid,False,'new file',self.vol,0))
        need(len(set(self.ids))==len(self.ids),'ALIASES')
        self.stable()
    def stable(self):
        nt=self.nt
        hs=self.dirs+list(self.files.values())
        need([ident(nt,h) for h in hs]==self.ids,'OBJECT')
        for i,h in enumerate(hs):
            folder=i<len(self.dirs)
            nt.verify(h,self.sid,folder,'retained',self.vol,0 if folder else nt.info(h).lo)
    def save(self,k,b):
        self.stable()
        put(self.nt,self.files[k],b)
    def four(self):
        self.stable()
        r=[]
        for k,cap in zip(NAMES[1:5],(262144,65536,8192,8192)):
            h=self.files[k]
            need(self.nt.flush(h),'FLUSH')
            r.append(get(self.nt,h,cap))
        return r

def source(issuer,cap,packet,anchor,nt,req,img,script,mode):
    # The issuer owns the trusted in-process capability; no serialized boolean is authoritative.
    expected=issuer.borrow(cap)
    need(type(packet) is bytes and packet==expected,'SOURCE')
    t=json.loads(expected)
    need(wire(t)==expected and t['base']==ORIGINAL and t['reader']==READER,'BINDING')
    need(t['instance']==mode and re.fullmatch('[A-Z][A-Z0-9_]{1,60}',mode),'INSTANCE')
    need(type(t['n']) is int and t['n']==1 and t['host']==HOST,'NUMBER')
    need(t['once'] and t['script']==script and PureWindowsPath(script).is_absolute(),'COMMAND')
    need(sha(req)==t['request'] and sha(img)==t['image'] and t['kind']=='SUMMARY','BYTES')
    need(tuple(t['root'])==ident(nt,anchor),'ANCESTOR')
    if mode==NS:
        need(t['operator']==OP and t['job']==CHAIN and t['purpose']==PURPOSE and
             t['request']==REQ and t['account']=='thsxw','REAL_SCOPE')
    else:
        need(mode.startswith('PAPER41_') and t['request']!=REQ and t['job']=='paper-only','SAMPLE')
    return t
def inner_audit(v,req,t):
    v.stable()
    need(get(v.nt,v.files[NAMES[0]],1048576)==win(req.decode('utf8')),'REQUEST_READ')
    out,err,raw,line=v.four()
    meta=json.loads(raw)
    need(list(meta)==['n','host','start','request_sha256','end','rc','stdout_sha256','stderr_sha256'],'META')
    need(raw==win(json.dumps(meta,indent=1)) and line==win(json.dumps(meta)+'\n'),'FULL_INDEX')
    need(meta['request_sha256']==t['request'] and meta['host']==t['host'] and
         type(meta['n']) is int and meta['n']==t['n'],'NUMBER_OR_REQUEST')
    need(sha(out)==meta['stdout_sha256'] and sha(err)==meta['stderr_sha256'],'STREAM')
    return meta['rc'],raw,out,err

# Executed by the reviewed interpreter with -IB. Its only input is the original
# parent's anonymous pipe. The process cannot run the image prior to commit.
def boot(h,n):
    return ("import sys,hashlib\nb=sys.stdin.buffer.read("+str(n)+")\n"
            "if hashlib.sha256(b).hexdigest()!="+repr(h)+":raise SystemExit(43)\n"
            "__file__='<held-PC41-image>'\nexec(compile(b,__file__,'exec'))\n")
def send_once(nt,v,issuer,cap,t,req,img):
    with ExitStack() as s:
        v.stable()
        pairs=[(pass_writer(nt,v.files[k],s),ident(nt,v.files[k])) for k in NAMES[1:5]]
        start=subprocess.STARTUPINFO()
        start.lpAttributeList={'handle_list':[h for h,i in pairs]}
        cmd=[sys.executable,'-IB','-X','utf8','-c',boot(t['image'],len(img)),t['host'],'--script',t['script'],'--timeout','120']
        # A fresh process only waits for the pinned bytes until the independent issuer consumes.
        with subprocess.Popen(cmd,close_fds=True,startupinfo=start,stdin=subprocess.PIPE,
              stdout=subprocess.PIPE,stderr=subprocess.PIPE,creationflags=subprocess.CREATE_NO_WINDOW) as p:
            try:
                header={k:t[k] for k in ('host','n','request','instance','once','script')}
                header.update(writers=pairs,pid=p.pid)
                proof=dict(association=t,ids=v.ids,pid=p.pid,command=sha(wire(cmd)))
                b=wire(proof)
                v.save('binding.json',b)
                v.save('request.txt',win(req.decode('utf8')))
                v.stable()
                need(issuer.spend(cap,wire(t),tuple(v.ids),p.pid,sha(b)) is True,'ISSUE')
                echo,errors=p.communicate(img+wire(header)+b'\n'+req)
            except BaseException:
                if p.stdin and not p.stdin.closed:p.stdin.close()
                p.wait()
                v.save('exit.json',wire(dict(pid=p.pid,rc=p.returncode,delivery='uncertain')))
                raise
            status=wire(dict(pid=p.pid,rc=p.returncode,echo=len(echo),error=len(errors)))
            v.save('exit.json',status)
            need(get(nt,v.files['binding.json'],65536)==b and issuer.match(cap,wire(t),tuple(v.ids),p.pid,sha(b)) is True,'LEASE')
            return p.returncode,len(echo),len(errors),status

def conclude(v,issuer,cap,t,req,wait,inspect_once,validate):
    v.stable()
    outer,outlen,errlen,status=wait
    need(get(v.nt,v.files['exit.json'],8192)==status,'WAIT_RECORD')
    need(json.loads(status)==dict(pid=issuer.pid(cap),rc=outer,echo=outlen,error=errlen),'WAIT_BIND')
    need(type(outer) is int and outer==0,'OUTER')
    need(outlen==errlen==0,'ECHO')
    rc,m,so,se=inner_audit(v,req,t)
    need(type(rc) is int and rc==0,'INNER')
    a=inspect_once(t['n'],t['request'],outer,'SUMMARY',req,m,so,se,validate)
    need(a=='RESTRICTED_WIRE_ONLY','VALIDATE')
    v.stable()
    return a

def supervise(nt,anchor,issuer,cap,packet,req,img,script,instance,inspect_once,validate):
    # Only call from the original authenticated issuer with the independently
    # bound validator and inspector. No directory or receipt is an authority.
    t=source(issuer,cap,packet,anchor,nt,req,img,script,instance)
    with ExitStack() as stack:
        token,sid,label=nt.my_user(stack)
        need(issuer.is_owner(cap,sid,nt) is True,'OWNER')
        need(issuer.begin(cap,packet) is True,'REENTRY')
        v=Vault(nt,stack,anchor,sid,label,t)
        try:
            wait=send_once(nt,v,issuer,cap,t,req,img)
            result=conclude(v,issuer,cap,t,req,wait,inspect_once,validate)
            v.save('verdict.json',wire(dict(check=result,downstream_release=False)))
            v.stable()
            need(issuer.close_once(cap,tuple(v.ids),result) is True,'CLOSE')
            return result
        except BaseException:
            # Never infer an exit or a release. No exception text goes into the protocol.
            issuer.hold(cap)
            raise
