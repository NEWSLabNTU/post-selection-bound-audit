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
eq('scope',a['scope'],'ORIGIN2')
eq('commands/edits/files',(len(a['commands']),len(a['added']),len(a['files'])),(27,17,79))
rx=re.compile(r'(?i)(?:^|[;&|{}\n(])\s*((?:remove|move|clear|rename)-item|(?:stop|start)-process|del|rmdir|rm|mv|unlink|sudo|kill|git|ssh|scp|sftp|invoke-(?:command|expression|webrequest))(?=[\s;|]|$)')
risk=[]
inv=[]
for n,r in enumerate(a['commands'],1):
    cmd=a['prefix'][r['env']]+r['cmd']
    py=re.findall(r'(?:^|;)\s*python\s+(?:-\S+\s+|utf8\s+)*"?([^\s";]+\.py)\b',cmd)
    inv.extend((n,x) for x in py)
    print('command',n,'exit',r['exit'],'python',py,'output',cmd.count('Out-File '),'risks',rx.findall(cmd))
    if r['exit']!=0 or rx.search(cmd) or cmd.count('Out-File ')!=cmd.count('-NoClobber'):risk.append(n)
eq('python',inv,[(24,'$uo/test_origin.py')])
for file in a['added']:
    print('apply_patch: new',file)
    if not file.startswith(('next_n/cg_ready_o/joint_o/origin2/','next_n/cg_ready_o/joint_o/junction_o/')):risk.append(file)
pins={n:(Path(p),sha) for n,p,sha in a['files']}
eq('distinct files',len(pins),len(a['files']))
print('No external host commands. Earlier observation 12849 only as PC evidence, 2026-12-29 14:44:24–25 UTC+8. C6633 and C6634 hash only here, C6711 empty hash. No CLI replay.')
for n in (6823,6824,6825,6826):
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
print("Editor evidence only: C6831–36. No shell launch by the initial unparsed expression. Single quote repair in drafting. No change to code under test.")
out=['classification\tsection\tid\tmode\tpath']
loaded=(6444,6425,6426,6644,6654,6470,6473,6554,6343,6823,6824,6825)
for n,path,_ in a['files']:
    role='前提'
    action='ordinary administrative evidence or source, direct or bound file hash'
    section='0'
    if n in (27,1800,6405,6826):role='工具'
    if n in (6531,6472,4038,6245,6627,6631,6630,6637,6707,6711,6901,6902):role='背景'
    if n in (6181,6182,6185,6402,6404,6407,6410,6411,6444,6508,6512,6513,6527,6245,6389,6391,6392,6630,6644,6654,6800,6801,6802,6803):section='0,1'
    if n in (6343,6425,6426,6470,6472,6473,6552,6554,6820,6821,6823,6824,6825,6830):section='1,2'
    if n in (6710,6726,6728,6730) or 6837<=n<=6843:section='0,2'
    if n in (6826,6827,6828,6829,6531) or 6831<=n<=6836:section='3'
    if n in loaded:action='hash and load PC module for synthetic boundary, no production call'
    if n in (6402,6411):action='ordinary approval table and literal constants only, no dereference'
    if n in (6633,6634,6711):action='PC saved SSH 12849 hashes only, original observation 2026-12-29 14:44:24–25 +08'
    if n in (6707,6901,6902):action='other local administrative record, shared evidence only'
    if n in (6710,6728,6730):action='same-owner-approved ordinary handoff, static only'
    if n in (6820,6821,6822,6827,6828,6829,6830,6842,6843):action='new local artifact'
    if n==6826:action='PC-only script executed once'
    if 6831<=n<=6836:action='editor expression, diagnosis, diff or result, not executed as shell code'
    if n==6405:section='4'
    out.append('\t'.join((role,section,'C'+str(n),action,path)))
for x in ['research-core/SKILL.md','research-analysis/SKILL.md','PowerShell','Codex apply_patch','Python -IB, standard library','records/commands.json','records/premises.tsv',Path(__file__).name,'records/'+Path(__file__).stem+'.txt','records/'+Path(__file__).stem+'_rc.txt',*a['handoff']]:
    out.append('\t'.join(('工具','4','-','local tool, scan or finalization',x)))
out.append('工具\t3\t-\tmodule imports only\tNumPy')
with (D/'records/premises.tsv').open('x',encoding='utf8',newline='') as f:f.write('\n'.join(out)+'\n')
verify()
print('PASS scoped scan, original evidence retained.')
