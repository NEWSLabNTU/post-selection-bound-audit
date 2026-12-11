"""Scan tool requests in the active Codex rollout, omitting embedded file and package payloads."""
import json
import sys
from pathlib import Path
p=Path(sys.argv[1])
active=False
for n,line in enumerate(p.open(encoding='utf8'),1):
    row=json.loads(line)
    data=row.get('payload',{})
    if data.get('role')=='user' and 'PROMPT_CL739_r2_SUPPLEMENT_12_FINAL2.md' in str(data):
        active=True
    if not active or data.get('type') not in ('function_call','custom_tool_call'):
        continue
    cmd=str(data.get('arguments',data.get('input','')))
    print(n,data.get('name'),cmd[:400].replace('\n',' '), 'flags', [w for w in ('Remove-Item','os.kill','os.replace','require_escalated','ssh_log.py') if w in cmd])
