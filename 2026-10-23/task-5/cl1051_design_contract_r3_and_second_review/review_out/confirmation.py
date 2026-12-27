# Additional raw excerpt only. resume.py looked for user_message events, absent in this log.
# No rerun or replacement of the scientific checks. Show message type and literal user text.
from pathlib import Path
import json
src=Path.home()/'.codex/sessions/2026/12/12/rollout-2026-12-12T22-17-50-01a26a9e-04c4-7343-b2c4-dd5d75cf25e4.jsonl'
print(src.name,'expected supplement then confirmation, observed user lines')
for i,b in enumerate(src.read_bytes().splitlines(),1):
    if i not in (531,617):continue
    z=json.loads(b)['payload']
    if z.get('role')=='user':print(i,z['type'],z['role'],z['content'][0]['text'])
