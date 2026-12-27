"""From T5: python -I -B cl_mainline_review_timing_20261219/verify.py.
Offline audit of local hashes, administrative logs, permitted old aggregates and synthetic timing.
No model, network, launch, study inputs or persisted test grants. No random draws.
"""
from pathlib import Path
from datetime import datetime,timedelta,timezone
from decimal import Decimal as D, ROUND_CEILING
import ast,csv,hashlib,io,json,math,re,sys,time
P=Path(__file__).resolve().parent;root=P.parent
def rd(f): return (root/f).read_text('utf-8-sig')
def sha(b):return hashlib.sha256(b).hexdigest()
def h(f):return sha((root/f).read_bytes())
def readj(s):return json.loads(s,parse_float=D)
r='cl1329_keyan11/REPORT_TIMING_SUCCESSION_KEYAN11_20261219.md'
rc='cl1329_keyan11/CLAIMS_REPORT_TIMING_SUCCESSION_KEYAN11_20261219.txt'
pairs=re.findall(r'^C(\d+) \| sha \| T5\\(.*) \| ([0-9a-f]{64})$',rd(r),re.M)
c={int(n):p for n,p,d in pairs}
assert len(pairs)==len(c)==78 and all(h(c[int(n)])==d for n,p,d in pairs)
assert rd(rc).rstrip().endswith('RESULT: PASS') and h(r) in rd(rc)
print('Python',sys.version.split()[0],'report',h(r),'claims',len(c),'MATCH, receipt',h(rc))
site=rd(P/'live118.txt').split('---\n')[-1]; assert ' rc=0' in site
a02=readj(rd(c[5])); I=a02['cache']['init_seconds']
print('241 original a02 status',a02['status'],a02['original_worker_state'],'returned',a02['released'],'elapsed after cache h (not G)',round((a02['at_ns']-a02['cache']['at_ns'])/3.6e12,4),'I',I)
def quote(g):return int((I+g*D('133.5')).to_integral_value(rounding=ROUND_CEILING))+7200
def lim(hr):return (D(3600)*hr-I-7200)/D('133.5')
print('G scenario limits seconds for 48h and 64h with old I',lim(48),lim(64))
def byevent(block):
    ev={}
    for l in block.splitlines():
        try: row=readj(l)
        except Exception: continue
        if type(row)==dict and 'event' in row:ev[row['event']]=row
    return ev
g={}; digests=set()
for code,idx in zip('CDE',[20,22,70]):
    b=site.split(code+'_full_01\n')[1].split('EXIT 0')[0]
    obs=byevent(b);local=byevent(rd(c[idx]))
    for ev in ('group','end','memory'): assert obs[ev]==local[ev]
    st=obs['start'];m=obs['memory'];e=obs['end'];v=obs['group']
    assert st['N']==5858 and st['NE']==3247 and st['rows']==3299254 and st['driver']==h(c[25]) and set(st['threads'].values())=={'1'}
    assert v['key']==[1,'P0',0,0] and len(v['spans'])==18 and e['complete'] and 'EXIT 0' in rd(c[idx])
    pin=re.search('^([0-9a-f]{64})  -',b,re.M)[1]
    assert pin in rd(c[idx]);digests.add(pin)
    g[code]=v['G_seconds'];q=quote(g[code]);assert abs(sum(v['by_stage'].values())-g[code])<D('0.00001')
    print(code,'G',g[code],'memory serialization outside G',v['receipt_seconds'],'wall',e['wall_seconds'],'sample GB',m['peak_anon_plus_bank']/1e9,'3-bank estimate',m['three_bank_equivalent']/1e9,'quote s,h',q,round(q/3600,6),'vs48/64',q-172800,q-230400)
assert len(digests)==1
print('Synthetic projection hash each via 118',digests.pop())
print('E quote gap s vs 48,64',lim(48)-g['E'],lim(64)-g['E'],'ratio over E',lim(48)/g['E'],lim(64)/g['E'])
de=g['D']-g['E']; direct=D('195.48')-D('94.87')
print('D - E, score_prepared from rounded profile, remainder (not a variance estimate)',de,direct,de-direct)
print('E 107 x same G (illustration, not ETA)',float(g['E']*107/3600),'h; no change to ceiling or grant')
for ratio in ['1.00','1.25','1.50']:
    v=g['E']*D(ratio)
    print('sensitivity',ratio,'x E seconds',v,'quote',quote(v),'h',round(quote(v)/3600,4))
zone=timezone(timedelta(hours=8))
def when(ns):return datetime.fromtimestamp(ns/1e9,zone)
def hm(t):return t.strftime('%m-%d %H:%M:%S')
start=datetime(2026,12,19,8,30,tzinfo=zone)
for hp in [0,30.48,56.88]:
    print('Scenario only',hm(start),'plus HP hrs',hp,'plus E or 64 h',hm(start+timedelta(hours=hp,seconds=quote(g["E"]))),hm(start+timedelta(hours=hp+64)))
