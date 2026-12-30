"""Scan only current Codex command snapshots. Preserve verbatim commands in the adjacent JSON."""
import ast, hashlib, json, re, sys
from pathlib import Path
D=Path(__file__).resolve().parent
def h(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def eq(k,a,b):
    print(k,'observed',a,'expected',b,flush=True)
    if a!=b:raise AssertionError(k)
eq('scanner.before',h(Path(__file__)),sys.argv[1])
f=D/'records/pc_calls.json'
eq('history',h(f),sys.argv[2])
x=json.loads(f.read_bytes())
print(x['source'])
eq('actions',(len(x['commands']),len(x['edits_add_only']),len(x['files'])),(19,13,55))
rx=re.compile(r'(?i)(?:^|[;&|{}\n(])\s*((?:remove|move|clear|rename)-item|(?:stop|start)-process|del|rmdir|rm|mv|unlink|sudo|kill|git|ssh|scp|sftp|ssh_log\.py|invoke-(?:command|expression|webrequest))(?=[\s;|]|$)')
risky=[]
executed=[]
for row in x['commands']:
    line=x['prefixes'][row['p']]+row['cmd']
    matches=rx.findall(line)
    apps=re.findall(r'(?:^|;)\s*python\s+-IB -X utf8 "\$co/([a-z_]+\.py)"',line)
    executed.extend(apps)
    print('command',row['n'],'status',row['exit'],'program',apps,'Out-File',line.count('Out-File '),'matches',matches)
    if row['exit']!=0 or matches or line.count('Out-File ')!=line.count('-NoClobber'):
        risky.append(row['n'])
eq('destructive, remote, failure or unguarded output',risky,[])
eq('local scripts',executed,['precheck.py','exercise.py'])
fp={n:(D.parents[8]/p,z) for n,p,z in x['files']}
danger=[]
for i in (6420,6422,6425,6426,6427,6432):
    p,z=fp[i]
    eq(str(i)+' identity',h(p),z)
    for node in ast.walk(ast.parse(p.read_bytes())):
        if not isinstance(node,ast.Call):continue
        method=ast.unparse(node.func)
        if method in ('os.rename','os.unlink','os.remove','os.rmdir','os.kill','os.system','shutil.rmtree',
                      'subprocess.run','subprocess.Popen','socket.socket','socket.create_connection'):
            danger.append([i,node.lineno,method])
        if method in ('exec','compile','np.load') or method.endswith(('.open','.read_bytes','.write')):
            print('inspect manually',i,node.lineno,method)
eq('destructive/remote Python names',danger,[])
print('Manual review. Only six authored programs and the approved engine were executed as local scripts or source modules. The observation shell text was parsed but not executed. No research files or station actions.')
print('Scope ends after metadata candidate hashes. No SSH calls or server readings. Excludes interpreter, shell and gate internals. Finalization steps are manually classified below.')
notes={
 0:(6400,6401,13,27,1800,4038,6132,6133,6136,6245,6251,6252,6253,6370,6371,6389,6390,6391,6420,6421,6423,6424,6430,6431),
 1:(6181,6182,6184,6185,6402,6403,6404,6407,6409,6410,6411,6422,6430),
 2:(6180,6181,6182,6343,6344,6406,6408,6425,6426,6427,6429,6438),
 3:(6420,6424,6430,6431,6432,6433,6434,6435,6436,6437),
 4:(6403,6412,6428,6429,6438),5:(6405,)}
lines=['class\tsection\tclaim\tmode\tpath']
for n,p,z in x['files']:
    section=','.join(str(j) for j,ns in notes.items() if n in ns)
    typ='工具' if n in (27,1800,6405,6420,6432) else ('背景' if n in (4038,6180,6251,6252,6253,6404,6407) else '前提')
    mode='read or digest' if n<6420 else 'local creation and readback'
    if n in (6343,6420,6422,6425,6426,6427,6432):mode='local execution, injected fictional inputs only for numerical work'
    if n in (6436,6437):mode='invented byte strings only'
    if n==6428:mode='authored request only, no execution'
    if n==6245:mode='historical refusal kept'
    lines.append('\t'.join((typ,section,'C'+str(n),mode,p)))
for f in ('python -IB -X utf8, numpy','audit_ready_o.py','records/pc_calls.json','records/premises.tsv',
          'records/audit_ready_o.txt','records/audit_ready_o_rc.txt','HANDOFF_CG_READY_O.md','CLAIMS_HANDOFF_CG_READY_O.txt',
          'records/gate_ready.txt'):
    lines.append('\t'.join(('工具','5','-','outside snapshot or planned finalization',f)))
with (D/'records/premises.tsv').open('x',encoding='utf8',newline='') as out:
    out.write('\n'.join(lines)+'\n')
print('No claim of missing files on a server. Future checks (holder, runtime, current origin, new rights and closure) are deliberately outstanding and were not searched.')
eq('scanner.after',h(Path(__file__)),sys.argv[1])
print('PASS captured PC scope.')
