"""241 only. No model or input access, no change of any existing lease."""
import os,subprocess,json,re,time
from pathlib import Path
from bound import HOME,read,need,enc,sha
ROOT=HOME/'mtr_formal_241/mt_cl1308_a02'
CODE='49b326e92f26eac1f89745b1a117ce8c0f844988b774b79fd9bdf82bc614189a'
SCHEDULE='26721788fdd340de0a22f3f48a265f41dfd369f89fc65feb87ecd57fc39f1e07'
SHARING='078a92eb40468cede1318855dbf75a6d752f25d52586754dd71891079aee3561'
G=2**30
def absent(*args):return all(not os.path.lexists(p) for p in args)
def live(tag):
    pane=subprocess.check_output(['/usr/bin/tmux','list-panes','-t','MT_CL1308_a02_'+tag,'-F','#{pane_pid}'],text=True,timeout=10).strip()
    need(pane.isdigit())
    pending=[int(pane)]
    tree={}
    while pending:
        pid=pending.pop()
        r=Path('/proc')/str(pid)
        if pid in tree:continue
        need(r.stat().st_uid==os.getuid())
        fields=(r/'stat').read_bytes().rsplit(b')',1)[1].split()
        need((str(pid)==pane or int(fields[1]) in tree) and fields[0] not in (b'X',b'Z'))
        tree[pid]=int(fields[19])
        pending+=list(map(int,(r/'task'/str(pid)/'children').read_text().split()))
    return int(pane),tree
def admission(d,order):
    need(order['seed']=='06')
    raw=read(d/'slot',order['slot_proof'])
    v=json.loads(raw)
    need(enc(v)==raw and v['run']=='MT-CL1308-a02' and v['tag'] in ('p07','p08','c06','c07','c08'))
    need(v['schedule']==SCHEDULE and v['sharing']==SHARING and v['package']==order['package'])
    need(all(v[k] is True for k in ('k6_t1_clear','q6_priority_clear','cpu_io_ok','throughput_ok','continuous_window')))
    need(v['q6_reserved'] is False and v['trace_mib']==12288 and v['trace_bytes']==10*G)
    # Original 241 F06 128-row process samples. Not a lifetime maximum.
    need(v['sample_sha']=='8a55322ba2474842c2bfdd894bcdbf2559602e12ab06fc4217541bd79cb75c16')
    need(v['sample_mib']==6710 and v['margin_mib']==5578 and v['upper_bound'] is False)
    need(v['tag'] in ('c07','p08','c08') and v['stage_serial'] is True)
    if v['training_bytes']==0:
        need(v['tag']=='c08' and v['predict_mib']==0 and v['training_returned'] is True)
        need(re.fullmatch('[0-9a-f]{64}',v['training_closed']))
    else:need(v['training_bytes']==8*G and v['predict_mib']==(4096 if v['tag']=='p08' else 0))
    need(v['from_ns']==order['from_ns'] and v['until_ns']==order['until_ns'] and v['reserve_ns']==order['reserve_ns'])
    need(all(re.fullmatch('[0-9a-f]{64}',v[k]) for k in ('resource_sha','grant','start','budget_sha')))
    return v
