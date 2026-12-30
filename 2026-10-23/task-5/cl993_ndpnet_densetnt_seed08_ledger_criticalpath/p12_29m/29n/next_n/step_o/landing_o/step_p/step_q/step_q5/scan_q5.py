"""Codex PC audit for P12_CALL_FIX_29Q5 only. No filesystem enumeration or target execution."""
from pathlib import Path
import ast,re,hashlib,json,sys
P=Path(__file__).resolve().parent
T=P.parents[8]
R=P/'records'
pins={"calls_a.json":"00f7ff64304752c2926c829a67502e694bddffba036615b849f7d1075f36f7ed","calls_b.json":"a18cd81ef0d332d30aca5880b3fae2430a06b85aef37ba9aa4e7a09611361b94"}
tools={"PLAN_Q5.txt":"e49c085b4e28814a22edabdb4f62cd6c6afe9c648646aa10d4642ad2f43623d7","patch_q5.py":"98d180010c1ead5f87fe1481f16fe5916b0ff91e35c9ad5a5b5762fa716dbf52","test_patch_q5.py":"262c307b4ae54c937c94d2f4c99cc259b8ee4e654ab86b58f4f629862897ab76","diagnose_fixture_q5.py":"276e07b7f531dc70171110a6f8274b302bc9f8cc19f6b0371095767ccb0971e2","FIXTURE_E.txt":"75a815f7c5f89f7e57cf3a000088e435f2d794af58ef7c8b0a83ad33b9d7d120","test_patch_q5_r2.py":"fca33f8744db7221ea5d7c38377ed36bc58aa07562bddccd6e8d6e7c826f8eec","SOURCES_Q5.json":"ffb8873896921a4b8e1fe644f46588a3729e498cb6fbc4dc93439f339b89c8f6","build_software_q5.py":"c47c5e51c13ae3334b8876fe6685841a799d675e7218de5e8cd5b82e376da861","build_control_q5.py":"e9888bbfb97f0b290187e1fd60608f92bac77ad154c7b488d05be9322a430ea5","CHECK_JOIN_Q5.txt":"42083e68cd792faf8afb3e47fdc6d31cca96da98753e0b639d7774271abfc465","check_join_q5.py":"44e3c15a3f4dc6fcc5d38bf72e4d598b0566d980bf19a10c818319213cf8e938"}
ref={"C7012":["cl635_skills_release_active/DISPATCH_CHECK_DISCIPLINE_v4.md","32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd"],"C7013":["cl_mainline_operations_20261222/REVIEW_RELEASE_07.tsv","36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b"],"C7014":["cl_mainline_coord_resume_20261226/takeover/OWNER_1308_20261226.txt","e34f0cf9e8b47067a833482453165a66d11e18ac4a7a7d80835c97f396405a0c"],"C7649":["cl_mainline_coord_resume_20261226/takeover/DT_STOP_LOCATE_29Q_r2.md","cb4dd5cc0a27855378c406a693a9607868996c3a05b57cd90bed09aea51035f7"],"C7650":["cl_mainline_coord_resume_20261226/takeover/CLAIMS_DT_STOP_LOCATE_29Q_r2.txt","1ea0307e57c8fba206210ed583eebd8beb89fd708b97e304c34b9eb9a1349fef"],"C7554":["cl_mainline_coord_resume_20261226/takeover/DT_CONTROL_ONCE_29Q_r4.md","81bf0e9501bbdd6714e5318fac73eb287397810269828217b165e7a444407fcf"],"C7555":["cl_mainline_coord_resume_20261226/takeover/CLAIMS_DT_CONTROL_ONCE_29Q_r4.txt","51b220d2e473390533d9ea7aa9c6b5558a7e810eb2644f7bd758834175567cf3"]}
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


items=[]
def add(role,section,path,h):
    items.append('\t'.join((role,section,path,h)))
def item(role,section,p,h=None):
    b=p.read_bytes()
    if h:eq('frozen '+p.name,sha(b)==h,True)
    add(role,section,p.relative_to(T).as_posix(),sha(b))
    return b
log=[]
coverage={}
for f,h in pins.items():
    body=json.loads(item('tool','4',R/f,h))
    log.extend(body['calls'])
    if 'shell' in body:scan('prefix',body['shell'])
