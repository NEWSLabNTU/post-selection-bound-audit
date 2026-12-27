"""241 only. No model or input access, no change of any existing lease."""
import os,subprocess,json,re,time
from pathlib import Path
from bound import HOME,read,need,enc,sha
ROOT=HOME/'mtr_formal_241/mt_cl1308_a02'
CODE='49b326e92f26eac1f89745b1a117ce8c0f844988b774b79fd9bdf82bc614189a'
SCHEDULE='0da4da1e4d73c44ea8199f7efef81b3558b6b38398e633f12a8da6fe0727949a'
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
    need(v['q6_reserved'] is False and v['predict_mib']==4096 and v['trace_mib']==24000)
    need(v['training_bytes']==8*G and v['trace_bytes']==16*G)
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
            else:need(absent(folder))
            continue
        issued=json.loads(read(g,v['grant']))
        start=json.loads(read(folder/'START.json',v['start']))
        req=start['request']
        need(issued['run']==req['run']==v['run'] and issued['source']==CODE)
        need(issued['seed']==req['seed']==int('202610'+tag[1:]) and issued['role']==req['role']==kind)
        need(start['grant']==sha(enc(dict(request=req,release=v['grant']))))
        need(issued['expires_ns']>=v['until_ns'] and time.time_ns()<v['until_ns'])
        if kind=='predict':
            priority=json.loads(read(ROOT/(str(req['seed'])+'.GPU0.priority.json'),issued['priority_sha']))
            need(priority['priority_proof']==SCHEDULE and priority['sharing']==SHARING)
            need(priority['gpu']=='GPU-0b2c709a-5d79-56b4-b644-14f02a3cc18f' and priority['exclusive'] is False)
            need(start['admission']['priority']==issued['priority_sha'])
            need(priority['mode']=='group_idle' or (priority['mode']=='shared' and
                  priority['peak_mib']+priority['margin_mib']<=v['predict_mib'] and priority['host_bytes']==8*G))
        if not absent(folder/'EXIT.json'):
            need(not initial)
            z=json.loads(read(folder/'EXIT.json'))
            need(z['start']==v['start'] and z['codes']==([0,0] if kind=='predict' else [0]))
        if not absent(ROOT/(tag+'.exit')):
            need(not initial and read(ROOT/(tag+'.exit'))==b'0\n' and (folder/'CLOSED.json').is_file())
def card(v,initial,smi,free,util):
    pred=v['tag'][0]=='p'
    q='compute-apps=pid,used_gpu_memory'
    if pred and not absent(ROOT/(v['tag']+'.exit')):pred=False
    if pred:
        a,t=live(v['tag'])
        need(a==v['pane'] and t.get(v['worker'])==v['tick'])
    rows=[tuple(map(int,line.split(','))) for line in smi(q).splitlines()]
    others=[(p,m) for p,m in rows if p!=os.getpid()]
    if pred:
        b,u=live(v['tag'])
        need(b==a and u.get(v['worker'])==v['tick'])
        need(len(others)==1 and others[0][0]==v['worker'] and 0<others[0][1]<=v['predict_mib'])
    else:need(not others)
    if initial:
        need(not any(p==os.getpid() for p,m in rows))
        if not pred:need(util==0)
        # Free already excludes the current worker. Reserve the full gap up to 4096.
        need(free>=v['trace_mib']+v['predict_mib']-(others[0][1] if pred else 0))
    return others