def stage(v,initial):
    need(absent(ROOT/'TRAINING_HOLD',ROOT/'HOLD.json',ROOT/'PRECHECK.json',ROOT/'COMMON_STOP'))
    current=v['tag']
    for tag in ('p06','c06','p07','c07','p08','c08'):
        kind='predict' if tag[0]=='p' else 'pair'
        folder=ROOT/('202610'+tag[1:]+'_'+kind)
        need(absent(folder/'HOLD.json',folder/'COMMON_STOP'))
        g=ROOT/(folder.name+'.grant.json')
        if tag!=current:
            if not absent(g):need(read(ROOT/(tag+'.exit'))==b'0\n' and (folder/'CLOSED.json').is_file())
            else:need(v['training_bytes'] and absent(folder))
            continue
        issued=json.loads(read(g,v['grant']))
        start=json.loads(read(folder/'START.json',v['start']))
        req=start['request']
        need(issued['run']==req['run']==v['run'] and issued['source']==CODE)
        need(issued['seed']==req['seed']==int('202610'+tag[1:]) and issued['role']==req['role']==kind)
        need(start['grant']==sha(enc(dict(request=req,release=v['grant']))))
        need(time.time_ns()<v['until_ns'])
        if v['training_bytes']:need(issued['expires_ns']>=v['until_ns'])
        if kind=='predict':
            priority=json.loads(read(ROOT/(str(req['seed'])+'.GPU0.priority.json'),issued['priority_sha']))
            need(priority['priority_proof']==SCHEDULE and priority['sharing']==SHARING)
            need(priority['gpu']=='GPU-0b2c709a-5d79-56b4-b644-14f02a3cc18f' and priority['exclusive'] is False)
            need(start['admission']['priority']==issued['priority_sha'])
            need(priority['mode']=='group_idle' or (priority['mode']=='shared' and
                  priority['peak_mib']+priority['margin_mib']<=v['predict_mib'] and priority['host_bytes']==8*G))
        if not v['training_bytes']:
            need(tag=='c08' and read(ROOT/'c08.exit')==b'0\n')
            e=read(folder/'EXIT.json')
            close=json.loads(read(folder/'CLOSED.json',v['training_closed']))
            need(json.loads(e)['codes']==[0] and json.loads(e)['start']==v['start'])
            need(close['exit_sha256']==sha(e) and req['ego']==36854 and req['cut_atol']==req['value_atol']==0)
            need(read(ROOT/'c08.receipt').splitlines()[1:]==[b'BEGIN',b'CLOSED '+v['training_closed'].encode()])
            continue
        if not absent(folder/'EXIT.json'):
            need(not initial)
            z=json.loads(read(folder/'EXIT.json'))
            need(z['start']==v['start'] and z['codes']==([0,0] if kind=='predict' else [0]))
        if not absent(ROOT/(tag+'.exit')):
            need(not initial and read(ROOT/(tag+'.exit'))==b'0\n' and (folder/'CLOSED.json').is_file())
def card(v,initial,smi,free,util):
    # Device free already reflects all current users. Only match our own bound worker.
    pred=v['tag']=='p08' and absent(ROOT/'p08.exit')
    resident=0
    if pred:
        a,t=live(v['tag'])
        need(a==v['pane'] and t.get(v['worker'])==v['tick'])
        rows=smi('compute-apps=pid,used_gpu_memory').splitlines()
        own=[int(m) for pid,m in (line.split(',') for line in rows) if pid.strip()==str(v['worker'])]
        b,u=live(v['tag'])
        need(b==a and u.get(v['worker'])==v['tick'])
        need(len(own)==1 and 0<own[0]<=v['predict_mib'])
        resident=own[0]
    if initial:need(free>=v['trace_mib']+v['predict_mib']-resident)
    return dict(training_mib=resident,utilization=util)

BOOT='a11acd87-d3ec-4314-b818-3d5377592b66'
def effective_cpu():
    base=Path('/sys/fs/cgroup')
    sub,=[v[4:] for v in Path('/proc/self/cgroup').read_text().splitlines() if v.startswith('0::/')]
    p=base/sub
    need(p.resolve(strict=True)==p and (base==p or base in p.parents))
    limit=len(os.sched_getaffinity(0))
    while True:
        if (p/'cpu.max').is_file():
            q,n=(p/'cpu.max').read_text().split()
            if q!='max':limit=min(limit,int(q)/int(n))
        if p==base:return limit
        p=p.parent

def current_cpu():
    rows=subprocess.check_output(['/usr/bin/vmstat','-n','1','4'],text=True,
        env=dict(LC_ALL='C',PATH='/usr/bin:/bin'),timeout=12).splitlines()
    cap=effective_cpu()
    keys=rows[1].split()
    data=[list(map(int,row.split())) for row in rows[3:]]
    need(len(data)==3 and all(len(r)==len(keys) for r in data))
    sums={k:sum(r[keys.index(k)] for r in data) for k in ('id','wa','si','so','bi','bo')}
    need(cap*sums['id']>=2*100*len(data))
    need(not all(r[keys.index('si')]+r[keys.index('so')]>0 for r in data))
    return dict(capacity=cap,load=os.getloadavg()[0],interval_sums=sums)

