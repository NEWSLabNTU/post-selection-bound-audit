"""Original holder adapter only. No path lookup, shell, transport, signing or data reader.
review(): exclusively on pre-authenticated archival references and clearances.
run(): caller holds exclusive scope; consume() is an external durable once operation.
finish(): caller supplies authenticated true exits and raw, bounded administrative streams.
No caller-supplied PASS. Unknown origin, site, purity or previous evidence => do not call.
"""
import json
import stat
from hashlib import sha256

N='NDPNet'
B='AutoBot'
S=(20261006,20261007,20261008)
LINK='70b829e3adb3e2cd43f79063810e7dd93027a2c04e30064f2d06a07f05d085ac'
ORDER='31ebce6867bc4f73ef89571a3591c3727e8ed34294de83bbb947fb6f3b436dfd'
CATEGORIES={N:('deployment','accepted','closed','complete','exit'),B:('product','day_order')}
LIMIT=1048576

class Hold(Exception):
    pass

def require(cond):
    if not cond: raise Hold()

def digest(buf):
    require(type(buf) is bytes and 0<len(buf)<=LIMIT)
    return sha256(buf).hexdigest()

def pack(obj):
    return (json.dumps(obj,sort_keys=True,separators=(',',':'),allow_nan=False)+'\n').encode('ascii')

def ref(h):
    require(type(h) is str and len(h)==64 and set(h)<=set('0123456789abcdef') and h!='0'*64)
    return h

def fields(obj,keys):
    require(type(obj) is dict and set(obj)==set(keys))

def slots(model):
    return (('deployment',)+tuple('%s-%s'%(k,s) for s in S for k in ('accepted','closed'))+
            ('complete','exit')) if model==N else tuple('product-'+str(s) for s in S)

def public(model,selected,day):
    # Only actual, verified objects from this request are reported. Unselected = unestablished here.
    out=[]
    for s in S:
        proved=[]
        for k in CATEGORIES[model]:
            if k=='day_order':
                if s in day: proved.append(k)
            elif k in selected or (k+'-'+str(s)) in selected: proved.append(k)
        out.append(dict(seed=s,verified=proved,missing=[k for k in CATEGORIES[model] if k not in proved]))
    return pack(out)

def _review(m,link):
    fields(m,('order','source','program','command','holder','issue','host','model','purpose','objects','prior'))
    model=m['model']
    require(model in (N,B) and m['order']==ORDER and m['source']==LINK and m['host']=='241'
            and m['purpose']=='missing-administrative-identities-only')
    for k in ('holder','program','command','issue'): ref(m[k])
    p=m['prior']
    ob=m['objects']
    require(type(ob) is dict and ob and set(ob)<=set(slots(model)))
    for name,r in ob.items():
        fields(r,('locator','history','clearance'))
        for v in r.values(): ref(v)
    require(len({v['locator'] for v in ob.values()})==len(ob))
    if model==N:
        fields(p,('session','release','config_pin','pid','uid','root','prefix','accepted','terminal'))
        for k in ('session','release','config_pin','root'): ref(p[k])
        require(all(type(p[k]) is int and p[k]>0 for k in ('pid','uid')))
        aa={str(s) for s in S if 'accepted-'+str(s) in ob}
        cc={str(s) for s in S if 'closed-'+str(s) in ob}
        fields(p['prefix'],aa)
        fields(p['accepted'],cc)
        for s in S:
            key=str(s)
            if key in aa: ref(p['prefix'][key])
            if key in cc: ref(p['accepted'][key])
            if key in aa & cc:
                require(p['accepted'][key]==ob['accepted-'+key]['history'])
        if 'complete' in ob:
            t=p['terminal']
            fields(t,('previous','last_closed','through','handoff'))
            require(ref(t['previous'])!=ref(t['last_closed']))
            if 'closed-20261008' in ob:
                require(t['last_closed']==ob['closed-20261008']['history'])
            require(t['through'] in (['primary'],['primary','supplement']))
            fields(t['handoff'],('primary','supplement'))
            require(t['handoff']['primary']=='accepted' and type(t['handoff']['supplement']) is str
                    and t['handoff']['supplement'])
        else: require(p['terminal'] is None)
    else:
        fields(p,(str(s) for s in S if 'product-'+str(s) in ob))
        for key,row in p.items():
            fields(row,('writer','codec','deployment','issuer','members','day_order','product'))
            for k in ('writer','codec','deployment','issuer','product'): ref(row[k])
            if row['day_order'] is not None: ref(row['day_order'])
            fields(row['members'],link.AB_NAMES)
            for h in row['members'].values(): ref(h)
    # The locator refers to a single holder-side object, never a client-supplied path.
    return pack(m)

