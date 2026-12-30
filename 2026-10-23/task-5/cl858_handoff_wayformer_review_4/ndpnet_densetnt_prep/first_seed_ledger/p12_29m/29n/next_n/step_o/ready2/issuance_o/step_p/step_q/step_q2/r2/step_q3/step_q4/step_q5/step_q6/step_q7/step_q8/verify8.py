"""Fresh local PC only. No operational material, no execution of rendered command."""
from pathlib import Path
import types,time,ast,json,inspect
from hashlib import sha256
D=Path(__file__).resolve().parent
def need(test,label):
    print(label, bool(test),flush=True)
    if not test:raise AssertionError(label)
def no(label,fn):
    try:fn()
    except (ValueError,KeyError):need(True,'reject '+label)
    else:raise AssertionError(label)
def get(n,pin):
    raw=(D/n).read_bytes()
    need(sha256(raw).hexdigest()==pin,n)
    return raw
get('RESUME8.txt','3e16ed381b6a778e2c7b342014cd9872adc9886d17bbc807c8f2b515bffee896')
s=get('dispatch8.ps1','0e98f613eab6c9aa92e80baba65a0ff2788f1d96aa68ad4822095a44b77c3673')
b=get('pack8.py','a47bf2910699da8976d1deb3ec34bb13909f9f3388dc9db0500ecece049163a8')
need(s.count(b'--script ')==1 and sha256(b).hexdigest().encode() in s,'dispatch single')
p=types.ModuleType('local')
p.__file__=str(D/'pack8.py')
exec(compile(b,p.__file__,'exec'),vars(p))
j=p.bridge()
inv=j.inventory()
for k in inv:j.source(inv,k)
o,f,l,ref,paths,pins,landing=j.globals_registry(inv)
need(len(paths)==9 and len(pins)==6 and all(l[s]['manifest']==pins['manifest/'+s]
    for s in j.module(inv,'L').SEEDS),'registered nine paths and six independent pins')
need(l['scripts']['FACTS.tsv']==f and len(ref)==64 and len(l['landing'])==64,'source and admin references')
need(all(len(l[s][k])==64 for s in j.module(inv,'L').SEEDS for k in ('readback','receipt')),'embedded')
q=j.module(inv,'issue')
need(q.PINS['B']==j.module(inv,'B').BOOK and inv['issue'][1]==j.module(inv,'B').ISSUE,'live issue')
for k in ('S','M','A','K','J','P','U','Z'):q.code(j.source(inv,k),k)
origin=j.module(inv,'B').verify_public(j.source(inv,'public'))
no('old reservation',lambda:j.fresh(origin,time.time_ns()))
q0=dict(row=('NDPNet',86400,32<<30,j.OLD_END,j.OLD_END+10),cpu=23,
        admitted_ns=j.OLD_END+1,expires_ns=j.OLD_END+10+86400*10**9)
j.fresh(q0,j.OLD_END+2)
no('cutoff',lambda:j.fresh(q0,j.OLD_END+10))
no('wrong cpu',lambda:j.fresh(dict(q0,cpu=22),j.OLD_END+2))
test={'x':(b'local',{'key':[3]})}
need(j.decode(j.box(test))==test,'roundtrip')
no('reserved key',lambda:j.box({'$bytes':'raw'}))
no('raw input',lambda:p.decode({k:json.dumps({x:None for x in v}|({'ref_blob':0} if k=='holder' else {})) for k,v in p.SECTIONS.items()}))
need('derived' not in p.SECTIONS['holder'] and 'pair' in p.SECTIONS['holder'],'five positions')
cmd=p.compose({})
need(cmd.count(b' -IB -X utf8 - ')==1 and b'--script ' not in cmd,'only interpreter')
need(p.original()[2]['issue']==inv['issue'][1] and p.MAP==j.SOFT,'same packet')
print('RESULT: PASS')