eq('indexes',[k for k,c in log],list(range(155,182)))
for k,c in log:scan(k,c)
base='cl_mainline_coord_resume_20261226/takeover/'
add('premise','1',base+'P12_CALL_FIX_29Q5.md','6d0ca2a492a3561186763e9d3ab81a81d1d484f99334a4ed5b591de4a58208ce')
add('premise','1',base+'CLAIMS_P12_CALL_FIX_29Q5.txt','3e8612965c34cdca2fb227c416d2951e0e936d7fa96e7d687addc16db32ccb29')
for k,(p,h) in ref.items():add('premise' if k.startswith('C70') else 'background','1',p,h)
add('background','1',str(P.parent.relative_to(T).as_posix())+'/HANDOFF_DT_PRECHECK_29Q.md','ordinary reference')
for s in ('research-core','research-analysis'):add('tool','1','skill/'+s+'/SKILL.md','release07')
add('tool','4',base+'p12_dt_runtime_29n/py312/Scripts/python.exe','-IB -X utf8')
add('tool','4','cl958_reviewer_tools_v6/r3/gate_all.py','gate and its existing dependencies')
makers=[]
for name,h in tools.items():
    b=item('tool' if name.endswith('.py') else 'premise','2-4',P/name,h)
    if name.endswith('.py'):makers.append(name);ast_scan(name,b,0)
for k,(p,h) in json.loads((P/'SOURCES_Q5.json').read_bytes()).items():
    add('background' if k.endswith(('.md','.txt')) else 'premise','2-3',p,h)
for line in (P/'work/variant/SOFTWARE.tsv').read_text('ascii').splitlines():
    path,n,h=line.split('\t')
    if path.endswith('/launch_dense.py'):continue
    add('premise','2',path,h)
add('premise','3','cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/resource_o.py','desk_o.py fixed import')
out=json.loads(item('premise','3',R/'control.json','fa40f1ab8277d154a8173ab45e3271b8c8d9058848ed353009a38a408ad737b7'))
changed=[]
for name,(rel,h) in out['files'].items():
    b=item('premise','2-3',P/'work'/rel,h)
    if name.endswith(('.py','.py.in')):ast_scan(rel,b,0);changed.append(name)
eq('standalone tools',len(makers),7)
eq('bound python source and templates',len(changed),24)
for stem,script,rc in [('focused','test_patch_q5.py',1),('why_fixture','diagnose_fixture_q5.py',0),
                        ('focused_r2','test_patch_q5_r2.py',0),('software_build','build_software_q5.py',0),
                        ('control_build','build_control_q5.py',0),('join','check_join_q5.py',0)]:
    pre=item('premise','4',R/(stem+'.pre')).decode()
    post=item('premise','4',R/(stem+'.post')).decode()
    eq(stem+' pre',pre.startswith('planned '+tools[script]+' actual '+tools[script]+' plan '+tools['PLAN_Q5.txt']+' at '),True)
    eq(stem+' post',post.splitlines()[-1],'exit='+str(rc)+' expected=0 post='+tools[script]+' unchanged=True')
for k in ('software_checks.txt','software.json'):item('premise','2',R/k)
item('tool','4',Path(__file__),sys.argv[1])
for k in ('scan.pre','scan.post','HANDOFF_DT_Q5.md','CLAIMS_HANDOFF_DT_Q5.txt','doc.post'):
    add('tool','4','step_q5/'+('records/' if k.endswith(('.pre','.post')) else '')+k,'tail')
note=('use\tsection\tfile\tidentity_or_basis\n'+'\n'.join(items)+'\n').encode()
with (R/'PREMISES.tsv').open('xb') as stream:eq('length',stream.write(note),len(note))
eq('premises readback',(R/'PREMISES.tsv').read_bytes()==note,True)
print('COVERAGE',len(log),len(items),sha(note))
print('Source: current Codex shell command bodies 155..181 with common prefix. Here-string bodies are the immutable named files. Scan is lexical and AST, not system tracing.')
print('Imports are original fixed software. No actual remote, credential or journal call. Uncaptured tail is only creation of these two command files, scanner, scan outputs, handoff, original gate/receipt and readback.')