def review(m,link):
    try:
        return _review(m,link)
    except Exception:
        pass
    raise Hold()

def _journal(link,p,slot,raw,snapshot):
    uid=p['uid']
    require(snapshot==((stat.S_IFDIR|0o700,uid),(stat.S_IFREG|0o600,uid,1),(stat.S_IFDIR|0o700,uid)))
    if slot=='complete':
        t=p['terminal']
        prev=t['previous']
        body=dict(stages=list(link.stages())+t['through'],handoff=t['handoff'])
    else:
        kind,key=slot.split('-')
        body={'seed':int(key)}
        if kind=='accepted':
            prev=p['prefix'][key]
            body['private']=ref(link.json_obj(raw)['body']['private'])
        else:
            prev=p['accepted'][key]
    exact=link.wire(dict(attempt=link.ATTEMPT,session=p['session'],previous=prev,stage=slot,body=body))
    require(raw==exact)

def _run(m,pin,bound,port,link):
    raw_plan=review(m,link)
    require(digest(raw_plan)==ref(pin))
    model=m['model']
    p=m['prior']
    objects=m['objects']
    fields(bound,('program','source','command','order','holder','issue','host','model'))
    require(all(v==m[k] for k,v in bound.items()))
    if model==B:
        # Original holder supplies only the already checked, authenticated historical index.
        ab=port.index(link.AB_INDEX)
        for key,old in p.items():
            require(ab[key]['products_sha256']==old['product'])
            require(port.codec_identity(key)==old['codec'])
    else:
        require(port.bound_root()==p['root'])
    require(review(m,link)==raw_plan)
    # No object operation prior to this confirmation. Rejection or uncertain response stops.
    require(port.consume(m['issue'],pin)==(m['issue'],pin))
    day=[]
    for slot in slots(model):
        if slot not in objects: continue
        r=objects[slot]
        data,snapshot=port.once(slot,r['locator'],r['clearance'],LIMIT)
        require(digest(data)==r['history'])
        if model==N:
            if slot=='deployment':
                # Original verified, purely administrative projection, never a recomputed cfg.
                d=port.project(slot,data)
                expected=dict(attempt=link.ATTEMPT,session=p['session'],release=p['release'],
                        config_pin=p['config_pin'],pid=p['pid'],kit=link.KIT,package=link.P01,
                        reader=link.READER,writer=link.WRITER,members=link.KIT_MEMBERS)
                require(pack(d)==pack(expected))
            elif slot=='exit':
                x=link.json_obj(data)
                require(type(x['pid']) is int and x['pid']==p['pid'] and type(x['rc']) is int and x['rc']==0)
            else:
                _journal(link,p,slot,data,snapshot)
        else:
            key=slot.split('-')[1]
            seed=int(key)
            row=p[key]
            idx=ab[key]
            # Original authenticated decoder must prove that the preimage commits the full list.
            preimage,inventory,ctx=port.project(slot,data)
            require(digest(preimage)==row['product'])
            expected=dict(model=B,seed=seed,**{k:row[k] for k in ('issuer','deployment','writer','codec')},
                          **{k:idx[k] for k in ('entry','environment','entry_sha256','environment_sha256')})
            if row['day_order'] is not None:
                expected['day_order']=row['day_order']
                day.append(seed)
            require(pack(ctx)==pack(expected) and type(inventory) is tuple)
            members={}
            for name,h in inventory:
                require(type(name) is str and name and name not in members)
                members[name]=ref(h)
            require(all(members[k]==h for k,h in row['members'].items()))
    require(review(m,link)==raw_plan)
    return public(model,objects,day)

def run(m,pin,bound,port,link):
    """Called by the original authenticated host. Never return error context on either stream."""
    try:
        return 0,_run(m,pin,bound,port,link)
    except BaseException:
        return 1,b''

def finish(m,pin,link,result):
    """No use until original independent supervisor, wrapper & audit have closed."""
    try:
        require(digest(review(m,link))==ref(pin))
        fields(result,('issue','command','pin','rc','child','stderr','stdout','stop'))
        require(result['issue']==m['issue'] and result['command']==m['command'] and result['pin']==pin)
        require(all(type(result[k]) is int and result[k]==0 for k in ('rc','child')))
        require(result['stderr']==b'' and result['stop'] is False)
        day=[] if m['model']==N else [int(s) for s,r in m['prior'].items() if r['day_order'] is not None]
        exact=public(m['model'],m['objects'],day)
        require(type(result['stdout']) is bytes and result['stdout']==exact)
        return exact
    except BaseException:
        pass
    raise Hold()
