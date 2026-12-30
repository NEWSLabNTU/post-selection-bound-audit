"""Scan own current PC source and in-turn command registry, no log directory access."""
from pathlib import Path
import ast,re,hashlib
d=Path(__file__).resolve().parent
items=['records/commands.tsv','scope.py','parent.ps1','handles39.py','child39.py']
key=re.compile(r'(?i)(?<![\w.-])(?:remove-item|move-item|clear-content|set-content|set-acl|icacls|start-process|stop-process|kill|ssh|scp|rsync|sudo|reboot|shutdown|rm|mv|rmdir|unlink|rmtree|rename|replace-file|send-message|SetSecurityInfo|SetFileSecurityW|DeleteFileW|NtSetSecurityObject|Get-Acl|Get-ChildItem|CreateNew)(?=\s|\(|$|\x27|\x22|,|;)')
with (d/'records/scan.txt').open('x',encoding='utf8',newline='\n') as f:
    def check(k,w,g):
        print(k,'expected',w,'observed',g,file=f,flush=True)
        if type(w)!=type(g) or w!=g:raise SystemExit(2)
    serial=[];bad=[]
    for name in items:
        b=(d/name).read_bytes()
        print('source',name,hashlib.sha256(b).hexdigest(),file=f)
        s=b.decode('utf8')
        for i,line in enumerate(s.splitlines(),1):
            if name==items[0] and re.match('^p[0-9]+\t',line):
                idx,rc,kind,cmd=line.split('\t',3)
                serial.append(int(idx[1:]))
                if rc!='0':bad.append(idx)
            for m in key.finditer(line):print('keyword',name,i,m.group(),file=f)
        if name.endswith('.py'):
            for x in ast.walk(ast.parse(s)):
                if not isinstance(x,ast.Call):continue
                k=getattr(x.func,'attr',getattr(x.func,'id',''))
                if k in ('open','exec','eval','Popen','run','write','remove','close','unlink','open_root','create','duplicate','write_text','write_bytes','system','rename','chmod','mkdir','replace','kill','rmtree','iterdir','walk','set_security','get_sd'):
                    print('inspect',name,x.lineno,k,file=f)
    check('scope',5,len(items))
    check('command count and identities',list(range(148,161)),serial)
    check('nonzero prior PC commands',[],bad)
    print('Synthetic objects are not reopened. No original session, later authorship, imported libraries, OS internals or gate internals included.',file=f)
