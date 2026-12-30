"""Codex 29D local command review, file inventory and recorded model readback."""
import ast
from hashlib import sha256
from pathlib import Path
import contextlib
import json
import re
import traceback

D=Path(__file__).resolve().parent
R=D/'records'
T=D.parents[2]


def sha(p):
    return sha256(p.read_bytes()).hexdigest()


def eq(what,actual,expected):
    print(what,'observed',actual,'expected',expected,flush=True)
    if actual!=expected:
        raise AssertionError(what)


def main():
    snapshot=R/'commands29d.json'
    eq('current turn shell record',sha(snapshot),'67da79e22363e89d18c475733f7256c492b6399634e912bedfa52fae0a75d3d8')
    log=json.loads(snapshot.read_bytes())
    print(log['source'])
    items=log['commands']
    heads=re.compile(r'(?i)(?:^|[;\n|&{])\s*(sudo|rm|rmdir|del|remove-item|move-item|mv|erase|rd|rename-item|clear-content|set-content|copy-item|taskkill|kill|stop-process|ssh|scp|sftp|curl|invoke-webrequest|invoke-expression|git\s+(?:reset|clean|push|restore))(?=\s|;|$)')
    hits=[]
    for it in items:
        cmd=log['prefixes'][it['p']]+it['cmd']
        hits+=[(it['n'],m.group(1)) for m in heads.finditer(cmd)]
        print('recorded shell',it['n'],'exit',it['exit'])
    eq('command count',len(items),38)
    eq('nonzero exits in recorded snapshot including preserved formatter failure',
       [(it['n'],it['exit']) for it in items if it['exit']],[(4,1)])
    eq('command heads',hits,[])
    for p in log['add']:
        eq('local additions '+p,(T/p).resolve().is_relative_to(D),True)
    print('premises / classifications')
    files={}
    for x in log['files']:
        n=x['n']
        path=files[n]=T/x['path'][3:]
        eq(str(n)+' '+x['role']+' '+x['path'],sha(path),x['sha'])
    eq('rows',len(files),49)
    for doc,claim in ((601,602),(604,605),(606,607)):
        lines=files[claim].read_text(encoding='utf-8-sig').splitlines()
        eq(str(doc)+' receipt','draft sha256 after fill: '+sha(files[doc]) in lines,True)
        eq(str(doc)+' final line',lines[-1],'RESULT: PASS')
    for i,k in enumerate(('research-core','research-analysis')):
        p=Path.home()/'.codex/skills'/k/'SKILL.md'
        eq('tool '+str(p),k+' '+sha(p),files[621].read_text(encoding='utf-8-sig').splitlines()[i].strip())
    manifest=json.loads(files[613].read_bytes())
    for k,item in manifest.items():
        use='original ordinary array helper' if k in ('post','six','transfer_join') else 'version / static'
        eq('前提 §2 '+k+' '+use+' '+item['path'],sha(T/item['path']),item['sha256'])
    eq('original pins',len(manifest),23)
    eq('before vs after',files[639].read_bytes()==files[640].read_bytes(),True)
    eq('pre-run pin count',len(files[639].read_text(encoding='utf8').splitlines()),9)
    for i in (641,642):
        eq('terminal '+str(i),files[i].read_text(encoding='utf8').splitlines()[-1],'RESULT: PASS')
    for i in (651,652,655):
        data=files[i].read_text(encoding='utf8')
        eq('script heads '+str(i),[m.group(1) for m in heads.finditer(data)],[])
    calls=[]
    unsafe={'unlink','remove','rmdir','rmtree','rename','kill','killpg','system','move','truncate',
            'send','connect','sendall','execl','execv','popen','replace'}
    for i in range(630,636):
        code=files[i].read_text(encoding='utf8')
        for n in ast.walk(ast.parse(code)):
            if isinstance(n,ast.Call):
                f=ast.unparse(n.func)
                if f.rsplit('.',1)[-1] in unsafe and f!='x.replace':
                    calls.append((files[i].name,n.lineno,f))
                if f in ('exec','compile','subprocess.run','x.replace') or f.endswith(('.open','.mkdir','.write')):
                    print('review',files[i].name,n.lineno,f)
    eq('named destructive or remote calls',calls,[])
    # Extra readback of the printed inventory. Scenario only, not a measured peak.
    a=json.loads(files[643].read_bytes())
    d=a['stages']['donor_gather']
    print('component counts: all, without codec+returned pairs, phase count',
          len(a['parts']),sum(not v['unit'].startswith('B_') for v in a['parts'].values()),len(a['stages']))
    for r in a['limits']:
        estimated=d['known']+sum({'R':r,'ptr':8,'M':a['windows']*30}[k]*v for k,v in d['symbols'].items())
        # Independent contiguous-layout accounting for the named simultaneous arrays.
        w=a['windows']
        packed=22242874620+64+4*14*w*8
        six=3*((2*r+w)*8+6*4*w*8)
        gather=480*w+3*(1440*w+2*w+w+240*r+17*w)
        eq('donor named subtotal only with one-byte masks, 8-byte pointers at R='+str(r),estimated,packed+six+gather)
    print('No SSH, host measurements or live inputs. Coverage: direct shell and added sources only. Interpreter internals, external services, post-cutoff audit and handoff operations are not included.')
    print('RESULT: PASS')


if __name__=='__main__':
    with (R/'audit29d.txt').open('x',encoding='utf8') as f,contextlib.redirect_stdout(f),contextlib.redirect_stderr(f):
        try:
            main()
        except BaseException:
            traceback.print_exc()
            raise