def leaf_bytes(pid,tick):
    r=Path('/proc')/str(pid)
    def identity():
        st=(r/'stat').read_bytes().rsplit(b')',1)[1].split()
        need(r.stat().st_uid==os.getuid() and st[0] not in (b'Z',b'X') and int(st[19])==tick)
        need(not (r/'task'/str(pid)/'children').read_text().strip())
    def sizes(name,keys):
        fields={}
        with (r/name).open('rt') as stream:
            for line in stream:
                k,_,tail=line.partition(':')
                if k not in keys:continue
                v,u=tail.split()
                need(k not in fields and v.isdigit() and u=='kB')
                fields[k]=int(v)*1024
        return [fields[k] for k in keys]
    identity()
    anon,swap=sizes('status',('RssAnon','VmSwap'))
    private,pss=sizes('smaps_rollup',('Anonymous','Pss_Anon'))
    identity()
    return conservative(anon,swap,private,pss)
def conservative(anon,swap,private,pss):
    if swap or not 0<=pss<=private:return 0
    return max(0,min(anon,2*pss-private))
def own(v):
    # The independently bound slot identifies eligible leaves. No scan for extra processes.
    leaves=v.get('leaves',[])
    if not leaves or v['training_bytes']==0:return {}
    need(len(leaves)<=(2 if v['tag'][0]=='p' else 1))
    need(len({pid for pid,tick in leaves})==len(leaves))
    need(all(type(x) is int and x>0 for row in leaves for x in row))
    vals={}
    boot=Path('/proc/sys/kernel/random/boot_id')
    if boot.read_text().strip()!=BOOT:return {}
    pane,tree=live(v['tag'])
    need(pane==v['pane'])
    for pid,tick in leaves:
        if pid==pane or tree.get(pid)!=tick:continue
        try:vals[pid]=leaf_bytes(pid,tick)
        except (OSError,KeyError,ValueError,IndexError):continue
    a,b=live(v['tag'])
    need(a==pane and boot.read_text().strip()==BOOT)
    return {pid:vals[pid] for pid,tick in leaves if pid in vals and b.get(pid)==tick}
def allocations(v,credit30):
    # The externally authenticated slot binds the release receipt and residual commitments.
    # A missing PID, a time limit or a zero credit never releases the 94 GiB.
    returned=v.get('k6_return')
    other=v['other_unfunded_bytes']
    need(type(other) is int and other>=0)
    if returned is None:
        credit=credit30(dict(boot=BOOT,k6_tick=31464776,credit_anon=True))
        need(0<=credit<=70*G)
        return 94*G+other,credit
    need(returned['decision']=='RETURNED' and returned['boot']==BOOT and
         returned['pid']==3654495 and returned['tick']==31464776 and
         returned['released_bytes']==94*G and returned['t1_reconciled'] is True)
    need(re.fullmatch('[a-f0-9]{64}',returned['terminal_sha']) and
         re.fullmatch('[a-f0-9]{64}',returned['release_sha']))
    need(Path('/proc/sys/kernel/random/boot_id').read_text().strip()==BOOT)
    try:Path('/proc/3654495').stat()
    except ProcessLookupError:pass
    except FileNotFoundError:pass
    else:raise ValueError('K6 release conflict')
    return other,0
def headroom(v,available30,credit30):
    stage(v,True)
    before=own(v)
    reserved,credit=allocations(v,credit30)
    ram=available30()
    after=own(v)
    stage(v,True)
    actual=min(v['training_bytes'],sum(min(x,after.get(i,0)) for i,x in before.items()))
    required=reserved+v['training_bytes']+v['trace_bytes']-credit-actual
    need(ram>=required)
    return dict(ram=ram,credit=credit,training_credit=actual,reserved=reserved,required=required)
