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
f=mt/'first_read_final'
t=mt/'first_read_two_kept'
p=mt/'first_read_pre06'
d=json.loads((p/'RELEASE_CANDIDATE_MTR_WOMD_20261225_r4.json').read_bytes())
ck('logical totals',d['counts'],[5858,3150786,148468])
for seed,a in d['ledgers'].items():
    ck(seed,sorted(x for x in a if x!='checkpoint_sha256'),['C','F','O','O_CERT'])
say('expected window shards if intact',12*d['counts'][0],'not measured on site')
for host,n in [('241',2),('139',4)]:
    # Old admin list. Keep only count and allocated MiB from the w summaries.
    path=f/'transfer'/('t01_'+host+'.view')
    lines=[(i,s) for i,s in enumerate(path.read_text('utf-8-sig').splitlines(),1) if s.startswith('w: ')]
    say('admin',path,sha(path.read_bytes()),'units from corresponding .sh line 8: du -sB1M')
    ck('F/C lines',len(lines),n)
    for (i,s),arm in zip(lines,(['06F','06C'] if n==2 else ['07F','07C','08F','08C'])):
        say(host,i,arm,s)
        ck('count',int(s.split()[1]),5858)
path=f/'records/final_numbers/transfer_numbers.txt'
say('admin transfer includes ancillary files',path,sha(path.read_bytes()))
sizes=[]
for i,s in enumerate(path.read_text('utf8').splitlines()[:8],1):
    a=s.split()
    say(i,' '.join(a[:9]))
    ck(a[0]+' windows',int(a[4]),5858)
    sizes.append((int(a[6]),int(a[8])))
ck('07+08 whole trees from transfer, NOT w/',[sum(x) for x in zip(*sizes)],[46966,230594565680])
for file,rg in [('code/downstream.py',(75,84)),('code/ledger41.py',(229,233)),('code/release41.py',(18,21)),('code/parent41.py',(1,15)),('WATCH_MTR_WOMD_FIRST_READ_20261225_r4.md',(75,97))]:
    path=t/file
    say(file,sha(path.read_bytes()))
    for i,s in enumerate(path.read_text('utf8').splitlines(),1):
        if rg[0]<=i<=rg[1]:say(i,s)
for file in [t/'site241/pack_r7.py',p/'site241/pack53.py',p/'site241/make_sign.py',t/'fill_ruling44.py']:
    say(file,sha(file.read_bytes()),'read only, NOT run')
    for i,s in enumerate(file.read_text('utf8').splitlines(),1):
        if any(k in s for k in ('rehearsal','watch','start.read_text','only','nothing else','HOURS =','owner_ruling','signed correction')):say(i,s[:190])
base=root/'cl131_post_seed2_tools/phase_b/ssh_log/12681_10.4.42.241'
a=(base/'stdout.txt').read_bytes()
ck('12681 pin',sha(a),'4f5203623c7b5dc1c32c352d03e8aec3035e5a8b9e481cee381ed64f478f4688')
for k in ['MemAvailable','MemFree']:
    v=[int(x) for x in re.findall("'"+k+":': ([0-9]+)",a.decode())]
    say(k,'observed',v,'watch L39 24GB; compare independently (field not specified)',[x>=24000000000 for x in v])
for path,b in re.findall('volume (\\S+) .*?available_bytes (\\d+)',a.decode()):
    ck(path+' >=20GB '+b,int(b)>=20000000000,True)
for path in [base/'meta.json',base/'stdout.txt',base/'stderr.txt',base/'request.txt']+sorted(rec.glob('*.txt')):
    if path.stem!=src.stem:say('record',path,sha(path.read_bytes()))
ck('after',sha(src.read_bytes()),sys.argv[1])
