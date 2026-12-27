set -eu
cd /home/thsxw
/usr/bin/python3 -I -B -S - <<'WF_ADMIN_ONLY'
import datetime as dt,hashlib,json,os,stat,subprocess as sp,socket,time,sys
from pathlib import Path
FINAL=True
HOME=Path('/home/thsxw')
RUN='WF-O-CL1307-a01'
L=HOME/'WF_O_LINK24'/'state'
S=HOME/'WF_CL1324'/'state'
T=HOME/RUN
B=HOME/(RUN+'.server23')
E=HOME/(RUN+'.entry')
PY='/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python'
GPU='GPU-0b2c709a-5d79-56b4-b644-14f02a3cc18f'
C2='4de6718b484deb0579b22f6aa2b05002d1ef049d30a4e264b76fcf1e583c634d'
NEXT='b300ee98766fd336c94d2c76bf71330e62f71759e6dc982ddf8b60defe6aab55'
MH='b1579d569a96ab3f9cebd90c76db4246ea9ef9dedeb45386dca5bab41be1173b'
OWNER='04c3c07a98faf65ed54323183f77b3aeed9a528babd7ce99a7372b5d06c012f8'
REG='268392968dcac2bd166c2daad269da563fec6fdc3a5b773429ad78f0c87c67d5'
READY='b05445bc83edebc55f64d3eb84fb62bec45a6959e6071d30dd80c14c8daf02d7'
BOOT='a11acd87-d3ec-4314-b818-3d5377592b66'
OP='01a27483-73bf-7a93-9cc9-e91ebdeb2a23'
COORD='01a279ce-2ada-7b43-a86a-dfd5b1985e6f'
def sha(x):return hashlib.sha256(x).hexdigest()
def wire(x):return (json.dumps(x,sort_keys=True,separators=(',',':'),allow_nan=False)+'\n').encode()
def argv(x):return b''.join(str(v).encode()+b'\0' for v in x)
def need(ok):
    if not ok:raise ValueError()
def emit(k,**fields):
    print(k,json.dumps(fields,sort_keys=True,allow_nan=False,separators=(',',':')),flush=True)
def exists(p):return os.path.lexists(p)
seen={}
def read(p):
    if p in seen:return seen[p][0]
    if not exists(p):return None
    st=p.lstat()
    need(p.resolve(strict=True)==p and st.st_uid==1000090 and st.st_nlink==1 and
         stat.S_ISREG(st.st_mode) and stat.S_IMODE(st.st_mode)==0o600 and 0<=st.st_size<=4194304)
    with os.fdopen(os.open(p,os.O_RDONLY|os.O_NOFOLLOW|os.O_NONBLOCK),'rb') as f:
        need(os.path.samestat(st,os.fstat(f.fileno())))
        b=f.read(st.st_size+1)
        need(len(b)==st.st_size and st.st_ctime_ns==os.fstat(f.fileno()).st_ctime_ns==p.lstat().st_ctime_ns)
    seen[p]=(b,sha(b))
    return b
def pin(p):return seen[p][1]
def record(p):
    b=read(p)
    if b is None:return None
    v=json.loads(b)
    need(type(v) is dict and wire(v)==b)
    return v
def cmd(*args):
    return sp.check_output(args,stdin=sp.DEVNULL,stderr=sp.DEVNULL,timeout=10).decode().strip()
def live(pid,expect,ppid=None,tick=None):
    need(type(pid) is int and pid>1)
    p=Path('/proc')/str(pid)
    try:
        st=(p/'stat').read_bytes().rsplit(b')',1)[1].split()
        raw=(p/'cmdline').read_bytes()
        need(p.stat().st_uid==1000090 and raw==argv(expect) and (p/'exe').samefile(expect[0]))
        need(st[0] not in (b'X',b'Z') and (ppid is None or int(st[1])==ppid))
        need(tick is None or int(st[19])==tick)
        need(int((p/'stat').read_bytes().rsplit(b')',1)[1].split()[19])==int(st[19]))
        return dict(pid=pid,parent=int(st[1]),tick=int(st[19]),state=st[0].decode(),argv_sha=sha(raw))
    except FileNotFoundError:return None
