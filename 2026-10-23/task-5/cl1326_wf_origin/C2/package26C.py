"""Assemble static C candidate only. No runtime imports."""
from pathlib import Path
import ast,io,zipfile,json,hashlib,difflib
B=Path(__file__).resolve().parent
D=B.parent
T=D.parent
Y=T/'cl1326_keyan10/coordC'
A=D/'B2'
def need(x):
    if not x:raise ValueError('hold')
def sha(x):return hashlib.sha256(x).hexdigest()
def load(p,h):
    data=p.read_bytes()
    need(sha(data)==h)
    return data
def put(n,data):
    with (B/n).open('xb') as f:need(f.write(data)==len(data))
    need((B/n).read_bytes()==data)
    print(n,sha(data))
def only(x,a,b):
    need(x.count(a)==1)
    return x.replace(a,b)
def wire(obj):return (json.dumps(obj,sort_keys=True,separators=(',',':'))+'\n').encode()
old=json.loads(load(A/'LAYOUT.json','4a7d8fd3e4a525b43651666ad7b43a337ed1a456d9aa9adcf3796592793d64dc'))
src={k:load(A/k,v) for k,v in old.items()}
src['receipt26.src']=load(A/'receipt26.src','13952796eeaf58e2fa26035168495f8ed4d20c01e508a278428626f11457f8d8')
partial=json.loads(load(D/'C/PARTIAL9.json','11368e26ee05102063d913c4f24478badb519e53181b2fc2e0ba8102c36bf779'))
files={k:load(D/'C'/k,v) for k,v in partial.items()}
files['registrar.py']=load(Y/'registrarC2.py','caa46129adfcc132cafdc1d53f2afe8911bbdd04537f10bbecf50756e30552a1')
load(Y/'launch.template','e5a40ce88215e21277b8681a752f4fa4022f65f45e92b90cba375dda8b2b2bf7')
b=files['bridge26.py'].decode()
b=only(b,'    t.o_unused()\n    t.cpu_unused()',"""    t.o_unused()
    t.cpu_unused()
    # Repeat the same HP check after a potentially long wait and under the original lock.
    hp=HOME/'cl131/cl1005_multiobj/heldout'
    t.vacant([hp/('HP07-a01'+ext) for ext in ('.coord','.code','.slot24')]+[hp/'pair1303/HP07-a01'])""")
b=only(b,'class Shared:',"""def live_budget(d):
    base=d['budget']
    need(base['other_ram']==0 and base['memory']==24*2**30 and base['reserve']==4*2**30)
    price=sys.modules['__main__'].k6()
    other=price['increment']
    need(type(other) is int and other>=0 and ((price['active'] is True and other>0)
         or (price['active'] is False and other==0)))
    return dict(base,other_ram=other)

class Shared:""")
b=only(b,'        self.site=dict(runtime=',"""        limits=live_budget(d)
        self.site=dict(runtime=""")
b=only(b,"t.budget(self.site['resources'],d['budget'],'O')","t.budget(self.site['resources'],limits,'O')")
b=only(b,"        t.budget(t.resources(),self.d['budget'],'O')","        limits=live_budget(self.d)\n        t.budget(t.resources(),limits,'O')")
files['bridge26.py']=b.encode()
pins={k:sha(v) for k,v in files.items()}
need(set(pins)==set(old) and {k for k in pins if pins[k]!=old[k]}=={'bridge26.py','server26.py','registrar.py'})
files['LAYOUT.json']=wire(pins)
r=load(D/'C/receipt26.src','91820e49d3cb082f6f5a85a1b56c466cfcee1eb1f2e81d86c774389d9716ea6a').decode()
r=only(r,'@LAYOUT@',sha(files['LAYOUT.json']))
r=only(r,"    if coord['dead']:\n        import re","""    import re
    notice=None
    try:
        raw=cmd('/usr/bin/tmux','-N','-L','WFO1307a01','capture-pane','-p','-J','-S','-','-t',coord['pane'])
        for line in raw.splitlines():
            match=re.fullmatch(r'WF26C_(ROOM|ADMIT) ([0-9]{1,20}) ([0-9]{1,20}) ([0-9]{1,20}) ([0-9]{1,20})',line.strip())
            if match:
                ts,free,other,required=map(int,match.groups()[1:])
                need(required==other+28*2**30 and 0<ts<=time.time_ns())
                if match[1]=='ADMIT':need(free>required)
                notice=dict(kind=match[1],at_ns=ts,available=free,k6_increment=other,required=required)
        emit('LAST_RESOURCE_NOTICE',notice=notice)
    except Exception:
        raw=''
        notice=None
        emit('LAST_RESOURCE_NOTICE',unconfirmed=True)
    if coord['dead']:""")
