from pathlib import Path
import hashlib,re,ast
d=Path(__file__).resolve().parent
with (d/'records/audit_r2.txt').open('x',encoding='utf-8',newline='\n') as o:
    def check(k,w,g):
        print(k,'expected',w,'observed',g,file=o,flush=True)
        if w!=g:raise SystemExit(2)
    def source(p,h):
        b=(d/p).read_bytes()
        check(p+' SHA',h,hashlib.sha256(b).hexdigest())
        return b.decode('utf8')
    rows=source('records/commands.tsv','ea5def0d4687cd890abd5443d2a265882396389c2a955b4fe78399d35a1f56f7').splitlines()
    print(rows[0],file=o)
    records=[x.split('\t',3) for x in rows[2:]]
    check('local sequence',list(range(34,53)),[int(i[1:]) for i,_,_,_ in records])
    check('only nonzero retained',[('x40','1')],[(i,n) for i,n,_,_ in records if n!='0'])
    pat=re.compile(r'(?i)(?:\b(?:rm|rmdir|mv|del|ri|remove-item|clear-content|move-item|move|ren|rename-item|set-content|add-content|out-file|set-acl|icacls|ssh|scp|curl|start-process|stop-process|kill|unlink|rename|replace|rmtree|delete|subprocess|exec|eval)\b|>\s*\w|CreateNew|WriteAllLines|New-Item|-Recurse|Get-ChildItem)')
    def emit(i,s):
        out=sorted(set(x.group() for x in pat.finditer(s)))
        print(i,'hits',out,file=o)
    emit('prefix',rows[1])
    for i,rc,what,s in records:
        print(i,what,'exit',rc,file=o)
        emit(i,s)
    ps=source('draft_scope.ps1','1665dfabbf7378e0de5a8a2fd6a2e9edd1d321a458b3f137e5833437f34f8649')
    emit('PS',ps)
    for p,h in [('terms.py','790e9a8f81ad9aa305d950464042dbab49c39196e09294c85347b272dfc42041'),('terms_final.py','0b5ea28a39805ba0d1601e98950b3f7588382894c09bafae9f715592ace23da1')]:
        body=source(p,h)
        calls=sorted('ast.walk' if isinstance(x.func,ast.Attribute) and isinstance(x.func.value,ast.Name) and x.func.value.id=='ast' and x.func.attr=='walk' else x.func.attr if isinstance(x.func,ast.Attribute) else x.func.id for x in ast.walk(ast.parse(body)) if isinstance(x,ast.Call) and isinstance(x.func,(ast.Name,ast.Attribute)))
        print('static call names',sorted(set(calls)),file=o)
        check('no destructive or host call',[],sorted(set(calls)&set('unlink remove replace rmdir rmtree rename chmod chown exec eval run Popen system socket urlopen walk iterdir glob rglob'.split())))
        check('one exclusive records output',1,body.count(".open('x',"))
    print('Limited to named commands and first-party check source. Not a filesystem, session or server scan.',file=o)
