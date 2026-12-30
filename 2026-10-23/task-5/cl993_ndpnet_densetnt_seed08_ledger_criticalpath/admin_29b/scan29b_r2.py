"""Codex, only the retained 29B call ledger and local source. No host or intake."""
import ast
import hashlib
import re
from pathlib import Path

here = Path(__file__).resolve().parent
rec = here/'records'


def check(tag, got, want):
    print(tag, 'observed='+str(got), 'expected='+str(want), flush=True)
    if got != want:
        raise AssertionError(tag)


print('Coverage: command capture from exec helper for 29B calls 1-61. No other thread.')
print('Common PowerShell definitions normalized once. Here-string bodies in named files.')
print('Excluded: JS text-only assembly, raw terminal screen, dependency internals, gate and final packaging.')
lines=[]
for i in range(1,6):
    lines.extend((rec/('ops%d.txt'%i)).read_text(encoding='utf8').splitlines())
common=[x for x in lines if x.startswith('common ')]
calls=[int(x.split(' ',1)[0]) for x in lines if re.match(r'^\d+ ',x)]
check('common',len(common),3)
check('call numbers',calls,list(range(1,62)))
check('classified lines',len(lines),64)
check('write helper',any('[IO.FileMode]::CreateNew' in line for line in common),True)
shell=re.compile(r'(?:^|[\s;{}|&])(?:rm|del|mv|rd|rmdir|move|erase|remove-item|move-item|rename-item|clear-content|clear-item|set-content|out-file|copy-item|stop-process|taskkill|kill|ssh|scp|rsync|sftp|curl|wget|invoke-webrequest|invoke-restmethod)(?=\s|$)',re.I)
dot=re.compile(r'(?:\.|::)(?:Delete|Move|ReplaceFile|WriteAllText|WriteAllBytes|Kill|StartProcess|Send|Connect)\s*\(',re.I)
for label,pattern in [('destructive or network verb',shell),('direct host op',dot)]:
    check(label,[(i,m.group().strip()) for i,line in enumerate(lines,1) for m in pattern.finditer(line)],[])
src=(rec/'premises.tsv').read_text(encoding='utf8').splitlines()
rows=[x.split('\t') for x in src[1:]]
check('inventory',len(rows),99)
check('shape',all(len(row)==4 and row[2][0] in '012345' for row in rows),True)
check('roles',set(row[1] for row in rows)=={'前提','背景','工具'},True)
check('ids',[x[0] for x in rows]==['C%02d'%i for i in range(1,84)]+['T%d'%i for i in range(1,17)],True)
byname={row[3]:row[0] for row in rows}
check('unique',len(byname),len(rows))
txt='\n'.join(lines)
for name,value in [('r','cl993_ndpnet_densetnt_seed08_ledger_criticalpath'),('s','cl993_ndpnet_densetnt_seed08_ledger_criticalpath/admin_29b'),('t','cl_mainline_coord_resume_20261226/takeover')]:
    txt=txt.replace('$'+name+'/',value+'/')
lit=set(re.findall(r'(?:cl[\w]+|C:)(?:/[\w.\-]+)+\.\w+',txt))
check('unlisted literal operands',sorted(lit-set(byname)),[])
print('Literal files', ' '.join(sorted(byname[p] for p in lit)))
print('Manual coverage: q[0..3] at C01..C04, two skills T10,T11. File creation body by filename.')
print('Local name-only lookups 3-5,16,18,20,30 restricted to assigned operator folders. No server access.')
print('No required local file claimed missing. Evidence gaps describe coverage of the authorized sources.')
ops={'unlink','rename','remove','rmdir','rmtree','write_text','write_bytes','open','system','popen','Popen',
     'run','spawn','connect','send','sendall','kill','move','copy','copyfile','execv','exec','eval','__import__'}
