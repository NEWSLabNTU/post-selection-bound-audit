"""Own command log and named new software only. No session file."""
import hashlib,re,ast
from pathlib import Path
d=Path(__file__).resolve().parent
files=['records/commands_%d.tsv'%i for i in range(4)]+['shapes.py','provenance.py','preview_e.py','common.py','common_v2.py','entry.py','admin.py','summary.py','pc_receipt.py','build.py','fake.py','test_admin.py','test_summary.py','isolation.py','custody5.py','admin_once.sh','summary_once.sh','../independent/doc_delta.py']
risk=re.compile(r'(?i)(?<![\w.-])(?:remove-item|move-item|clear-content|set-content|start-process|stop-process|kill|ssh|scp|rsync|sudo|reboot|shutdown|rm|mv|rmdir|unlink|rmtree|rename|replace-file|send-message)(?=\s|\(|$)')
with (d/'records/scan.txt').open('x',encoding='utf8',newline='\n') as o:
    n=0
    for k in files:
        b=(d/k).read_bytes()
        print(k,hashlib.sha256(b).hexdigest(),file=o)
        text=b.decode('utf8')
        for i,line in enumerate(text.splitlines(),1):
            if re.match('^[nr][0-9]+\\t',line):
                n+=1
                if line.split('\t')[1]!='0':print('nonzero original',line.split('\t')[:3],file=o)
            for match in risk.finditer(line):print('match',k,i,match.group(),file=o)
        if k.endswith('.py'):
            t=ast.parse(text)
            for x in ast.walk(t):
                if isinstance(x,ast.Call) and isinstance(x.func,(ast.Name,ast.Attribute)):
                    name=x.func.id if isinstance(x.func,ast.Name) else x.func.attr
                    if name in ('exec','eval','run','Popen','write_bytes','write_text','rename','unlink','rmtree','replace','system','remove','kill'):
                        print('review',k,x.lineno,name,file=o)
    print('source command count expected 79 observed',n,file=o)
    print('No session file. First-party log only. Tool contents, raw old session, dependencies and later authoring not scanned.',file=o)
