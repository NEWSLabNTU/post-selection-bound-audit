"""Codex administrative check. Sources and records only. No history search."""
from pathlib import Path
import hashlib
import json
import re

D=Path(__file__).resolve().parent
T=D.parents[1]
R=D/"records"


def check(label, expected, actual):
    good=expected==actual
    print(label,"expected",repr(expected),"observed",repr(actual),
          "MATCH" if good else "HOLD",file=out,flush=True)
    if not good:
        raise SystemExit(2)


def verified(label,p,pin):
    data=p.read_bytes()
    check(label+" "+p.name,pin,hashlib.sha256(data).hexdigest())
    return data.decode('utf-8-sig')


def audit():
    spec=json.loads(verified('工具 §5',R/'commands.json','46421f0bfa48ee730ba65867c9be0a8793da1273195702ec2d09b7fc1044a09b'))
    outer=verified('工具 §5',R/'outer.txt','9fb75d8e28238216aef693367db249114070e891d6d0be01e256c03b55f95486')
    print(spec['scope'],spec['roles'],spec['local'],sep='\n',file=out)
    spec.update(json.loads(verified('工具 §5',R/'refs.json','cec96242b8342fe277e466d9729e1209bdcd49cdee6f5dffbbb8735ed943fe7f')))
    docs={}
    for i,(role,name,pin) in enumerate(spec['refs'],1):
        docs[i]=verified(role,T/name,pin)
    for end in spec['receipt_ends']:
        receipt=docs[end].splitlines()
        check("receipt "+str(end),"draft sha256 after fill: "+spec['refs'][(29 if end==36 else end-2)][2],receipt[1])
        check("receipt tail "+str(end),"RESULT: PASS",receipt[-1])
    rows=[s.split(" | ") for s in docs[1].splitlines() if re.match(r'^C\d+ \| ',s)]
    for k,kind,p,h in rows:
        expected=k+' '+kind+' '+str(T/p[3:])+' expected '+h+' | observed '+h+' | MATCH'
        check(k+" receipt text only",1,docs[2].splitlines().count(expected))
    raw=docs[len(docs)]
    check("first execution","Codex "+spec['label']+" shell exit 1",outer.splitlines()[0])
    check("shell return","real exit 1",next(x for x in outer.splitlines() if x.startswith('real exit ')))
    check("raw output included",True,raw.strip() in outer)
    check("acceptance disposition, no rerun",True,raw.splitlines()[-1].endswith(" HOLD"))
    calls=spec['calls']
    check("ordered ids",list(range(1,29+1)),[v['n'] for v in calls])
    destructive=re.compile(r'(?i)(?:^|[\s;&|{])((?:remove|clear|set|move|rename|stop|copy|start|invoke|out|add)-(?:item|process|content|file|acl|expression|webrequest)|rmdir|rm|mv|del|rd|erase|unlink|sudo|ssh|scp|rsync|icacls|chmod|taskkill|git|curl|pwsh|bash|cmd|kill|tee|truncate|robocopy)(?=[\s;(]|$)|\.(?:delete|move)\(|(?:^|\s)>>?\s')
    danger_py=re.compile(r'\b(?:os\.(?:system|remove|unlink|rename|replace|kill|chmod)|shutil\.(?:rmtree|move|copy)|subprocess\.|socket\.|requests\.|\.unlink\(|\.rmdir\()')
    for row in calls:
        n=row["n"]
        label=str(n)+" "+row["note"]
        cmd=spec["common"][:row['prefix']]+row["cmd"]
        check(label+" recorded rc",1 if n in (8,29) else 0,row['rc'])
        check(label+" shell commands",["Out-File"] if n==15 else [],destructive.findall(cmd))
        if n==15: check(label+" exclusive listing",True,"-NoClobber" in cmd)
        check(label+" exclusive file",'body' in row,"'CreateNew'" in cmd)
        if 'body' in row:
            txt=(D/row['body']).read_text(encoding='utf8')
            check(label+" creation placeholder",1,cmd.count('@@BODY@@'))
            if row['body'].endswith('.ps1'): check(label+' ps1 calls',[],destructive.findall(txt))
            if row['body'].endswith('.py'):
                check(label+" Python destructive or network verbs",[],danger_py.findall(txt))
    print("Scan covers the listed shell commands and newly saved Python bodies separately. "
          "Text bodies scanned separately. Only our two listing helpers are ps1. exec is limited to the pinned ordinary code. "
          "Does not scan dependencies, interpreter internals, later record/gate tooling or other assignments.",
          file=out)
    print("AUDIT COMPLETE. NUMERIC ACCEPTANCE REMAINS HOLD.",file=out)


if __name__=="__main__":
    with (R/"audit28i.txt").open("x",encoding="utf8",newline="\n") as out:
        audit()
