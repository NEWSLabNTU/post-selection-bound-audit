"""Scoped Codex check. Reads only the supplied own command record and local ordinary inputs."""
from pathlib import Path
import ast,hashlib,json,re,sys
D=Path(__file__).resolve().parent
def h(x):return hashlib.sha256(x).hexdigest()
def eq(k,a,b):
    print(k,'observed',a,'expected',b,flush=True)
    if a!=b:raise AssertionError(k)
def verify():
    eq('scanner',h(Path(__file__).read_bytes()),sys.argv[1])
    eq('snapshot',h((D/'records/commands.json').read_bytes()),sys.argv[2])
verify()
a=json.loads((D/'records/commands.json').read_bytes())
print('Source:',a['source'])
onsite=a['scope']=='ENV01'
eq('scope',a['scope'],'ENV01' if onsite else 'ACCESS2')
eq('commands/edits/files',(len(a['commands']),len(a['added']),len(a['files'])),(11,3,35) if onsite else (10,6,24))
rx=re.compile(r'(?i)(?:^|[;&|{}\n(])\s*((?:remove|move|clear|rename)-item|(?:stop|start)-process|del|rmdir|rm|mv|unlink|sudo|kill|git|ssh|scp|sftp|invoke-(?:command|expression|webrequest))(?=[\s;|]|$)')
risk=[]
inv=[]
for n,r in enumerate(a['commands'],1):
    cmd=a['prefix'][r['env']]+r['cmd']
    py=re.findall(r'(?:^|;)\s*python\s+(?:-\S+\s+|utf8\s+)*"?([^\s";]+\.py)\b',cmd)
    inv.extend((n,x) for x in py)
    print('command',n,'exit',r['exit'],'python',py,'output',cmd.count('Out-File '),'risks',rx.findall(cmd))
    if r['exit']!=0 or rx.search(cmd) or cmd.count('Out-File ')!=cmd.count('-NoClobber'):risk.append(n)
eq('python',inv,[(7,'$eo/check_env.py'),(8,'cl131_post_seed2_tools/phase_b/ssh_log.py'),(10,'$eo/check_env.py')] if onsite else [(9,'$ko/check_access2.py')])
for file in a['added']:
    print('apply_patch: new',file)
    if not file.startswith('next_n/cg_ready_o/'+('env01/' if onsite else 'joint_o/access2/')):risk.append(file)
pins={n:(Path(p),sha) for n,p,sha in a['files']}
if onsite:
    print('No replay. Sole historical foreground dispatch: ',a['commands'][7]['cmd'])
    for n in (6474,6709,6710,6711,6712):
        file,sha=pins[n]
        data=file.read_bytes()
        eq(str(n),h(data),sha)
        print(n,'PC saved record lines',len(data.splitlines()),'bytes',len(data))
    req=pins[6474][0].read_text(encoding='utf8')
    eq('shell destructive or other station invocations',rx.findall(req),[])
    print('Task 12849 recorded time 2026-12-29 14:44:24-25 UTC+08. Only local saved request, streams and metadata. No CLI re-execution.')
    print('Manual review C3895 is the original fixed wrapper. Its normal local logging and sole SSH command are explicitly intended. C6474 source reviewed under ENV01, no watcher or process enumeration.')
for n in ((6702,) if onsite else (6750,6753)):
    file,sha=pins[n]
    raw=file.read_bytes()
    eq('local script '+str(n),h(raw),sha)
    for x in ast.walk(ast.parse(raw)):
        if not isinstance(x,ast.Call):continue
        f=ast.unparse(x.func)
        if f in ('os.remove','os.unlink','os.rename','os.replace','os.kill','os.system','shutil.rmtree',
                 'socket.socket','socket.create_connection','subprocess.Popen','subprocess.run'):risk.append([n,x.lineno,f])
        if f in ('exec','compile') or f.endswith(('.open','.read_bytes','.write','.writelines','.iterdir','.acquire','.resolve','.read_direct')):
            print('manual review',n,x.lineno,f)
eq('unaccounted dangerous command or write',risk,[])
print('Limit: lexical commands plus AST of own changed Python files. Excludes tool internals, PowerShell/Python libraries, this scanner, final gate, handoff editing and hash readback. No claim of complete OS event tracing.')
print('Manual: original checked modules from ordinary files only. No invocation of real authority, fitting, scoring or private writes. No other station command.')
out=['classification\tsection\tid\tmode\tpath']
for n,path,_ in a['files']:
    role='前提'
    action='ordinary local source or receipt'
    section='0'
    if n in (27,1800,6405,6702,6753):role='工具'
    if n in (6531,6550,6551,6556,6557,6472,4038,5800):role='背景'
    if onsite:
        if n in (6474,3895):action='original request / wrapper executed once in order 12849'
        if n in (6702,6703,6704,6705,6706,6556,6557,6610,6611):section='0,1'
        if n in (6707,6708,6709,6710,6711,6712,6474,3895,6573,6618):section='1,2'
        if n in (6709,6710,6711,6712):action='PC log, original wrapper, 2026-12-29 14:44:24–25 UTC+8'
        if 6702<=n<=6708:action='local check development and output'
    else:
        if n in (6750,6755,6758,6470,6475,6554,6629,6630,6422,6425,6529):section='0,1'
        if n in (6752,6753,6754,6756,6757):section='2'
        if n in (6750,6753,6422,6425,6529,6470,6475):action='local ordinary module executed, only synthetic records'
        if n in (6751,6752,6754,6755,6756,6757,6758):action='local evidence created or read'
    if n==6405:section='3'
    out.append('\t'.join((role,section,'C'+str(n),action,path)))
for x in ['research-core/SKILL.md','research-analysis/SKILL.md','PowerShell','Codex apply_patch','Python -IB, standard library','records/commands.json','records/premises.tsv',Path(__file__).name,'records/'+Path(__file__).stem+'.txt','records/'+Path(__file__).stem+'_rc.txt',*a['handoff']]:
    out.append('\t'.join(('工具','3','-','local tool, scan or finalization',x)))
if onsite:
    out.append('背景\t0\t-\tname only for serial number, command 3 and local check 7\tcl131_post_seed2_tools/phase_b/ssh_log')
else:out.append('工具\t2\t-\tmodule imports only\tNumPy')
with (D/'records/premises.tsv').open('x',encoding='utf8',newline='') as f:f.write('\n'.join(out)+'\n')
verify()
print('PASS scoped scan, original evidence retained.')
