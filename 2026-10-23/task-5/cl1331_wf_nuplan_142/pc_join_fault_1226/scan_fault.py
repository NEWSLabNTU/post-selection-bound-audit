"""One Codex dispatch only. Print tool identities, command heads and audited files."""
from pathlib import Path
from hashlib import sha256
from contextlib import redirect_stdout,redirect_stderr
import ast,json,re,traceback
H=Path(__file__).resolve().parent
S=Path.home()/'.codex/sessions/2026/12/13/rollout-2026-12-13T22-01-31-01a26fb5-7104-7da0-8102-6bb476b7b4fa.jsonl'
START=17369
def sha(b):return sha256(b).hexdigest()
def scan():
    print('Own Codex response_item tool inputs only',S,'first',START)
    danger=set('rm del erase remove-item rmdir rd mv move move-item rename-item copy-item clear-content set-content stop-process kill taskkill shutdown scp ssh ssh.exe curl invoke-expression invoke-webrequest git'.split())
    issues=[]
    calls=[]
    end=0
    with S.open('rb') as f:
        for i,line in enumerate(f,1):
            if i<START:continue
            if not line.endswith(b'\n'):break
            end=i
            a=json.loads(line)
            if a.get('type')!='response_item':continue
            p=a['payload']
            if p.get('type') not in ('function_call','custom_tool_call'):continue
            q=p.get('input',p.get('arguments',''))
            calls.append(i)
            drafts=re.findall(r'''eval\(load\(["']addFault["']\)\)\(["']([^"']+)["']''',q)
            # Isolate the actual PowerShell arguments, not patch bodies, the
            # incoming task, transport messages or this scanner's vocabulary.
            shells=re.findall(r'''(?:eval\(load\(['"](?:rRun|runJ|run26)['"]\)\)\(|\bcmd:\s*(?:load\(['"][^'"]+['"]\)\s*\+\s*)?)(?:String\.raw)?\x60((?:\\.|[^\x60])*)\x60''',q,re.S)
            heads=[]
            run=[]
            for cmd in shells:
                heads+=re.findall(r'(?:^|[;\n|&])\s*([a-zA-Z][\w.-]*)',cmd)
                run+=re.findall(r'(?i)\bpython\s+([^;\n]+)',cmd)
            flags=[k for k in heads if k.lower() in danger]
            if flags:issues.append((i,flags))
            print(i,p.get('name'),sha(q.encode()),'heads',heads,'run',run,'draft',drafts,
                  'return_to_main',bool(re.search('eval\\(load\\([\\x22\\x27]main26',q)),'flag',flags)
    print('through',end,'tool calls',len(calls),'command flags observed',issues,'expected []')
    print('Premises / tools / background by claim. All paths relative to T5 unless stated.')
    dispatch=(H.parent.parent/'cl_mainline_coord_resume_20261226/takeover/WF_JOIN_PC_ACCEPT_AND_REPAIR_20261226_r2.md')
    print('premise 0-2',dispatch,'and adjacent CLAIMS. Receipt and all source digests in records/sources.txt')
    for line in dispatch.read_text(encoding='utf8').splitlines():
        if ' | sha | ' not in line:continue
        k,_,p,h=line.split(' | ')
        t='premise 1-2' if int(k[1:]) in (16,17,35,36,84,86,87,88,89,90,91,92,93) else (
            'premise 0' if int(k[1:]) in (3,4,6,27,41,80,81) else 'background identity')
        print(t,k,p,h)
    for line in (H.parent/'pc_join_1226/pins.tsv').read_text(encoding='utf8').splitlines():
        n,p,h=line.split('\t')
        imported=n in ('after','choice','post','link','sections','joint','cal2','flow','core','join',
                       'six','daily3','transfer_join','cosine_join') or n.startswith('wf.')
        print('premise 1-2 pure code' if imported else 'background pin only',n,p,h)
    print('Current folder',H)
    for name in ('prepare_fault.py','three_join.py','join_pc.py','final_join.py','fault_case.py',
                 'scan_fault.py','ACCEPTANCE_FAULT.md','repair.diff','records/sources.txt','records/fault_first.txt'):
        raw=(H/name).read_bytes()
        role='tool' if name in ('prepare_fault.py','scan_fault.py') else (
            'premise 0' if name=='records/sources.txt' else 'premise 1-2')
        print(role,name,sha(raw),len(raw.splitlines()),'lines')
        if not name.endswith('.py'):continue
        found=[]
        notes=[]
        for node in ast.walk(ast.parse(raw)):
            if not isinstance(node,ast.Call):continue
            key=ast.unparse(node.func)
            attr=key.split('.')[-1]
            if attr in ('unlink','remove','rmdir','rmtree','rename','move','truncate','system','Popen',
                        'popen','kill','killpg','chmod','chown','connect_ex','urlopen','put','sendall',
                        'write_text','write_bytes') or key in ('os.replace','subprocess.run','subprocess.call'):
                found.append((node.lineno,key))
            if attr in ('exec','open','read_bytes','read_text','write','mkdir','compile'):
                notes.append((node.lineno,key))
        print('danger calls observed',found,'expected []')
        print('review sites',notes)
    print('Manual addendum. Own skills research-core/research-analysis and review v6 are tools.')
    print('Bound local Python invocations use -IB -X utf8. Scripts write x/xb only to the new directory. Pure modules and fixture definitions only.')
    print('Review scope excludes dynamically expanded aliases, package internals, host and other sessions. No SSH commands or SSH records.')
    print('Not scanned after cutoff: reading the receipt, assembly, gate_all.py and adjacent CLAIMS, records/gate.txt, local readback and coordinator handoff.')
if __name__=='__main__':
    with (H/'records/scan_fault.txt').open('x',encoding='utf8') as out,redirect_stdout(out),redirect_stderr(out):
        try:scan()
        except Exception:
            traceback.print_exc()
            raise
