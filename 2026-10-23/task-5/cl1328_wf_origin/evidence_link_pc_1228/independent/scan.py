"""Read only this delivery's in-memory command exports. No external session record."""
import json, re
from pathlib import Path
base=Path(__file__).resolve().parent/'records'
pat=re.compile(r'(?i)(?<![.\w])(?:ssh|scp|sftp|rsync|rm|rmdir|del|unlink|mv|kill|pkill|killall|tmux|sudo|chmod|chown|remove-item|move-item|copy-item|stop-process|start-process|start-job|invoke-command|invoke-expression|set-content|out-file|tee-object)\b|(?:^|\s)>>?\s|\.unlink\(|\.rename\(|rmtree\(|subprocess\.|os\.system\(')
with (base/'scan.txt').open('x',encoding='utf8',newline='\n') as log:
    print('Source: actual captured shell requests incl editable script bodies. Excludes documentation and closing checks. No other log read.',file=log)
    for i in (1,2,3):
        d=json.loads((base/('commands%d.json'%i)).read_text(encoding='utf8'))
        for row in d['entries']:
            s=d['prefix']+row['command']
            print(row['id'],row['role'],'exit expected 0 observed',row['rc'],'lexical matches',
                  [m.group() for m in pat.finditer(s)],file=log)
