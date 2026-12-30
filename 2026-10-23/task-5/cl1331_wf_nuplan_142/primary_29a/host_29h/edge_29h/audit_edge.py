"""Local, fixed-extent review of this session's writer edge only."""
import ast
from contextlib import redirect_stdout, redirect_stderr
from hashlib import sha256
import json
from pathlib import Path
import re
import traceback

D=Path(__file__).resolve().parent
T=D.parents[3]
R=D/'records'


def check(label,x,y):
    print(label,'observed',x,'expected',y,flush=True)
    if x!=y:
        raise AssertionError(label)


def main():
    data=(R/'commands_edge.json').read_bytes()
    check('snapshot',sha256(data).hexdigest(),'49fc907014d9c070f3c9f88a1c1f6a56df3514a6eebfed9fe1f37ab56471807c')
    rec=json.loads(data)
    print(rec['source'])
    print(rec['directory_names_only'])
    cmd=rec['commands']
    check('snapshot size',len(cmd),18)
    bad=re.compile(r'(?im)(?:^|[|;({\n])\s*(?:&\s*)?(?:rm|del|rd|mv|ren|erase|remove-item|move-item|rename-item|clear-content|set-content|copy-item|rmdir|unlink|truncate|kill|stop-process|start-process|ssh|scp|sftp|curl|invoke-webrequest|invoke-expression|sudo|git|wsl|cmd|bash|sh|iex)\b')
    for n,r in enumerate(cmd,1):
        check('shell '+str(n)+' exit',r['exit'],0)
        check('shell '+str(n)+' specified destructive/remote heads',bad.findall(r['env']+r['cmd']),[])
    print('case run:',cmd[15]['cmd'])
    check('direct additions',len(rec['added']),14)
    for s in rec['added']:
        p=T/s
        check('new '+str(p.name),p.is_file() and D.parent in p.parents,True)
    check('inventory count',len(rec['inventory']),41)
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
    check('frozen files',hashes['C907'],hashes['C906'])
    check('frozen rows',len((R/'before.txt').read_text(encoding='utf-8-sig').splitlines()),16)
    plan=(D/'PLAN_EDGE.tsv').read_text(encoding='utf-8-sig').splitlines()[1:]
    check('planned rows',len(plan),11)
    for line in plan:
        check(line.split('\t')[0],all(hashes[c] in line for c in ('C903',)),True)
    cases=(R/'cases_edge.txt').read_text(encoding='utf-8').splitlines()
    check('last line',cases[-1],'P09 EDGE WRITER ONLY SYNTHETIC PASS')
    labels=['ok','auth_true','seen_true','scope_true','blank_principal','empty_batch',
            'empty_scope_key','diff_bytes']
    for i in range(3):
        labels.extend(p+'_'+str(i) for p in ('system','empty','type','pack'))
    labels.extend(('compare_entry','post_primary','after_prior_put','before_forced',
                   'forced_guard','last_rpc','final_uncertain'))
    check('edge cases',[r[3:] for r in cases if r.startswith('OK ')],labels)
    check('pre-issue rejects',sum(x.startswith('no issue entries observed= ()') for x in cases),19)
    print('Checks with observed/expected values:',sum(' observed=' in line for line in cases))
    for name in ('host29h.py','cases_edge.py'):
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
    # Losslessly apply each exact old-side hunk with no fuzzy matching.
    older=(D.parent/'host29h.py').read_text(encoding='utf-8-sig').splitlines()
    patch=(D/'writer_edge_02.diff').read_text(encoding='utf-8-sig').splitlines()
    check('names',patch[:2],['--- a/host_29h/host29h.py','+++ b/host_29h/edge_29h/host29h.py'])
    i=2
    n=0
    offset=0
    while i<len(patch):
        n+=1
        a,u,b,v=map(int,re.fullmatch(r'@@ -(\d+),(\d+) \+(\d+),(\d+) @@',patch[i]).groups())
        i+=1
        check('start '+str(n),a+offset,b)
        check('original '+str(n),patch[i:i+u]==['-'+x for x in older[b-1:b-1+u]],True)
        i+=u
        check('additions '+str(n),sum(r.startswith('+') for r in patch[i:i+v]),v)
        older[b-1:b-1+u]=[r[1:] for r in patch[i:i+v]]
        offset+=v-u
        i+=v
    check('hunks',n,9)
    check('rebuilt',older==(D/'host29h.py').read_text(encoding='utf-8-sig').splitlines(),True)
    print(rec['after'])
    print('Scope: direct commands and names in both new sources only. Pinned local modules only. Interpreter, inherited internals, host, remote, the audit and post-snapshot operations excluded.')
    print('RESULT: PASS')


if __name__=='__main__':
    with (R/'audit_edge.txt').open('x',encoding='utf-8') as out:
        with redirect_stdout(out),redirect_stderr(out):
            try:
                main()
            except Exception:
                traceback.print_exc()
                raise
