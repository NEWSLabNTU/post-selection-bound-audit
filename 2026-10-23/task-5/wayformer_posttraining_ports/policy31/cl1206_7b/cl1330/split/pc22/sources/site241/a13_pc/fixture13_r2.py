"""PC-only invented 2100 dates. No registry files, credentials, network or operational reader."""
from collections import Counter,defaultdict
from datetime import date,timedelta
from types import SimpleNamespace
import ast,hashlib,json,sys
from pathlib import Path
P=Path(__file__).resolve().parent
T=P.parents[8]
Q=P.parents[5]
def need(ok):
    if not ok:raise ValueError('fixture')
def load(path,h):
    b=path.read_bytes()
    need(hashlib.sha256(b).hexdigest()==h)
    return b
def extract(b,targets,scope):
    tree=ast.parse(b)
    defs=[f for f in tree.body if isinstance(f,ast.FunctionDef) and f.name in targets]
    need(len(defs)==len(targets))
    exec(compile(ast.Module(body=defs,type_ignores=[]),'component fixture','exec'),scope)
    return SimpleNamespace(**scope)
def comp(v,d,n,vbase,dbase):
    # Two neighbours per recurrent date, then deterministic additional edges and leaves.
    edges=[(i,(i+j)%v) for j in range(v) for i in range(d)]
    return [(i+dbase,j+vbase) for i,j in edges[:n]]
def build():
    edges=comp(13,36,134,0,0)+[(i,0) for i in range(36,50)]+[(0,13),(1,14)]
    edges+=comp(10,26,82,15,50)+[(i,15) for i in range(76,85)]+[(50,25)]+[(85,26)]
    need(len(set(edges))==len(edges)==243)
    cities=[name for name,n in [('boston',21),('las_vegas',141),('pittsburgh',19),('singapore',40),('未认证',22)] for _ in range(n)]
    dates=[(date(2100,1,1)+timedelta(days=i)).strftime('%Y.%m.%d') for i in range(86)]
    days=[dates[i]+'_veh-'+str(9000+j) for i,j in edges]
    text='recording_id,city,vehicle_day\n'+''.join('fake'+str(i)+','+cities[i]+','+d+'\n' for i,d in enumerate(days))
    return text.encode('utf-8-sig'),dates

