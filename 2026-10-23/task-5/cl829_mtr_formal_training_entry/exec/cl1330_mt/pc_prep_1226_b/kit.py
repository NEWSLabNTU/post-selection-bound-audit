from pathlib import Path
import sys,hashlib,json,re
src=Path(__file__).resolve()
home=src.parent
root=home.parents[3]
mt=home.parent
rec=home/'records'
out=(rec/(src.stem+'.txt')).open('x',encoding='utf8')
def say(*x):print(*x,file=out,flush=True)
def sha(x):return hashlib.sha256(x).hexdigest()
def ck(name,a,b):
    say(name,'observed',a,'expected',b)
    if a!=b:raise SystemExit(2)
ck('script',sha(src.read_bytes()),sys.argv[1])
p=mt/'first_read_pre06'
t=mt/'first_read_two_kept'
code=t/'code'
r=p/'RELEASE_CANDIDATE_MTR_WOMD_20261225_r4.json'
ck('r4',sha(r.read_bytes()),'73966b19d84de9d742fdc21b78910a3aea397e866b3f1abcf81bd412d8ad7bd9')
d=json.loads(r.read_bytes())
ck('mode,attempt,files',(d['mode'],d['attempt'],len(d['code'])),('real',1,81))
for path,pin in d['code'].items():
    f=code/path
    ck('under-code '+path,code in f.resolve().parents,True)
    ck(path,sha(f.read_bytes()),pin)
extras=sorted(str(f.relative_to(code)) for f in code.rglob('*') if f.is_file() and f.relative_to(code).as_posix() not in d['code'])
say('local unlisted names (do not include)',extras,'remote requires []')
for k in ['valid_from_ns','expires_ns','owner_ruling','counts','seeds']:say(k,d[k])
for k,v in d['ledgers'].items():
    for key,x in v.items():say('fields only',k,key,sorted(x) if isinstance(x,dict) else type(x).__name__)
for name,pin in [('watch/look41.py','3f10cc3920c6a44b0ecee43ec3f4d73b1045ae4f52e31da0a6a37efb4c48d4f1'),('watch/answer41.py','c64d02a4929464b79d094e636ee1d9d5628f8527c9aaca35a7e92687d6796ce6'),('fill_ruling44.py','7ce8983b3475933154d64c40bc0858bba92dd32d3ff97ff5b4c87b1165c4c8a8')]:
    ck(name,sha((t/name).read_bytes()),pin)
for f in (t/'site241/pack_r7.py',p/'site241/pack53.py',p/'site241/s01_sign.sh'):
    say('historical only',f,sha(f.read_bytes()))
for m in sorted(mt.glob('first_read_*')):
    if not m.is_dir():continue
    for f in sorted(m.glob('DELIVERY_*.md')):
        if 'DRAFT' in f.name:continue
        say('public delivery',f.name,sha(f.read_bytes()))
        for i,line in enumerate(f.read_text('utf8').splitlines(),1):
            if re.search(r'分片|总大小|总字节|个文件|每本|每份账本|[Ss]hard|盘上.*GB|[0-9]+ GB',line):say(i,line[:360])
    for sub in ('','site241','dress','records'):
        if not (m/sub).is_dir():continue
        for f in sorted((m/sub).iterdir()):
            if re.search(r'(?i)shard|deploy|install|^pack|^place|[._]sizes?|_bytes|_count|_stat\b|inventory|capacity|space|volum|[._]du\b|^du\b',f.name):say('name only',m.name,sub,f.name)
ck('after',sha(src.read_bytes()),sys.argv[1])
