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

import ast
folder=root/'cl131_post_seed2_tools/phase_b/ssh_log'
pin='c03926121d22c94164fa4a17975b1982fde2dbefec9bd0f6593d9dd0c54f30c9'
carrier=home/'carrier26_r2.py'
ck('carrier',sha(carrier.read_bytes()),'f74b2efbf96230118428301fca1eaf446010cded0e5dfe3259ddeef95587f228')
pins=ast.literal_eval(next(n.value for n in ast.parse(carrier.read_bytes()).body if isinstance(n,ast.Assign) and n.targets[0].id=='pins'))
pins['admin241.sh']='b95a92b251e1dd83cb2602b0281c77a6b6cf0602819f41184e83c39a0b66bc99'
responses={}
def capture(n,name):
    p=(mt/'pc_prep_1226_b' if name=='admin241.sh' else home)/name
    path=folder/(str(n)+'_10.4.42.241')
    meta=json.loads((path/'meta.json').read_bytes())
    say(n,name,meta)
    ck('meta',(meta['n'],meta['host'],meta['request_sha256'],meta['rc']),(n,'10.4.42.241',pins[name],0))
    ck('original',sha(p.read_bytes()),pins[name])
    for k in ('request','meta','stdout','stderr'):
        q=path/(k+('.json' if k=='meta' else '.txt'))
        b=q.read_bytes()
        say('premise',q,'lines',len(b.splitlines()),'sha256',sha(b))
        if k=='meta':continue
        if k=='request':
            say('CRLF count',b.count(b'\r\n'))
            b=b.replace(b'\r\n',b'\n')
            ck('request identical',b==p.read_bytes(),True)
        if k=='stderr':ck('empty',len(b),0)
        if k=='stdout':responses[n]=b.decode().splitlines()
        ck(k+' sha',sha(b),meta[k+'_sha256'])
for i,name in enumerate(('admin241.sh','shards.sh','check.sh','receipt_check.sh','prelabel.sh','started.sh','look0.sh'),12690):capture(i,name)
ck('check',responses[12693][1], 'check accepted rc 0 '+pin)
ck('baseline only',(rec/'base12691.txt').read_text('utf-8-sig').splitlines()[-1],'baseline only; no comparison yet')
lines=responses[12695][1:]
ck('start lines',len(lines),6)
for i in range(3):
    seed=str(20261006+i)
    for j,(role,pid) in enumerate([('parent',1123849),('child',1123858+i)]):
        ck('process',lines[2*i+j],f'prelabel_{seed} 2026-12-26T15:28:44+0800 {role} {pid} [9, 10, 12, 13, 14, 19, 20, 23]')
    ck('alive '+seed,'step prelabel_'+seed+'_01 started 2026-12-26T15:28:44+0800, no EXIT; its process: there' in responses[12696],True)
ck('parent','the parent: there' in responses[12696],True)
ck('after',sha(src.read_bytes()),sys.argv[1])
