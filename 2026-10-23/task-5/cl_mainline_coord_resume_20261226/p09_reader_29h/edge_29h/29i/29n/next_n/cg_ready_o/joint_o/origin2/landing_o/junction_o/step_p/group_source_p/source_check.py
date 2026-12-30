"""Administrative source-only check. Never import the target code or follow declared paths."""
import ast,hashlib,re
from pathlib import Path
here=Path(__file__).resolve().parent
root=here.parents[12]
out=here/'records'
ledger=(out/'ledger_source.txt').read_text(encoding='utf8').splitlines()
sha=lambda b:hashlib.sha256(b).hexdigest()
with (out/'source_check.txt').open('x',encoding='utf8') as f:
    def emit(*a): print(*a,file=f,flush=True)
    data={}
    pins={}
    for line in ledger[:34]:
        k,role,h,p=line.split(' ',3)
        k=int(k)
        body=(root/p).read_bytes()
        emit(k,role,sha(body),p)
        assert h==sha(body)
        pins[k]=h
        data[k]=body.decode('utf-8-sig')
    for i in (1,7,10,15,18,25):
        receipt=data[i+1].splitlines()
        emit('document and receipt',i,pins[i] in receipt[1],receipt[-1])
        assert pins[i] in receipt[1] and receipt[-1]=='RESULT: PASS'
    for i,n,tag in [(7,9,'C11'),(10,12,'C26'),(15,17,'C6411'),(15,21,'C6644'),(15,22,'C6654'),
                    (15,23,'C6426'),(15,24,'C6444'),(18,20,'C7117'),(25,13,'C04'),(25,14,'C02')]:
        match=[line for line in data[i].splitlines() if line.startswith(tag+' | sha | ') and pins[n] in line]
        emit('source pin',i,tag,n,len(match))
        assert len(match)==1
    decl=[node.value for node in ast.parse(data[17]).body if isinstance(node,ast.Assign)
          and getattr(node.targets[0],'id',None)=='EXPECTED']
    emit('EXPECTED declarations',len(decl))
    if len(decl)==1:
        expected=ast.literal_eval(decl[0])
        targets=[k for k in expected if str(k)=='20261006']
        emit('06 declarations',len(targets))
        if len(targets)==1:
            lab=expected[targets[0]]['labels']
            path=lab.get('groups_path')
            pin=lab.get('groups_sha256')
            emit('06 path matches historical S08 line 26',isinstance(path,str) and bool(path) and ('#'+path+'#') in data[7].splitlines()[25].replace(chr(96),'#'))
            emit('06 pin matches historical C47 line 113',isinstance(pin,str) and bool(re.fullmatch('[0-9a-f]{64}',pin)) and pin in data[10].splitlines()[112])
    for n,ranges in [(9,[(73,84),(97,114),(125,125),(203,203)]),(34,[(29,31)]),(12,[(93,100)]),
                     (13,[(84,86),(91,91)]),(14,[(54,58)]),(21,[(108,115),(162,165),(204,204)]),
                     (22,[(135,137),(164,178)]),(23,[(41,48)]),(24,[(54,55)])]:
        rows=data[n].splitlines()
        for start,end in ranges:
            for k in range(start,end+1):
                emit(n,k,rows[k-1])
    commands=[l for l in ledger if l.startswith('>')]
    pattern=r'(?i)\b(?:rm|rmdir|del|erase|remove-item|move-item|mv|unlink|ssh|scp|curl|invoke-webrequest|stop-process|kill|chmod|start-process)\b'
    emit('normalized commands',len(commands),'flagged',[s for s in commands if re.search(pattern,s)])
    emit('audit code direct call names',sorted({ast.unparse(n.func) for n in ast.walk(ast.parse(Path(__file__).read_text('utf8'))) if isinstance(n,ast.Call)}))
    emit('STATIC ADMINISTRATIVE REVIEW ONLY')