def run():
    load(P/'source13.py','c437660405b6e48e7c9d39ed9ec143f095dde54250e4521ba83dadaa0035b0ad')
    sys.path.insert(0,str(P))
    import source13 as a
    base=T/'cl999_heldout_protected_build_prep'
    fn=load(base/'exec_glue/cl999g/s04/code/join_stats.py','fce6020c672465f8592692543daaf175ab4d70bf2c1931b377fd9a768845f8f1')
    orig=extract(fn,{'connected_blocks'},dict(defaultdict=defaultdict))
    reader=load(Q/'cl1330/wf_k31_day_mt/a13_22/a13.py','a71829ed80b02acf0cece7b5808162bfbfc85cdfe2e9f0b0f8b86b26d583e676')
    constants={n.targets[0].id:ast.literal_eval(n.value) for n in ast.parse(reader).body
               if isinstance(n,ast.Assign) and isinstance(n.targets[0],ast.Name) and n.targets[0].id in ('SIZES','HISTORY','FIELDS')}
    bands=load(Q/'cl1330/wf_k31_day_mt/r2/day_bands.py','6521c64708e3fb823219a240850ddc7092b1cb17dbfb247d829950d0b474b4e4')
    cities=next(ast.literal_eval(n.value) for n in ast.parse(bands).body if isinstance(n,ast.Assign) and isinstance(n.targets[0],ast.Name) and n.targets[0].id=='CITIES')
    nine=extract(reader,{'state','validate','partition'},dict(need=need,stats=orig,day=SimpleNamespace(CITIES=cities),**constants))
    recipe=load(T/'cl1330_keyan10/wf/approval22/roster22.py','8be0c79fdf8e66d35a147eb287b92dbbf124620e9b465f7fa725b191908e5cb8')
    group={}
    exec(compile(recipe,'roster22.py','exec'),group)
    raw,dates=build()
    rows=group['_map'](raw)
    need([sum(n>1 for n in Counter(r[k] for r in rows).values()) for k in ('vehicle','date')]==[23,62])
    # Select an arbitrary synthetic 29-date subset covering 92 synthetic days.
    freq=Counter(r['date'] for r in rows)
    dp={(0,0):()}
    for d in dates:
        for (n,m),v in list(dp.items()):
            if n<29 and m+freq[d]<=92:dp.setdefault((n+1,m+freq[d]),v+(d,))
    dev=set(dp[29,92])
    train=set(dates[20:64])
    tr=('vehicle_day,city\n'+''.join(dates[20+i%44]+'_veh-'+str(500+i)+',other-city\n' for i in range(564))).encode()
    prev=json.loads(a._training(tr))
    flags=[dict(day=[r['city'],r['vehicle_day']],date_seen_dev=r['date'] in dev,
                same_city_date_seen_training=None if i%2 else False) for i,r in enumerate(rows)]
    out=a._join(rows,flags,prev)
    check=a.graph_status(out,orig.connected_blocks)
    need(check['used'] and check['sizes']==[150,92,1])
    need(out==a._join(rows[::-1],[dict(f,same_city_date_seen_training=True) for f in flags[::-1]],prev))
    need(all(t['date_seen_training']==(t['date'] in train) for t in out.values()))
    need(nine.validate(out,rows[:-1])==out)
    group9=nine.partition(out)
    need(len(group9['date_seen']['seen'])==sum(r['date'] in dev|train for r in rows))
    need(nine.state(None,False)=='unknown' and nine.state(True,None)=='seen' and nine.state(False,False)=='unseen')
    other=[dict(r) for r in rows]
    item=next(r for r in other if r['date']==dates[0] and r['vehicle']=='9000')
    item.update(vehicle='9015',vehicle_day=dates[0]+'_veh-9015')
    merged=a._graph(other)
    changed=a.graph_status(merged,orig.connected_blocks)
    need(not changed['used'] and changed['reason'] and all(x['block'] is None for x in merged.values()))
    bad=[]
    def refuse(k,f):
        try:f()
        except ValueError:bad.append(k)
        else:raise RuntimeError(k)
    refuse('registry_digest',lambda:a.project_training(tr))
    refuse('registration_count',lambda:a._training(tr.rsplit(b'\n',2)[0]))
    refuse('missing_day',lambda:a._join(rows,flags[:-1],prev))
    refuse('duplicate_day',lambda:a._join(rows,flags+[flags[0]],prev))
    refuse('city_mismatch',lambda:a._join(rows,[dict(flags[0],day=['x',flags[0]['day'][1]])]+flags[1:],prev))
    refuse('source',lambda:a._join(rows,flags,dict(prev,source_sha256=a.DEV)))
    refuse('date_coverage',lambda:a._join(rows,flags,dict(prev,dates=prev['dates'][:-1])))
    refuse('dev_type',lambda:a._join(rows,[dict(flags[0],date_seen_dev=1)]+flags[1:],prev))
    refuse('wrong_block',lambda:nine.validate({**out,rows[0]['vehicle_day']:dict(out[rows[0]['vehicle_day']],block=9)},rows))
    refuse('blind_pin',lambda:a.bind({},b'',b'',roster_sha256='wrong',training_projection_sha256='wrong'))
    return out,dict(scope='synthetic only, no live pins or source reads',graph=check,NA_graph=changed['sizes'],
        count=len(out),reader_functions=['validate','partition','state'],faults=bad,same_city_ignored=True)
if __name__=='__main__':
    out,summary=run()
    for n,v in [('SYNTHETIC_DAYS.json',out),('CHECK.json',summary)]:
        with (P/n).open('xb') as f:f.write((json.dumps(v,sort_keys=True,separators=(',',':'))+'\n').encode())
    print(summary)
