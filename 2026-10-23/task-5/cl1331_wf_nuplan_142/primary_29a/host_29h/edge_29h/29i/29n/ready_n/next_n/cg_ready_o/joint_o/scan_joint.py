"""Own Codex execution log and local ordinary source audit, excluding shell/interpreter internals."""
import ast,hashlib,json,re,sys
from pathlib import Path
D=Path(__file__).resolve().parent
def h(f):return hashlib.sha256(f.read_bytes()).hexdigest()
def check(k,a,b):
    print(k,'observed',a,'expected',b,flush=True)
    if a!=b:raise AssertionError(k)
selfp=Path(__file__)
log=D/'records/joint_log.json'
check('scanner',h(selfp),sys.argv[1])
check('snapshot',h(log),sys.argv[2])
z=json.loads(log.read_bytes())
print(z['source'])
check('number of commands, add targets, premises',(len(z['commands']),len(z['edits_add_only']),len(z['files'])),(26,10,68))
danger=re.compile(r'(?i)(?:^|[;&|{}\n(])\s*((?:remove|move|clear|rename)-item|(?:stop|start)-process|del|rmdir|rm|mv|unlink|sudo|kill|git|ssh|scp|sftp|ssh_log\.py|invoke-(?:command|expression|webrequest))(?=[\s;|]|$)')
bad=[]
calls=[]
for item in z['commands']:
    line=z['prefixes'][item['p']]+item['cmd']
    tags=danger.findall(line)
    py=re.findall(r'(?:^|;)\s*python\s+[^"]*"([^"]+)"',line)
    calls+=py
    print('ordinal',item['n'],'rc',item['exit'],'apps',py,'Out-File',line.count('Out-File '),'risks',tags)
    if tags or item['exit']!=0 or line.count('Out-File ')!=line.count('-NoClobber'):bad.append(item['n'])
check('shell risk',bad,[])
check('Python calls',calls,['$gate','$jj/basis_pc.py','$jj/exercise_holder.py'])
for item in z['edits_add_only']:
    print('local add',item)
    if not item.startswith('next_n/cg_ready_o/'):bad.append(item)
check('outside target',bad,[])
files={n:(Path.cwd()/path,sha) for n,path,sha in z['files']}
check('unique pins',len(files),68)
for n in (6523,6529,6530,6531,6343,6422,6425,6426,6427):
    f,pin=files[n]
    check('C'+str(n),h(f),pin)
    for node in ast.walk(ast.parse(f.read_bytes())):
        if not isinstance(node,ast.Call):continue
        func=ast.unparse(node.func)
        if func in ('os.rename','os.unlink','os.remove','os.rmdir','os.kill','os.system','shutil.rmtree',
                    'subprocess.run','subprocess.Popen','socket.socket','socket.create_connection'):
            bad.append([n,node.lineno,func])
        if func in ('exec','compile','np.load','np.savez','zipfile.ZipFile') or func.endswith(
            ('.open','.read_bytes','.write','.read_direct','.acquire','.resolve','.shard','.groups')):
            print('manual',n,node.lineno,func)
check('dangerous call names',bad,[])
print('Manual coverage: #3 finalizes previous handoff with original v6, #17 inspects ordinary pinned software only, #22 dynamically compiles pinned modules and supplies only fictional inputs. Fixture bytes are created with xb. No CLI to a station, business data, launch or live audit.')
print('Outside scanner: V8 orchestration, PowerShell and Python internals, previous handoff gate internals, own scan, drafting, v6 final validation and hash readback. Prior gate ordinary dependencies listed separately in parent records/premises.tsv. No SSH record or remote reading for this unit.')
print('No finding about actual files at a server. Read authority, real datasets, resolution and journal capability still require original holder attestation. No missing-path inventory is claimed.')
index={
    0:(13,27,1800,4038,6245,6370,6389,6390,6391,6400,6401,6500,6501,6503,6504,6517,6518,6523,6524,6525,6526,6527,6528,6537),
    1:(6181,6182,6184,6185,6343,6344,6402,6404,6406,6408,6411,6422,6425,6509,6510,6511,6513,6514,6515,6516,6529,6536),
    2:(6181,6245,6343,6389,6426,6427,6429,6502,6503,6505,6512,6530,6536),
    3:(6403,6407,6410,6428,6506,6507,6508,6522,6523,6526,6527,6528,6536),
    4:(6422,6425,6426,6427,6529,6530,6531,6532,6533,6534,6535),5:(6405,6439)}
rows=['class\tsections\tclaim\tmode\tpath']
for n,path,_ in z['files']:
    section=','.join(str(k) for k,v in index.items() if n in v)
    role='工具' if n in (27,1800,6405,6439,6523,6531) else ('背景' if n in (6510,6511,6406,6185,4038,6404) else '前提')
    action='local read or digest'
    if n in (6523,6531,6343,6422,6425,6426,6427,6529,6530):action='local Python, ordinary or simulated'
    elif n==6405:action='original v6 previous delivery'
    elif n>=6523 or n in (6517,6518):action='local creation and readback'
    elif n==6245:action='historical refusal receipt hash only'
    elif n==6428:action='metadata text only, not launched'
    rows.append('\t'.join((role,section,'C'+str(n),action,path)))
for p in ('Python -IB, numpy','PowerShell','apply_patch add-only','records/joint_log.json',
          'scan_joint.py','records/scan_joint.txt','records/scan_joint_rc.txt','records/basis_used.tsv',
          'HANDOFF_CG_HOLDER_O.md','CLAIMS_HANDOFF_CG_HOLDER_O.txt','records/gate_joint.txt'):
    rows.append('\t'.join(('工具','5','-','tools, audit or finalization',p)))
with (D/'records/basis_used.tsv').open('x',encoding='utf8',newline='') as stream:stream.write('\n'.join(rows)+'\n')
check('scanner.after',h(selfp),sys.argv[1])
check('snapshot.after',h(log),sys.argv[2])
print('PASS scoped Codex command scan.')
