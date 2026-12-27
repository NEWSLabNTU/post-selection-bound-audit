"""Own visible calls after split audit through this invocation. No private text."""
import hashlib,json,re
from pathlib import Path
file=Path.home()/'.codex/sessions/2026/12/13/rollout-2026-12-13T22-01-02-01a26fb4-fe0d-71a1-9379-297cee1e1da9.jsonl'
print('Ordinals >5774. Excludes final transcript hash and response. Source literals are lexical hits.')
with file.open('rb') as fp:
    for line in fp:
        if b'"ordinal":' not in line:continue
        row=json.loads(line)
        i=row.get('ordinal',0)
        if i<=5774 or row.get('type')!='response_item':continue
        item=row['payload']
        if item.get('type')!='custom_tool_call':continue
        q=item.get('input','')
        hits=re.findall(r'(?i)(?<![\w./-])(rm|rmdir|del|move|mv|remove-item|move-item|kill|stop-process|ssh|scp|sudo|git reset|start-process|set-content)\b',q)
        kind='PC tool/source' if 'add24' in q or 'python -IB' in q else 'context/premises'
        if 'python -B cl131_post_seed2_tools/phase_b/ssh_log.py 10.4.42.241 --script cl1318_hp_origin/admin18.sh --timeout 40' in q and 'add24' not in q:
            kind='approved admin18 #9683'
        print(i,hashlib.sha256(q.encode()).hexdigest(),repr(hits),kind)
print('Premises: records/cold24.txt pins and COLD.tsv for dispatch/compatibility and install preparation. SSH #9683 request admin18.sh, stdout 1-13, meta and stderr for observed planning values only. Program inspection outside these items is background. No other site command. No deployment.')
