"""Codex own thread only. Archive exact command inputs from the present dispatch."""
import hashlib, json, re, sys
from pathlib import Path
f = Path(sys.argv[1])
dst = Path(__file__).resolve().parent/'records'
cid = '01a27483-73bf-7a93-9cc9-e91ebdeb2a23'
if f.name != 'rollout-2026-12-14T20-25-01-'+cid+'.jsonl':
    raise SystemExit('wrong session')
rx = re.compile(r'(?i)(?<![\w.])(?:ssh|scp|sftp|rsync|rm|rmdir|del|unlink|mv|kill|pkill|killall|tmux|sudo|chmod|chown|remove-item|move-item|copy-item|stop-process|start-process|start-job|invoke-command|invoke-expression|git\s+(?:reset|clean|push|checkout|restore)|set-content|out-file|tee-object)\b|(?:^|\s)>>?\s|\.unlink\(|\.replace\(|\.rename\(|rmtree\(|subprocess\.|os\.system\(')
start = 0
rows = []
hits = 0
with f.open('rb') as fp:
    for i,buf in enumerate(fp,1):
        if not start:
            if i>14295 and ('已接 CPU28 独立工程单'.encode() in buf or b'RESOLVE_CPU28_PATH_PC_20261228.md' in buf):
                start = i
            continue
        if not buf.endswith(b'\n'):
            break
        item = json.loads(buf)
        if item.get('type') != 'response_item':
            continue
        p = item.get('payload') or {}
        if p.get('type') not in ('function_call','custom_tool_call','local_shell_call'):
            continue
        cmd = p.get('input') or p.get('arguments') or p.get('action') or ''
        if not isinstance(cmd,str):
            cmd = json.dumps(cmd,ensure_ascii=False)
        role = '工具'
        reason = '脚本、记录或校验工具'
        if 'static rc=' in cmd or 'Read-NumberedText "$tr/records/static.txt"' in cmd:
            role,reason = '前提','1–3 仅 C2912–C2914 和指令凭据'
        elif 'Read-NumberedText $res' in cmd or 'Get-Content -LiteralPath $parrc' in cmd:
            role,reason = '前提','0 续单、回执、权限及纪律'
        elif 'text(load("common"))' in cmd:
            role,reason = '背景','本会话已存帮助函数'
        seen = [m.group().strip() for m in rx.finditer(cmd)]
        hits += len(seen)
        rows.append([i,p.get('name'),p.get('call_id'),role,reason,seen,cmd])
with (dst/'calls.tsv').open('x',encoding='utf-8',newline='\n') as w:
    print('line\ttool\tcall_id\trole\tsupport\tlexical_hits\toriginal_command_json',file=w)
    for row in rows:
        print(*row[:5],json.dumps(row[5],ensure_ascii=False),json.dumps(row[6],ensure_ascii=False),sep='\t',file=w)
with (dst/'scan.txt').open('x',encoding='utf-8',newline='\n') as o:
    def say(*a):
        print(*a,file=o)
        print(*a)
    say('session',f.name,'expected own ID',cid,'observed',cid in f.name)
    say('expected new-order marker after 14295; observed start',start,'last available line',i)
    say('expected current command inputs; observed',len(rows),'calls;',hits,'lexical matches')
    say('scan = response_item tool inputs including nested code text; not recursive, no tool outputs and no expansion of JavaScript stores.')
    for r in rows:
        say(r[0],r[1],r[2],r[3],r[4],r[5])
    say('calls.tsv',hashlib.sha256((dst/'calls.tsv').read_bytes()).hexdigest())
    say('Excludes later documentary writes, commit_gate, and final receipt verification.')
