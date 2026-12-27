"""Private A13 projection. No IO, service, grant, labels, raw positions or outcome API.
The original custodian authenticates the training projection and build roster.
Supply only the same in-memory CL999E buffer already verified by item 7.
"""
import csv,hashlib,io,json,re
from collections import Counter,defaultdict
from datetime import date
LIST='e0a2073f17297a5d72a81e958339a193eb91c24f172d611149514c51c9572494'
MAP='96334abe06a097a9464e33a9a1586ff5f1f43d43dc7a53bdb51728804c9038bb'
DEV='8998cbaa6b69655307d024c820ae6d3e4d5964a86f582b41f96b290863bac2df'
TRAIN='ce7d2a1fb5bc6c0a4f7a74d00ef5b7517b9f21d29268b4a678edc533c30f387b'
EXPOSURE='9d2ff9bd7b8f09fb79576e3ed1960c003c0a9d2987a2c5c9ab927908cb1f3ec6'
ASSEMBLER='e68a3968291d5767af42e81cb1131e8c9837b0b55deb74902d425d1d4e080a99'
CITIES={'boston':21,'las_vegas':141,'pittsburgh':19,'singapore':40,'未认证':22}
SIZES=(150,92,1)
def need(v):
    if not v:raise ValueError('A13 binding refused')
def sha(raw):return hashlib.sha256(raw).hexdigest()
def encode(x):return (json.dumps(x,sort_keys=True,separators=(',',':'),allow_nan=False)+'\n').encode()
def distinct(pairs):
    need(len(pairs)==len(dict(pairs)))
    return dict(pairs)
def calendar(x):
    need(type(x) is str and re.fullmatch(r'[0-9]{4}\.[0-9]{2}\.[0-9]{2}',x))
    date.fromisoformat(x.replace('.','-'))
    return x
def parts(day):
    m=re.fullmatch(r'([0-9]{4}\.[0-9]{2}\.[0-9]{2})_veh-([0-9]+)',day)
    need(m)
    return calendar(m[1]),m[2]

def _training(raw):
    t=csv.DictReader(io.StringIO(raw.decode('utf-8-sig'),newline=''))
    need(t.fieldnames and len(set(t.fieldnames))==len(t.fieldnames) and 'vehicle_day' in t.fieldnames)
    days=[parts(r['vehicle_day'])[0] for r in t]
    need(len(days)==564)
    return encode(dict(source_sha256=TRAIN,recordings=564,dates=sorted(set(days))))

def project_training(raw):
    """Only at an approved registry holder. Return a private date set, never raw rows."""
    need(type(raw) is bytes and sha(raw)==TRAIN)
    return _training(raw)

def _graph(records):
    need(len(records)==len({r['recording_id'] for r in records})==243)
    need(Counter(r['city'] for r in records)==CITIES)
    nodes={}
    membership=defaultdict(set)
    for r in records:
        day=r['vehicle_day']
        dt,v=parts(day)
        need(day not in nodes and r['recording_id'] and (dt,v)==(r['date'],r['vehicle']))
        nodes[day]=dict(city=r['city'],vehicle=v,date=dt)
        for k in ('vehicle','date'):membership[k,nodes[day][k]].add(day)
    need(sum(k=='vehicle' for k,_ in membership)==27 and sum(k=='date' for k,_ in membership)==86)
    todo=set(nodes)
    blocks=[]
    while todo:
        start=min(todo)
        stack=[start]
        todo.remove(start)
        seen={start}
        while stack:
            d=stack.pop()
            for k in ('vehicle','date'):
                new=todo & membership[k,nodes[d][k]]
                todo-=new
                seen.update(new)
                stack.extend(new)
        blocks.append(seen)
    blocks.sort(key=len,reverse=True)
    valid=tuple(map(len,blocks))==SIZES
    for i,group in enumerate(blocks,1):
        for d in group:nodes[d]['block']=i if valid else None
    return nodes

def graph_status(nodes,connected_blocks):
    """Check with the original authenticated join_stats.connected_blocks before sealing."""
    pairs={d:(r['vehicle'],r['date']) for d,r in nodes.items()}
    sizes,block=connected_blocks(pairs)
    need(len(nodes)==243 and set(block)==set(nodes))
    valid=tuple(sizes)==SIZES
    need(all(r['block']==(block[d] if valid else None) for d,r in nodes.items()))
    return dict(sizes=sizes,used=valid,reason=None if valid else 'component sizes are not exactly (150, 92, 1)',
                projection_sha256=sha(encode(nodes)))

def _join(records,flags,projection):
    nodes=_graph(records)
    need(set(projection)=={'source_sha256','recordings','dates'} and projection['source_sha256']==TRAIN
         and type(projection['recordings']) is int and projection['recordings']==564)
    dates=projection['dates']
    need(type(dates) is list and dates==sorted({calendar(d) for d in dates}) and len(dates)<=564)
    train=set(dates)
    seen=set()
    by_date={}
    for f in flags:
        city,d=f['day']
        need(d in nodes and d not in seen and nodes[d]['city']==city)
        seen.add(d)
        v=f['date_seen_dev']
        need(type(v) is bool or v is None)
        dt=nodes[d]['date']
        need(by_date.setdefault(dt,v) is v)
        nodes[d].update(date_seen_dev=v,date_seen_training=dt in train)
    need(seen==set(nodes))
    # Historical full-source checks. A contradiction is held, not repaired by reassignment.
    need(sum(v is True for v in by_date.values())==29 and len(set(by_date)&train)==44)
    need(Counter(z['date_seen_dev'] for z in nodes.values())=={True:92,False:151})
    return {d:nodes[d] for d in sorted(nodes)}

def bind(roster,exposure_bytes,training_bytes,*,roster_sha256,training_projection_sha256):
    """Return the exact daily dict for the A13 reader; both pins must be external."""
    need(sha(encode(roster))==roster_sha256 and roster['list_sha256']==LIST
         and roster['verified_mapping_sha256']==MAP)
    need(type(exposure_bytes) is bytes and len(exposure_bytes)==69812 and sha(exposure_bytes)==EXPOSURE)
    exp=json.loads(exposure_bytes,object_pairs_hook=distinct)
    pins=exp['inputs']
    need(exp['schema']=='cl999e-ho7b-exposure-v1' and exp['exclusion_list']=='m0')
    need((pins['list_sha256'],pins['dev_registry_sha256'],pins['training_pool_registry_sha256'],
          pins['assembler_sha256'])==(LIST,DEV,TRAIN,ASSEMBLER))
    need(type(training_bytes) is bytes and sha(training_bytes)==training_projection_sha256)
    tr=json.loads(training_bytes,object_pairs_hook=distinct)
    need(encode(tr)==training_bytes)
    return _join(roster['recordings'],exp['daily_flags'],tr)