def pane(target):
    try:
        out=cmd('/usr/bin/tmux','-N','-L','WFO1307a01','display-message','-p','-t',target+':',
            '#{session_name}|#{pid}|#{pane_id}|#{pane_pid}|#{pane_dead}|#{pane_dead_status}|#{window_panes}|#{session_windows}')
        name,server,pane,pid,dead,rc,panes,windows=out.split('|')
        need(name==target and server=='503573' and panes==windows=='1' and dead in ('0','1'))
        return dict(session=name,server=server,pane=pane,pid=int(pid),dead=int(dead),
                    status=int(rc) if rc.isdigit() else None,**({'literal_blank':rc==''} if pane=='%3' else {}))
    except (OSError,sp.SubprocessError,ValueError):return None
def select(d,keys):return {k:d[k] for k in keys.split() if k in d}
def admin():
    need(Path.cwd()==HOME and socket.gethostname()=='newslab-server-241' and os.getuid()==os.geteuid()==1000090)
    need(Path('/proc/sys/kernel/random/boot_id').read_text().strip()==BOOT)
    emit('OBSERVED',at_ns=time.time_ns(),local=dt.datetime.now().astimezone().isoformat(),final=FINAL,run=RUN,boot=BOOT)
    locks=[L/'BRIDGE25_HOLD',L/'COORD_HOLD',L/'WF_HOLD',B/'HOLD.json',S/'O.HOLD']
    present=[str(x) for x in locks if exists(x)]
    emit('LOCKS',failures=present,common=exists(L/'REGISTRAR25'),issued=exists(HOME/(RUN+'.issue23')/'ACTIVE.json'),
         occupied=exists(HOME/(RUN+'.occupied24')),transfer=exists(L/'COORD_INTENT'),settled=exists(L/'COORD_SETTLED'),
         returned=exists(L/'RETURN25'))
    for x in locks:
        if exists(x):
            r=record(x)
            emit('HOLD',path=str(x),digest=pin(x),**select(r,'admission grant parent at run pid mode'))
    prior=pane(RUN+'-coord')
    need(prior==dict(session=RUN+'-coord',server='503573',pane='%1',pid=2548266,dead=1,status=47))
    emit('RETAINED',**prior)
    second=pane(RUN+'-coord26')
    need(second and second['pane']=='%2' and second['pid']==2979329 and second['dead']==1)
    emit('RETAINED',**second)
    predecessor=pane(RUN+'-coord26c')
    need(predecessor and predecessor['pane']=='%3' and predecessor['pid']==3289404)
    emit('PREDECESSOR',**predecessor)
    scope=record(L/'REGISTRAR25')
    LAYOUT=scope['layout'] if scope is not None else NEXT
    need(LAYOUT in (C2,NEXT))
    if LAYOUT==C2:
        order='24b1c2cd41f3004003ef15553f788e7b6903a36a797cd0a3a94e80dd8096ff6c'
        decision='afd97ca3a3961f0e272319da0f51aabdc3a4dd8d42f7ea1d4a2b305173a5ef53'
        root=HOME/'WF_COORD26C'
        prefix='WF26C_'
        coord=predecessor
    else:
        order='095b8400896b606142c5705c5641e2946cf8f8847eb7e07456008162f2a65cd2'
        decision='87099b72368c7d85798ed736131e97d75c27e910792a6a199f2287daef986f82'
        root=HOME/'WF_COORD27R'
        prefix='WF27_'
        coord=pane(RUN+'-coord27')
        need(coord and coord['pane'] not in ('%0','%1','%2','%3') and coord['pid'] not in (2548266,2979329,3289404))
        if scope is not None:
            need(predecessor['dead']==1 and predecessor['status']==47)
            need(not exists(Path('/proc/3289404')))
    # Never reinterpret a missing, stale or unrecognized order as a valid route.
    event=record(root/'event26.json')
    need(pin(root/'event26.json')==order and event['layout']==LAYOUT)
    need(sha(wire(event['decision']))==decision and event['decision']['run']==RUN)
    need(sha(read(root/'LAYOUT.json'))==LAYOUT)
    need(event['decision']['budget']['seconds']==14400)
    emit('ROUTE',layout=LAYOUT,order=order,decision=decision,until_ns=event['decision']['until_ns'])
    original=pane(RUN)
    need(original and original['pane']=='%0' and original['pid']==503574 and not original['dead'])
    emit('PANES',original=original,coordinator=coord)
    import re
    notice=None
    passive=verified=False
    try:
        raw=cmd('/usr/bin/tmux','-N','-L','WFO1307a01','capture-pane','-p','-J','-S','-','-t',coord['pane'])
        for line in raw.splitlines():
            if LAYOUT==NEXT:
                entry=re.fullmatch(r'PASSIVE_PREDECESSOR ([0-9]{1,20}) ([0-9]{1,10})',line.strip())
                if entry:
                    need(int(entry[2])==coord['pid'] and 0<int(entry[1])<=time.time_ns())
                    passive=True
                entry=re.fullmatch(r'PREDECESSOR_VERIFIED ([0-9]{1,20}) ([0-9a-f]{64})',line.strip())
                if entry:
                    need(predecessor['dead']==1 and predecessor['status']==47 and 0<int(entry[1])<=time.time_ns())
                    verified=True
                    emit('VERIFIED_EXIT',pid=3289404,at_ns=int(entry[1]),fault_sha=entry[2])
            match=re.fullmatch(prefix+r'(ROOM|ADMIT) ([0-9]{1,20}) ([0-9]{1,20}) ([0-9]{1,20}) ([0-9]{1,20})',line.strip())
            if match:
                ts,free,other,required=map(int,match.groups()[1:])
                need(required==other+28*2**30 and 0<ts<=time.time_ns())
                if match[1]=='ADMIT':need(free>required)
                notice=dict(kind=match[1],at_ns=ts,available=free,k6_increment=other,required=required)
        emit('LAST_RESOURCE_NOTICE',notice=notice)
    except Exception:
        raw=''
        notice=None
        passive=verified=False
        emit('LAST_RESOURCE_NOTICE',unconfirmed=True)
    history=raw
    events=None
    if coord['dead']:
        # Missing pane status stays unconfirmed. A fault never supplies the exit code.
        try:
            safe={'registrar.py','bridge26.py','contract26.py','server26.py','event26.py','send24.py',
                  'site24.py','issuer24.py','server23.py','bind_pc.py','receipts.py','subprocess.py',
                  'pathlib.py','__init__.py','socket.py','posixpath.py','zipfile.py'}
            def kind(v):
                return v if re.fullmatch('[A-Z][A-Za-z0-9_]{0,60}(?:Error|Exception|Exit|Interrupt|Expired)',v) else 'OTHER'
            def frame(n,i):
                name=Path(n).name
                return [name if name in safe else 'OTHER',i if type(i) is int and 0<i<=100000 else None]
            events=[]
            for v in raw.splitlines():
                line=v.strip()
                if line.startswith(prefix+'ADMIN_FAULT '):
                    _,exc,trace=line.split(' ',2)
                    events.append([kind(exc),[frame(n,i) for n,_,i in json.loads(trace)[:24]]])
                elif line.startswith('File "'):
                    match=re.match(r'^File "([^"]+)", line ([0-9]{1,6})\b',line)
                    if match:events.append(['FRAME',frame(match[1],int(match[2]))])
                elif kind(line.split(':',1)[0])!='OTHER':
                    events.append([kind(line.split(':',1)[0])])
            emit('ADMIN_FAULT',normalized=events[:32])
        except Exception:
            events=None
            emit('ADMIN_FAULT',unconfirmed=True)
    try:
        row=cmd('/usr/bin/nvidia-smi','-i','0','--query-gpu=uuid,memory.free,utilization.gpu','--format=csv,noheader,nounits').split(', ')
        need(row[0]==GPU)
        device=[list(map(int,x.split(','))) for x in cmd('/usr/bin/nvidia-smi','-i','0',
                '--query-compute-apps=pid,used_gpu_memory','--format=csv,noheader,nounits').splitlines()]
        emit('GPU0',uuid=row[0],free_mib=int(row[1]),utilization=int(row[2]),compute_pid_mib=device)
    except (OSError,sp.SubprocessError,ValueError):emit('GPU0',unconfirmed=True)
    reg=record(S/'O.registration.json')
    ready=record(L/'READY')
    need(pin(S/'O.registration.json')==REG and pin(L/'READY')==READY and ready['registration']==REG)
    need(reg['pid']==503574 and reg['starttick']==14415758 and reg['boot']==BOOT)
    emit('ORIGINAL',registration=REG,ready=READY,pid=reg['pid'],tick=reg['starttick'])
    expected=[PY,'-I','-B',root/'registrar.py']
    if scope is None:
        if not coord['dead'] and not present:
            proc=live(coord['pid'],expected,ppid=503573)
            need(proc is not None)
            need(pane(coord['session'])==coord and not exists(L/'REGISTRAR25'))
            need(not any(exists(p) for p in [L/'COORD_INTENT',HOME/(RUN+'.issue23'),HOME/(RUN+'.occupied24'),S/'O.event']))
            emit('PRE_REGISTRATION',process=proc,last_resource_notice=notice,issued=False)
            if not FINAL and passive and not verified and not predecessor['dead']:
                need(notice is None and LAYOUT==NEXT)
                prev=live(3289404,[PY,'-I','-B',HOME/'WF_COORD26C'/'registrar.py'],503573,16066735)
                need(prev and prev['argv_sha']=='b1b5d78c23e0bc8f71675cc189e835f09fda2384ec0377a88285c357f2ea24b3')
                need(not exists(L/'REGISTRAR25'))
                emit('PASSIVE_PREDECESSOR',original=prev,successor=proc,registered=False,terminal_unknown=True)
                return 0
            if not FINAL and verified and notice is None:
                emit('PREDECESSOR_CLEARED',registered=False,terminal_unknown=True)
                return 0
            if not FINAL and verified and notice and notice['kind']=='ROOM':
                emit('RESOURCE_WAIT_OBSERVED',registered=False,terminal_unknown=True)
                return 0
        emit('NO_REGISTRATION_OBSERVED',terminal_unknown=True)
        return 3
    need(scope['registration']==REG and scope['ready']==READY and scope['layout']==LAYOUT and scope['mode']=='SHARED_O')
    need(scope['order']==order and scope['authority']==decision)
    emit('REGISTRAR25',digest=pin(L/'REGISTRAR25'),**select(scope,'parent order authority at layout mode'))
    transfer=record(L/'COORD_INTENT')
    assigned=record(L/'SCHEDULE25')
    alloc=record(L/'COORD_ALLOCATION')
    if transfer:
        need(transfer['admission']==pin(L/'REGISTRAR25') and transfer['mode']=='SHARED_O_TRANSFER_ONLY')
        need(transfer['original']==ready['physical'] and transfer['order']==scope['order'])
    if assigned and alloc:
        leader=assigned['leader']
        if LAYOUT==C2:need(leader['tick']==16066735)
        need(leader==transfer['registrar'] and leader['pid']==scope['parent']==alloc['pid'])
        need(leader['boot']==BOOT and leader['argv']==sha(argv(expected)))
        need(assigned['order']==scope['order'] and assigned['assignment']==pin(L/'COORD_ALLOCATION'))
        need(alloc['authority']==COORD and alloc['owner']==OWNER and alloc['decision']==scope['authority'])
        need(alloc['boot']==BOOT and alloc['run']==RUN and alloc['anchor']==transfer['anchor'])
        if coord:
            need(coord['pid']==leader['pid'])
            if not coord['dead']:emit('REGISTRAR_LIVE',process=live(leader['pid'],expected,tick=leader['tick']))
        emit('ASSIGNMENT',leader=leader,assignment=assigned['assignment'],slot=alloc['slot'],until=alloc['until'])
    lock=record(HOME/(RUN+'.occupied24'))
    if lock:
        need(lock['operator']==OP and lock['gpu']==GPU and lock['authority']==scope['authority'])
        need(lock['slot']==alloc['slot'] and lock['until']==alloc['until'])
        emit('O_LOCK',digest=pin(HOME/(RUN+'.occupied24')),**select(lock,'grant at pre until'))
    stage=record(B/'stage.json')
    if stage:emit('STAGE',**select(stage,'rc at grant'))
    raw=read(B/'raw.log')
    lines=raw.splitlines() if raw else []
    starts=[x for x in lines if x.startswith(b'OUTER_START ')]
    outer=[x for x in lines if x.startswith(b'RAW_OUTER_EXIT ')]
    rawsteps=[x[4:] for x in lines if x.startswith(b'RAW ')]
    shell=record(B/'shell.json')
    emit('OUTER',shell_pid=int(starts[0].split()[-1]) if len(starts)==1 else None,
         outer_rc=int(outer[0].split()[1]) if len(outer)==1 else None,
         outer_at=outer[0].split()[2].decode() if len(outer)==1 else None,
         shell=select(shell,'pid rc grant at argv') if shell else None,
         raw_sha=pin(B/'raw.log') if raw is not None else None,hold_marker=any(x.startswith(b'HOLD ') for x in lines))
    intent=record(T/'intent.json')
    phase='registered'
    if lock:phase='occupied'
    if stage:phase='stage_returned'
    if starts:phase='shell_started'
    if intent:
        need(intent['manifest']==MH and intent['grant']==lock['grant'] and intent['run']==RUN and intent['gpu'][1]==GPU)
        args=[PY,'-B','-s',E/'run.py',MH,lock['grant']]
        args=list(map(str,args))
        need(sha(wire(args))==intent['argv_sha'])
        emit('INTENT',**select(intent,'pid started manifest grant argv_sha interpreter gpu'))
        phase='outer_started'
        if not shell and not outer and len(starts)==1:
            emit('OUTER_LIVE',process=live(intent['pid'],args,int(starts[0].split()[-1])))
    records={}
    pids=[]
    exits=[]
    for i in range(6):
        row={}
        for key in ('start','pid','claim','commit','raw','exit'):
            n='%02d_%s'%(i,key)
            path=T/(n+'.json')
            v=record(path)
            if v is not None:
                row[key]=v
                records[n]=pin(path)
        if not row:continue
        seed=20261006+i//2
        job=('ORDER','REREAD')[i%2]
        phase='%s_%s_%s'%(seed,job,list(row)[-1])
        a=row['start']
        need((a['step'],a['seed'],a['job'],a['outer'])==(i,seed,job,intent['pid']))
        need(a['argv']==args+[str(i)] and sha(wire(a['argv']))==a['argv_sha'])
        pid=row.get('pid',{}).get('pid')
        fields=dict(step=i,seed=seed,job=job,started=a['started'],argv_sha=a['argv_sha'],
                    pid=pid,claim=row.get('claim',{}).get('utc'),wait=select(row.get('raw',{}),'rc finished'),
                    exit_sha=records.get('%02d_exit'%i),last=list(row)[-1])
        if pid:
            need(type(pid) is int and pid>1 and pid not in pids)
            pids.append(pid)
            if 'raw' not in row and not shell:fields['live']=live(pid,a['argv'],a['outer'])
        if 'raw' in row:
            v=row['raw']
            need((v['pid'],v['step'],v['seed'],v['job'])==(pid,i,seed,job))
        if 'commit' in row:
            u=row['commit']
            fields['commit_sha']=records['%02d_commit'%i]
            fields['tally']=select(u['tally'],'windows actions references nonempty empty')
            if not i%2:fields.update(select(u,'peak reserved gpu_proof'))
            else:fields['same_input']=select(u['same_input'],'references top_changed max30_mm max60_mm max_probability max_top_ade_between_mm')
        if 'exit' in row:
            need(row['exit']==dict(row['raw'],commit=records['%02d_commit'%i]) and row['raw']['rc']==0)
            need(row['commit']['pid']==pid==row['claim']['pid'])
            exits.append(records['%02d_exit'%i])
        emit('STEP',**fields)
    complete=record(T/'complete.json')
    if complete:phase='six_complete'
    if shell:phase='shell_returned'
    receipt=record(B/'received.json')
    hand=record(S/'O.handover.json')
    if receipt:phase='received'
    if hand:phase='handover'
    returned=record(L/'RETURN25')
    if returned:phase='return_recorded'
    emit('PHASE',observed=phase,complete=complete and complete['finished'],hold=bool(present),
         received=receipt and pin(B/'received.json'),handover=hand and pin(S/'O.handover.json'),
         returned=returned and pin(L/'RETURN25'),at_ns=time.time_ns())
    if present or any(exists(x) for x in locks):return 4
    if not returned:
        if FINAL or not coord or coord['dead'] or (stage and stage['rc']!=0) or (shell and shell['rc']!=0):return 5
        return 0
    need(complete and len(exits)==len(set(exits))==len(rawsteps)==6)
    need(stage['rc']==0 and stage['grant']==lock['grant'] and shell['rc']==0 and shell['grant']==lock['grant'])
    need(len(starts)==len(outer)==1 and int(starts[0].split()[-1])==shell['pid'])
    need(lines[-1]==outer[0] and outer[0].split()[1]==b'0')
    need(shell['argv']==sha(wire(['/bin/bash','--noprofile','--norc',str(E/'outer.sh'),MH,lock['grant']])))
    need(complete['run']==RUN and complete['commits']==[record(T/('%02d_exit.json'%i)) for i in range(6)])
    need(all(sha(rawsteps[i]+b'\n')==records['%02d_raw'%i] for i in range(6)))
    records.update(intent=pin(T/'intent.json'),complete=pin(T/'complete.json'),grant=sha(read(HOME/(RUN+'.grant.json'))))
    need(len(records)==39 and records==receipt['o_pins'] and records['grant']==lock['grant'])
    need(receipt['o_wait']==dict(shell_wait=pin(B/'shell.json'),shell_rc=0,outer_wait=pin(B/'raw.log'),
         outer_rc=0,run=RUN,pid=intent['pid'],grant=lock['grant']))
    need(receipt['o_priority']['shared']==OWNER and receipt['downstream_release'] is False)
    need(hand['received']==pin(B/'received.json') and hand['authority']==scope['authority'])
    need(hand['lock']==pin(HOME/(RUN+'.occupied24')) and hand['priority']=='SHARED_O' and hand['downstream_release'] is False)
    need(hand['own_exited']==sorted(pids+[shell['pid'],intent['pid']]) and hand['gpu']['info'][1]==GPU)
    need(not set(hand['own_exited']).intersection(int(x.split(',')[0]) for x in hand['gpu']['apps']))
    need(scope['at']<=lock['at']<=shell['at']<=receipt['at']<=hand['at']<=returned['at']<alloc['until'])
    signed=record(L/'COORD_SIGNED')
    endorsed=record(L/'COORD_ENDORSED')
    settled=record(L/'COORD_SETTLED')
    b=signed['body']
    bh=sha(wire(b))
    need(b['role']==COORD and b['operator']==OP and b['leader']==leader==returned['parent'])
    need(b['decision']==scope['authority'] and b['shared']==OWNER and b['layout']==LAYOUT)
    need(b['status']=='O_RECEIVED_ONLY' and b['downstream_release'] is returned['downstream_release'] is False)
    need(b['exits']==exits and b['pins']==sha(wire(records)) and b['waits']==receipt['o_wait'])
    need(b['verified']==dict(received=pin(B/'received.json'),handover=pin(S/'O.handover.json')))
    need(b['completed_ns']==hand['at'] and b['elapsed_ns']==hand['at']-lock['at'])
    need(endorsement_ok(assigned,bh,leader,settled,signed,endorsed,b,returned))
    need(len(b['seeds'])==3)
    for i,z in enumerate(b['seeds']):
        prod=record(T/('%02d_commit.json'%(2*i)))
        confirm=record(T/('%02d_commit.json'%(2*i+1)))
        need(z['seed']==prod['seed']==confirm['seed']==20261006+i)
        need(z['same_input']==confirm['same_input'] and z['peak']==prod['peak'] and z['reserved']==prod['reserved'])
        need(z['tally']==prod['tally']==confirm['tally'] and prod['index']==confirm['index'])
        need(z['tally']['windows']==5858 and z['tally']['actions']==148468)
        need(z['same_input']['references']==z['tally']['references'])
        emit('ENV',seed=z['seed'],F_identity=sha(wire(z['F'])),O_identity=sha(wire(z['O'])),
             interpreter=prod['interpreter'],packages=select(prod['packages'],'torch numpy omegaconf PyYAML'),
             cuda=prod['cuda'],cudnn=prod['cudnn'],device=prod['device'],modules_sha=sha(wire(prod['modules'])),
             libraries_sha=sha(wire(prod['libraries'])))
    before,after=b['mtr_before'],b['mtr_after']
    fresh=(len(after['points'])==2 and after['points'][0][2]*1e9>=lock['at']
           and after['points'][1][2]*1e9<=hand['at'] and after['points']!=before['points']
           and after['actions_per_second'] is not None)
    emit('RECONCILED',scope='O_RECEIVED_ONLY',body=bh,signed=pin(L/'COORD_SIGNED'),settled=pin(L/'COORD_SETTLED'),
         wait_count=6,pins=39,elapsed_ns=b['elapsed_ns'],peak_bytes=max(z['peak'] for z in b['seeds']),
         reserved_bytes=max(z['reserved'] for z in b['seeds']),other_gpu_count=len(hand['gpu']['apps']),
         mtr_before=select(before,'at points actions_per_second'),mtr_after_points=after['points'],
         new_full_interval=fresh,mtr_interval_rate=after['actions_per_second'] if fresh else None,
         downstream_release=False)
    if any(exists(x) for x in locks):return 4
    if not coord or not coord['dead']:return 6
    if coord['status']==0:return 0
    if not (FINAL and LAYOUT==C2 and coord['status'] is None and coord['literal_blank'] and events==[]):return 6
    need(coord['pane']=='%3' and coord['pid']==3289404 and leader['tick']==16066735)
    need(bh=='ff98a90b61fcd5e278bd0c6c101d82cb2582c7b2cb894f5531e58e64c804a2d1')
    need(pin(L/'RETURN25')=='d533914c7f69458bc861357400290e6c270c0343ed4c9636b4bba01c40a9e1b0')
    need([z.strip() for z in history.splitlines() if z.strip().startswith('O_RECEIVED_ONLY')]==
         [' '.join(('O_RECEIVED_ONLY',order,bh,pin(L/'RETURN25')))])
    def blank():
        v=cmd('/usr/bin/tmux','-N','-L','WFO1307a01','display-message','-p','-t','%3',
            '#{session_name}|#{pid}|#{pane_id}|#{pane_pid}|#{pane_dead}|#{pane_dead_status}|#{pane_dead_signal}|x')
        need(v==RUN+'-coord26c|503573|%3|3289404|1|||x')
    blank()
    z=Path('/proc/3289404/stat')
    if exists(z):
        fields=z.read_bytes().rsplit(b')',1)[1].split()
        need(fields[:2]==[b'Z',b'503573'] and fields[19]==b'16066735')
    blank()
    ruling='464b85bdaa708985fbd841a416c53c26c117ded71d389a3165c0c9b8288a66c6'
    need(re.fullmatch('[0-9a-f]{64}',ruling) and len(set(ruling))>1)
    emit('C2_EXCEPTION',ruling=ruling,order=order,body=bh,returned=pin(L/'RETURN25'),status=None)
    return 0

def endorsement_ok(a,h,leader,s,e,v,b,r):
    return (e['endorsement']==pin(L/'COORD_ENDORSED') and v==dict(issuer=COORD,parent=leader['pid'],
        boot=BOOT,order=a['assignment'],body=h,verified=b['verified'],status='O_RECEIVED_ONLY') and
        s==dict(allocation=a['assignment'],returned=pin(L/'COORD_SIGNED'),body=h) and
        r['allocation']==a['assignment'] and r['result']==dict(body=h,signed=pin(L/'COORD_SIGNED'),
        endorsement=pin(L/'COORD_ENDORSED'),settled=pin(L/'COORD_SETTLED')))

try:
    rc=admin()
except Exception as exc:
    import traceback
    emit('UNCONFIRMED',error=type(exc).__name__,line=traceback.extract_tb(exc.__traceback__)[-1].lineno)
    rc=7
emit('OBSERVATION_END',observation_rc=rc,at_ns=time.time_ns())
sys.exit(rc)
WF_ADMIN_ONLY
