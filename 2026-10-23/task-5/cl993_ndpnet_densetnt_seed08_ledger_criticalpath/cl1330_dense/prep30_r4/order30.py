"""PC-only formatting and receipt comparison. No authority, network, reservation or code import.
Use only with independently authenticated final evidence, never with sample receipts."""
from pathlib import Path
import sys, json, hashlib, re, time, os
D=Path(__file__).resolve().parent
K=D.parent/'join30'
W=K/'event30'
BLANK='328987e98007c252abfe78f763cddc2455559e0da559007baa7e9ca42dcb7b00'
HOSTS={'118':'newslab-118-server','241':'newslab-server-241'}
SITE={'118':'055b9e19f54d77ba43414daf4362cd39e0e009a826df2fc5d36a0b68c794aa9d',
      '241':'6ebf28f63d4a0e39feee51aa4b9a6c37669e80647fda60bff4c185432ffb3aa2'}
def require(ok):
    if not ok:raise ValueError('hold for reconciliation')
def unique(pairs):
    v=dict(pairs);require(len(v)==len(pairs));return v
def wire(v):return json.dumps(v,sort_keys=True,ensure_ascii=False,allow_nan=False).encode()
def sha(b):return hashlib.sha256(b).hexdigest()
def ident(v):return sha(wire(v))
def digest(h):require(type(h) is str and re.fullmatch('[0-9a-f]{64}',h) and int(h,16))
def raw(p,h):
    digest(h);require(p.resolve(strict=True)==p and p.is_file() and p.stat().st_nlink==1)
    b=p.read_bytes();require(sha(b)==h);return b
def event(n):
    p=W/(n+'.json')
    require(p.resolve(strict=True)==p and p.is_file() and p.stat().st_nlink==1)
    b=p.read_bytes();v=json.loads(b,object_pairs_hook=unique);require(wire(v)==b)
    return v
def shape(a,b):
    if isinstance(a,dict):
        require(type(b) is dict and set(a)==set(b))
        for k in a:shape(a[k],b[k])
    elif a is not None:require(wire(a)==wire(b))
def prepare(h):
    require(not os.path.lexists(W) and not os.path.lexists(D/'review_bytes.json'))
    template=json.loads(raw(D/'order_fields.json',BLANK))
    v=json.loads(raw(D/'handoff.json',h),object_pairs_hook=unique)
    shape(template,v)
    x=v['at_handoff'];u=v['proposed'];e=v['original_evidence_sha256']
    require(e['request']==v['request_r4_sha256'])
    for k,pin in e.items():
        b=raw(K/'evidence30'/k,pin)
        require(0<len(b)<=1048576)
        if k=='site_proof':
            reserve=json.loads(b,object_pairs_hook=unique)['reserve_241']
    require(len({e[k] for k in ('owner','accepted_K6','T1_private')})==3)
    require(x['K6_decision']=='accepted' and type(x['K6_groups']) is int and x['K6_groups']==107)
    require(x['exclusive'] is True and x['prior']=='unspent' and all(x['unspent'][k] is True for k in HOSTS))
    require(x['attempt'].startswith('DenseTNT-CL1330-T1-') and len(x['attempt'])>len('DenseTNT-CL1330-T1-'))
    for p in x['pairs'].values():digest(p)
    require(len(set(x['pairs'].values()))==3)
    for k in 'not_before_ns issue_by handoff_by seconds expires_ns site_until_ns terminal_by peak_bytes reserve_bytes remaining_quota disk_needed inode_needed'.split():
        require(type(x[k]) is int and x[k]>0)
    s=10**9;now=time.time_ns()
    require(x['not_before_ns']<=now<x['issue_by']*s<x['handoff_by']*s<x['expires_ns']<=x['site_until_ns'])
    require(x['expires_ns']<x['terminal_by']*s and x['expires_ns']-x['not_before_ns']<=48*3600*s)
    require(x['seconds']<=86400 and now+x['seconds']*s>=x['handoff_by']*s)
    require(x['cpus'] and all(type(c) is int and c>=0 for c in x['cpus']) and x['cpus']==sorted(set(x['cpus'])))
    require(x['peak_bytes']==70*2**30 and x['remaining_quota']>=x['disk_needed'])
    for k in ('attempt','site_until_ns','reserve_bytes'):require(wire(reserve[k])==wire(x[k]))
    growth=reserve['growth_by_commitment'];margin=reserve['margin_bytes']
    require(type(growth) is dict and all(k.strip() and type(v) is int and v>=0 for k,v in growth.items()))
    require(type(margin) is int and margin>0 and x['reserve_bytes']==sum(growth.values())+margin)
    for n,pin in [('FILES.json',u['tree']),('outer30_r2.json',u['bundle'])]+[('outer30_r2_'+k+'.json',p) for k,p in SITE.items()]:
        raw(K/n,pin)
    data=wire(dict(u,**e,**x,ruling=e['owner']))
    dest=D/'review_bytes.json'
    with dest.open('xb') as f:
        require(f.write(data)==len(data));f.flush();os.fsync(f.fileno())
    require(dest.read_bytes()==data)
    print('FOR INDEPENDENT MATCH ONLY',sha(data))
