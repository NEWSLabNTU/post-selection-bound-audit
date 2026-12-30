"""Static command ledger for the W10 pointer review only."""
from pathlib import Path
import hashlib,re,sys
D=Path(__file__).resolve().parent
sha=lambda b:hashlib.sha256(b).hexdigest()
def check(label,a,b):
    print(label,'observed',a,'expected',b)
    if a!=b:raise ValueError(label)
check('pinned reader',sha(Path(__file__).read_bytes()),sys.argv[1])
watch=re.compile(r'(?i)(?:\b(?:sudo|scp|ssh|rsync|curl|wget|rm|rd|del|mv|kill|taskkill|chmod|chown|rmdir|Remove-Item|Move-Item|Rename-Item|Set-Content|Set-Acl|Invoke-WebRequest|Invoke-Expression|Start-Process|Stop-Process|Clear-Item|Clear-Content|os\.system|Popen|exec|execfile|unlink|rmtree|rename|replace|subprocess\.run|New-Item|CreateNew|Write-RecordQ8)\b|&\s*\$ex|[012]?>>?)')
for leaf in ['ops_q7.txt','basis_q7.tsv','locate_q7.py','SCOPE_Q7.txt','records/locate_q7.pre','records/locate_q7.post']:
    b=(D/leaf).read_bytes()
    print('PIN',leaf,sha(b))
    rows=b.decode('utf-8').splitlines()
    if leaf=='ops_q7.txt':
        check('ops',[int(s.split(' ')[0]) for s in rows[3:]],[152,157,158,159,160,161,162,163,164,165,166,167,168,169])
        subject=rows
    elif leaf=='locate_q7.py':
        subject=rows
    else:continue
    for n,line in enumerate(subject,1):
        print('scan',leaf,n,' '.join(watch.findall(line)) or '-')
print('Coverage: local W10 calls only. The separate business handle and the C99 document correction are outside this ledger. The subsequent ledger and administrative gate use no work-item input.')