cap=next(readj(k[9:]) for k in rd(c[7]).splitlines() if k.startswith('capacity '))
mem=int(cap['memory']['MemAvailable'].split()[0])*1024
print('HP07 old snapshot',hm(when(cap['ts'])),'mem, short GiB',mem/2**30,(107045211160-mem)/2**30)
m={int(k):(int(t),int(n)) for k,t,n in re.findall(r'^mark (\d+) (\d+) (\d+)',rd(c[6]),re.M)}
t1,v1=m[5750]
log=re.findall(r'C_PROGRESS (\d+) (\d+) (\d+) (\d+)',rd(c[6]))[-1]
assert int(log[0])==5700
n=int(log[3]);done=int(log[2])+v1-m[5700][1]
for span in [50,200]:
    t0,v0=m[5750-span];rate=(v1-v0)*1e9/(t1-t0);end=when(t1)+timedelta(seconds=(n-done)/rate)
    print('06 5750 windows',done,'left',n-done,'since',span,round(rate,5),'C end',hm(end),'plus 2h',hm(end+timedelta(hours=2)))
def hit(idx):return list(map(int,re.search('C_COUNT (\\d+) (\\d+) (\\d+)',rd(c[idx])).groups()))
tt0,k0,m0=hit(9);tt,k,m1=hit(10)
elapsed=float(re.search(r'C_PID_ELAPSED_S ([.\d]+)',rd(c[10]))[1])
for label,rate in [('recent',(m1-m0)*1e9/(tt-tt0)),('cum',m1/elapsed)]:
    finish=when(tt)+timedelta(seconds=(n-m1)/rate)
    print('139 host clock 07',k,m1,label,round(rate,6),'end',hm(finish),'08 same speed +6.605h',hm(finish+timedelta(seconds=n/rate,hours=6.605)))
pins=readj(rd(c[46]))
for k,i in [('launch',44),('status',45)]:
    assert pins['requests'][k]['sha256']==h(c[i])
    assert bytes.fromhex(re.search(r"source = bytes.fromhex\('([0-9a-f]+)'\)",rd(c[i]))[1])==(root/c[41]).read_bytes()
assert pins['frozen']['toff29_r2.py']==h(c[40]) and pins['worker_sha256']==h(c[41])
prior=json.loads(rd(c[50]))
assert [p['expected_sha256'] for p in pins['input_paths_and_pins']]==[r['read']['sha256'] for r in prior['administrative']['reads']]
priorDA=list(csv.DictReader(io.StringIO(rd(c[53])),delimiter='\t'))[:3]
ref={n.targets[0].id:ast.literal_eval(n.value) for n in ast.parse(rd(c[40])).body if isinstance(n,ast.Assign)}
assert tuple(v[3] for v in prior['W2_side_mm'][:3])==ref['W2']
assert tuple(float(v['D_A']) for v in priorDA)==ref['D_A']
print('T_off launch/status and embedded worker, old inputs by #9679, W2 and DA exact. No table access.',h(c[44]))
# Compare dry documents with the actual pure schema predicate. Synthetic data remain in RAM.
def only(idx,names,env):
    src=ast.parse(rd(c[idx]))
    fs=[x for x in src.body if isinstance(x,ast.FunctionDef) and x.name in names]
    assert len(fs)==len(names)
    exec(compile(ast.Module(fs,type_ignores=[]),c[idx],'exec'),env)
a=dict(T5=root,AUTO=(root/c[64]).parent,hashlib=hashlib,Path=Path,json=json,re=re)
a['PINS']=ast.literal_eval(next(x.value for x in ast.parse(rd(c[68])).body if isinstance(x,ast.Assign) and x.targets[0].id=='PINS'))
only(68,('sha','enc','need','constants','build'),a)
chain,run,nxt=a['constants'](); enc=a['enc']
b=dict(hashlib=hashlib,json=json,re=re,time=time,RUN=run,NEXT=nxt,CHAIN=chain,ROLES=('science07','common','facts06','resource'))
only(67,('need','canonical','sha','digest'),b);b['enc']=b['canonical'];only(65,('parse',),b);only(64,('clearance',),b)
ch=dict(event=sha(b'not real'),review=sha(b'fake'),closed=sha(b'none'),run=run,next_run=nxt,nonce='toy')
ch=enc(ch);s=enc(dict(challenge=sha(ch),run=run,review=sha(b'fake'),closed=sha(b'none'),science07='PASS'))
for state in ('ACCEPTED','NOT_ACCEPTED'):
    f,q=a['build'](ch,s,state)
    slot=enc(dict(challenge=sha(ch),run=nxt,common_sha=sha(q),resource='RESERVED_08',valid_from=0,valid_until=int(time.time())+1))
    docs=dict(facts06=f,common=q,science07=s,resource=slot)
    data=enc({k:json.loads(x) for k,x in docs.items()});pins=enc({k:sha(x) for k,x in docs.items()})
    assert b['clearance'](data,pins,ch)['facts']['science06']==state
    try:b['clearance'](data,pins,enc(dict(json.loads(ch),nonce='another toy')))
    except ValueError:pass
    else:raise AssertionError('stale challenge')
    print('139 local-only fixture',state,'matches original clearance schema, stale challenge refused; COMMON_CLEAR is asserted by writer, not a science test')
