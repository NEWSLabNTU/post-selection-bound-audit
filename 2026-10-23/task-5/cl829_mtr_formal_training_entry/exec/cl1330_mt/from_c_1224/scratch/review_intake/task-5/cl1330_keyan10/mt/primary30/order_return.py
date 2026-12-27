"""Read the *received* administrative stream, never model inputs or private shards."""
import hashlib,json,math,re,sys
from pathlib import Path
P=Path(__file__).resolve().parent
H=lambda b:hashlib.sha256(b).hexdigest()
def require(ok,msg):
    if not ok:raise ValueError(msg)
def encode(v):
    return (json.dumps(v,allow_nan=False,separators=(',',':'),sort_keys=True)+'\n').encode()
def decode(h,s):
    x=json.loads(s)
    require(H(encode(x))==h,'receipt bytes')
    return x
def compare(t,cert):
    groups=[v for k,v in t.items() if k!='all']
    require(groups and (not cert or set(t)=={'all','1_vs_1'}),'batch support')
    n=t['all']
    require(n['n']==32,'native pairing')
    for k,v in t.items():
        require(k=='all' or re.fullmatch(r'\d+_vs_\d+',k),'batch labels')
        require(0<=v['six_set_flips']<=v['six_order_flips']<=v['n'],'order counts')
        for key,val in v.items():
            require(isinstance(val,(int,float)) and math.isfinite(val) and val>=0,'finite and nonnegative')
            if key=='n' or key.endswith(('_flips','_gt1mm')):
                require(type(val)==int and val<=v['n'],'count')
                require(k!='all' or sum(g[key] for g in groups)==val,'disjoint denominators')
            else:
                require(k!='all' or max(g[key] for g in groups)==val,'max')
    return dict(n=n['n'],top1=n['top1_flips'],six_order=n['six_order_flips'],six_set=n['six_set_flips'],
                above1mm={k:n[k+'_gt1mm'] for k in ('winner','ordered','all64')},
                peak_mm={k:n[k+'_max_abs_m']*1000 for k in ('winner','ordered','all64')},
                batches={k:v['n'] for k,v in t.items() if k!='all'})
