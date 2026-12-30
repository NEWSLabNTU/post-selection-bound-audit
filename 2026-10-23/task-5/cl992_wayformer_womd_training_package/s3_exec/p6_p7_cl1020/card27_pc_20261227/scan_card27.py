"""Own Codex command input scan. No results, messages or reasoning harvested. PC only."""
from pathlib import Path
import re,sys,json,hashlib
D=Path(__file__).resolve().parent
def h(x):return hashlib.sha256(x).hexdigest()
mode=sys.argv[1]
if mode not in ('before','after') or h(Path(__file__).read_bytes())!=sys.argv[2]:raise SystemExit('self')
session=Path.home()/'.codex/sessions/2026/12/14/rollout-2026-12-14T20-25-01-01a27483-73bf-7a93-9cc9-e91ebdeb2a23.jsonl'
patterns={'destructive':r'(?i)(?<![\w.])(?:remove-item|move-item|clear-content|del|rm|rmdir|mv|kill(?:all)?|pkill|sudo|shutdown|reboot|stop-process|truncate|shutil.rmtree|os.remove|unlink)\b|\.unlink\s*\(|>\s*[^ >=\d]','net':r'(?i)(?:\bssh(?:\.exe)?\s|--script|10\.4\.42\.24[13]|invoke-webrequest|send_message_to_thread|ssh_log\.py)','write':r'(?i)(?:write|new-item|set-content|createnew|open\(.x|apply_patch)'}
with (D/'records'/('commands_'+mode+'.tsv')).open('x',encoding='utf8') as out, session.open('rb') as inp:
    print('source',session,'from line 13252 through snapshot EOF; response_item command inputs only, no model/opaque/tool outputs',file=out)
    print('before',sys.argv[2],'patterns',json.dumps(patterns),file=out)
    print('line\tUTC\tcall\ttool\tinput_sha256\tflags\tmatched_tokens\tnamed_basenames',file=out)
    count=0
    for i,raw in enumerate(inp,1):
        if i<13252:continue
        if i==13252 and b'01a2b7f1-877e-7e61-b7bf-1a837e1f2776' not in raw:raise SystemExit('start')
        if not any(t in raw[:200] for t in [b'"type":"custom_tool_call"',b'"type":"function_call"']):continue
        row=json.loads(raw)
        if row['type']!='response_item':continue
        item=row['payload']
        if item['type'] not in ('custom_tool_call','function_call'):continue
        cmd=item.get('input') or item.get('arguments') or ''
        hits={k:sorted(set(re.findall(rx,cmd))) for k,rx in patterns.items() if re.search(rx,cmd)}
        names=sorted(set(re.findall(r'(?<![\w.-])[\w.-]+\.(?:py|sh|md|txt|tsv|jsonl?|ps1)\b',cmd,re.I)))
        print(i,row['timestamp'],item['call_id'],item['name'],h(cmd.encode()),','.join(hits) or '-',json.dumps(hits,ensure_ascii=True),','.join(names),sep='\t',file=out)
        count+=1
    print('snapshot end',i,'calls',count,'after',h(Path(__file__).read_bytes()),file=out)
    if not count or h(Path(__file__).read_bytes())!=sys.argv[2]:raise SystemExit('missing scan')
    print(mode,count,i)