r=only(r,"            raw=cmd('/usr/bin/tmux','-N','-L','WFO1307a01','capture-pane','-p','-J','-S','-','-t',coord['pane'])\n",'')
r=r[:r.index("            wait=None")]+"""            event=record(root/'event26.json')
            need(pin(root/'event26.json')==order and event['layout']==LAYOUT)
            need(sha(wire(event['decision']))==decision and event['decision']['run']==RUN)
            need(pane(RUN+'-coord26c')==coord and not exists(L/'REGISTRAR25'))
            need(not any(exists(p) for p in [L/'COORD_INTENT',HOME/(RUN+'.issue23'),HOME/(RUN+'.occupied24'),S/'O.event']))
            emit('PRE_REGISTRATION',process=proc,last_resource_notice=notice,issued=False)
            if not FINAL and notice and notice['kind']=='ROOM':
                emit('RESOURCE_WAIT_OBSERVED',registered=False,terminal_unknown=True)
                return 0
"""+r[r.index("        emit('NO_REGISTRATION_OBSERVED'"):]
for k in ('@FINAL@','@ORDER@','@DECISION@'):need(r.count(k)==1)
ast.parse(r.split("<<'WF_ADMIN_ONLY'\n")[1].split('\nWF_ADMIN_ONLY')[0].replace('@FINAL@','False'))
for k,v in files.items():
    if k.endswith('.py'):ast.parse(v,k)
diff=[]
for k in ('registrar.py','bridge26.py','server26.py','receipt26.src'):
    new=r if k=='receipt26.src' else files[k].decode()
    diff.extend(difflib.unified_diff(src[k].decode().splitlines(True),new.splitlines(True),'B2/'+k,'C2/'+k))
a=load(A/'COLD26B.sh','ad5f547957961db00b81284a07c8afdc32edea17907ea452d3f9e2690cca834c')
prefix,body=a.split(b'RAW = {',1)
tail=body[body.index(b'DIR = os.O_DIRECTORY'):]
prefix=only(prefix,b"NAME = 'WF_COORD26B'",b"NAME = 'WF_COORD26C'")
raw={k:(sha(v),v.hex()) for k,v in sorted(files.items())}
script=prefix+b'RAW = '+repr(raw).encode()+b'\n'+tail
ast.parse(script.split(b"<<'COORD_ONLY'\n")[1].split(b'\nCOORD_ONLY')[0])
out=io.BytesIO()
with zipfile.ZipFile(out,'w') as z:
    for k,v in sorted(files.items()):z.writestr(zipfile.ZipInfo(k),v)
for k,v in sorted(files.items()):put(k,v)
put('receipt26.src',r.encode())
put('changes.diff',''.join(diff).encode())
put('WF26C.zip',out.getvalue())
put('COLD26C.sh',script)
items=[B/n for n in sorted(files)]+[B/k for k in ('receipt26.src','changes.diff','WF26C.zip','COLD26C.sh','package26C.py')]
items.extend([Y/'registrarC2.py',Y/'launch.template',A/'LAYOUT.json',D/'diag26/PANE2_ONLY.sh',D/'C/PARTIAL9.json',D/'C/receipt26.src'])
items.extend(T/'cl131_post_seed2_tools/phase_b/ssh_log'/('%d_10.4.42.241'%n)/f for n in (9745,9746,9747) for f in ('stdout.txt','meta.json'))
put('REVIEW.sha256',''.join(sha(p.read_bytes())+'  '+p.relative_to(T).as_posix()+'\n' for p in items).encode())
