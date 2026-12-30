"""Current Codex inputs serialized in memory. No access to session or server logs."""
import json,re
from pathlib import Path
root=Path(__file__).parent
pattern=re.compile(r'(?i)(?<![\w.-])(?:rm|rmdir|remove-item|clear-content|del|erase|move|move-item|mv|kill|taskkill|stop-process|ssh|scp|rsync|sudo|chown|chmod|unlink|rmtree|truncate|set-content|writealltext|add-content|out-file|new-item|>>?)(?![\w.-])')
print("Source: current 29B in-memory shell inputs, step 0 to administrative cutoff, ordinals 1-9")
for record in (root/'records/commands.jsonl').read_text('utf-8').splitlines():
    line=json.loads(record)
    print(line['ordinal'],'exit',line['exit'],'tokens including literals',pattern.findall(line['cmd']))
print('step0.ps1',pattern.findall((root/'step0.ps1').read_text('utf-8')))
print('Excluded: tool internals, later filing, non-command fields. Manual supplement records/register.txt.')
