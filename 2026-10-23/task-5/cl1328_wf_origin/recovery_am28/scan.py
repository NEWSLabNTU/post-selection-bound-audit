"""Codex own command set only. No session, receipt directory or index access."""
from pathlib import Path
import ast,re,hashlib
d=Path(__file__).resolve().parent
k=re.compile(r'(?i)(?<![\w.-])(?:remove-item|move-item|clear-content|set-content|set-acl|icacls|start-process|stop-process|kill|ssh|scp|rsync|sudo|reboot|shutdown|rm|mv|rmdir|unlink|rmtree|rename|replace-file|send-message|nvidia-smi|CreateNew|Get-ChildItem)(?=\s|\(|$|\x27|\x22|,|;)')
with (d/'records/scan.txt').open('x',encoding='utf8',newline='\n') as f:
    def check(key,x,y):
        print(key,'expected',x,'observed',y,file=f,flush=True)
        if x!=y:raise SystemExit(2)
    seq=[];bad=[]
    for name in ['records/commands.tsv','help40.py','admin_review.py']:
        b=(d/name).read_bytes()
        print(name,hashlib.sha256(b).hexdigest(),file=f)
        s=b.decode('utf8')
        for i,line in enumerate(s.splitlines(),1):
            if re.match(r'^x[0-9]+\t',line):
                idx,rc,kind,cmd=line.split('\t',3)
                seq.append(int(idx[1:]))
                if rc!='0':bad.append(idx)
            for hit in k.finditer(line):print('keyword',name,i,hit.group(),file=f)
        if name.endswith('.py'):
            for node in ast.walk(ast.parse(s)):
                if not isinstance(node,ast.Call):continue
                fn=getattr(node.func,'attr',getattr(node.func,'id',''))
                if fn in ('run','Popen','exec','eval','open','write_bytes','write_text','replace','system','remove','unlink','rmdir','iterdir','kill','rename','chmod','mkdir'):
                    print('inspect',name,node.lineno,fn,file=f)
    check('covered command numbers',list(range(14)),seq)
    check('nonzero',[],bad)
    print('Exclusions: no original session scan, no earlier attempts, no gate internals or subsequent authoring. Actual wrapper scope documented in command registry.',file=f)
