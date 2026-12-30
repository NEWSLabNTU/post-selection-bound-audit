"""This session's local command ledger for this job. Excludes its own maintenance tail."""
import re,json,hashlib,ast
from pathlib import Path
d=Path(__file__).resolve().parent
t=d.parents[3]
def sha(x):return hashlib.sha256(x).hexdigest()
def read(k):return (d/'records'/k).read_text('utf8')
q=json.loads(''.join(json.loads(read('calls_l_%d.txt'%i)) for i in range(2)))
paths={}
observed=0
for line in read('base_l.tsv').splitlines():
    key,kind,name,h=line.split('\t')
    paths[int(key)]=(name,h)
    if not kind.startswith('\u80cc\u666f'):
        if sha((t/name).read_bytes())!=h:raise ValueError('changed '+key)
        observed+=1
print('rows',len(paths),'prerequisites+tools pinned',observed,'background by original command only',len(paths)-observed)
for a,b in ((8300,8301),(9304,9305),(9098,9099),(9040,9041),(9954,9955),(9134,9135),(8599,8600)):
    rec=(t/paths[b][0]).read_text('utf8').splitlines()
    if rec[-1]!='RESULT: PASS' or rec[1]!='draft sha256 after fill: '+paths[a][1]:raise ValueError('order '+str(a))
print('seven gate pairs fit')
edits=[];flags=[];rc=[];heredoc=0;inline=0
def scan(text,idx):
    pat=r'(?i)(?<![\w-])(rm|rmdir|del|erase|unlink|remove-item|clear-content|set-content|move-item|move|mv|copy-item|rename-item|start-process|stop-process|chmod|chown|ssh|ssh_log|scp|plink|sudo|curl|invoke-webrequest|invoke-expression|Get-ChildItem|taskkill|git|icacls)(?![\w-])'
    for m in re.finditer(pat,text):flags.append((idx,m[0]))
scan(q['common'],0)
for i,x in enumerate(q['calls'],292):
    if i!=x['n']:raise ValueError('order')
    if x['rc']!=0:rc.append([i,x['rc']])
    cmd=x['cmd']
    if 'body' in x:
        member=d/x['body']
        if not cmd.startswith("$file='"+member.relative_to(t).as_posix()+"';") or cmd.count('{BOUND}')!=1:raise ValueError('body')
        cmd=cmd.replace('{BOUND}',member.read_text('utf8'))
    if "$b=@'\n" in cmd:
        heredoc+=1
        cmd=re.sub(r"(?s)\$b=@'\n.*?\n'@;",'$body;',cmd)
    if cmd.startswith("@'\n"):
        inline+=1
        tree=ast.parse(cmd.split("\n'@ | python")[0][3:])
        print('inline',i,sorted({ast.unparse(f.func) for f in ast.walk(tree) if isinstance(f,ast.Call)}))
        cmd=cmd.split("\n'@ | ")[1]
    scan(cmd,i)
    if 'WriteAllText' in cmd:edits.append((i,cmd.split("'")[1]))
print('PowerShell count',len(q['calls']),'literal bodies',heredoc,'inline',inline,'nonzero',rc)
print('draft writes before delivery',edits)
print('shell scan matches',flags)
site=(t/paths[8300][0]).read_text('utf8').splitlines()[6]
send=[x['n'] for x in q['calls'] if site in x['cmd'].splitlines()]
print('authorized original command occurrences',send,'expected [296]')
if send!=[296]:raise ValueError('send record')
print('External log record via receipt_l.py and its text output only. Shared log count only. Own request 1-2287, stdout 1, stderr empty, meta 1-10. Shared log index is append-only by ssh_log and not read.')
for code in [8715,8211,9180,9181,8303]:
    path=t/paths[code][0]
    tree=ast.parse(path.read_text('utf8'))
    lines=[(x.lineno,ast.unparse(x.func)) for x in ast.walk(tree) if isinstance(x,ast.Call)
           and re.search(r'(?:^|\.)(?:open|write_text|write_bytes|write|mkdir|unlink|rmdir|remove|rename|replace|rmtree|system|fork|exit|_exit|Popen|run|chmod|chown|waitpid|mkfifo|write|select|kill|connect|exec|execv)$',ast.unparse(x.func))]
    print('module',path.name,sorted(lines))
print('One installation only. Module matches include inactive functions. No scientific submission. Quoted script bodies are not shell commands. No system library internals, other sessions or subsequent record/audit maintenance in scope.')
