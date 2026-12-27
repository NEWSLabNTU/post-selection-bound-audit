"""Local source, PC admin and integer checks only. No guest or operator import."""
from pathlib import Path
import json,hashlib,re,ast,zipfile,sys
D=Path(__file__).resolve().parent
T=D.parent
def check(k,x,y):
    print(k,'observed',x,'expected',y,flush=True)
    if x!=y:raise ValueError(k)
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
f=T/'cl_mainline_next_after1314_20261217/NEXT_KEYAN10_AFTER_CL1314_r2.md'
c=f.with_name('CLAIMS_'+f.stem+'.txt')
check('dispatch',sha(f),'8c6c41d8527382fff80a29263613c3fc462ad0a21f686fef0d2806302e445d36')
check('claims',sha(c),'1c0dbf0351b8c1333fafa80258357f5f18f754dc3b9012cd3c431c3eb07cef87')
lines=c.read_text(encoding='utf-8-sig').splitlines()
check('last',lines[-1],'RESULT: PASS')
check('bound',lines[1].split()[-1],sha(f))
for line in f.read_text(encoding='utf-8-sig').splitlines():
    a=line.split(' | ')
    if a[0] in 'C03 C05 C26 C27 C28 C41 C42 C43 C44 C50'.split():
        check(a[0],sha(T/a[2][3:]),a[3])
for n,h in enumerate(('cc511f76e50f675fdad05f9775aa85d916430ab641a5b7636bc69e84b0a0cbd2',
'4900df61c08077acdbf50de472da91cbc904de6223c1f36756b626e617c5a992',
'11b1bfeecb83961c8d93d2a8af317534f8b82ac39fbd52f8daae21165afc0ee5'),9656):
    p=T/'cl131_post_seed2_tools/phase_b/ssh_log'/('%d_10.4.42.241'%n)
    meta=json.loads((p/'meta.json').read_bytes())
    check(n,(sha(p/'stdout.txt'),meta['stdout_sha256'],meta['rc'],meta['host']),(h,h,0,'10.4.42.241'))
    r=(p/'stdout.txt').read_bytes().decode().splitlines()
    print('Observation',n,r[0])
    if n==9656:
        mem=int(r[7].split()[-1])
        print('available',mem,'GPU',r[2],'two compute rows',len(r[4:6]),'filesystem',r[10],r[13],'fd limit',r[15])
    if n==9657:
        print('available',r[45],'limits',r[17],r[24],r[31:35],r[35:44:3],r[48])
    if n==9658:
        print('prior GPU process RSS KiB',r[2].split()[-4],'last',r[-1])
p=T/'cl1312_hp_origin'
check('archive',sha(p/'code_only.zip'),'2a7e65198b7bb6b6eece12975200458573bececc3bdfd43ecdae77cb242d7ce5')
check('manifest',sha(p/'files.json'),'8c465af1acc0f6eb5c144d9060c3780e5eb1f0a95dec39d1664f0f0bb4c36e3a')
with zipfile.ZipFile(p/'code_only.zip') as z:
    m=json.loads(z.read('files.json'))
    check('guest manifest equality',m==json.loads((p/'files.json').read_bytes()),True)
    check('member count',len(m),51)
    check('mismatches',[k for k,h in m.items() if hashlib.sha256(z.read(k)).hexdigest()!=h],[])
    for name in ('entry.py','dispatch.py','controller.py','parent_r2.py','workers.py','hp07_fd.py','runner.py','receipt.py'):
        key,=[k for k in m if k.split('/')[-1]==name]
        for i,l in enumerate(z.read(key).decode().splitlines(),1):
            if re.search(r'controller.execute|dispatch\(parent|register_pair\(|start_cpu_only\(|project_seed\(|sources.single\(|start_projected_cpu\(|os.fork\(|counter.close\(|hp07_fd.release|deliver\(server|confirm_all_three|confirm_mtr06|authorize_device_once|reconcile_terminal|transport.receive|policy.execute|append_private_index|transport.send|take_fd\(site|os.waitpid|device_clear|preflight_result\(',l):
                print(name,i,l.strip())
for line in (T/'cl1312_keyan10/hp/pins.tsv').read_text(encoding='utf-8-sig').splitlines():
    h,k=line.split('\t')
    check(k,sha(T/k),h)
# Evaluate arithmetic alone. All operational functions remain unexecuted.
a=ast.parse((D/'phase_handoff.py').read_bytes())
plain=[n for n in a.body if isinstance(n,ast.FunctionDef) and n.name in ('phases','capacity','natural','positive','require')]
check('pure functions',len(plain),5)
env={}
exec(compile(ast.Module(body=plain,type_ignores=[]),'<arithmetic>','exec'),env)
q=env['phases']()
check('phase count',len(q),15)
check('one parent buffer',[(k,x['buffers']) for k,x in q.items() if 'buffers' in x],
      [('load1',82957516),('load2',82957516),('load3',82957516)])
check('CPU payload',q['cpu3']['active']-3*(4817*2400+4818*32),71801520)
check('single menu pair',q['pair1']['menus'],1507155840)
check('maximum frame',49+12000+32,12081)
check('index disk bytes',48*(3139908*3+9969+6984+9756),48*9446433)
wf=4619052276+1512377280+937280000
check('WF reference',wf,7068709556)
for k,x in q.items():
    print('phase',k,sum(x.values()),'remaining',mem-sum(x.values()),'with WF reference',mem-sum(x.values())-wf,x)
print('reviewed guard remaining strictly before ten terms and remaining CPU costs',mem-74832956439-71801520-82957516-1,'with WF reference',mem-74832956439-71801520-82957516-1-wf)
# Boundary in integer arithmetic, not a simulated authority or real assessment.
net={k:sum(x.values())+2 for k,x in q.items()}
ext={k:1 for k in q}
other={k:0 for k in q}
check('strict +1',set(env['capacity'](net,ext,other).values()),{0})
other['pair1']=1
try:env['capacity'](net,ext,other)
except ValueError:blocked=True
else:blocked=False
check('equality rejected',blocked,True)
print('END local only')
