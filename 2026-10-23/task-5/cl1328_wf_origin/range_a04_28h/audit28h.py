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
    spec=json.loads(verified('工具 §5',R/'commands.json','5eef2d6998f8c96791713f38d9143e95a25e25162b670251c00f862f41ed4183'))
    outer=verified('工具 §5',R/'outer.txt','2b8909b32503f49f2f37e4ae5348f683beb7d2a5da1343d2e44b9252d0299c9f')
    print(spec['scope'],spec['roles'],spec['local'],sep='\n',file=out)
    docs={}
    for i,(role,name,pin) in enumerate(spec['refs'],1):
        docs[i]=verified(role,T/name,pin)
    for end in spec['receipt_ends']:
        receipt=docs[end].splitlines()
        check("receipt "+str(end),"draft sha256 after fill: "+spec['refs'][end-2][2],receipt[1])
        check("receipt tail "+str(end),"RESULT: PASS",receipt[-1])
    rows=[s.split(" | ") for s in docs[1].splitlines() if re.match(r'^C\d+ \| ',s)]
    for k,kind,p,h in rows:
        expected=k+' '+kind+' '+str(T/p[3:])+' expected '+h+' | observed '+h+' | MATCH'
        check(k+" receipt text only",1,docs[2].splitlines().count(expected))
    raw=docs[len(docs)]
    check("first execution","Codex "+spec['label']+" shell exit 0",outer.splitlines()[0])
    check("shell return","real exit 0",next(x for x in outer.splitlines() if x.startswith('real exit ')))
    check("raw output included",True,raw.strip() in outer)
    check("acceptance",'RESULT: PASS',raw.splitlines()[-1])
    calls=spec['calls']
    check("ordered ids",list(range(1,7+1)),[v['n'] for v in calls])
    destructive=re.compile(r'(?i)(?:^|[\s;&|{])((?:remove|clear|set|move|rename|stop|copy|start|invoke|out|add)-(?:item|process|content|file|acl|expression|webrequest)|rmdir|rm|mv|del|rd|erase|unlink|sudo|ssh|scp|rsync|icacls|chmod|taskkill|git|curl|pwsh|bash|cmd|kill|tee|truncate|robocopy)(?=[\s;(]|$)|\.(?:delete|move)\(|(?:^|\s)>>?\s')
    danger_py=re.compile(r'\b(?:os\.(?:system|remove|unlink|rename|replace|kill|chmod)|shutil\.(?:rmtree|move|copy)|subprocess\.|socket\.|requests\.|\.unlink\(|\.rmdir\()')
    for row in calls:
        n=row["n"]
        label=str(n)+" "+row["note"]
        cmd=spec["common"][:row['prefix']]+row["cmd"]
        check(label+" rc",0,row['rc'])
        check(label+" shell commands",[],destructive.findall(cmd))
        check(label+" exclusive file",'body' in row,"'CreateNew'" in cmd)
        if 'body' in row:
            txt=(D/row['body']).read_text(encoding='utf8')
            check(label+" creation placeholder",1,cmd.count('@@BODY@@'))
            if row['body'].endswith('.py'):
                check(label+" Python destructive or network verbs",[],danger_py.findall(txt))
    print("Scan covers the listed shell commands and newly saved Python bodies separately. "
          "PowerShell text bodies are inert. exec is limited to the pinned ordinary code. "
          "Does not scan dependencies, interpreter internals, later record/gate tooling or other assignments.",
          file=out)
    print("RESULT: PASS",file=out)


if __name__=="__main__":
    with (R/"audit28h.txt").open("x",encoding="utf8",newline="\n") as out:
        audit()
