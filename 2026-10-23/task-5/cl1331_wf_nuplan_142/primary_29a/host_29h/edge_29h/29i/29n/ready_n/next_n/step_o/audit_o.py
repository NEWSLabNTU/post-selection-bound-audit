"""Codex local 29O session scan. Read only the saved command snapshot and the four authored programs."""
import ast, hashlib, json, re, sys
from pathlib import Path
D=Path(__file__).resolve().parent
def sha(b):
    return hashlib.sha256(b).hexdigest()
def check(k,a,b):
    print(k,'observed',a,'expected',b,flush=True)
    if a!=b:
        raise RuntimeError(k)
data=(D/'records/calls_o.json').read_bytes()
check('self before',sha(Path(__file__).read_bytes()),sys.argv[1])
check('snapshot',sha(data),sys.argv[2])
x=json.loads(data)
print(x['source'])
rows=x['commands']
check('PC invocations',len(rows),25)
check('add-only edits',len(x['apply_patch_additions']),8)
check('bound source and product rows',len(x['files']),53)
rx=re.compile(r'(?i)(?:^|[;&|{}\n(])\s*((?:remove|move|clear|rename)-item|(?:stop|start)-process|del|rmdir|rm|mv|unlink|sudo|kill|git|ssh|scp|sftp|ssh_log\.py|invoke-(?:command|expression|webrequest))(?=[\s;|]|$)')
bad=[]
for r in rows:
    raw=x['prefixes'][r['prefix']]+r['cmd']
    hits=rx.findall(raw)
    writes=raw.count('Out-File ')
    ex=re.findall(r'(?i)(?:^|;)\s*python\s+-IB -X utf8 "\$stepO/([a-z_]+\.py)"',raw)
    print('command',r['order'],'exit',r['exit'],'Out-File',writes,'python',ex,'action_matches',hits)
    if hits or r['exit']!=0 or writes!=raw.count('-NoClobber'):
        bad.append(r['order'])
check('commands with destructive/remote match, nonzero status or unguarded Out-File',bad,[])
py=[]
pins={n:h for n,p,h in x['files']}
for no,name in ((2112,'verify_o.py'),(2115,'cg_single.py'),(2116,'reference_o.py'),(2118,'accept_o.py')):
    src=(D/name).read_bytes()
    check('inspected '+name,sha(src),pins[no])
    for call in ast.walk(ast.parse(src)):
        if isinstance(call,ast.Call):
            method=call.func
            f=method.attr if isinstance(method,ast.Attribute) else (method.id if isinstance(method,ast.Name) else '')
            if f in {'unlink','remove','rmtree','rmdir','rename','system','popen','Popen','run','kill','connect','send','request','write_bytes','write_text'}:
                py.append((name,call.lineno,f))
            if f in {'exec','compile','open','write','read_bytes','read_text','replace'}:
                print('supplement',name,call.lineno,ast.unparse(call.func))
check('authored Python destructive or remote call names',py,[])
print('Manual inspection: exec/compile loads only pinned PC modules or selected pure declarations. replace calls are dataclass field variants. xb creates three new synthetic files. No server calls.')
print('Excludes interpreter import internals, prior turns, tools inside v6, and operations after snapshot. No SSH lines or remote observations.')
props={
 '0':(2100,2101,13,4038,5800,6132,6133,6136,6148,6149,6223,6244,6245,6251,2110,2111,2113,2114),
 '1':(2015,6180,6181,6182,6184,2040,2041,2042,2043,2045,2070,2071,2072,2115,2116),
 '2':(2015,6181,6182,6184,2020,2023,2024,2025,2026,2032,2115,2124),
 '3':(2115,2116,2117,2118,2119,2120,2121,2122,2123),
 '4':(2020,2023,2024,2038,2119,2120,2124),
 '5':(27,1800,2074,2112)}
lines=['type\tsection\trole\tpin\tpath']
for n,p,h in x['files']:
    sec=','.join(k for k,ns in props.items() if n in ns)
    kind='工具' if n in (27,1800,2074,2112) else ('背景' if not sec or n in (6148,6149,6223,2020,2025,2026) else '前提')
    role='PC source read/hash'
    if 2110<=n<=2124:
        role='created and read back' if n not in (2112,2118,2116,2115) else 'created and executed on PC'
    if n in (2040,2041,2042,2043,2045,2070,2071,2072):
        role='read, selected numerical declarations executed on PC'
    if n in (6244,6245):
        role='prior refusal only'
    lines.append('\t'.join([kind,sec or '-',role,'C'+str(n),p]))
for f in x['tools']:
    lines.append('\t'.join(['工具','0,3,5','read or executed on PC','-',f]))
for f in ('audit_o.py','records/calls_o.json','records/audit_o.txt','records/audit_o_rc.txt','records/premises_o.tsv',
          'HANDOFF_SINGLE_CG_29O.md','CLAIMS_HANDOFF_SINGLE_CG_29O.txt','records/gate_o.txt'):
    lines.append('\t'.join(['工具','5','manual post-cutoff coverage, planned at snapshot','-',f]))
with (D/'records/premises_o.tsv').open('x',encoding='utf-8',newline='') as stream:
    stream.write('\n'.join(lines)+'\n')
print('Not present as live credentials: real seed approvals and authenticated input, runtime and sink records. Not queried. No directory enumeration.')
check('self after',sha(Path(__file__).read_bytes()),sys.argv[1])
print('PASS within captured local scope.')
