"""Stop-report paperwork only. Does not open the live session or any historical file."""
from pathlib import Path
import re,hashlib
d=Path(__file__).resolve().parent
words=re.compile(r'(?i)(?<![\w.])(?:ssh|scp|sftp|rsync|rm|rmdir|del|unlink|mv|kill|pkill|killall|tmux|sudo|chmod|chown|remove-item|move-item|copy-item|stop-process|start-process|start-job|invoke-command|invoke-expression|set-content|out-file|tee-object)\b|(?:^|\s)>>?\s|\.unlink\(|\.rename\(|rmtree\(|subprocess\.|os\.system\(')
with (d/'records/visible_scan.txt').open('x',encoding='utf-8',newline='\n') as o:
    print('Scope: current order visible commands only (manual inventory plus source actually invoked). Original session not reopened. No scan of other tool records.',file=o)
    for n in ('records/visible_commands.tsv','origin.py','editor_diag.py','admin_source_e.py'):
        b=(d/n).read_bytes()
        findings=[(i,m.group().strip()) for i,s in enumerate(b.decode('utf-8').splitlines(),1) for m in words.finditer(s)]
        print(n,hashlib.sha256(b).hexdigest(),'expected no operational destructive/remote requests; lexical matches',findings,file=o)
    print('No command expansion. Raw editor input kept separately. Later stop documentation and gate commands excluded.',file=o)
