"""Read only the new public engineering/admin records. No private journal or issuing module."""
from pathlib import Path
import ast,hashlib,sys,json,re
P=Path(__file__).resolve().parent
D=P.parent
T=D.parents[8]
R=P/'records'
def eq(k,a,b):
    print(k,'observed=',a,'expected=',b,flush=True)
    if type(a)!=type(b) or a!=b:raise ValueError(k)
def sha(b):return hashlib.sha256(b).hexdigest()
rules=r"(?i)(?<![\w-])(?:rm|del|rd|erase|rmdir|unlink|mv|move|cp|copy|ren|rename|remove-item|move-item|copy-item|set-content|clear-content|out-file|rename-item|set-acl|icacls|chmod|chown|sudo|taskkill|stop-process|kill|pkill|shutdown|start-process|ssh|sftp|scp|rsync|curl|wget|invoke-webrequest|invoke-restmethod|invoke-command|invoke-expression|git\s+(?:clean|reset|push|restore|revert|checkout)|-force)(?![\w-])|::(?:delete|move|copy|writeall\w+|replace)\s*\(|(?<![0-9])>>?"
def scan(i,c):
    for m in re.finditer(rules,c):
        print('raw shell hit',i,m.start(),repr(m.group(0)))
    for m in re.finditer(r'(?i)(?:Get-ChildItem|-Recurse|Get-Acl|Set-Acl|ssh_log\.py|Invoke-DenseMLocal)',c):
        print('context',i,m.start(),m.group(0))

calls=set('open unlink remove rename replace rmtree write_text write_bytes rmdir write mkdir chmod chown system exec eval send socket push connect Popen run spawn start import_module kill urlopen glob rglob iterdir listdir scandir run_path setprofile addaudithook sched_setaffinity umask dup2 supervise worker'.split())
def ast_scan(name,source,offset):
    tree=ast.parse(source)
    important=[]
    read=[]
    for node in ast.walk(tree):
        if not isinstance(node,ast.Call): continue
        f=ast.unparse(node.func)
        verb=f.rsplit('.',1)[-1]
        at=node.lineno+offset
        if verb in calls:
            flags=[ast.unparse(flag) for flag in node.args[1:2] if verb=='open']
            important.append((at,f,flags))
        if verb in {'read_text','read_bytes','exists','lstat','stat','is_file','is_dir','statvfs'}:
            read.append((at,verb))
    print('calls',name,sorted(important),'metadata/named reads',sorted(read))


a5=["PLAN_Q5.txt","patch_q5.py","SOURCES_Q5.json","test_patch_q5.py","records/focused.pre","records/focused.post","diagnose_fixture_q5.py","records/why_fixture.post","FIXTURE_E.txt","test_patch_q5_r2.py","records/focused_r2.post","build_software_q5.py","records/software_build.post","records/software.json","records/software_checks.txt","build_control_q5.py","records/control_build.post","records/control.json","CHECK_JOIN_Q5.txt","check_join_q5.py","records/join.post","records/calls_a.json","records/calls_b.json","scan_q5.py","records/scan.post","records/PREMISES.tsv"]
a6=["PLAN_Q6.txt","prepare_instance_q6.py","records/prepare.pre","records/prepare.post","page_q6.py","records/page.pre","records/page.post","records/v6.pre","records/v6.post","DUTY_R5.txt","first_r5.py","records/r5_check.pre","records/r5_check.post","records/r5_actual.pre","records/r5_actual.post","records/calls_q6.json"]
expected={"prepare_instance_q6.py":"ba5e914efb7173b6e8755bb24933be205a77ec864e1548eb2f631eea229d453e","page_q6.py":"1eb3ba44db7cb738982d285a172ed1f7c905f134930f5226deae556000ad6cde","first_r5.py":"071576b2a3dcffb48d127a57b4925e2f4db101adf66ba1f968dd631f90326dd9","records/calls_q6.json":"b0fef341cc5a0e7715531701c8c6963f97cc306b2c63f3fc980af0fa789d03e3","PLAN_Q6.txt":"00f5b09420910419c277db1eb5babc118a8a511fdc205336ce6b52c0c127974a","DUTY_R5.txt":"a3bc3432bbf662aec8bcfe4c20b40ac7c44dd9c42077a3790876c6eab26e0ad0"}
index={}
items=['role\tsection\tordinary-file-or-coverage\tbinding']
def add(k,n,p,h):
    items.append('\t'.join((k,n,p,h)))
