"""This session's local command ledger for this job. Excludes its own maintenance tail."""
import re,json,hashlib,ast
from pathlib import Path
d=Path(__file__).resolve().parent
t=d.parents[2]
def sha(x):return hashlib.sha256(x).hexdigest()
def read(k):return (d/'records'/k).read_text('utf8')
q=json.loads(''.join(json.loads(read('calls_z_%d.txt'%i)) for i in range(5)))
paths={}
observed=0
for line in (read('base_z_0.tsv')+read('base_z_1.tsv')).splitlines():
    key,kind,name,h=line.split('\t')
    paths[int(key)]=(name,h)
    if not kind.startswith('\u80cc\u666f'):
        if sha((t/name).read_bytes())!=h:raise ValueError('changed '+key)
        observed+=1
print('rows',len(paths),'prerequisites+tools pinned',observed,'background by original command only',len(paths)-observed)
for a,b in ((9300,9301),(9304,9305),(8599,8600),(9750,9751),(9925,9926),(9952,9953),(9954,9955)):
    rec=(t/paths[b][0]).read_text('utf8').splitlines()
    if rec[-1]!='RESULT: PASS' or rec[1]!='draft sha256 after fill: '+paths[a][1]:raise ValueError('order '+str(a))
print('seven gate pairs fit')
edits=[];flags=[];rc=[];heredoc=0;inline=0
def scan(text,idx):
    pat=r'(?i)(?<![\w-])(rm|rmdir|del|erase|unlink|remove-item|clear-content|set-content|move-item|move|mv|copy-item|rename-item|start-process|stop-process|chmod|chown|ssh|ssh_log|scp|plink|sudo|curl|invoke-webrequest|invoke-expression|Get-ChildItem|taskkill|git|icacls)(?![\w-])'
    for m in re.finditer(pat,text):flags.append((idx,m[0]))
scan(q['common'],0)
for i,x in enumerate(q['calls'],151):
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
for code in [9962,9963,9964,9965,9966,9972,9977,9978,9979,9980,9982,9986]:
    path=t/paths[code][0]
    tree=ast.parse(path.read_text('utf8'))
    lines=[(x.lineno,ast.unparse(x.func)) for x in ast.walk(tree) if isinstance(x,ast.Call)
           and re.search(r'(?:^|\.)(?:open|write_text|write_bytes|write|mkdir|unlink|rmdir|remove|rename|replace|rmtree|system|fork|exit|_exit|Popen|run|chmod|chown|waitpid|kill|connect|exec|execv)$',ast.unparse(x.func))]
    print('module',path.name,sorted(lines))
print('No site invocation in this job. Quoted script bodies are not shell commands. Local verifier used Git Bash -n on program text only. No system library internals, other sessions or subsequent record/audit maintenance in scope.')
