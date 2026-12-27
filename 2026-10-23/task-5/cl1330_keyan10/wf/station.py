"""Original PC channel only, one explicit offline action per invocation. No SSH or loop."""
import sys,time,traceback
from pathlib import Path as P
sys.path.insert(0,str(P(__file__).resolve().parent))
from desk import *
from frames import unpack
LOGS=T/'cl131_post_seed2_tools/phase_b/ssh_log'
REVIEW=T/'cl_mainline_wf241_final_20261220'
INDEX='1be66b615d15d75301546977afed8650eb387f0cd80955e95e77ed96e5b00b4d'
def origin(n,digest):
    p=LOGS/('%d_10.4.42.241'%int(n))
    m=read(p/'meta.json')
    need(m['host']=='10.4.42.241' and m['rc']==0 and m['n']==int(n) and m['stdout_sha256']==digest)
    need(get(p/'stderr.txt',m['stderr_sha256'])==b'')
    need(H((p/'request.txt').read_bytes().replace(b'\r\n',b'\n'))==m['request_sha256'])
    return get(p/'stdout.txt',digest),m
def installation(raw,meta):
    header=get(R/'INSTALL.json',INDEX)[:-1]
    cfg=json.loads(header)['final']
    need(len(cfg)==69 and meta['stdin_sha256']=='d725ae9efa9b32d841237ed034376fbb4fce1d8dba26d232e39b2dba7846b167')
    suffix='%d %s'%(len(cfg),H(header))
    lines=['SOURCE_RUNTIME 166 '+suffix]+['READBACK %s %s %s'%(n,h,h) for n,h in sorted(cfg.items())]+['PLACED '+suffix+' NO_TICKET_NO_RUN']
    need(raw==('\n'.join(lines)+'\n').encode())
def synthetic(b):
    lines=b.decode('ascii').splitlines()
    need(lines[-1]=='SYNTHETIC_ONLY PASS')
    for s in SEEDS:
        need('SYNTH %d observed PENDING expected PENDING'%s in lines)
        need('SYNTH_CHAIN %d admin=MATCHED first-before-fd61=YES duplicate-clear=FALSE'%s in lines)
def room(s,b):
    head,stage,a,ns,r,k,n,q,g,clear=b.decode('ascii').rstrip('\n').split(' ')
    need((head,stage,a,clear)==('WF241','ADMIT',name(s),'UNUSED'))
    need(int(r)+int(k)-94*2**30==int(n)>=int(q)==16*2**30 and 0<=int(k)<=70*2**30 and int(g)>=7449)
    need(0<=time.time_ns()-int(ns)<1800*NSX)
def issue(s,filename,approval,install,ih,synth,sh,live,lh):
    # Digests supplied separately by mainline reviewer and original operator.
    p=(REVIEW/filename).resolve(strict=True)
    need(REVIEW.resolve() in p.parents and get(p,approval))
    installation(*origin(install,ih))
    synthetic(origin(synth,sh)[0])
    room(s,origin(live,lh)[0])
    need(int(install)<int(synth)<int(live))
    j.inspect_only(s,'pre')
    j.ROOT.mkdir(exist_ok=True)
    need(j.ROOT.resolve()==j.ROOT)
    admission=enc(dict(approved_by='01a278fd-4f4d-72d1-9018-7cd1f5bd5826',approval=approval,placement=[install,ih],
                       synthetic=[synth,sh],admission=[live,lh],seed=s,executor=EXEC))
    transfer=D/'out'
    transfer.mkdir(exist_ok=True)
    dest=transfer/(name(s)+'.ticket.json')
    need(not dest.exists())
    ticket=prepare(j.ROOT,s,approval,admission,j.append,time.time_ns())
    view=Desk(j.ROOT,s)
    need(view.ident['ticket_sha']==H(ticket))
    put(dest,ticket)
    print(name(s),'PRECOMMITTED readback OK',dest.name,H(ticket))
def receive(action,s,n,digest):
    raw,_=origin(n,digest)
    d=Desk(j.ROOT,s)
    first=action=='first'
    parts=unpack(raw,first)
    if first:
        d.observe(**parts)
        print(name(s),'SUCCESS_LOCKED')
    else:
        print(name(s),'ACCOUNTED_DECLARATION_ONLY',d.finish(parts,j.append))
def main():
    action,num,*args=sys.argv[1:]
    need(action in ('pre','first','close') and sys.flags.isolated and sys.flags.dont_write_bytecode and not sys.flags.optimize)
    seed=int(num)
    name(seed)
    if action=='pre':issue(seed,*args)
    else:receive(action,seed,*args)
if __name__=='__main__':
    try:main()
    except Exception as error:
        print('HOLD',type(error).__name__,[(P(x.filename).name,x.lineno) for x in traceback.extract_tb(error.__traceback__)])
        sys.exit(1)