def read(p,role,sec):
    label=p.relative_to(T).as_posix()
    b=p.read_bytes()
    h=sha(b)
    add(role,sec,label,h)
    index[label]=h
    return b
for k in a5:
    read(D/k,'background' if k.startswith('records/why') else 'premise','1')
for k in a6:
    b=read(P/k,'tool' if k.endswith('.py') else 'premise','1-3')
    if k in expected:eq('pin '+k,sha(b)==expected[k],True)
    if k.endswith('.py'):ast_scan(k,b,0)
read(Path(__file__),'tool','3')
eq('self',sha(Path(__file__).read_bytes())==sys.argv[1],True)
ops=json.loads((R/'calls_q6.json').read_bytes())
eq('Codex commands',[row[0] for row in ops['calls']],list(range(182,200)))
scan('base',ops['shell'])
for n,cmd in ops['calls']:scan(n,cmd)
eq('one signed launch command',sum(" $h original 2>&1" in v for n,v in ops['calls']),1)
for stem,driver in [('prepare','prepare_instance_q6.py'),('page','page_q6.py'),('v6','page_q6.py'),
          ('r5_check','first_r5.py'),('r5_actual','first_r5.py')]:
    before=(R/(stem+'.pre')).read_text('utf8')
    after=(R/(stem+'.post')).read_text('utf8').splitlines()
    eq('pre '+stem,before.startswith('planned '+expected[driver]+' actual '+expected[driver]+' plan '+expected['PLAN_Q6.txt']+' at '),True)
    eq('post '+stem,after[-1],'exit=0 expected=0 post='+expected[driver]+' unchanged=True')
eq('software-only return',after[-2],'P12_DT_INSTALL_29Q05 1 2026-12-29T23:29:24+08:00 2026-12-29T23:29:29+08:00 outer=0 inner=0 verified software only')
base='cl_mainline_coord_resume_20261226/takeover/'
for op,kind in [('DT_REINSTALL_29Q5_r4','background'),('DT_REINSTALL_29Q5_r5','premise'),('P12_REAL_ADMISSION_29Q6','premise')]:
    add(kind,'1-2',base+op+'.md','public dispatch')
    add(kind,'1-2',base+'CLAIMS_'+op+'.txt','adjacent proof')
auth=T/base/'DT_REINSTALL_29Q5_r5.md'
body=auth.read_bytes()
eq('original dispatch',sha(body)=='5e419838a37668c4c83f02094a42d8732f251cf4b2dd6003e5b97f56e592f282',True)
for k,role,path,h in re.findall(r'^(C\d+) \| (exec|sha) \| T5\\([^|]+?) \| ([0-9a-f]{64})\s*$',body.decode('utf-8-sig'),re.M):
    add('premise','1-2',path,h)
for name in ('attachment_o.py','page_review_o.py','gate_private_o.py'):
    add('background','1',(D.parents[3]/'install_ready'/name).relative_to(T).as_posix(),'already held source only')
for k in ('research-core','research-analysis'):add('tool','1','skill/'+k,'07')
add('tool','1-3',base+'p12_dt_runtime_29n/py312/Scripts/python.exe','-IB -X utf8')
add('tool','1-3','cl958_reviewer_tools_v6/r3/gate_all.py','bound dependencies')
add('premise','2','new holder PC domain only','complete private annex, coverage and entry identities retained in original custody')
add('premise','2','current software slot 1 only','2026-12-29T23:29:24+08:00 to 23:29:29+08:00. Full fixed installer script and full request, streams, metadata and single index row in-domain. No other remote call.')
add('premise','2','new software inventory','original 55 and one fresh entry are itemized in the Q5 premises and control inventory')
add('tool','3','ordinary tail','command list, premises, tool and output, two handoffs, two original public gates, outputs and readback')
b=('\n'.join(items)+'\n').encode()
with (R/'PREMISES_Q6.tsv').open('xb') as f:eq('write roles',f.write(b),len(b))
eq('complete coverage records',(R/'PREMISES_Q6.tsv').read_bytes()==b,True)
print('GUARDED ADMIN SCAN',len(items)-1,sha(b))
print('Source: own Codex PS 182..199, first two and 186..187 finish Q5. Here-string payloads are named files. Commands through the sole actual Q6 software wait. Not OS or child-process instrumentation.')
print('Original private records remain under the holder account. No reinspection of private or prior domain. Tail enumerated in premises.')
print('AUDIT-IDS',json.dumps({p.split('step_q5/')[-1]:h for p,h in index.items()},sort_keys=True))