"""Own visible tool inputs after the latest user task only. Local lexical audit."""
from c15 import *
import re
path=Path.home()/'.codex/sessions/2026/12/15/rollout-2026-12-15T21-04-44-01a279ce-2ada-7b43-a86a-dfd5b1985e6f.jsonl'
print('Input',path.name,'expect owner task',F.name)
started=False
n=0
for line in path.open('rb'):
 if b'"response_item"' not in line:continue
 o=json.loads(line);a=o.get('payload',{})
 if a.get('role')=='user' and F.name.encode() in line and b'Task:' in line:
    if not started:print('start observed',o.get('ordinal'),o.get('timestamp'));started=True
 if not started or a.get('type') not in ('custom_tool_call','function_call'):continue
 x=a.get('input',a.get('arguments',''))
 if not isinstance(x,str):continue
 n+=1
 hits=re.findall(r'(?i)(?<![\w./-])(remove-item|move-item|del|mv|rm|rmdir|kill|stop-process|sudo|ssh|scp|set-content|start-process|git reset)\b',x)
 tag='tool' if re.search('apply_patch|add|write_|send|msg|store|audit|drive|cmd|py',x,re.I) else 'background'
 print(o.get('ordinal',n),o.get('timestamp'),a.get('name'),hashlib.sha256(x.encode()).hexdigest(),tag,hits)
print('observed visible calls',n,'through snapshot only. Source excerpts can trigger hits. No argument bytes exported. Dynamic paths and external original operators are not reconstructed from inputs. Premises listed separately by claim. Post-snapshot documentation, receipt and delivery omitted.')
