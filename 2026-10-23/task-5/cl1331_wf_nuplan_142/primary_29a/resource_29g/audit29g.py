"""Local, fixed-extent review of this session's resource-only delta."""
import ast
from contextlib import redirect_stdout, redirect_stderr
from hashlib import sha256
import json
from pathlib import Path
import re
import traceback

D=Path(__file__).resolve().parent
T=D.parents[2]
R=D/'records'


def check(label,x,y):
    print(label,'observed',x,'expected',y,flush=True)
    if x!=y:
        raise AssertionError(label)


def main():
    data=(R/'commands29g.json').read_bytes()
    check('snapshot',sha256(data).hexdigest(),'70a49614139741d425662a9d109c3ee40e6b1af4fe9cda96ad14d715b66431b2')
    rec=json.loads(data)
    print(rec['source'])
    print(rec['directory_names_only'])
    cmd=rec['commands']
    check('snapshot size',len(cmd),16)
    bad=re.compile(r'(?im)(?:^|[|;({\n])\s*(?:&\s*)?(?:rm|del|rd|mv|ren|erase|remove-item|move-item|rename-item|clear-content|set-content|copy-item|rmdir|unlink|truncate|kill|stop-process|start-process|ssh|scp|sftp|curl|invoke-webrequest|invoke-expression|sudo|git|wsl|cmd|bash|sh|iex)\b')
    for n,r in enumerate(cmd,1):
        check('shell '+str(n)+' exit',r['exit'],0)
        check('shell '+str(n)+' specified destructive/remote heads',bad.findall(r['env']+r['cmd']),[])
    print('case run:',cmd[13]['cmd'])
    check('direct additions',len(rec['added']),6)
    for s in rec['added']:
        p=T/s
        check('new '+str(p.name),p.is_file() and D in p.parents,True)
    check('inventory count',len(rec['inventory']),27)
    hashes={}
    for item in rec['inventory']:
        c=item['id']
        p=T/Path(item['path']).relative_to('T5')
        hashes[c]=sha256(p.read_bytes()).hexdigest()
        check(c+' '+item['role']+' '+p.name,hashes[c],item['hash'])
    for k,name in enumerate(rec['skills']):
        release=(T/'cl_mainline_operations_20261222'/'REVIEW_RELEASE_07.tsv').read_text(encoding='utf-8-sig')
        h=sha256((Path.home()/'.codex'/'skills'/name/'SKILL.md').read_bytes()).hexdigest()
        check('tool '+name,name+' '+h,release.splitlines()[k].strip())
    check('frozen files',hashes['C726'],hashes['C725'])
    check('frozen rows',len((R/'before.txt').read_text(encoding='utf-8-sig').splitlines()),10)
    plan=(D/'PLAN29G.tsv').read_text(encoding='utf-8-sig').splitlines()[1:]
    check('planned rows',len(plan),9)
    for line in plan:
        check(line.split('\t')[0],all(hashes[c] in line for c in ('C720','C721')),True)
    cases=(R/'cases29g.txt').read_text(encoding='utf-8').splitlines()
    check('last line',cases[-1],'RESULT: PASS')
    check('expected invalid variants',len([r for r in cases if r.split(' observed ')[0] in (
        'duplicate pool','duplicate promise','self promise','unrelated same bytes',
        'wrong range','reused twice','excess credit','timing not bound','wrong reader cut','one operator')]),10)
    print('Checks with observed/expected values:',sum(' observed ' in line for line in cases))
    diff=[]
    for name in ('resource29g.py','cases29g.py'):
        src=(D/name).read_text(encoding='utf-8-sig')
        tree=ast.parse(src)
        calls=[]
        for node in ast.walk(tree):
            if isinstance(node,ast.Call):
                func=node.func
                k=func.id if isinstance(func,ast.Name) else getattr(func,'attr','')
                if k in ('open','read_bytes','compile','exec'):
                    print('manual scope',name,node.lineno,k)
                if k in ('unlink','rmdir','rmtree','rename','remove','move','kill','popen',
                         'Popen','system','execv','spawn','execve','run_command','socket','connect',
                         'urlopen','chdir','write_bytes','write_text'):
                    calls.append((node.lineno,k))
        check(name+' named destructive/remote calls',calls,[])
        rows=src.splitlines()
        diff+=['--- /dev/null','+++ b/'+name,'@@ -0,0 +1,'+str(len(rows))+' @@']
        diff.extend('+'+line for line in rows)
    check('two file delta',diff==(D/'delta29g.diff').read_text(encoding='utf-8-sig').splitlines(),True)
    print(rec['after'])
    print('Scope: direct commands and names in both new sources only. Pinned local modules only. Interpreter, inherited internals, host, remote, the audit and post-snapshot operations excluded.')
    print('RESULT: PASS')


if __name__=='__main__':
    with (R/'audit29g.txt').open('x',encoding='utf-8') as out:
        with redirect_stdout(out),redirect_stderr(out):
            try:
                main()
            except Exception:
                traceback.print_exc()
                raise
