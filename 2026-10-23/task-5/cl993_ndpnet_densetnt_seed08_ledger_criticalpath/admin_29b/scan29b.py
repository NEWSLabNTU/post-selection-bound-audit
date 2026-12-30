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
    source=(here/name).read_text(encoding='utf8')
    if name.endswith('.sh'):
        source='\n'.join(source.splitlines()[3:-1])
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
    check(name+' unusual calls',sorted(x[1] for x in hits),want)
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
