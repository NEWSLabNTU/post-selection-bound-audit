let bind=Object.fromEntries(Array.from(load('b:'+load('step29A').C3734[0]).matchAll(/^(C\d+) \| sha \| T5\\([^|]+) \| ([0-9a-f]{64})$/gm),m=>[m[1],[m[2].replaceAll('\\','/'),m[3]]]));let d=load('allK');let p={...Object.fromEntries(['C3034','C3035','C3036','C3037','C3052','C3053'].map(k=>[k,bind[k]])),C3748:d.C3748,C3749:d.C3749};text(Object.keys(p));store('ad29',p)
store('prefix29',`(n,p)=>\`"""P06 29A, only assigned PC sources. No references followed."""
from pathlib import Path
import sys,hashlib,json,re
W=Path(__file__).resolve().parent
T=W.parents[1]
P=T/'cl1332_mtr_nuplan_118'
D=P/'exec/dev0607_gate26_pc01'
pins=\${JSON.stringify(p,null,1)}
def sha(b):return hashlib.sha256(b).hexdigest()
with (W/'records/\${n}.txt').open('x',encoding='utf-8') as out:
    def log(*args):print(*args,file=out,flush=True)
    def eq(k,a,b):
        log(k,'observed',a,'expected',b)
        if a!=b:raise SystemExit(k)
    def read(k):
        path,pin=pins[k]
        f=T/path
        eq(k+' exists',f.is_file(),True)
        b=f.read_bytes()
        eq(k+' '+path,sha(b),pin)
        return b.decode('utf-8-sig').splitlines()
    def pair(d,c):
        r=read(c)
        eq(c+' last',r[-1],'RESULT: PASS')
        eq(c+' filled',[x for x in r if x.startswith('draft sha256 after fill:')],['draft sha256 after fill: '+pins[d][1]])
        return read(d)
    def me():eq('self',sha(Path(__file__).read_bytes()),sys.argv[1])
    me()
\``)
let n='locate29_r2';let s=eval(load('prefix29'))(n,p)+String.raw`    for d,c in [('C3034','C3035'),('C3036','C3037'),('C3052','C3053'),('C3748','C3749')]:
        for i,l in enumerate(pair(d,c),1):
            if l.startswith(chr(96)*3+'claims'):break
            if not l.strip() or re.search(r'\.h5|[\\/](home|tmp|mnt|records|ssh_log)|受限路径|留出|[a-f0-9]{52}',l,re.I):continue
            if re.search('启动|预检|F3|日志|签字|已收|核收|原岗|步骤',l):
                log(d,i,l[:370])
    for f in (P/'prestart_admin_1228',P/'exec/prestart_admin_1228',D/'prestart_admin_1228',D/'start_evidence_pc01',D):
        log('location',f.relative_to(T).as_posix(),f.is_dir(),'local delivery pointer only')
        if not f.is_dir(): continue
        for obj in sorted(f.iterdir(),key=lambda x:x.name):
            if obj.suffix.lower() in ('.md','.py','.sh','.diff') or obj.name.startswith('CLAIMS_') or obj.name in ('records','out','approved','templates'):
                log('entry',obj.name)
    me()
    log('Four historical pairs. No linked files opened. Direct PC names under assigned preparation paths only.')
print('P06 location references')
`
await eval(load('add'))(n+'.py',s);await eval(load('hs'))(n+'.py')