for name in ('fixture29b.py','basis29b.py','scan29b.py','REQUEST_118_29B_01.sh'):
    if name=='REQUEST_118_29B_01.sh':
        raw=(here/name).read_bytes()
        check('fixed request bytes',hashlib.sha256(raw).hexdigest(),'874ae0802bbaf9bf883917dab6ec66f95fae21a5eb71fd3d839582b1c0a2039c')
        envelope=raw.decode('ascii').splitlines()
        check('fixed header',envelope[:3],['nvidia-smi --help >/dev/null 2>&1 || exit 71','set -eu',
            "exec /usr/bin/python3 -IBS - 2>/dev/null <<'DENSE29B'"])
        check('end and LF',(envelope[-1],envelope.count('DENSE29B'),b'\r' not in raw),('DENSE29B',1,True))
        source='\n'.join(envelope[3:-1])
    else:
        source=(here/name).read_text(encoding='utf8')
    parsed=ast.parse(source)
    hits=[]
    for n in ast.walk(parsed):
        if isinstance(n,ast.Call):
            f=n.func
            op=f.attr if isinstance(f,ast.Attribute) else f.id if isinstance(f,ast.Name) else ''
            if op in ops:
                hits.append((n.lineno,ast.unparse(f)))
    print(name,sorted(hits))
    want={'fixture29b.py':['exec'], 'REQUEST_118_29B_01.sh':['fs.open']*3}.get(name,[])
    classified=list(hits)
    if name=='REQUEST_118_29B_01.sh':
        # No name-only exception. Require the unchanged exact module and all four original hits.
        check('raw call identities',sorted(hits),[(33,'fs.open'),(53,'fs.open'),(73,'fs.open'),(97,'run')])
        nodes=list(ast.walk(parsed))
        imports=sorted((n.lineno,ast.unparse(n)) for n in nodes if isinstance(n,(ast.Import,ast.ImportFrom)))
        check('imports with no alias',imports,[(2,'import os'),(3,'import stat'),(4,'import sys')])
        check('top-level imports',all(n in parsed.body for n in nodes if isinstance(n,ast.Import)),True)
        defs=[n for n in nodes if isinstance(n,(ast.FunctionDef,ast.AsyncFunctionDef,ast.ClassDef))
              and n.name in ('run','response','fs','os')]
        check('only module-local definitions', sorted((n.lineno,n.name,type(n).__name__,n in parsed.body)
              for n in defs),[(28,'run','FunctionDef',True),(95,'response','FunctionDef',True)])
        for fn in defs:
            check('plain parameter '+fn.name,
                  (ast.unparse(fn.args),fn.decorator_list==[],fn.returns is None),('fs',True,True))
        check('no other parameter binding',sorted((n.lineno,n.arg) for n in nodes
              if isinstance(n,ast.arg) and n.arg in ('fs','run','response','os')),[(28,'fs'),(95,'fs')])
        check('no name rebinding',[(n.lineno,n.id) for n in nodes if isinstance(n,ast.Name)
              and n.id in ('run','response','fs','os') and not isinstance(n.ctx,ast.Load)],[])
        check('no scope mutation',[(n.lineno,type(n).__name__) for n in nodes
              if isinstance(n,(ast.Nonlocal,ast.Global)) or isinstance(n,ast.ExceptHandler)
              and n.name in ('run','response','fs','os')],[])
        check('name uses',sorted((n.lineno,n.id) for n in nodes if isinstance(n,ast.Name)
              and n.id in ('run','response','os')),[(97,'run'),(104,'os'),(104,'response')])
        check('main branch', (parsed.body[-1].lineno,ast.unparse(parsed.body[-1].test)),
              (103,"__name__ == '__main__'"))
        run_node=next(n for n in defs if n.name=='run')
        response_node=next(n for n in defs if n.name=='response')
        for line,container,expected in [
             (33,run_node,"fs.open('/', dirs)"),
             (53,run_node,'fs.open(name, dirs, dir_fd=parent)'),
             (73,run_node,'fs.open(leaf, file_mode, dir_fd=parent)'),
             (76,run_node,'fs.read(fd, 11)'),
             (97,response_node,'run(fs)'),
             (104,parsed.body[-1],'response(os)')]:
            found=[ast.unparse(n) for n in ast.walk(container) if isinstance(n,ast.Call) and n.lineno==line]
            check('exact positional and named arguments '+str(line),found,[expected])
        check('directory + file flags',sorted((n.lineno,ast.unparse(n)) for n in ast.walk(run_node)
              if isinstance(n,ast.Assign) and n.lineno in (30,31)),
              [(30,'dirs = fs.O_RDONLY | fs.O_DIRECTORY | fs.O_NOFOLLOW | fs.O_CLOEXEC'),
               (31,'file_mode = fs.O_RDONLY | fs.O_NOFOLLOW | fs.O_CLOEXEC | fs.O_NONBLOCK')])
        check('local binding',[(ln,fn) for ln,fn in hits if (ln,fn)==(97,'run')],[(97,'run')])
        classified.remove((97,'run'))
    check(name+' unusual calls',sorted(x[1] for x in classified),want)
print('Hand review fixture: compile exact pinned guest, inactive main, inject Fake only. No shell execution.')
print('Saved request only: first help to null, isolated interpreter stdin, directories and one O_RDONLY choice open.')
print('Marker stat only, no walk or listing, request did not execute on any host.')
for stem,expected in [('basis',114),('fixture',29)]:
    result=(rec/(stem+'.post')).read_text(encoding='utf8').splitlines()
    check(stem+' exit line',result.index('exit observed=0 expected=0')+1,expected)
    before=(rec/(stem+'.pre')).read_text(encoding='utf8').splitlines()
    after=result[expected:]
    check(stem+' before-after',sorted(e[4:] for e in before),sorted(e[5:] for e in after))
print('Hand tail: immutable file creation for ledger, inventory, scan and plan, pre/post records, readback and gate_all.')
print('No old task repeats, no old telemetry or protected artifacts included.')
print('\n'.join(src))
