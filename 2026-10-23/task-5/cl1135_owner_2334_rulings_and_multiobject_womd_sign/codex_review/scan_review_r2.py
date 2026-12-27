"""Scan this Codex session only. No message text, hidden reasoning or tool output is copied.
Collect command-side references (not evidence that a file was read in full). See the review for indirect reads."""
from pathlib import Path
import hashlib, json, os, re, sys
here=Path(__file__).resolve().parent
tid='01a27018-c4a0-7123-866e-a9fe73f0e22c'
src=Path.home()/'.codex'/'sessions/2026/12/13'/('rollout-2026-12-13T23-50-01-'+tid+'.jsonl')
pat=re.compile(r'(?i)(?:^|[;&\n|]\s*|[ \t])((?:remove|clear|move|rename|set|out|copy|stop|start|invoke)-(?:item|content|file|process|command)|rm|rmdir|del|mv|kill|pkill|ssh|scp|sftp|sudo|git\s+(?:push|reset|clean|restore)|shutil\.rmtree|os\.(?:remove|unlink|system)|\.unlink|\.write_(?:text|bytes))(?=\s|\(|$)|\*\*\* (?:Delete|Move|Update) File:|(?:^|\s)>>?\s+[^\s\d]')
names=re.compile(r'(?i)[\w-]+\.(?:md|py|txt|tar|jsonl|json|sh|log)\b|\bC(?:0[1-9]|1[0-3])\b')
assert sys.argv[1] in ('premises','close')
assert os.environ['CODEX_THREAD_ID']==tid
with (here/'records'/('scan_'+sys.argv[1]+'.txt')).open('x',encoding='utf-8') as out:
    def put(*args,**kwargs):
        print(*args,file=out,**kwargs)
    put('Codex session',src.name,'scanner',hashlib.sha256(Path(__file__).read_bytes()).hexdigest())
    put('Coverage: response_item custom_tool_call/function_call input only. All exec inputs, including JS wrappers. Excludes tool outputs and messages. Review labels cover indirect, dynamically expanded and helper-internal paths.')
    put('line | tool | category | command-side tokens or file hints | command risk matches')
    n=hits=other=0
    with src.open(encoding='utf-8') as f:
        for i,line in enumerate(f,1):
            if not line.endswith('\n'):
                break
            item=json.loads(line)
            a=item.get('payload',{})
            if item.get('type')!='response_item' or a.get('type') not in ('custom_tool_call','function_call'):
                continue
            inp=a.get('input') or a.get('arguments') or ''
            if not isinstance(inp,str):
                inp=json.dumps(inp)
            name=a.get('name','?')
            if name!='exec':
                other+=1
            n+=1
            author="load('addfile')" in inp or 'tools.apply_patch(' in inp or "store('report" in inp
            group='author/tool definition' if author else ('local script or submission' if 'python -B' in inp else 'inspection or draft assembly')
            # Report lexical matches conservatively, including authored prose or source fragments.
            found=[x.group().strip() for x in pat.finditer(inp)]
            hits+=len(found)
            hints=sorted(set(names.findall(inp)))
            put(i,name,group,','.join(hints) or '-',repr(found),sep=' | ')
    put('through line',i,'calls',n,'non-exec',other,'risk hits',hits)
    put('Limit: not a syscall trace. JS storage, assembled paths, in-script I/O, and subsequent calls require manual reconciliation.')
