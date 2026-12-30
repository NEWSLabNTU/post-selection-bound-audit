"""Only this turn's own saved command strings and fixed source files."""
import hashlib,ast,re
from pathlib import Path
d=Path(__file__).resolve().parent
names=['records/commands.tsv','../directory37.ps1','../readiness37.py','step0.py','flow38.py','boundary.py','delta.py','WRAPPER38.diff.txt']
risk=re.compile(r'(?i)(?<![\w.-])(?:remove-item|move-item|clear-content|set-content|set-acl|icacls|start-process|stop-process|kill|ssh|scp|rsync|sudo|reboot|shutdown|rm|mv|rmdir|unlink|rmtree|rename|replace-file|send-message)(?=\s|\(|$|\x27|\x22)')
with (d/'records/scan.txt').open('x',encoding='utf8',newline='\n') as f:
    def check(k,w,g):
        print(k,'expected',w,'observed',g,file=f,flush=True)
        if type(w)!=type(g) or w!=g:raise SystemExit(2)
    seq=[];bad=[]
    for name in names:
        b=(d/name).read_bytes()
        print('source',name,hashlib.sha256(b).hexdigest(),file=f)
        raw=b.decode('utf8')
        for i,line in enumerate(raw.splitlines(),1):
            if name==names[0] and re.match('^x[0-9]+\t',line):
                key,rc,kind,command=line.split('\t',3)
                seq.append(int(key[1:]))
                if rc!='0':bad.append(key)
            for m in risk.finditer(line):print('keyword',name,i,m.group(),file=f)
        if name.endswith('.py'):
            for x in ast.walk(ast.parse(raw)):
                if not isinstance(x,ast.Call):continue
                k=getattr(x.func,'attr',getattr(x.func,'id',''))
                if k in ('open','exec','eval','Popen','run','remove','unlink','write','write_text','write_bytes','system','rename','chmod','mkdir','replace','kill','outer','reserve_new','append_admin_once','consume_once'):
                    print('inspect',name,x.lineno,k,file=f)
    check('source coverage',8,len(names))
    check('command ids',list(range(117,141)),seq)
    check('nonzero in this range',[],bad)
    print('No original session or older logs scanned. Does not cover later authoring, scan itself, gate, imported libraries or any OS event logs.',file=f)
