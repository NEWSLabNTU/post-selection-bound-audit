"""T5 local administrative evidence only. No imports from the reviewed software."""
from pathlib import Path
import hashlib,re
here=Path(__file__).resolve().parent
rec=here/'records'
rec.mkdir(exist_ok=True)
root=here.parents[1]
d=root/'cl_mainline_coord_resume_20261226/takeover/DISPATCH_NUPLAN_RETURN_20261226.md'
c=root/'cl_mainline_coord_resume_20261226/takeover/CLAIMS_DISPATCH_NUPLAN_RETURN_20261226.txt'
def check(k,got,want):
    print(k,'observed',got,'expected',want,flush=True)
    if got!=want: raise ValueError(k)
def digest(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def main():
    check('receipt',digest(c),'cc4eef50ff09c5ea19ab612325580eeef4bc047988aee7518cd32df4517a48ca')
    check('dispatch',digest(d),'52355b782980b20b9d2a27c150b5396b95d9095969d54483c7db7cd7f1ef44d8')
    for p,r in [(d,c)]:
        t=r.read_text('utf-8-sig').splitlines()
        check(r.name,t[1],'draft sha256 after fill: '+digest(p))
        check(r.name,t[-1],'RESULT: PASS')
    pins={}
    for row in d.read_text('utf-8-sig').splitlines():
        if ' | sha | ' not in row: continue
        key,_,name,h=row.split(' | ')
        p=root/name[3:]
        check(key+' '+name,digest(p),h)
        pins[key]=p
    for a,b in [('C01','C02'),('C04','C05')]:
        t=pins[b].read_text('utf-8-sig').splitlines()
        check(b,t[1],'draft sha256 after fill: '+digest(pins[a]))
        check(b,t[-1],'RESULT: PASS')
    for line in pins['C27'].read_text('utf-8-sig').splitlines():
        name,h=line.split()
        check(name,digest(Path.home()/'.codex/skills'/name/'SKILL.md'),h)
    print('Named receipts and top-level document inventory only, no absence inferred outside this scope.')
    for p,pattern in [(pins['C12'].parent,r'^score_gates_.*08.*\.txt$'),(here.parent,r'wayformer|wf|盘点|inventory'),(here.parent/'exec',r'wayformer|wf|盘点|inventory'),(here.parent/'exec'/'score_gates',r'wayformer|wf|盘点|inventory')]:
        print(p,pattern)
        for a in sorted(p.iterdir()):
            if re.search(r'truth|真值|sealed|封存|confirmation|judgement|heldout|留出',a.name,re.I):continue
            if re.search(pattern,a.name,re.I): print(a.name)
if __name__=='__main__':
    from contextlib import redirect_stdout
    with (rec/'first.txt').open('x',encoding='utf-8') as out,redirect_stdout(out):
        main()
