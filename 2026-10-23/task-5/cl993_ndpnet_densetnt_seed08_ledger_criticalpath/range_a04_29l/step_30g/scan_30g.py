"""Static command ledger for the 30G software review only."""
from pathlib import Path
import hashlib,re,sys
D=Path(__file__).resolve().parent
sha=lambda b:hashlib.sha256(b).hexdigest()
def check(label,a,b):
    print(label,'observed',a,'expected',b)
    if a!=b:raise ValueError(label)
check('pinned reader',sha(Path(__file__).read_bytes()),sys.argv[1])
watch=re.compile(r'(?i)(?:\b(?:sudo|scp|ssh|rsync|curl|wget|rm|rd|del|mv|kill|taskkill|chmod|chown|rmdir|Remove-Item|Move-Item|Rename-Item|Set-Content|Set-Acl|Invoke-WebRequest|Invoke-Expression|Start-Process|Stop-Process|Clear-Item|Clear-Content|os\.system|Popen|exec|execfile|unlink|rmtree|rename|replace|subprocess\.run|New-Item|CreateNew|Write-RecordQ8)\b|&\s*\$ex|[012]?>>?)')
for leaf in ["ops_30g.txt","BASIS_30G.tsv","FORMAL_B_30G.tsv","REQUEST_30G.json","check_30g.py","SCOPE_30G.txt","DRAFT_CHANGE_30G.txt","verify_30g.py","VERIFY_30G.txt","records/verify_30g.pre","records/verify_30g.post"]:
    b=(D/leaf).read_bytes()
    print('PIN',leaf,sha(b))
    rows=b.decode('utf-8').splitlines()
    if leaf=='ops_30g.txt':
        check('ops',[int(s.split(' ')[0]) for s in rows[3:]],[177,178,179,180,181,182,183,184,185,186,187,188,189,190,191,192])
        subject=rows
    elif leaf.endswith('.py'):
        subject=rows
    else:continue
    for n,line in enumerate(subject,1):
        print('scan',leaf,n,' '.join(watch.findall(line)) or '-')
print('Coverage: local DenseTNT 30G calls only. The separate business handle and the W10 record are outside this ledger. The subsequent ledger and administrative gate use no work-item input.')