def receive(blob,receipt,grant,gh,seed=None):
    require(H(blob)==receipt and H(grant)==gh,'external digest')
    g=json.loads(grant)
    s=g['seed'] if seed is None else seed
    joint=g['seed']=='07_then_08'
    require(s in ('07','08') if joint else s==g['seed']=='06','order scope')
    started={}; closed={}; records={}; status={}; role=None
    ex=None; pair=None; chain=None; last_wait=None
    lines=blob.decode('utf-8').splitlines()
    # The fixed progress command may append COMMITTED *after* the observation timestamp.
    stamp=r'\d{4}-\d\d-\d\dT\d\d:\d\d:\d\d\+08:00'
    if lines and re.fullmatch(stamp,lines[0]):
        cut,=[i for i in range(1,len(lines)) if re.fullmatch(stamp,lines[i])]
        require(all(x.startswith('COMMITTED ') or not x for x in lines[cut+1:]),'progress suffix')
        lines=lines[1:cut]+lines[cut+1:]
    for line in lines:
        if not line:continue
        prefix=line.split(' ',1)[0]
        if prefix=='CHAIN':
            require(joint and chain is None,'chain')
            head=re.fullmatch(r'CHAIN (None|0) EXIT (None|0) controller_bytes (\d+)',line)
            require(head is not None,'check server parent')
            chain,ex,_=head.groups()
        elif prefix=='EXIT':
            require(not joint and ex is None,'parent')
            ex=line.split()[1]
        elif prefix in ('formal','certificate'):
            role,kind,h,payload=line.split(' ',3)
            z=decode(h,payload)
            if kind=='START':
                require(z['role']==role and z['grant']==gh and z['seed']==s and z['proof']['ready'] is True,'start')
                require(role not in started and (role=='formal' or 'formal' in closed),'sequence')
                require(g['from_ns']<=z['ns']<g['until_ns'],'time')
                started[role]=(h,z)
                records[role]={}
                status[role]={'start':h,'ns':z['ns'],'free_mib':z['proof']['free'],'net_bytes':z['proof']['net']}
            else:
                require(kind=='CLOSED' and role not in closed and z['release'] is False and z['role']==role,'closure')
                require(z['start']==started[role][0] and z['host']==records[role]['H'],'host')
                require(z['totals']==dict(windows=5858,actions=148468,windows_without_context_object=0,actions_equal_to_the_native_input=5858),'order totals')
                require(z['stages']==[records[role][p+'.exit'] for p in ('produce','verify')],'exit linkage')
                require(set(z['pins'])=={'RUN_IDENTITY.json','HEADER.json','LEDGER.jsonl','READBACK.json'},'pins')
                status[role].update(closed=h,order=z['totals']['actions'],matched=compare(z['tail'],role=='certificate'))
                closed[role]=z
        elif prefix=='HOST_CHECK_RECEIPT.json':
            _,h,v=line.split()
            require(v=='pass' and re.fullmatch('[a-f0-9]{64}',h),'H receipt')
            records[role]['H']=h
            status[role]['H']=v
        elif prefix in ('PRODUCED','produce.exit','verify.exit'):
            k,h,raw=line.split(' ',2)
            v=decode(h,raw)
            if k=='PRODUCED':
                require(v==dict(windows=5858,actions=148468,host=records[role]['H']),'produced')
            else:
                require(v['phase']+'.exit'==k and v['rc']==0 and v['start']<=v['end'],'stage')
            records[role][k]=v
            status[role][k]=h
        elif prefix=='COMMITTED':
            windows,actions,ns=map(int,line.split()[1:])
            # The log suffix may still be from O after O_CERT has started.
            def covers(r):
                phase=records[r].get('produce.exit')
                return (phase['start']<=ns<=phase['end'] if phase is not None
                        else started[r][1]['ns']<=ns)
            owners=[r for r in started if covers(r)]
            require(len(owners)==1 and 1<=windows<=5858 and 0<actions<=148468,'production')
            owner=owners[0]
            if owner not in closed:
                status[owner]['observed_commit']=dict(windows=windows,actions=actions,ns=ns)
        elif prefix=='PAIR_CLOSED':
            pair=line.split()[1]
            require(len(closed)==2 and H(encode(dict(grant=gh,seed=s,release=False,arms=closed)))==pair,'pair closure')
        elif prefix=='WAIT' and joint:
            item=json.loads(line.split(' ',1)[1])
            a=item['proof']
            require(a['ready'] is False and a['net']==a['available']+a['credit']-a['reserved']-g['other_ram_bytes'],'wait')
            last_wait=dict(phase=item['phase'],c_phase=a['c_phase'],time_ns=a['time_ns'],
                           free_mib=a['free'],net_bytes=a['net'],cpu=a['cpu']['ready'],
                           gpu_plan_mib=12288+a['growth']+g['other_gpu_mib'])
        elif prefix!='WAIT':
            raise ValueError('review original administrative stream')
    require(ex=='None' or ex=='0' and pair,'parent exit')
    if joint:
        require(chain is not None,'missing chain')
        return dict(seed=s,arms=status,exit=ex,chain_exit=chain,pair=pair,last_wait=last_wait,scientific_release=False)
    return dict(seed=s,arms=status,exit=ex,pair=pair,scientific_release=False)
if __name__=='__main__':
    num,receipt,gh=sys.argv[1:]
    require(re.fullmatch('[0-9]{5}',num),'administrative id')
    file=P.parents[2]/'cl131_post_seed2_tools/phase_b/ssh_log'/(num+'_10.4.42.241')/'stdout.txt'
    print(encode(receive(file.read_bytes(),receipt,(P/'grant06.json').read_bytes(),gh)).decode(),end='')
