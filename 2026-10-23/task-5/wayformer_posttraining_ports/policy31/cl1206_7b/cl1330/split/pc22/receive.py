"""Offline transport interface. Authentication, external one-use arbitration and
authority checks are caller responsibilities. No network/launch functionality."""
import json, hashlib, os, re, struct
from pathlib import Path
import split as s

def require(ok, reason):
    if not ok:
        raise ValueError(reason)

def write_once(path, data):
    with path.open('xb') as f:
        f.write(data)
        f.flush()
        os.fsync(f.fileno())

def encode(x):
    return (json.dumps(x,ensure_ascii=True,sort_keys=True,separators=(',',':'),allow_nan=False)+'\n').encode()

def digest(b):
    return hashlib.sha256(b).hexdigest()

def ref(path):
    return dict(path=str(path),sha256=digest(path.read_bytes()))

def checked(path,pin):
    raw=path.read_bytes()
    require(digest(raw)==s.sha(pin),'changed bytes')
    return json.loads(raw)

def layout(stage,members):
    require(stage in s.PHASES[2:6],'phase')
    cache=stage=='project'
    prefix='cache' if cache else stage
    fixed={prefix+'/INDEX.json'}
    if not cache:
        fixed.update((prefix+'/HEADER.json',prefix+'/COMPLETE.json',prefix+'.controls.json'))
    names=set(members)
    ids={n[len(prefix)+1:-4] for n in names if re.fullmatch(prefix+r'/[a-f0-9]{64}\.npz',n)}
    require(ids and names==fixed|{prefix+'/'+i+ext for i in ids for ext in
                                (('.npz',) if cache else ('.npz','.json'))},'member set')
    for h in members.values():
        s.sha(h)

def frame(source, stream, stage, members):
    """One bounded stream per receipt. Member order is the sorted manifest order."""
    layout(stage,members)
    for name,h in sorted(members.items()):
        path=source/name
        require(path.resolve()==path,'noncanonical source')
        raw=path.read_bytes()
        require(digest(raw)==h,'source digest')
        stream.write(struct.pack('>Q',len(raw)))
        stream.write(raw)

def exact(stream,n):
    parts=[]
    while n:
        data=stream.read(min(n,1048576))
        require(data,'short frame')
        parts.append(data)
        n-=len(data)
    return b''.join(parts)

def accept(root,stream,stage,members,manifest_pin,limit,link,expected_link,verify,cut=None):
    """Caller owns a fresh, private, trusted local root. The ACK is the last write.
    link is recomputed from the authenticated receipt prefix at destination.
    verify must rederive the exact member map and validate the local artifacts."""
    layout(stage,members)
    require(s.sha(link)==s.sha(expected_link),'wrong predecessor')
    require(s.canonical_hash(members)==s.sha(manifest_pin),'manifest')
    require(type(limit) is int and limit>0 and root.resolve()==root,'destination')
    folder=root/('cache' if stage=='project' else stage)
    ack=root/(stage+'.ack')
    stop=root/(stage+'.stop')
    intent=root/(stage+'.intent')
    require(not any(os.path.lexists(x) for x in (intent,ack,stop,folder)),'spent or partial')
    if cut: cut('before_intent')
    write_once(intent,encode(dict(link=link,stage=stage)))
    try:
        if cut: cut('after_intent')
        folder.mkdir(mode=0o700)
        measured=[]
        count=0
        first=True
        # COMPLETE is quarantined until decoded metadata and all shards have passed.
        for name,h in sorted(members.items()):
            size,=struct.unpack('>Q',exact(stream,8))
            require(0<size<=limit-count,'byte budget')
            count+=size
            raw=exact(stream,size)
            require(digest(raw)==h,'wire digest')
            out=root/name
            write_once(out,raw)
            measured.append((name,digest(out.read_bytes())))
            if cut and name.endswith('/COMPLETE.json'): cut('complete_only')
            if first and name.endswith('.npz'):
                first=False
                if cut: cut('first_shard')
        require(not stream.read(1),'trailing bytes')
        s.match_transfer(members,measured,manifest_pin)
        require(verify()==members,'derived manifest')
        result=dict(stage=stage,link=link,manifest=manifest_pin,files=len(measured),bytes=count)
        if cut: cut('before_ack')
        write_once(ack,encode(result))
        require(ack.read_bytes()==encode(result),'ack readback')
        return result
    except BaseException:
        write_once(stop,encode(dict(stage=stage,link=link)))
        raise

def accepted(root,stage,expected):
    require(not os.path.lexists(root/(stage+'.stop')),'stopped')
    require((root/(stage+'.intent')).read_bytes()==encode(dict(stage=stage,link=expected['link'])),'intent')
    require((root/(stage+'.ack')).read_bytes()==encode(expected) and expected['stage']==stage,'ack')

def ledger_map(root,seed,cache,cache_sha,pins):
    tag='s'+str(seed)
    base=root/tag
    header,index,complete=[checked(base/(name+'.json'),pins[name]) for name in ('HEADER','INDEX','COMPLETE')]
    checked(root/(tag+'.controls.json'),pins['controls'])
    sides={s.sha(k):checked(base/(k+'.json'),v) for k,v in pins['sidecars'].items()}
    return s.ledger_members(seed,cache,cache_sha,header,index,complete,pins,sides)

def seed_refs(root,seed):
    tag='s'+str(seed)
    return dict(index=ref(root/tag/'INDEX.json'),header=ref(root/tag/'HEADER.json'),
                completion=ref(root/tag/'COMPLETE.json'),controls=ref(root/(tag+'.controls.json')))

def seed_evidence(root,seed,cache,cache_sha):
    tag='s'+str(seed)
    pins={k:ref(root/tag/(k+'.json'))['sha256'] for k in ('HEADER','INDEX','COMPLETE')}
    pins['controls']=ref(root/(tag+'.controls.json'))['sha256']
    pins['sidecars']={s.sha(w['window_id']):ref(root/tag/(w['window_id']+'.json'))['sha256']
                      for w in cache['windows']}
    return pins,ledger_map(root,seed,cache,cache_sha,pins)
