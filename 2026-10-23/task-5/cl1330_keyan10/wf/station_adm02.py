"""Administrative continuation. No authority built in. Each ticket needs separate live receipt and verified external orders."""
import sys,traceback
from pathlib import Path as P
sys.path.insert(0,str(P(__file__).resolve().parent))
import station as st
from continuation import *

def readiness(s,b):
    tag,stage,a,ns,r,k,n,q,g,clear=b.decode('ascii').rstrip('\n').split(' ')
    need((tag,stage,a,clear)==('WF241','ADMIT',name(s),'UNUSED'))
    need(0<=int(k)<=70*2**30 and int(r)+int(k)-94*2**30==int(n) and int(q)==16*2**30 and int(g)>=0)
    need(0<=time.time_ns()-int(ns)<1800*NSX)
    # A precommit may wait within the one time window. No launch credit from this sample.
    return 'eligible_snapshot' if int(n)>=int(q) and int(g)>=7449 else 'wait_only'

def issue(s,authority,filename,approval,synth,sh,live,lh):
    p=(st.REVIEW/filename).resolve(strict=True)
    need(st.REVIEW.resolve() in p.parents and approval!=OLD_APPROVAL)
    review=get(p,approval)
    for h in (authority,OLD_APPROVAL,OLD_TICKET,OLD_TERMINAL,REQUEST,sh):
        need(h.encode() in review)
    st.installation(*st.origin('10248','aff8efcae4a585c5887a3887d9aee1ff5ff35dca7475408cc3e7356d6871048a'))
    st.synthetic(st.origin('10254','7fef2fc5d01fe67beac2f0f852dcb7da9d280b3aa63d192d0d57ac6a72c7790c')[0])
    need(10259<int(synth)<int(live) and st.origin(synth,sh)[0])
    state=readiness(s,st.origin(live,lh)[0])
    j.inspect_only(s,'pre')
    j.ROOT.mkdir(exist_ok=True)
    need(j.ROOT.resolve()==j.ROOT)
    admission=enc(dict(approved_by='01a278fd-4f4d-72d1-9018-7cd1f5bd5826',approval=approval,authority=authority,
              predecessor=OLD_TICKET,noninvocation=OLD_TERMINAL,request=REQUEST,synthetic=[synth,sh],admission=[live,lh],
              snapshot=state,attempt=name(s),stage='adm02' if s==SEEDS[0] else 'original',executor=EXEC))
    transfer=D/'out_adm02'
    transfer.mkdir(exist_ok=True)
    dest=transfer/(name(s)+'.ticket.json')
    need(not dest.exists())
    ticket=prepare(j.ROOT,s,approval,admission,j.append,time.time_ns())
    view=Desk(j.ROOT,s)
    need(view.ident['ticket_sha']==H(ticket) and view.t['order_sha']==ORDER)
    put(dest,ticket)
    print(name(s),'PRECOMMITTED readback OK',state,dest.name,H(ticket))
def main():
    action,num,authority,*args=sys.argv[1:]
    need(action in ('pre','first','close') and sys.flags.isolated and sys.flags.dont_write_bytecode and not sys.flags.optimize)
    seed=int(num)
    name(seed)
    actual(authority)
    if action=='pre':issue(seed,authority,*args)
    else:st.receive(action,seed,*args)
if __name__=='__main__':
    try:main()
    except Exception as error:
        print('HOLD',type(error).__name__,[(P(x.filename).name,x.lineno) for x in traceback.extract_tb(error.__traceback__)])
        sys.exit(1)
