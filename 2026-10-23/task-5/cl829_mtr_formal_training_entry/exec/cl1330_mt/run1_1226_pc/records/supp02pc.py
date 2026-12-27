from pathlib import Path
import sys,hashlib,json,re
src=Path(__file__).resolve()
home=src.parent.parent
root=home.parents[3]
mt=home.parent
rec=home/'records'
rec.mkdir(exist_ok=True)
out=(rec/(src.stem+'.txt')).open('x',encoding='utf8')
def say(*x):print(*x,file=out,flush=True)
def sha(x):return hashlib.sha256(x).hexdigest()
def ck(name,a,b):
    say(name,'observed',a,'expected',b)
    if a!=b:raise SystemExit(2)
ck('script',sha(src.read_bytes()),sys.argv[1])

import os,ast
rel=home/'RELEASE.json'
ck('C92',sha(rel.read_bytes()),'c03926121d22c94164fa4a17975b1982fde2dbefec9bd0f6593d9dd0c54f30c9')
v=json.loads(rel.read_bytes())
t=mt/'first_read_two_kept'
code=t/'code'
carrier=home/'carrier26_r2.py'
ck('C67',sha(carrier.read_bytes()),'f74b2efbf96230118428301fca1eaf446010cded0e5dfe3259ddeef95587f228')
pins=ast.literal_eval(next(n.value for n in ast.parse(carrier.read_bytes()).body if isinstance(n,ast.Assign) and n.targets[0].id=='pins'))
for k in ['after06.sh','active07.sh','active08.sh','close07.sh','close08.sh','look_all0.sh','look_all540.sh','shards.sh']:
    ck('carrier '+k,sha((home/k).read_bytes()),pins[k])
    tag='once' if k=='after06.sh' else '0003' if k=='shards.sh' else '0001'
    ck('PC unused '+k+' '+tag,os.path.lexists(rec/('wire_'+k+'_'+tag+'.txt')),False)
    for i,s in enumerate((home/k).read_text('utf8').splitlines(),1):
        if re.search(r'^STEP=|^SEED=|^WATCH=|previous=|stage==STEP|gate\(admin\)|not any\(admin|parent=cmd|not all\(v|runner\(',s):say(k,i,s)
ck('look41',sha((t/'watch/look41.py').read_bytes()),'3f10cc3920c6a44b0ecee43ec3f4d73b1045ae4f52e31da0a6a37efb4c48d4f1')
ck('manual',sha((t/'WATCH_MTR_WOMD_FIRST_READ_20261225_r4.md').read_bytes()),'bf9ab52f0fef2209c4a9a4e9c33dc3f8367431f8c88d2a1d430e4d40b146a952')
say('access registration only',v['access_log'])
sources={}
for k,h in v['code'].items():
    if not k.endswith('.py'):continue
    p=code/k
    ck('code '+k,sha(p.read_bytes()),h)
    sources[k]=p.read_text('utf-8-sig').splitlines()
say('code only count',len(sources))
for k,i,term in [('staged_r11.py',199,'Sdonor_choice=z.fit.donor_choice'),('check_records42.py',77,"'Sdonor'")]:ck(str((k,i,term)),term in sources[k][i-1],True)
for k,lines in sources.items():
    for i,s in enumerate(lines,1):
        if re.search(r's_?donor|donor_choice|main_table|ordinary_eight|^ARMS\s*=',s,re.I):
            say(k,i,s)
ck('after',sha(src.read_bytes()),sys.argv[1])
