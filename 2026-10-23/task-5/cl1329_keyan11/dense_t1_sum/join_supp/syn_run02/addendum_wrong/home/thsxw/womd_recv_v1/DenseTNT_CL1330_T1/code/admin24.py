"""Authenticated control via the original administrative wrapper only.
Every call supplies a separate pinned input, never a binary SSH log."""
from pathlib import Path
import os,sys,subprocess,time,stat,signal,json
sys.path.insert(0,str(Path(__file__).resolve().parent))
from leg24 import here,wire,need,read,ident,mark,wait,sha
from worker24 import verify_tree,digest,interpreter,KIT,ACTIVE,ac,valid
PY={'118':'/home/thsxw/cl820/cl823/venv/bin/python',
    '241':'/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python'}
def admin(host,op,tag,doc):
    root=here(host);base=root/'code'
    u=read(root/'session')
    need(ident(u)==tag and u['python']==PY[host] and u['host']==host)
    need(u['activation']==ACTIVE and u['B5']==ac.RESULT and u['scope']=='T1')
    by=u['issue_by'];end=u['handoff_by']
    verify_tree(base,u['code'])
    if op=='exit':
        need(host=='241' and doc=={'go':ident(read(root/'go'))})
        if not (root/'outer.done').is_dir():
            return dict(event=tag,status='unconfirmed')
        rc=read(root/'outer');spawn=read(root/'spawn')
        need(all(rc[k]==v for k,v in spawn.items()) and rc['event']==tag)
        need(rc['maxrss_kib']>0 and rc['elapsed_ns']>0 and min(rc['user_s'],rc['system_s'])>=0)
        if rc['rc']!=0:
            need((root/'terminal-fault-t1.done').is_dir())
            f=read(root/'terminal-fault-t1');need(f['outer_sha']==ident(rc))
            return dict(status='failed',exit=rc,fault=f)
        need(not any((root/n).exists() for n in ('leg-fault','fault')))
        need(all((root/(n+'.done')).is_dir() for n in ('cpu-independent','returned','reader-journal/complete')))
        detach=read(root/'cpu-independent');ack=read(root/'relay-accepted')
        need(detach['accept']==ident(ack) and detach['pid']==rc['pid'] and ack['go']==doc['go'])
        need(detach['reader']==ack['reader']==read(root/'go')['reader'])
        ret=read(root/'returned')
        need(rc['returned']==ident(ret) and ret['parent']==rc['pid'] and ret['stage']==host)
        need(ret['receipt']==ident(read(root/'reader-journal/complete')))
        from summary30 import project
        # Only a verified zero-exit 241 parent can release the approved aggregate schema.
        paper=project(root,u,read(root/'go'),ret)
        return dict(status='closed',exit=rc,returned=ret,detach=detach,paper=paper)
    need(time.time()<(end if op in ('transfer','detach') else by))
    need(not any(os.path.lexists(root/n) for n in ('leg-fault','fault')))
    if op=='start':
        need(doc=={'session':tag})
        interpreter(host,u)
        need(not set(os.listdir(root)).intersection({'journal','restricted','tmux','issued','returned','outer','go','leg-start'}))
        need(digest(root/'KIT24.json')==KIT)
        valid(u)
        mark(root/'start',doc)
        argv=['/usr/bin/tmux','-S',str(root/'tmux'),'-f','/dev/null','new-session','-d','-P','-F','#{pane_pid}',
              '-s','DenseTNT_T1_CL1330','-c',str(root),'/usr/bin/python3','-IB',str(base/'admin24.py'),'outer',host,tag]
        pid=int(subprocess.check_output(argv,stdin=subprocess.DEVNULL,timeout=20))
        facts=wait(root/'facts',min(time.time()+100,by))
        need(facts['session']==tag and read(root/'spawn')['pid']==facts['pid'] and read(root/'spawn')['outer']==pid)
        return facts
    if op=='bind':
        need(doc['pin']==ident(doc['grant']) and doc['facts'][host]==read(root/'facts'))
        need(doc['grant']['sessions'][host]==tag and doc['grant']['handoff_by']==end)
        mark(root/'bound',doc)
        return wait(root/'prepared',min(by,time.time()+100))
    if op=='arm':
        p=read(root/'prepared')
        need(doc['prepared']==ident(p) and doc['grant']==p['authorization'] and doc['deadline']==end)
        need(doc['reader']==p['reader'])
        mark(root/'go',doc)
        need(wait(root/'armed',min(by,time.time()+30))==tag)
        return dict(host=host,go=ident(doc),armed=tag)
    go=read(root/'go')
    if op=='connected':
        need(doc=={'go':ident(go),'host':host})
        for name in ('leg-tx','worker-tx'):need(wait(root/name,min(time.time()+30,by))==tag)
        mark(root/'connected',ident(go))
        return dict(host=host,event=tag,go=ident(go))
    if op=='transfer':
        need(doc=={'go':ident(go),'host':host})
        leg=read(root/'leg-closed')
        need(leg['event']==tag and leg['eof'] is True)
        receipt=read(root/'handoff')
        need(receipt['event']==tag and receipt['pid']==read(root/'spawn')['pid'])
        proof=dict(host=host,go=ident(go),handoff=receipt,leg=leg)
        if host=='118':
            rc=wait(root/'outer',min(end,time.time()+30))
            need(rc['rc']==0 and rc['pid']==receipt['pid'] and rc['returned']==ident(read(root/'returned')))
            need(rc['event']==tag and all(rc[k]==v for k,v in read(root/'spawn').items()))
            proof['exit']=rc
        return proof
    need(host=='241' and op=='detach' and doc['go']==ident(go) and doc['leg241']==ident(read(root/'leg-closed')))
    need(doc['headers']==read(root/'handoff')['headers'] and doc['grant']==go['grant'] and doc['until']==end)
    need(doc['codes']==[0,0] and doc['source_rc']==0 and doc['eof'] is True)
    mark(root/'relay-accepted',doc)
    return wait(root/'cpu-independent',min(time.time()+30,end))

