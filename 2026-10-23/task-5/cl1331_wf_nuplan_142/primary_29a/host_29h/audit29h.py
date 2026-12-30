"""Local, fixed-extent review of this session's host and writer delta."""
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
    data=(R/'commands29h.json').read_bytes()
    check('snapshot',sha256(data).hexdigest(),'d4b3287185ef1cbbdef6daa50141e789a894c9b4b6d5deca474eb953245fefb3')
    rec=json.loads(data)
    print(rec['source'])
    print(rec['directory_names_only'])
    cmd=rec['commands']
    check('snapshot size',len(cmd),34)
    bad=re.compile(r'(?im)(?:^|[|;({\n])\s*(?:&\s*)?(?:rm|del|rd|mv|ren|erase|remove-item|move-item|rename-item|clear-content|set-content|copy-item|rmdir|unlink|truncate|kill|stop-process|start-process|ssh|scp|sftp|curl|invoke-webrequest|invoke-expression|sudo|git|wsl|cmd|bash|sh|iex)\b')
    for n,r in enumerate(cmd,1):
        check('shell '+str(n)+' exit',r['exit'],0)
        check('shell '+str(n)+' specified destructive/remote heads',bad.findall(r['env']+r['cmd']),[])
    print('case run:',cmd[27]['cmd'])
    check('direct additions',len(rec['added']),6)
    for s in rec['added']:
        p=T/s
        check('new '+str(p.name),p.is_file() and D in p.parents,True)
    check('inventory count',len(rec['inventory']),45)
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
    check('frozen files',hashes['C846'],hashes['C845'])
    check('frozen rows',len((R/'before.txt').read_text(encoding='utf-8-sig').splitlines()),18)
    plan=(D/'PLAN29H.tsv').read_text(encoding='utf-8-sig').splitlines()[1:]
    check('planned rows',len(plan),9)
    for line in plan:
        check(line.split('\t')[0],all(hashes[c] in line for c in ('C841',)),True)
    cases=(R/'cases29h.txt').read_text(encoding='utf-8').splitlines()
    check('last line',cases[-1],'P09 WRITER 29H SYNTHETIC ONLY PASS')
    check('ten independent hand cases',[r[3:] for r in cases if r.startswith('OK ')],
          ['normal','swap','lost','generation','reader','module','denied','margin','expired','cap'])
    print('Checks with observed/expected values:',sum(' observed=' in line for line in cases))
    diff=[]
    for name in ('host29h.py','cases29h.py'):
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
    check('two file delta',diff==(D/'delta29h.diff').read_text(encoding='utf-8-sig').splitlines(),True)
    print(rec['after'])
    print('Scope: direct commands and names in both new sources only. Pinned local modules only. Interpreter, inherited internals, host, remote, the audit and post-snapshot operations excluded.')
    print('RESULT: PASS')


if __name__=='__main__':
    with (R/'audit29h.txt').open('x',encoding='utf-8') as out:
        with redirect_stdout(out),redirect_stderr(out):
            try:
                main()
            except Exception:
                traceback.print_exc()
                raise