def compare(step,h):
    b=raw(D/'review_bytes.json',h);u=json.loads(b)
    require(wire(event('permit'))==b)
    stages={k:event('stage'+k) for k in HOSTS}
    outer=json.loads(raw(K/'outer30_r2.json',u['bundle']))
    tree=json.loads(raw(K/'FILES.json',u['tree']))
    for k,a in stages.items():
        require(all(wire(a[f])==wire(v) for f,v in u.items()))
        require(a['host']==k and a['code']==SITE[k] and a['entry']==outer['worker24.py'])
        require(a['host_identity']==ident([HOSTS[k],1000090,a['journal']]))
        require(a['environment']==ident([a['python_sha'],a['code'],a['journal'],k]))
    sessions={k:ident(v) for k,v in stages.items()}
    if step=='stage':print('stage',sessions);return
    facts={k:event('start'+k) for k in HOSTS}
    for k,f in facts.items():
        require(f['session']==sessions[k] and f['pid']>0 and f['issued_at']+u['seconds']>=u['handoff_by'])
        require(all(f[n]==stages[k][n] for n in ('host','attempt','host_identity','activation','pairs','seconds','entry','environment','code')))
        require(set(f['offers'])==set(u['pairs']))
        for seed,pub in f['offers'].items():
            require(pub['source'] is (k=='118') and pub['spec']['scope']=='T1')
            require(pub['spec']['pair']==u['pairs'][seed] and pub['spec']['seed']==int(seed))
    r=facts['241'];digest(r['configuration'])
    require(r['layout']==u['layout'] and r['provider_code']==u['provider_code'])
    require(r['bridge_registry']==tree['custody24.py'] and ident(r['event'])==u['activation'])
    require(set(r['sources'])==set(u['pairs']) and len(r['callbacks'])==9)
    for name,pin in r['callbacks'].items():require(tree[name+'.py']==pin)
    chain=r['event']['binding']
    require(chain['B5']==u['B5'] and set(chain['seeds'])==set(facts['118']['rows'])==set(u['pairs']))
    for n,item in facts['118']['rows'].items():
        z=chain['seeds'][n]
        require(all(item[k]==z[k] for k in ('B2_admin','anchor','ack')))
        require(item['grant']['build']==z['build'] and item['grant']['seed']==int(n))
    g=event('transport-draft')
    require(g==dict(u,sessions=sessions,facts={k:ident(f) for k,f in facts.items()},configuration=r['configuration']))
    if step=='start':print('transport for independent match',ident(g));return
    p=event('bind241');go=event('proposed')
    require(wire(p)==wire(event('bind118')) and p['authorization']==ident(g)==go['grant'])
    require(p['sessions']==sessions and p['configuration']==g['configuration'] and p['reader']==go['reader']!=ident(g))
    require(len(p['plans'])==3 and go['prepared']==ident(p) and go['both']==list(HOSTS))
    require(go['deadline']==u['handoff_by'] and set(go['argv'])==set(HOSTS))
    for key in [*p['plans'],p['reader'],*go['argv'].values()]:digest(key)
    if step=='bind':print('prepared + GO for independent match',ident(p),ident(go));return
    require(event('issue')==go and event('binary-exits')==dict(direct=False,eof=True,outer=[0,0]))
    v={k:event('transfer'+k) for k in HOSTS}
    for k,f in v.items():
        require(f['host']==k and f['go']==ident(go) and f['handoff']['pid']==facts[k]['pid'])
        require(f['handoff']['event']==sessions[k]==f['leg']['event'] and f['leg']['eof'] is True)
        require(f['handoff']['plans']==p['plans'])
    a,z=v['118'],v['241'];ex=a['exit'];d=event('detach241')
    require(ex['rc']==0 and ex['event']==sessions['118'] and ex['pid']==facts['118']['pid'])
    require(a['leg']['rx']==z['leg']['tx']>0 and a['leg']['tx']==z['leg']['rx']>0)
    require(a['handoff']['headers']==z['handoff']['headers'])
    ack=dict(reader=p['reader'],go=ident(go),grant=ident(g),leg241=ident(z['leg']),leg118=ident(a['leg']),
             source_rc=0,source_exit=ident(ex),argv=go['argv'],headers=a['handoff']['headers'],codes=[0,0],eof=True,until=go['deadline'])
    require(d['accept']==ident(ack) and d['reader']==p['reader'] and d['pid']==r['pid'] and d['at']<u['handoff_by']*10**9)
    print('handoff only',ident(d))
if __name__=='__main__':
    _,op,pin=sys.argv
    require(sys.flags.isolated and sys.dont_write_bytecode and __debug__)
    if op=='format':prepare(pin)
    else:
        require(op in ('stage','start','bind','detach'))
        compare(op,pin)