def outer(host,tag):
    root=here(host);u=read(root/'session')
    need(ident(u)==tag and u['host']==host and u['python']==PY[host])
    verify_tree(root/'code',u['code'])
    interpreter(host,u)
    env=dict(PATH='/usr/bin:/bin',LANG='C.UTF-8',HOME='/home/thsxw',CUDA_VISIBLE_DEVICES='',
             OMP_NUM_THREADS='1',MKL_NUM_THREADS='1',OPENBLAS_NUM_THREADS='1',NUMEXPR_NUM_THREADS='1',
             TMUX=os.environ['TMUX'],TMUX_PANE=os.environ['TMUX_PANE'])
    argv=[PY[host],'-IB',str(root/'code/worker24.py'),host,tag]
    with (root/'private.out').open('xb') as out:
        before_spawn=time.monotonic_ns()
        child=subprocess.Popen(argv,env=env,stdin=subprocess.DEVNULL,stdout=out,stderr=out,close_fds=True)
        info=dict(pid=child.pid,outer=os.getpid(),argv=ident(argv),event=tag)
        mark(root/'spawn',info)
        rc=child.wait()
        when=time.time_ns()
        duration=time.monotonic_ns()-before_spawn
        # The dedicated outer waits on exactly one worker, including on stop.
        usage=resource.getrusage(resource.RUSAGE_CHILDREN) if host=='241' or rc!=0 else None
        pin=ident(read(root/'returned')) if rc==0 else None
        end=dict(info,rc=rc,returned=pin,when=when)
        if host=='241':
            end.update(maxrss_kib=usage.ru_maxrss,elapsed_ns=duration,
                       user_s=usage.ru_utime,system_s=usage.ru_stime)
        mark(root/'outer',end)

        if rc!=0:
            err=read(root/'fault') if (root/'fault.done').is_dir() else None
            mark(root/'terminal-fault-t1',dict(
                event=tag,attempt=u['attempt'],
                pid=child.pid,outer=os.getpid(),host=host,rc=rc,at_ns=time.time_ns(),
                outer_sha=ident(read(root/'outer')),fault_sha=ident(err) if err else None,
                kind=err['kind'] if err else None,elapsed_ns=duration,maxrss_kib=usage.ru_maxrss))
        return rc
if __name__=='__main__':
    import resource
    os.umask(0o077);resource.setrlimit(resource.RLIMIT_CORE,(0,0))
    op,host,tag,*rest=sys.argv[1:]
    if op=='outer':sys.exit(0 if outer(host,tag)==0 else 1)
    [h]=rest
    raw=sys.stdin.buffer.read()
    need(sha(raw)==h and wire(json.loads(raw))==raw)
    answer=admin(host,op,tag,json.loads(raw))
    print('T1_ADMIN',wire(answer).decode(),flush=True)

