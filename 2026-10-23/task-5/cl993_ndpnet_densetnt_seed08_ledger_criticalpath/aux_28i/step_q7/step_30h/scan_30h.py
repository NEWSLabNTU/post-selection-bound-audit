"""Static command ledger for the 30H software review only."""
from pathlib import Path
import hashlib,re,sys
D=Path(__file__).resolve().parent
sha=lambda b:hashlib.sha256(b).hexdigest()
def check(label,a,b):
    print(label,'observed',a,'expected',b)
    if a!=b:raise ValueError(label)
check('pinned reader',sha(Path(__file__).read_bytes()),sys.argv[1])
watch=re.compile(r'(?i)(?:\b(?:sudo|scp|ssh|rsync|curl|wget|rm|rd|del|mv|kill|taskkill|chmod|chown|rmdir|Remove-Item|Move-Item|Rename-Item|Set-Content|Set-Acl|Invoke-WebRequest|Invoke-Expression|Start-Process|Stop-Process|Clear-Item|Clear-Content|os\.system|Popen|exec|execfile|unlink|rmtree|rename|replace|subprocess\.run|New-Item|mkdir|start|open|spawn|join|fsync|_put|attach|exec_module|import_module|CreateNew|Write-RecordQ8)\b|&\s*\$ex|[012]?>>?)')
for leaf in ["ops_30h.txt","SCOPE_30H.txt","route_30h.py","t3_once_30h.py","DRAFT_30H.txt","issue_t3_30h.py","BASIS_30H.tsv","check_new_30h.py","ACCEPT_30H.txt","records/check_new_30h.pre","records/check_new_30h.post"]:
    b=(D/leaf).read_bytes()
    print('PIN',leaf,sha(b))
    rows=b.decode('utf-8').splitlines()
    if leaf=='ops_30h.txt':
        check('ops',[int(s.split(' ')[0]) for s in rows[3:]],[201,202,203,204,205,206,207,208,209,210,211,212,213,214])
        subject=rows
    elif leaf.endswith('.py'):
        subject=rows
    else:continue
    for n,line in enumerate(subject,1):
        print('scan',leaf,n,' '.join(watch.findall(line)) or '-')
print('Coverage: local DenseTNT 30H calls only. The separate business handle and earlier handoffs are outside this ledger. The subsequent ledger and administrative gate use no work-item input.')
