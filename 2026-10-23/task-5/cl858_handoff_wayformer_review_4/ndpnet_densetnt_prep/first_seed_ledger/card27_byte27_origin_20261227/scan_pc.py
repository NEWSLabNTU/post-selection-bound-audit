"""Only this Codex session, CARD27/BYTE27 local-only calls. Not a site tool."""
from pathlib import Path
import sys, json, hashlib, re
sys.stdout.reconfigure(encoding="utf-8")
o=Path(__file__).resolve().parent
source=Path.home()/'.codex/sessions/2026/12/13/rollout-2026-12-13T22-02-30-01a26fb6-563a-7ef3-ba9b-254c24511ea7.jsonl'
danger=re.compile(r'(?i)(?<![\w.-])(?:rm|del|erase|kill|pkill|killall|sudo|rmdir|reboot|shutdown|systemctl|remove-item|move-item|stop-process|git\s+(?:push|reset|clean)|unlink|rmtree|truncate|drop\s+table)\b')
print("Codex",source.name,"from 2871 through cutoff below; tool inputs only, excludes outputs and internal fields")
print("Earlier administrative instructions copied from this same thread, not system or tool results")
calls=0
with (o/'records/commands.jsonl').open('x',encoding='utf8') as outfile:
    for n,line in enumerate(source.open(encoding='utf8'),1):
        if n<2871 and n not in (14,955,1287,2778,2841):continue
        obj=json.loads(line)
        if obj['type']!='response_item':continue
        p=obj['payload']
        if n<=2871:
            text=p.get('output') if n>1287 else p['content'][0]['text']
            print(n,text.split('<input>')[-1].split('</input>')[0][:240].replace('\n',' '))
            continue
        if p['type'] not in ('custom_tool_call','function_call'):continue
        raw=p.get('input',p.get('arguments',''))
        h=hashlib.sha256(raw.encode()).hexdigest()
        calls+=1
        print('TOOL',calls,n,obj['timestamp'],p['name'],h)
        print(json.dumps(dict(n=n,time=obj['timestamp'],tool=p['name'],sha=h,raw=raw),ensure_ascii=False),file=outfile)
        for idx,s in enumerate(raw.splitlines(),1):
            if danger.search(s): print('LEXICAL',n,idx,danger.findall(s))
print('CUTOFF',n,'calls',calls,'check final local paperwork separately')

