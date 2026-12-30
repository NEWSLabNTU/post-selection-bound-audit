"""Codex 28K. Normalized command copies and only this delivery's scripts."""
import ast
import re
from pathlib import Path

here = Path(__file__).resolve().parent
rec = here / 'records'

def check(label, actual, want):
    print(label, 'observed='+str(actual), 'expected='+str(want), flush=True)
    if actual != want:
        raise AssertionError(label)

print('Scope: Codex command ledger 28K through 63 inclusive. Common definitions appear once.')
print('Each here-string used for CreateNew is represented by its saved file. Python bodies scanned as AST.')
print('Outside automated coverage: terminal transcripts, dependencies, gate internals and later packaging.')
print('Hand tail: local scope review, CreateNew metadata, scan, sha256, handoff, gate_all, receipt readback.')
lines=[]
for fname in ('operations1.txt','operations2.txt','operations3.txt','operations4.txt'):
    lines += (rec / fname).read_text(encoding='utf8').splitlines()
common=[s for s in lines if s.startswith('common ')]
calls=[int(s.split(' ',1)[0]) for s in lines if re.match(r'^\d+ ',s)]
check('common-definitions',len(common),4)
check('commands',calls,list(range(1,64)))
check('line-classification',len(lines),len(common)+len(calls))
verb=re.compile(r'(?:^|[\s;{}|&])(?:rm|del|mv|rd|rmdir|move|erase|remove-item|move-item|rename-item|clear-content|clear-item|set-content|out-file|copy-item|stop-process|taskkill|kill|ssh|scp|rsync|sftp|curl|wget|invoke-webrequest|invoke-restmethod)(?=\s|$)',re.I)
dot=re.compile(r'(?:\.|::)(?:Delete|Move|ReplaceFile|WriteAllText|WriteAllBytes|Kill|StartProcess|Send|Connect)\s*\(',re.I)
for kind,pattern in [('shell',verb),('direct-host',dot)]:
    found=[(n,m.group().strip()) for n,line in enumerate(lines,1) for m in pattern.finditer(line)]
    check(kind,found,[])
check('write helper mode',any('[IO.FileMode]::CreateNew' in a for a in common),True)
scripts=["basis_k.py","members_k.py","curve_k.py","subset_k.py","fixture_k.py","check_curve_k.py","check_subset_k.py","retained_k.py","check_retained_k.py","audit_k.py"]
bad=set('unlink rename remove rmdir rmtree write_text write_bytes open system popen Popen run spawn connect send sendall kill replace move copy copyfile execv'.split())
for f in scripts:
    tree=ast.parse((here/f).read_text(encoding='utf8'))
    hits=[]
    for node in ast.walk(tree):
        if not isinstance(node,ast.Call):
            continue
        func=node.func
        if isinstance(func,ast.Attribute) and func.attr in bad:
            hits.append((node.lineno,func.attr))
        if isinstance(func,ast.Name) and func.id in ('open','__import__','exec','eval'):
            hits.append((node.lineno,func.id))
    check('Python op '+f,hits,[])
src=(rec/'premises.tsv').read_text(encoding='utf8').splitlines()
rows=[row.split('\t') for row in src[1:]]
check('inventory rows',len(rows),88)
check('inventory roles',set(x[1] for x in rows)=={'工具','前提','背景'},True)
check('distinct names',len(set(x[3] for x in rows)),len(rows))
check('inventory tags',[x[0] for x in rows],['C%02d'%n for n in range(1,81)]+['T%d'%n for n in range(1,9)])
check('command and script section',all(len(x)==4 and x[2][0] in '1234' for x in rows),True)
check('new scripts in inventory',sorted(Path(x[3]).name for x in rows if x[3].endswith('.py') and '/aux_dt_28k/' in x[3]),sorted(scripts))
# Map literal file operands back to the task inventory. Variable operands follow below.
literal=set(re.findall(r'(?:cl[\w]+|C:)(?:/[\w.\-]+)+\.\w+', '\n'.join(lines)))
fixed={r[3]:r[0] for r in rows}
check('undeclared literal operands',sorted(literal-set(fixed)),[])
print('Literal use:',' '.join(sorted(fixed[p] for p in literal)))
print('PowerShell $files 0..6=C01..C07, $r batches=C26,C30,C31,C35, $s=new C50..C80 plus T6,T7,T8.')
print('Basis bound reads C01..C49 and T1,T2. Scalar fixtures C21..C23, C32..C34, C45..C49.')
print('Explicit hand addition: T3 ordinary reference only. No SSH or external job. Shell 0x08 rendered literally.')
for stem,n in [('basis',None),('curve',16),('subset',32),('retained',20)]:
    result=(rec/(stem+'.post')).read_text(encoding='utf8').splitlines()
    idx=result.index('exit observed=0 expected=0')
    if n is not None:
        check(stem+' hand observations',idx-22,n)
    print(stem,'exit marker line',idx+1)
print('Premises by session command files and role annotation. Includes hand tail, T5 relative except skills.')
print('\n'.join(src))
print('No absence claim or server command. No session outside 28K. Remaining tail to be confirmed by custodian.')
