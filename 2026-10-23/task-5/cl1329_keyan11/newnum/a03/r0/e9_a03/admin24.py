"""Authenticated control via the original administrative wrapper only.
Every call supplies a separate pinned input, never a binary SSH log."""
from pathlib import Path
import os,sys,subprocess,time,stat,signal,json
sys.path.insert(0,str(Path(__file__).resolve().parent))
from leg24 import here,wire,need,read,ident,mark,wait,sha
from worker24 import verify_tree,digest,interpreter,KIT,ACTIVE,ac
PY={'118':'/home/thsxw/cl820/cl823/venv/bin/python',
    '241':'/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python'}
def admin(host,op,tag,doc):
    root=here(host);base=root/'code'
    u=read(root/'session')
    need(ident(u)==tag and u['python']==PY[host] and u['host']==host)
    need(u['activation']==ACTIVE and u['B5']==ac.RESULT and u['owner']==ac.OWNER24)
    need(u['scope']=='E9' and u['request']==ac.REQUEST24)
    by=u['issue_by'];end=u['handoff_by']
    need(time.time()<(end if op in ('transfer','detach') else u['terminal_by'] if op in ('exit','cached','timing') else by))
    verify_tree(base,u['code'])
    if op not in ('cached','timing'):
        need(not any(os.path.lexists(root/n) for n in ('leg-fault','fault')))
    if op=='start':
        need(doc=={'session':tag})
        interpreter(host,u)
        need(not set(os.listdir(root)).intersection({'journal','restricted','tmux','issued','returned','outer','go','leg-start'}))
        need(digest(root/'KIT24.json')==KIT)
        if host=='241':
            verify_tree(root/'numeric',u['numeric']);verify_tree(root/'oracle',u['coverage_code'])
        mark(root/'start',doc)
        argv=['/usr/bin/tmux','-S',str(root/'tmux'),'-f','/dev/null','new-session','-d','-P','-F','#{pane_pid}',
              '-s','DenseTNT_E9_CL1329_a03','-c',str(root),'/usr/bin/python3','-IB',str(base/'admin24.py'),'outer',host,tag]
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
        mark(root/'go',doc)
        need(wait(root/'armed',min(by,time.time()+30))==tag)
        return dict(host=host,go=ident(doc),armed=tag)
    go=read(root/'go')
    if op in ('cached','timing'):
        need(host=='241' and doc=={'go':ident(go)} and read(root/'cpu-independent')['pid']==read(root/'spawn')['pid'])
        label='cache-time' if op=='cached' else 'decision-time'
        stop=time.monotonic()+min(4200,u['terminal_by']-time.time())
        def failed():
            return any((root/n).exists() for n in ('fault','leg-fault','terminal-fault-a03.done')) or (
                (root/'outer.done').exists() and read(root/'outer')['rc']!=0)
        while not (root/(label+'.done')).exists() and not failed():
            if (root/'outer.done').exists() or time.monotonic()>=stop:
                return dict(event=tag,stage=op,status='unknown')
            time.sleep(2)
        if failed():
            until=min(stop,time.monotonic()+30)
            while not (root/'terminal-fault-a03.done').exists() and time.monotonic()<until:
                time.sleep(.2)
            item=None
            if (root/'terminal-fault-a03.done').exists():
                item=read(root/'terminal-fault-a03')
                need(item['event']==tag and item['rc']!=0 and item['outer_sha']==ident(read(root/'outer')))
            return dict(event=tag,stage=op,status='failure',terminal=item)
        t=read(root/label)
        if op=='cached':
            need(t['pid']==read(root/'spawn')['pid'])
            return dict(event=tag,status='cached',cache=t)
        need(t['pid']==read(root/'spawn')['pid'] and t['choice'] in ('stop','full107'))
        n=sum(1 for f in (root/'restricted').iterdir() if f.name.startswith('group-'))
        return dict(event=tag,decision=t,group_markers=n,outer=(root/'outer.done').exists(),fault=(root/'fault.done').exists())
    if op=='connected':
        need(doc=={'go':ident(go),'host':host})
        for name in ('leg-tx','worker-tx'):need(wait(root/name,min(time.time()+30,by))==tag)
        mark(root/'connected',ident(go))
        return dict(host=host,event=tag,go=ident(go))
    if op=='exit':
        rc=read(root/'outer');need(rc['rc']==0 and rc['pid']==read(root/'returned')['parent'])
        if host=='241':
            need(rc['event']==tag and rc['returned']==ident(read(root/'returned')))
            need(rc['maxrss_kib']>0 and rc['elapsed_ns']>0 and min(rc['user_s'],rc['system_s'])>=0)
        return dict(exit=rc,budget=read(root/'budget-close') if host=='241' else None)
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
            context=err['context'] if err else dict(seed=None,view=None)
            mark(root/'terminal-fault-a03',dict(
                event=tag,attempt=u['attempt'],predecessor=u['predecessor'],
                pid=child.pid,outer=os.getpid(),host=host,rc=rc,at_ns=time.time_ns(),
                outer_sha=ident(read(root/'outer')),fault_sha=ident(err) if err else None,
                kind=err['kind'] if err else None,context=context,
                maxrss_kib=usage.ru_maxrss,user_s=usage.ru_utime,system_s=usage.ru_stime,
                elapsed_ns=duration,
                decision_committed=(root/'decision-time.done').is_dir()))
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
    print('E9_ADMIN',wire(answer).decode(),flush=True)
