from pathlib import Path
from hashlib import sha256
import types,subprocess
D=Path(__file__).resolve().parent
W=D.parent
P=W/'pack_live_e.py'
S=W/'dispatch_live_e.ps1'
def h(b):return sha256(b).hexdigest()
def pins():
    assert h((D/'PLAN.txt').read_bytes())=='5536950899888ba288396573d90dd73e664ee76b1b7caafdf329fa84c6bcfbb0'
    assert h(P.read_bytes())=='03d99803b4dcbf98cfd9ae6c5211511a292011b71c3c3d713d8a6b1fdbaeddd9'
    assert h(S.read_bytes())=='78f696c30dae2c29c55ac14d3be894c30a6b88dd92cc247c961b3317620b6c10'
    assert h(here:=P.read_bytes()) in S.read_text() and P.name in S.read_text() and S.name in here.decode()
pins()
subprocess.run(['pwsh','-NonInteractive','-NoProfile','-Command',"""$e=$null;$a=[System.Management.Automation.Language.Parser]::ParseFile((Resolve-Path -LiteralPath 'dispatch_live_e.ps1').Path,[ref]$null,[ref]$e);if($e.Count -or !$a){exit 1}"""],cwd=W,check=True)
print('PS parse and mutual binding OK')
p=types.ModuleType('fixture')
p.__file__=str(P)
exec(compile(P.read_bytes(),P.name,'exec'),vars(p))
locked=dict(entry=h(S.read_bytes()),binder=h(P.read_bytes()),main=p.MAIN,inventory=p.MAP,join=p.JOIN)
for public in (True,False):
    if public:
        refs=('C8236','C8235','C8237','C8238','C8234')
        fields=list(locked.values())
        head=p.PREFIX+['1798598370','1798619400']
    else:
        refs=('C31','C32','C33','C34','C35','C36')
        fields=[h(tag.encode()) for tag in refs]
        head=['ND06_PRIVATE']
    tags=['['+r+']' for r in refs]
    stem=' | '.join(head+fields)
    suffix=''.join(tags)
    row=stem+' '+suffix
    if public:assert row==(D/'records/patch.txt').read_text(encoding='utf-8-sig').splitlines()[0]
    claims=[f'{tag} | sha | example | {v}' for tag,v in zip(refs,fields)]
    def check(r,c):
        lines=['Action: run',r]+c
        if public:
            md='\n'.join(lines).encode()
            ack=('commit_gate v6 on synthetic\ndraft sha256 after fill: '+h(md)+'\nRESULT: PASS').encode()
            assert p.order(md,ack,1798598371,locked)==1798619400
        else:
            assert p.cited_fields('\n'.join(lines).splitlines(),head[0],p.PRIVATE_REFS)==head+fields
    check(row,claims)
    cases=[(bad,claims) for bad in (row+'\n'+row,row+'\n '+row,stem,stem+suffix,stem+'  '+suffix,
             stem+'\u200b '+suffix,row+' ',row+' extra',row+tags[0],stem+' '+''.join(tags[::-1]),
             stem+' '+' '.join(tags),row.replace(tags[0],'[C999]'))]
    for i,(v,tag) in enumerate(zip(fields,tags)):
        other=h(('wrong'+v).encode())
        alt=claims.copy()
        alt[i]=alt[i].replace(v,other)
        badkind=claims.copy()
        badkind[i]=badkind[i].replace('sha','text')
        cases.extend([(row.replace(tag,''),claims),(row.replace(v,other),claims),(row,alt),
                      (row,claims+[claims[i]]),(row,claims[:i]+claims[i+1:]),(row,badkind)])
        if public:cases.append((row.replace(v,other),alt))
    for idx,(r,c) in enumerate(cases):
        try:check(r,c)
        except ValueError as e:
            assert str(e)=='hold'
        else:raise AssertionError((head[0],idx))
    print(head[0],'accepted 1, rejected',len(cases))
pins()
print('Citation delta only. No issuance. PASS')
